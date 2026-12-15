# dryson/Qwen-a35b-a3b-flash

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado en el repositorio `dryson/Qwen-a35b-a3b-flash` de Hugging Face, que redistribuye los pesos de la serie abierta Qwen4-35B-A3B de Qwen (Alibaba). Se trata de un modelo Mixture-of-Experts (MoE) muy disperso: 35.000 millones de parámetros totales con solo 3.000 millones activados por token, más 20.000 millones de parámetros de embeddings n-gram y 2.000 millones correspondientes a un módulo de predicción multi-token (MTP). La suma de pesos publicados en el Hub asciende a 19.349.865.712 parámetros y el repositorio ocupa 38,7 GB en formato safetensors.

Su relevancia radica en dos innovaciones: una arquitectura híbrida que combina Gated DeltaNet (atención lineal) con Qwen Sparse Attention (atención dispersa con presupuesto de 512 bloques o 2048 tokens), lo que reduce drásticamente la huella de caché KV y permite una ventana de contexto nativa de 1.048.576 tokens; y un enfoque orientado a agentes de largo horizonte, con menor número de rondas de interacción y razonamiento más conciso. La licencia es Apache 2.0, lo que facilita el uso comercial y la auto-hospedaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido causal con encoder de visión: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, MoE con 256 expertos (8 enrutados + 1 compartido), n-gram embeddings y MTP |
| Parametros totales | 35B en el LM (3B activados) + 20B de n-gram embedding + 2B MTP; 19.349.865.712 parámetros totales según metadatos del Hub |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | No disponible (no se detallan en la información proporcionada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (Transformers); compatible con vLLM, SGLang y TokenSpeed |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado como 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimensión 128), con un presupuesto de 512 bloques o 2048 tokens. El MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512. La dimensión oculta es 2048, el vocabulario (padded) es 248320 y se añaden 10.000.000 de n-gram embeddings (bigramas/trigramas) en la capa 2. Dispone además de un Gated Residual con 4 ramas y rango de cuello de botella 256.

El entrenamiento comprende fases de pre-entrenamiento y post-entrenamiento; la model card no detalla el número de tokens ni la composición del dataset, ni confirma si hubo RLHF o DPO. El módulo MTP (1 capa, entrenado con múltiples pasos) se actualizó el 2026/12/07 para mejorar la velocidad de generación sin modificar los pesos principales. El modelo está orientado a cargas agénticas de largo horizonte y a tareas de código con entregables visuales (frontend, modelado 3D, desarrollo de videojuegos).

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo de pensamiento diferenciados y más concisos que en generaciones anteriores.
- Comprensión de imagen y texto (pipeline `image-text-to-text`), con encoder de visión integrado.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas multi-paso y menor número de rondas de interacción.
- Contexto extremadamente largo (1M tokens nativos) gracias a la atención lineal y dispersa.
- Compatibilidad con tool calling y function calling a través de los frameworks de serving (vLLM, SGLang, TokenSpeed) y de la API oficial Qwen Cloud, que incluye herramientas integradas.
- Decodificación especulativa mediante el módulo MTP para acelerar la generación.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agentes autónomos de largo horizonte: el modelo puede mantener tareas de decenas o cientos de pasos con contexto de 1M tokens, reduciendo el número de rondas de interacción y el coste por tarea completada.
- Desarrollo frontend asistido: genera componentes y aplicaciones web completas con entregables visuales, integrándose en pipelines de CI/CD mediante tool calling.
- Atención al cliente multi-turno: gestiona conversaciones extensas con historial largo sin degradación de contexto, gracias a la ventana de 1M tokens y a la caché KV reducida.
- Análisis de documentos e imágenes: al aceptar entrada image-text, sirve para extraer información de capturas, diagramas o documentos escaneados junto con texto.
- Automatización de flujos de trabajo profesionales: la model card cita benchmarks como Work360 y AutomationBench-AA orientados a flujos industriales y profesionales, lo que lo hace adecuado para asistentes de conocimiento.
- Generación de código en producción: compatible con vLLM, SGLang y TokenSpeed, se despliega detrás de endpoints compatibles con OpenAI para autocompletado y revisión de código.
- Modelado 3D y desarrollo de videojuegos: la model card destaca mejoras en código para entregables creativos con software y herramientas profesionales.
- Despliegue local auto-hospedado: al ser Apache 2.0 y con solo 3B parámetros activos, es viable en infraestructura propia para equipos que no quieren depender de la API en la nube.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en el texto proporcionado.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 19,35B parámetros en safetensors y 38,7 GB de repositorio, la inferencia en BF16 requiere del orden de 70 GB de VRAM, y en cuantización de 8 bits alrededor de 20-25 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, GPUs de datacenter como A100 80GB o H100 son las candidatas naturales para BF16.
- Cabe en GPU de consumo: no confirmado; con cuantización agresiva (4 bits) podría aproximarse a GPUs de 24 GB, pero no hay datos oficiales.
- Opciones de despliegue: vLLM, SGLang y TokenSpeed (recomendados para producción); compatible con Hugging Face Transformers. No se menciona llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; la model card indica que varían significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, el propio modelo se sitúa en la categoría de MoE dispersos de ~35B totales y ~3B activos con contexto de 1M tokens, pero no se han facilitado cifras de alternativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta; como todo LLM, requiere verificación en tareas de alta precisión.
- Limitaciones de contexto o idioma: la ventana es de 1M tokens, pero no se especifican idiomas soportados ni calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos de la API Qwen Cloud si se usa el servicio gestionado.
- El repositorio `dryson/Qwen-a35b-a3b-flash` es una redistribución de terceros (0 descargas, 0 likes, creado el 2026-12-15); no es el repositorio oficial de Qwen, por lo que se recomienda verificar la integridad de los pesos antes de usarlos en producción.
- La model card está truncada en la información proporcionada (se corta en la sección de serving), por lo que pueden faltar advertencias adicionales del autor.
- El módulo MTP se actualizó el 2026/12/07; versiones antiguas del repositorio pueden tener distinta velocidad de generación.

## Enlaces

- Hugging Face: https://huggingface.co/dryson/Qwen-a35b-a3b-flash
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Qwen4-35B-A3B Overview en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (URL truncada en la información proporcionada)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
