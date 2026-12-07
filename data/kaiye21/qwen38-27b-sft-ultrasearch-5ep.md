# kaiye21/qwen38-27b-sft-ultrasearch-5ep

## Resumen

Qwen3.8-27B SFT ultrasearch es un ajuste fino supervisado (SFT) de parámetros completos sobre el modelo base Qwen3.8-27B, desarrollado por el usuario kaiye21. El modelo parte del base sin instruir (no de una versión instruct) y se entrena sobre 20.000 trayectorias agénticas de búsqueda del dataset openbmb/UltraData-SFT-Agent-2609, en su configuración Search_Agent. El objetivo es especializar al modelo en razonamiento agéntico con llamadas a herramientas de búsqueda, supervisando tanto los bloques de razonamiento (etiquetas think) como las llamadas estructuradas a herramientas.

Se trata de la ejecución 2 de 4 de una comparativa de datasets; este repositorio concreto contiene la exportación temprana con parada anticipada en la iteración 750 de 2.120 (aproximadamente época 2), seleccionada por ser la región de mínima pérdida de validación antes del sobreajuste. El checkpoint final de 5 épocas y los intermedios permanecen en formato Megatron en la máquina de entrenamiento, no en este repositorio.

La arquitectura es un transformer híbrido con 64 capas que alterna GatedDeltaNet y atención completa cada 4 capas, con 26.896 millones de parámetros y un vocabulario de 248.320 tokens. El contexto de entrenamiento es de 262.144 tokens con empaquetado offline. Es relevante para quien investigue el ajuste de modelos Qwen de última generación para tareas de búsqueda agéntica y quiera evaluar el efecto de datasets de trayectorias con herramientas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 64 capas (3x GatedDeltaNet + 1x atención completa, intervalo 4), hidden 5120 |
| Parámetros totales | 26.895.998.464 (~26,9B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (contexto de entrenamiento; contexto nativo del base no disponible) |
| Tipos de cuantización | No disponible (pesos en safetensors bf16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (exportación HF lista para vLLM/transformers) |
| Vocabulario | 248.320 tokens |
| Cabecera MTP | No incluida en este repo; la cabecera base congelada está en kaiye21/qwen38-27b-sft-swetraj-5ep (carpeta mtp-base/) |
| Tamaño del repositorio | 53,8 GB |

## Arquitectura y entrenamiento

El modelo es un transformer híbrido de 64 capas que intercala bloques GatedDeltaNet con bloques de atención completa en un patrón de intervalo 4 (3 capas GDN por cada capa de atención completa), con dimensión oculta de 5120 y vocabulario de 248.320 tokens. Incorpora una cabecera de predicción multi-token (MTP) en la arquitectura base, pero el entrenamiento se realizó sin ella: el conversor HF a Megatron entrena solo el modelo principal, y un intento de incluir la MTP en el grafo con empaquetado a 256K provocó OOM determinista (+~43 GiB de activaciones). Donde otros repositorios incluyen tensores mtp, estos son la cabecera base sin tocar (congelada en la exportación), utilizables para decodificación especulativa con una aceptación algo menor que una cabecera entrenada conjuntamente.

El ajuste fino es de parámetros completos sobre el base sin instruir, con 19.000 trayectorias de entrenamiento y 1.000 de validación (split 95/5, semilla 42, sin filas descartadas), aproximadamente 445 millones de tokens reales contando los bloques think. Se usaron secuencias empaquetadas de 262.144 tokens con empaquetado offline (documentos más largos que el paquete se dividen, sin atención entre documentos). La configuración de paralelismo fue TP=2 / PP=1 / CP=4 (p2p) / DP=1, batch global 4 (mbs 1 x gas 4), optimizador Adam distribuido con lr 5e-6 a 5e-7 coseno, warmup de 15 iteraciones, clip-grad 3.0, beta2 0.999, weight decay 0.01, bf16, pérdida por token y estados del optimizador descargados a CPU. El schedule fue de 5 épocas con validación cada 15 iteraciones y checkpoint cada 50. La pérdida se calcula solo sobre turnos del asistente: la plantilla de chat renderiza el razonamiento como bloques think y las llamadas como bloques tool_call, ambos supervisados, mientras que las respuestas de herramientas y los turnos de usuario/sistema no lo están. El entrenamiento corrió en 8 GPUs de 139,8 GiB con Megatron-Bridge y Megatron-Core, backend de flash attention y ~9,3k tokens/s sostenidos, con un tiempo total de ~66 horas. La pérdida de entrenamiento bajó de ~0,40 (época 1) a ~0,28 (final), y la de validación pasó de 0,394 (época 1) a un mínimo de 0,390 en torno a la época 2, subiendo a 0,410 en la época 4, lo que indica sobreajuste tardío; este repositorio exporta el checkpoint de la iteración 750 (pre-sobreajuste).

## Capacidades

- Generación de texto y razonamiento paso a paso, con bloques de razonamiento (etiquetas think) supervisados durante el entrenamiento.
- Llamada a herramientas (tool calling / function calling) con esquemas de herramientas y llamadas estructuradas en formato tool_call.
- Razonamiento agéntico multi-paso orientado a búsqueda: planificación, emisión de llamadas de búsqueda e integración de resultados de herramientas.
- Especialización en trayectorias de agente de búsqueda, no en conversación general ni en instrucciones arbitrarias.
- Capacidades multilingües: no disponible (no se documentan idiomas en la información proporcionada).
- Capacidades de visión o audio: no disponibles (el modelo es de texto, tag qwen3_5_text).
- Modo thinking: sí, mediante etiquetas think supervisadas en el entrenamiento.

## Casos de uso

- Agente de búsqueda documental: el modelo puede recibir un esquema de herramienta de búsqueda y emitir llamadas estructuradas en bucle, integrando los resultados en el razonamiento. Es adecuado porque el entrenamiento se hizo exactamente sobre trayectorias de búsqueda agéntica con llamadas y resultados de herramientas.
- Investigación asistida con múltiples consultas: dado un tema, el modelo planifica consultas sucesivas, evalúa resultados intermedios y refina la búsqueda. El formato tool_call supervisado facilita el encadenamiento de llamadas.
- Extracción de información estructurada desde resultados de búsqueda: tras recibir fragmentos de documentos, el modelo razona y devuelve respuestas sintetizadas, apoyándose en el contexto de 262.144 tokens para manejar muchos fragmentos en una sola pasada.
- Evaluación de pipelines de agentes: al ser un baseline de una comparativa de datasets, sirve para medir el efecto de distintos corpus de trayectorias sobre la calidad del agente de búsqueda.
- Prototipado de asistentes de soporte técnico con acceso a base de conocimiento: el modelo puede emitir llamadas a una herramienta de consulta interna y redactar la respuesta final a partir de los resultados.
- Generación de trazas de razonamiento para destilación o anotación: los bloques think supervisados permiten usar el modelo para producir cadenas de razonamiento etiquetadas en tareas de búsqueda.
- Fine-tuning posterior o investigación académica: al ser un SFT de parámetros completos sobre el base, es un punto de partida para experimentos de alineación o de especialización adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta pérdidas de entrenamiento y validación (train lm loss ~0,40 a ~0,28; validación mínima 0,390 en torno a la época 2, 0,410 en la época 4) y métricas de entrenamiento (~9,3k tokens/s, ~66 h en 8 GPUs de 139,8 GiB).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 54 GB solo para pesos (26,9B parámetros x 2 bytes), más caché KV y activaciones; requiere GPUs de 80 GB o múltiples GPUs.
- Cuantización a 8 bits: ~27 GB de pesos; a 4 bits: ~14 GB de pesos, aunque no se publican versiones cuantizadas oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con tensor parallelism para bf16. En consumer GPU, solo con cuantización agresiva (4 bits) y contexto reducido; no se documenta soporte verificado.
- Opciones de despliegue: el repositorio indica que la exportación safetensors es compatible con vLLM y transformers. llama.cpp, Ollama o TGI no están documentados para este modelo.
- Latencia y throughput: no disponibles para inferencia; solo se conoce el throughput de entrenamiento (~9,3k tokens/s en 8 GPUs).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B SFT ultrasearch (este) | ~26,9B | 262.144 (entrenamiento) | no disponible | safetensors en HF | SFT de 5 épocas, exportación en época 2 |
| Qwen3.8-27B base sin ajustar | no disponible | no disponible | no disponible | no disponible en la información | Punto de partida del SFT |
| kaiye21/qwen38-27b-sft-swetraj-5ep | misma arquitectura | mismo contexto de entrenamiento | no disponible | safetensors en HF | Ejecución hermana de la misma comparativa; contiene la cabecera MTP base |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Sobreajuste documentado: la pérdida de validación sube a partir de la época 2 (0,390 a 0,410 en la época 4); este repositorio exporta el checkpoint pre-sobreajuste, pero el modelo final de 5 épocas no está aquí.
- Especialización estrecha: entrenado solo sobre trayectorias de búsqueda agéntica; el rendimiento en conversación general, código o matemáticas no está evaluado y probablemente sea inferior al de un instruct generalista.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que verificar la licencia del base Qwen3.8-27B y del dataset UltraData-SFT-Agent-2609 (Apache-2.0) antes de desplegar.
- Sin cabecera MTP entrenada: la decodificación especulativa con la cabecera base congelada tendrá menor tasa de aceptación que con una cabecera entrenada conjuntamente.
- Idiomas no documentados: no hay garantía de calidad multilingüe fuera del inglés, idioma predominante probable del dataset de entrenamiento.
- Riesgo de alucinación: como todo modelo generativo, puede inventar resultados de búsqueda o contenido de herramientas; la supervisión de las llamadas no elimina este riesgo en la respuesta final.
- Sesgos: no documentados, pero heredados del base y del corpus de trayectorias de búsqueda; no hay evaluación de sesgos en la información disponible.
- Evaluación ruidosa: la validación se hizo con eval-iters=2, por lo que las estimaciones de pérdida son ruidosas.
- Repositorio de bajo uso (61 descargas, 0 likes): no hay validación comunitaria ni reportes independientes de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/kaiye21/qwen38-27b-sft-ultrasearch-5ep
- Repositorio hermano con la cabecera MTP base: https://huggingface.co/kaiye21/qwen38-27b-sft-swetraj-5ep
- Dataset de entrenamiento: openbmb/UltraData-SFT-Agent-2609 (configuración Search_Agent, Apache-2.0), referencia en la model card; URL directa no disponible en la información proporcionada.
- Script de entrenamiento: megatron-sft/scripts/finetune_qwen38_27b_sft.py (ruta citada en la model card; repositorio no enlazado en la información disponible).
- Papers, blogs o demos adicionales: no disponibles en la información proporcionada.
