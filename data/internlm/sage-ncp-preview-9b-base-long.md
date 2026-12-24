# internlm/Sage-NCP-Preview-9B-Base-Long

## Resumen

Sage-NCP-Preview-9B-Base-Long es un modelo de lenguaje de 8,90 mil millones de parámetros desarrollado por InternLM (Shanghai AI Laboratory) que extiende la ventana de contexto del checkpoint base Sage-NCP-Preview-9B-Base desde 8.192 hasta 262.144 tokens. El modelo introduce una arquitectura híbrida denominada Next Concept Prediction (NCP), que combina la predicción token a token tradicional con la predicción de conceptos: bloques de cuatro tokens que se codifican en un espacio vectorial compacto y se usan para guiar la generación del bloque siguiente.

La relevancia de esta ficha radica en dos factores. Primero, el modelo se publica bajo licencia Apache 2.0 con pesos abiertos en formato safetensors y arquitectura personalizada (`SageNCPForCausalLM`), lo que permite su estudio y despliegue en infraestructura propia. Segundo, el uso combinado de 16 capas Gated DeltaNet y 4 capas de Multi-head Latent Attention (MLA) repartidas por bloques de cuatro (tres GDN seguidas de una MLA) representa una apuesta por arquitecturas híbridas estado-espacio y atención latente para contextos ultra largos.

Esta variante "Base-Long" se entrenó con YaRN a una escala de 32× sobre el base, con 3.000 pasos de continuación sobre secuencias de 262.144 tokens. Sirve como inicialización para la variante Base-Agentic del mismo proyecto y está orientada a tareas de razonamiento y comprensión de documentos extensos en inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida `SageNCPForCausalLM`: token encoder (8 capas), concept predictor (16 capas) y token decoder (8 capas); Gated DeltaNet + Multi-head Latent Attention (MLA), con Next Concept Prediction (NCP) |
| Parametros totales | 8.896.602.394 (8,90B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (entrenado con YaRN, 32× sobre 8.192) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32; el autor muestra carga en BF16) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Otros datos técnicos relevantes: dimensión oculta / feed-forward de 4.096 / 12.288, 16 cabezas Q/K y 32 cabezas V en Gated DeltaNet (128 dimensiones por cabeza), MLA con 24 cabezas, rango de query 1.536 y rango K/V 512, 248.320 filas de embedding de tokens, codificación posicional YaRN con base RoPE 10.000.000 y factor 32×. Tamaño del repositorio: 35,6 GB.

## Arquitectura y entrenamiento

Sage-NCP combina la predicción clásica del siguiente token con una segunda tarea llamada Next Concept Prediction. Cada concepto representa un bloque de cuatro tokens: el encoder promedia los hidden states de los tokens 1–4 para formar el primer concepto, el predictor estima la representación conceptual de los tokens 5–8 y el decoder usa esa predicción para generar esos cuatro tokens uno a uno. El predictor de conceptos emplea 32 codebooks, cada uno con 128 vectores de 128 dimensiones; una cabeza independiente puntúa los vectores de cada codebook y calcula una suma ponderada, cuyos 32 resultados se concatenan en un vector de concepto de 4.096 dimensiones.

La columna vertebral consta de bloques de cuatro capas: tres capas Gated DeltaNet seguidas de una capa MLA. Conexiones residuales aprendidas mezclan estados entre capas y transportan información del encoder y del predictor al decoder. El checkpoint Base combina pesos de los pasos de mid-training 68.000, 76.000 y 92.000. Para extender el contexto se aplicó YaRN a las dimensiones rotatorias de las capas MLA con factor 32 y base RoPE de 10.000.000, seguido de una fase de continuación de 3.000 pasos: cada paso procesó 128 secuencias de 262.144 tokens, totalizando 100,66 mil millones de posiciones de token (incluido padding).

## Capacidades

- Generación de texto autoregresiva en inglés y chino.
- Modelado de contexto largo: ventana de 262.144 tokens entrenada explícitamente con YaRN a 32×.
- Predicción de conceptos a nivel de bloque de cuatro tokens (NCP), integrada en la arquitectura y usada como señal auxiliar durante el decoding.
- Razonamiento de opción múltiple y question answering corto (evaluado en C-Eval y NQ-Open con ventana de 8.192).
- Capacidad de servir como checkpoint base para post-entrenamiento posterior (el autor lo usó para inicializar Base-Agentic).
- No se documentan tool calling, function calling, capacidades de agente, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Análisis de documentos extensos: informes legales, expedientes o manuales que superen los 100.000 tokens pueden procesarse en una única pasada gracias a los 262.144 tokens de contexto; útil para resumen y extracción estructurada sin chunking agresivo.
- Búsqueda de información en corpus largos sin RAG: el modelo permite responder preguntas sobre contenidos íntegros cargados en contexto, evitando la complejidad de pipelines de recuperación.
- Generación de resúmenes de repositorios de código completos: al mantener trazas de contexto largas, puede condensar varios archivos y su interacción aunque no esté entrenado específicamente para código.
- Experimentación en investigación de arquitecturas híbridas: como checkpoint base con capas Gated DeltaNet + MLA y NCP, es adecuado para quienes estudian alternativas a transformers densos en tareas de long-context.
- Inicialización para post-entrenamiento propio: al ser un base checkpoint con licencia Apache 2.0, es un punto de partida razonable para SFT o RLHF orientados a dominio específico en inglés o chino.
- Evaluación comparativa de mecanismos de extensión de contexto: útil como referencia para medir eficacia de YaRN a 32× frente a otros esquemas (LongRoPE, Position Interpolation) en el mismo backbone.
- Aplicaciones de atención al cliente en contextos con historial muy largo (múltiples sesiones o registros extensos): el modelo puede gestionar diálogos con grandes cantidades de historial acumulado sin degradar la ventana.

## Benchmarks y rendimiento

El autor publica resultados en dos tareas de question answering en ventana corta de 8.192 tokens, en BF16 y con 5 ejemplos por prompt (el checkpoint almacena pesos en FP32; escala 0–100):

| Checkpoint | C-Eval accuracy | NQ-Open F1 |
|---|---:|---:|
| **Base-Long** (este modelo) | 70,88 | 26,51 |
| Base-Agentic | 69,02 | 23,39 |

Notas metodológicas: C-Eval cubre las 1.346 preguntas de validación en 52 asignaturas, eligiendo la letra más probable con desempate por orden de opción y promediando accuracy. NQ-Open cubre 3.610 preguntas sin pasajes recuperados, con decoding greedy, límite de 256 tokens generados y F1 normalizado por token sobre la primera línea no vacía, tomando el máximo entre respuestas de referencia.

No hay resultados publicados de MMLU, HumanEval, GSM8K ni benchmarks específicos de long-context en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos se publican en FP32 (35,6 GB de repositorio). Cargado en BF16 el modelo ocupa aproximadamente 17,8 GB solo de pesos; con KV cache y overhead de runtime es habitual trabajar con 24–32 GB. No se publican cifras oficiales de VRAM ni de cuantización.
- GPUs recomendadas: el ejemplo del autor usa una única GPU CUDA con soporte BF16 (`device_map={"": "cuda:0"}`). Para una sola GPU de 24 GB en BF16 encaja con margen ajustado; para contextos largos reales (cientos de miles de tokens) se requerirá hardware con mucha más memoria o técnicas de KV comprimido. No se detallan modelos concretos (A100, H100, RTX 4090) en la documentación.
- GPU de consumo: puede cargarse en RTX 4090 (24 GB) en BF16 con contexto corto; contextos largos y procesamiento simultáneo probablemente excedan su memoria. No hay confirmación oficial.
- Opciones de despliegue: el autor documenta Transformers 5.18.0 con `trust_remote_code=True` y LMDeploy en un entorno separado. No se menciona vLLM, llama.cpp, Ollama ni TGI, y el hecho de usar arquitectura `custom_code` limita el soporte inmediato en muchos runtimes.
- Latencia y throughput: no disponibles. El autor advierte que la implementación de Transformers recomputa el prefijo completo en cada paso de decoding (`use_cache=False` en el ejemplo), lo que implica un coste cuadrático y explica que probablemente LMDeploy u otra stack optimizada sea necesaria para producción.
- Requisitos de software en el ejemplo: Python 3.12, torch 2.9.1, transformers 5.18.0, accelerate 1.12.0, flash-linear-attention 0.5.1, fla-core 0.5.1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| **Sage-NCP-Preview-9B-Base-Long** | 8,90B | 262.144 | Apache 2.0 | Arquitectura híbrida Gated DeltaNet + MLA con NCP; entrenado con YaRN 32× |
| Sage-NCP-Preview-9B-Base (mismo proyecto) | 8,90B | 8.192 | Apache 2.0 | Checkpoint base sin extensión de contexto; este modelo lo extiende |
| Sage-NCP-Preview-9B-Base-Agentic | 8,90B | no disponible | Apache 2.0 | Variante agentic inicializada desde este checkpoint; C-Eval 69,02 y NQ-Open F1 23,39 |
| Otros modelos abiertos ~9B con contexto largo | no disponible | no disponible | — | No se dispone de comparaciones publicadas por el autor en la información proporcionada |

## Limitaciones y advertencias

- Idiomas: solo inglés y chino están declarados; no hay evaluación multilingüe y es probable un rendimiento degradado en otros idiomas, incluido el castellano.
- Arquitectura personalizada: requiere `trust_remote_code=True` y dependencias específicas (flash-linear-attention 0.5.1, fla-core 0.5.1, torch 2.9.1, transformers 5.18.0), lo que limita la portabilidad y el soporte en herramientas estándar.
- Rendimiento de decoding: la implementación de referencia recomputa el prefijo completo en cada paso (`use_cache=False`), lo que resulta inaplicable para producción en contextos largos; el autor sugiere LMDeploy, pero no publica métricas de latencia o throughput.
- Benchmarks escasos: solo se han publicado C-Eval (70,88) y NQ-Open F1 (26,51) con ventana de 8.192, no con la ventana máxima de 262.144; el comportamiento real a long-context no está cuantificado por el autor.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o de verificación factual; se recomienda validación humana en producción.
- Sesgos: no se documentan análisis de sesgos ni evaluaciones de seguridad; al ser un checkpoint base sin alineamiento explícito (no Instruct), es esperable ausencia de filtros y de comportamiento ajustado a directrices.
- Licencia Apache 2.0: permite uso comercial, pero los términos de la licencia y la atribución deben cumplirse; al ser un modelo base, no incluye cláusulas adicionales de uso aceptable documentadas en la ficha.
- Estado "Preview": el nombre indica un checkpoint de vista previa; cambios sustanciales entre versiones son esperables.
- Modelo orientado a base: sin fine-tuning de instrucciones no debe usarse como asistente conversacional listo para producción; es necesario SFT/RLHF o usar la variante Instruct o Agent.
- Reproducción: el autor indica que se usó padding en el cálculo de tokens entrenados (100,66 mil millones incluyendo padding); la composición exacta del dataset de continuación no está detallada.
- No hay información sobre cuantizaciones (GPTQ, AWQ, GGUF) publicadas oficialmente.

## Enlaces

- Hugging Face: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base-Long
- Checkpoint Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Variante Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Variante Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Variante Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- Variante Base-Agentic: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base-Agentic
- Colección de checkpoints: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Fichero de requisitos: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base-Long/blob/main/requirements.txt
- Paper (arXiv): 2609.10715 (URL completa no proporcionada en la información disponible)
