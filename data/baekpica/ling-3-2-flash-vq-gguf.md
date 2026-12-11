# Baekpica/Ling-3.2-flash-VQ-GGUF

## Resumen

Ling-3.2-flash VQ GGUF es una cuantización experimental de muy bajo bit del modelo multimodal Ling-3.2-flash de inclusionAI, publicada por el usuario Baekpica. El modelo base es un transformer híbrido de tipo mezcla de expertos (MoE) con 560B parámetros totales y 25B activos, diseñado para aceptar texto, imagen y vídeo y para trabajar con contextos de hasta 1.048.576 tokens. Esta conversión concreta reduce los pesos a unos 116 GB mediante una técnica de cuantización vectorial (VQ) con realimentación de error, pensada para caber en una única DGX Spark con 128 GB de memoria unificada.

La relevancia de esta ficha no está en el modelo original, sino en la receta de compresión: los expertos enrutados, que concentran el 96% de los pesos, se almacenan a 1,5 bits por peso mediante libros de códigos vectoriales de 8 dimensiones y 12 bits por vector, muy por debajo de los cuantizados GGUF de 4 bits habituales. El autor la presenta explícitamente como investigación exploratoria y no como sustituto directo del modelo fuente.

Arquitectura, tamaño y contexto están documentados en la model card: 72 capas con atención recurrente KDA y atención MLA con compuertas, 512 expertos enrutados con top-8, una capa MTP para decodificación especulativa y una torre de visión estilo Qwen3-VL. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con 63 capas KDA (atención delta recurrente) y 9 capas MLA con compuertas; capa MTP; torre de visión ViT |
| Parametros totales | 15.694.332.224 según safetensors del repo de cuantización; el modelo fuente declara 572,6B parámetros (incluyendo MTP y visión) |
| Parametros activos | 25B (560B-A25B en el modelo fuente) |
| Longitud de contexto | 262.144 tokens nativos; 1.048.576 con YaRN (factor 4, θ = 6.000.000) |
| Tipos de cuantizacion | Expertos enrutados en VQ de 8 dimensiones y 12 bits por vector (1,5 bits por peso); cuerpo en Q4_K; visión en BF16/F32; embeddings en BF16 |
| Idiomas soportados | en, zh, ko |
| Licencia | MIT |
| Formato de pesos | safetensors y GGUF (73 partes, 116,14 GB) |

## Arquitectura y entrenamiento

El modelo fuente sigue una arquitectura híbrida poco común: de las 72 capas, 63 usan Kimi Delta Attention (KDA), un mecanismo de atención recurrente con estado fijo, y solo 9 usan atención MLA completa sobre un latente de 512 dimensiones. Las capas 0 a 3 tienen FFN densa y de la 4 a la 71 hay MoE con 512 expertos enrutados, top-8 dentro de 4 de 8 grupos, router sigmoide con sesgo por experto y un experto compartido. El hidden es de 4.096, la FFN de experto de 1.280 y el vocabulario de 157.184 tokens. La capa 72 es una cabeza MTP con MLA y sus propios 512 expertos, usada para decodificación especulativa. La parte de visión es un ViT de 27 bloques con hidden 1.152, parche 16, parche temporal 2 y fusión 2×2, más un proyector de dos capas a 4.096; el modelo emplea M-RoPE con reparto [8, 12, 12].

Esta conversión no reentrena el modelo: recalibra los pesos. Los expertos enrutados se comprimen con hVQ, que construye libros de códigos Lloyd ponderados por importancia y asigna los índices mediante realimentación de error por bloques de 8 columnas a través del segundo momento de entrada de cada experto, con ganancias por fila resueltas por mínimos cuadrados bajo la misma métrica. El cuerpo va en Q4_K con importancia de columna derivada de calibración, y las matrices grandes de visión conservan BF16. El autor no documenta el volumen ni la composición del dataset de entrenamiento original.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo.
- Entrada de imagen y vídeo mediante pipeline image-text-to-text.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think en el modelo fuente).
- Generación de código y matemáticas, aunque degradadas por la cuantización agresiva.
- Soporte de tool calling y function calling heredado del modelo base.
- Capacidades de agente con decodificación especulativa mediante la capa MTP.
- Multilingüe en inglés, chino y coreano.
- Codificación de contexto de hasta 1M tokens con YaRN.

## Casos de uso

- Análisis de documentos largos: el modelo puede procesar hasta 1M tokens de texto en una sola secuencia, útil para revisar contratos, informes o bases de código completas en una única pasada.
- Comprensión de vídeo y vídeo-resumen: al aceptar entrada de vídeo hasta 262.144 tokens, sirve para generar descripciones, transcripciones o índices de contenido audiovisual.
- Asistente de investigación multimodal: combinación de imagen, texto y contexto largo para responder preguntas sobre figuras, tablas o capturas dentro de un corpus extenso.
- Prototipado de agentes con tool calling: la capa MTP permite decodificación especulativa y acelera bucles de razonamiento con llamadas a herramientas en entornos de desarrollo.
- Despliegue en hardware de memoria unificada: pensado para una DGX Spark (GB10) con 128 GB, encaja en escenarios de laboratorio o edge con presupuesto de VRAM limitado.
- Evaluación de técnicas de cuantización: útil para investigadores que comparan VQ, GPTQ e imatrix en modelos MoE de gran tamaño antes de adoptar una receta en producción.
- Traducción y generación multilingüe entre inglés, chino y coreano en entornos con recursos restringidos.

## Benchmarks y rendimiento

La model card incluye mediciones de throughput de prefill y decode entre 2K y 64K tokens en una DGX Spark (GB10), pero no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte que la cuantización a 1,5 bits por peso puede degradar el rendimiento frente al modelo fuente.

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 116,14 GB de pesos en disco; el tronco ocupa 104,56 GiB, MTP 1,56 GiB, visión 0,85 GiB y embeddings mapeados 1,20 GiB.
- Hardware de referencia: una DGX Spark (GB10) con 128 GB de memoria unificada.
- Cabe en GPU de consumo: no; el tamaño excede cualquier GPU consumer actual (RTX 4090 con 24 GB, RTX 5090 con 32 GB).
- GPU profesionales: requiere A100 80 GB en configuraciones multi-GPU o H100/H200 con suficiente memoria agregada; el autor lo dimensiona para memoria unificada de 128 GB.
- Caché: MLA latente en FP8 a 641 B por token y capa (5,63 GiB a 1M tokens); estado recurrente KDA de 276 MiB por secuencia independientemente del contexto.
- Despliegue: runtime ds4-dfm-rs (PR #172 y #173) con soporte GB10; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: el autor publica gráficas de prefill y decode de 2K a 64K tokens en DGX Spark, sin cifras textuales en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.2-flash VQ GGUF (esta ficha) | 560B totales / 25B activos (fuente); 15,7B en safetensors del repo | 1.048.576 con YaRN | MIT | Hugging Face, runtime ds4-dfm-rs |
| Ling-3.2-flash (fuente) | 560B totales / 25B activos | 262.144 nativo, 1M con YaRN | MIT | Hugging Face, FP8 |
| Ling-3.1-flash-1019 VQ GGUF | no disponible | no disponible | MIT | Hugging Face (release anterior de la misma línea) |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Cuantización experimental: los expertos a 1,5 bits por peso pueden provocar razonamiento en bucle, respuestas sin conclusión, texto roto a mitad de carácter (mostrado como �) y cambio de idioma a mitad de palabra.
- No es un sustituto directo del modelo fuente; el autor lo califica de investigación exploratoria.
- Los archivos pueden cambiar entre revisiones; se recomienda fijar un commit para builds reproducibles.
- Riesgo elevado de alucinación y de degradación en tareas de código y matemáticas por la compresión agresiva.
- Idiomas limitados a inglés, chino y coreano; no se documenta soporte de castellano.
- La licencia MIT permite uso comercial, pero la calidad degradada hace desaconsejable su uso en producción sin validación previa.
- El despliegue depende de un runtime específico (ds4-dfm-rs) y de hardware con memoria unificada de 128 GB; no hay soporte documentado para stacks estándar.
- La torre de visión se mapea desde SSD y solo reside en memoria durante la codificación, lo que puede introducir latencia adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Baekpica/Ling-3.2-flash-VQ-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Commit del modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash/tree/e3042e5f03c61d012b1574a0956bb03b16f464fc
- Release anterior de la línea: https://huggingface.co/Baekpica/Ling-3.1-flash-1019-VQ-GGUF
- Runtime ds4-dfm-rs: https://github.com/Baekpica/ds4-dfm-rs
- PR de soporte GB10: https://github.com/Baekpica/ds4-dfm-rs/pull/172
- PR de mediciones: https://github.com/Baekpica/ds4-dfm-rs/pull/173
- Discusiones: https://huggingface.co/Baekpica/Ling-3.2-flash-VQ-GGUF/discussions
