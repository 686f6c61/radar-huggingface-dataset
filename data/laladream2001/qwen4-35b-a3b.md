# laladream2001/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado bajo licencia Apache 2.0, distribuido en el repositorio de Hugging Face `laladream2001/Qwen4-35B-A3B`. Según la model card, forma parte de la serie abierta Qwen4 y emplea una arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE) de 256 expertos. El modelo declara 35B de parámetros activables con 3B activados por token, a los que se suman 20B de embeddings n-gram y 2B de MTP (multi-token prediction), lo que explica que el recuento real de safetensors ascienda a 56.823.261.843 parámetros totales.

La propuesta central es la eficiencia en secuencias largas: la ventana de contexto nativa alcanza 1.048.576 tokens y la arquitectura reduce la huella de caché KV gracias a la atención lineal y al indexador disperso. El modelo está orientado a cargas de trabajo agénticas de largo horizonte, generación de código y tareas multimodales de imagen-texto, con un pipeline declarado `image-text-to-text`.

Es relevante ahora porque representa la continuación de la familia Qwen4 en formato abierto, con compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed, y porque su diseño MoE de baja activación (3B activos sobre 35B nominales) apunta a un coste de inferencia contenido para despliegues autoalojados. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado resultados numéricos de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Vision Encoder; híbrido de Gated DeltaNet (atención lineal) y Qwen Sparse Attention, con MoE y embeddings n-gram |
| Parametros totales | 56.823.261.843 (safetensors); 35B nominales + 20B n-gram embedding + 2B MTP según model card |
| Parametros activos | 3B activados por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado como 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La dimensión oculta es 2048 y el embedding de tokens es de 248.320 entradas (con padding). La Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones y un indexador con estructura MQA de 4 cabezas de consulta y 1 cabeza de clave compartida, con presupuesto de 512 bloques o 2048 tokens. La capa MoE contiene 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto 512. Incorpora además un residual con puerta de 4 ramas y rango de cuello de botella 256, y una capa MTP entrenada con múltiples pasos.

La innovación declarada se concentra en tres frentes: la combinación de atención lineal y atención dispersa para reducir el coste y la caché en secuencias largas; los embeddings n-gram (10 millones de bigramas y trigramas en la capa 2), que mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador; y la eficiencia de tokens, con menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo. La model card indica que el modelo pasa por preentrenamiento y postentrenamiento, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. Esos datos figuran como no disponibles.

## Capacidades

- Generación de texto y razonamiento de propósito general en un modelo causal con codificador de visión.
- Procesamiento de imagen y texto de forma conjunta, dado el pipeline `image-text-to-text`.
- Capacidades agénticas de largo horizonte, orientadas a tareas sostenidas de conocimiento y productividad.
- Generación de código, con énfasis declarado en desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Razonamiento multimodal sobre gráficos y documentos visuales, según la referencia a ChartoGraphy en la model card.
- Niveles de esfuerzo de razonamiento diferenciados, con un modo de pensamiento más conciso por nivel.
- Contexto extremadamente largo de 1.048.576 tokens para documentos y conversaciones extensas.
- Compatibilidad con motores de servicio de producción (vLLM, SGLang, TokenSpeed) y con la API gestionada Qwen Cloud bajo el nombre `qwen4-35b-a3b`.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque la orientación agéntica y las herramientas integradas de la API oficial lo sugieren.

## Casos de uso

- Análisis de repositorios completos: con 1.048.576 tokens de contexto, el modelo puede ingerir un monorepositorio entero o una base de código extensa y responder preguntas de arquitectura, dependencias y refactorizaciones sin trocear el contenido.
- Agentes de productividad de largo horizonte: tareas que requieren múltiples pasos e interacción sostenida con herramientas, donde la eficiencia de tokens declarada reduce el número de rondas y el coste por tarea completada.
- Desarrollo frontend asistido: generación y revisión de componentes de interfaz, con soporte para flujos de trabajo sobre software profesional y maquetación a partir de capturas o especificaciones visuales.
- Modelado 3D y prototipado de videojuegos: el modelo declara capacidades específicas en entregables visuales y creativos, útiles para generar scripts de herramientas de modelado o lógica de juego.
- Procesamiento de documentos largos con imágenes: informes, contratos o expedientes que combinan texto extenso y gráficos, aprovechando el codificador de visión y el contexto nativo de un millón de tokens.
- Despliegue autoalojado en infraestructura propia: al ser Apache 2.0 y compatible con vLLM, SGLang y TokenSpeed, encaja en entornos con requisitos de soberanía de datos o sin acceso a APIs externas.
- Evaluación comparativa de modelos abiertos: útil como referencia de la arquitectura Qwen4 en experimentos de investigación sobre atención lineal, atención dispersa y MoE de baja activación.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en formato textual en la información proporcionada. No se han publicado cifras concretas en el texto consultado.

No se han publicado resultados de benchmarks en formato numérico en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo MoE con 3B parámetros activos y pesos totales de 56,8B requiere almacenar todos los pesos; en FP16 el repositorio ocupa 113,7 GB, por lo que se necesitan múltiples GPU o cuantización agresiva para caber en memoria.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del repositorio, un despliegue en FP16 exige varios aceleradores de clase A100/H100 con memoria agregada superior a 113 GB.
- Viabilidad en GPU de consumo: no confirmada. Con cuantización de 4 bits los pesos podrían rondar los 28-30 GB, lo que en teoría cabría en una RTX 4090 de 24 GB solo con cuantizaciones más agresivas o descarga parcial a CPU; no hay datos oficiales que lo confirmen.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card afirma mejoras de eficiencia en secuencias largas y menor huella de caché, pero sin cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks numéricos ni de especificaciones verificadas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa figura como no disponible.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B (safetensors) | 3B | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo entrenado con datos web, es previsible que herede sesgos de esos corpus, pero no hay evaluación publicada al respecto.
- Riesgo de alucinación: no cuantificado. La model card no incluye tasas de alucinación ni evaluaciones de veracidad.
- Idiomas soportados: no declarados. La ausencia de lista de idiomas impide garantizar un rendimiento multilingüe uniforme.
- Contexto: aunque la ventana nativa es de 1.048.576 tokens, no se han publicado evaluaciones de recuperación efectiva a esa longitud (needle-in-a-haystack u otras), por lo que el rendimiento real en el extremo del contexto no está verificado.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos de la API Qwen Cloud si se opta por el servicio gestionado en lugar del autoalojado.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta, sin historial de actualizaciones; el autor del repositorio (`laladream2001`) no coincide con el canal oficial de Qwen, lo que aconseja verificar la procedencia e integridad de los pesos antes de usarlos en producción.
- Requisitos de memoria: con 113,7 GB de pesos, el despliegue en precisión completa exige infraestructura multi-GPU; no hay guías publicadas de cuantización para este repositorio concreto.
- Compatibilidad de frameworks: la model card remite a las versiones más recientes de vLLM, SGLang y TokenSpeed, pero no especifica versiones mínimas ni configuraciones probadas.

## Enlaces

- Hugging Face: https://huggingface.co/laladream2001/Qwen4-35B-A3B
- Qwen Cloud (modelo `qwen4-35b-a3b`): https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- SGLang: https://www.sglang.io/
- vLLM: https://vllm.ai/
- Artificial Analysis (fuente de benchmarks citados): https://artificialanalysis.ai/
- Leaderboard de APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
