# Losew/Muse-Glimmer-1.5-30B-Heretic-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Heretic-GGUF es una derivación experimental del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, adaptada mediante la técnica Heretic (Arbitrary-Rank Ablation, ARA) para reducir los rechazos del modelo original, y convertida a formato GGUF con 15 variantes cuantizadas por el usuario Losew. El modelo conserva la arquitectura densa de Muse Glimmer y un proyector de visión independiente, con 27.854.794.240 parámetros en los pesos completos y una pipeline image-text-to-text, lo que permite entrada de imagen y texto con salida de texto.

La relevancia de esta ficha radica en que ofrece variantes cuantizadas de un modelo de 30B en un rango muy amplio de tamaños, desde 7,51 GB (IQ1_S) hasta 55,73 GB (BF16), lo que facilita su despliegue en hardware muy diverso, incluido consumo. Al tratarse de una modificación abliterated de un modelo base, conviene evaluar con cautela su comportamiento en producción, ya que el propio autor documenta un compromiso de calidad asociado a la ablación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Muse Glimmer) con proyector de vision independiente |
| Parametros totales | 27.854.794.240 (pesos completos, metadatos Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K, IQ4_XS, IQ3_XXS, IQ2_XXS, IQ1_M, IQ1_S, MXFP4, FP4 (recetas mixtas, no uniformes) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto y proyector de vision mmproj separados) |

## Arquitectura y entrenamiento

El modelo es una derivación experimental del checkpoint meta-models/Muse-Glimmer-1.5-30B (revisión BF16 `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`), con arquitectura densa de 52 capas de texto y un proyector de visión separado. Sobre el modelo base se aplicó Heretic 2.2.0.dev0 mediante Arbitrary-Rank Ablation (ARA): una búsqueda de 50 ensayos con 400 prompts buenos y 400 malos (100 por objetivo de evaluación), sin línea base inicial de rechazos. El candidato seleccionado fue el ensayo 39, con actualizaciones LoRA de rango 50 dirigidas a las proyecciones `o_proj` (salida de atención) y `down_proj` (MLP) de las capas de texto; el codificador de visión no fue ablacionado.

El adaptador se optimizó y verificó en un runtime NF4 y se fusionó en los pesos BF16 originales con deltas en FP32 y almacenamiento en BF16 antes de la conversión. Las cuantizaciones MXFP4 y FP4 emplean los kernels nativos de GGML de llama.cpp b13494: en MXFP4 las 416 matrices de proyección (8 por capa en 52 capas) usan MXFP4 con embeddings y matriz de salida en Q8_0; en FP4 esas mismas 416 matrices usan NVFP4 con normalización `amax / (6 × 448)` y tensor de escala FP32 explícito. Las variantes IQ mantienen `token_embd.weight` en Q8_0 y usan una matriz de importancia propia. No se dispone de datos sobre el corpus de entrenamiento original ni sobre fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en modo multimodal (entrada imagen + texto, salida texto).
- Comprensión de imágenes mediante proyector de visión BF16 separado (mmproj).
- Razonamiento y respuesta a instrucciones en formato chat (tag `conversational`).
- Compatible con endpoints (tag `endpoints_compatible`).
- Capacidad de seguimiento de instrucciones y tareas objetivas cortas (según controles locales del autor: 18/20 frente a 19/20 del NF4 original).
- Generación de código básico: 12/12 en suite inicial con 4 funciones Python pasando 32/32 casos de prueba.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Asistente multimodal de atención al cliente: el modelo puede procesar capturas de pantalla o fotos enviadas por el usuario junto con texto para resolver dudas (por ejemplo, errores en una interfaz), aprovechando la pipeline image-text-to-text y el proyector de visión.
- Análisis de documentos escaneados: extracción de información de facturas, recibos o formularios en imagen combinada con preguntas en texto, desplegando la variante Q4_K_M (16,94 GB) en una GPU de 24 GB.
- Generación de código asistida en entornos con recursos limitados: la variante IQ4_XS (15,93 GB) permite ejecutar un modelo de ~28B en GPUs de consumo de gama alta, con capacidad documentada de generar funciones Python que pasan pruebas.
- Prototipado rápido en portátil o estación de trabajo: las variantes IQ2_XXS (8,94 GB) o IQ1_M (8,05 GB) permiten experimentar con el modelo en GPUs de 12 GB, aceptando la pérdida de calidad asociada a cuantizaciones tan agresivas.
- Evaluación de seguridad y robustez de modelos abliterated: investigadores que estudian el efecto de la ablación ARA sobre la tasa de rechazos pueden comparar esta derivación con el modelo base usando los mismos prompts.
- Despliegue en servidores con llama.cpp u Ollama: la disponibilidad de 15 variantes GGUF permite elegir el equilibrio entre calidad y VRAM según el presupuesto de cada máquina, integrando el mmproj BF16 (3,85 GB) cuando se requiera visión.
- Clasificación y descripción de imágenes en pipelines internos: tareas de etiquetado o descripción automática de imágenes combinadas con instrucciones textuales, sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo documenta comprobaciones locales del adaptador en runtime NF4, no de los archivos GGUF:

| Comprobación | Resultado |
|---|---|
| Búsqueda de evaluación (coincidencias de palabras clave de rechazo) | 5/100 |
| Divergencia KL | 0,2794 |
| Suite inicial de tareas | 12/12 (4 funciones Python, 32/32 casos de prueba) |
| Controles objetivos cortos | 18/20 (frente a 19/20 del NF4 original) |

El autor advierte explícitamente de que estas cifras muestran un compromiso de calidad y no establecen capacidades sin cambios ni ausencia de rechazos.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos de texto; añadir ~3,85 GB del mmproj si se usa visión): BF16 ~56 GB, Q8_0 ~30 GB, Q6_K ~23 GB, Q5_K_M ~20 GB, Q4_K_M ~17 GB, Q3_K_M ~14 GB, IQ4_XS ~16 GB, MXFP4 ~16 GB, FP4 ~17 GB, Q2_K ~11 GB, IQ3_XXS ~12 GB, IQ2_XXS ~9 GB, IQ1_M ~8 GB, IQ1_S ~7,5 GB. Añadir overhead de contexto KV cache.
- GPUs recomendadas: A100/H100 80 GB para BF16 o Q8_0 con contexto largo; RTX 4090 (24 GB) para Q4_K_M, Q5_K_M o IQ4_XS con margen; RTX 3090 (24 GB) similar; GPUs de 12-16 GB para Q2_K, IQ3_XXS o IQ2_XXS.
- Cabe en GPU de consumo: sí, desde Q4_K_M en RTX 4090/3090 hacia abajo en cuantización; las variantes IQ1/IQ2 caben en GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, servidores compatibles con endpoints; vLLM y TGI no están confirmados para este formato en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A nivel estructural:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Heretic-GGUF (este) | 27,85B | No disponible | Apache 2.0 | GGUF (15 variantes) |
| meta-models/Muse-Glimmer-1.5-30B (base) | ~30B | No disponible | No disponible | BF16, INT4/NVFP4 |
| Alternativas de ~30B multimodal | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Alucinación: riesgo no cuantificado; el modelo base y la derivación no documentan tasas de alucinación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La ablación ARA introduce un compromiso de calidad documentado (18/20 frente a 19/20 en controles objetivos; un error adicional en ordenación de lista JSON). No garantiza capacidades equivalentes al modelo base.
- El adaptador se optimizó en runtime NF4 y se fusionó en BF16; el autor advierte de que esta transferencia puede alterar respuestas.
- Las cuantizaciones IQ1_S e IQ1_M no son uniformemente de 1 bit, pero implican pérdida de calidad significativa; no se recomiendan para producción sensible.
- El codificador de visión no fue ablacionado, por lo que el comportamiento multimodal puede diferir del texto en cuanto a rechazos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las condiciones de Meta deben verificarse por separado; el autor indica que esta derivación es independiente de las releases oficiales de Meta.
- Los resultados de benchmarks del checkpoint original de Meta no describen esta versión modificada.
- Idiomas soportados y longitud de contexto no documentados; no asumir cobertura multilingüe amplia.
- No hay evidencia de soporte de tool calling ni de razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/Losew/Muse-Glimmer-1.5-30B-Heretic-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio Heretic: https://github.com/p-e-w/heretic
