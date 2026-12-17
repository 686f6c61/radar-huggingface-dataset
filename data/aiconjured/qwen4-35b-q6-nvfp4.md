# AIconjured/Qwen4-35b-Q6-NVFP4

## Resumen

Qwen4-35b-Q6-NVFP4 es una recuantización a NVFP4 del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia experimental Qwen4 desarrollado por Qwen (Alibaba). El modelo base cuenta con 56.376.754.192 parámetros totales y aproximadamente 3.000 millones de parámetros activos, con una longitud de contexto máxima de 1.048.576 tokens y capacidad de entrada imagen-texto. La versión publicada por AIconjured parte de una fuente GGUF `UD-Q6_K` de dos partes y produce un único archivo GGUF de 42.683.353.792 bytes (~40 GB), un 17 % menor que la fuente.

La relevancia de esta ficha radica en que NVFP4 es un formato de coma flotante de 4 bits (1 bit de signo, 2 de exponente, 1 de mantisa con escala compartida por tensor) nativo en las GPU Blackwell (RTX 50-series, sm_120). La recuantización utiliza escalas de entrada derivadas de una imatrix (`--nvfp4-input-scale-policy imatrix-rms`) y una receta de tipos de tensor que mantiene en Q8_0 las capas sensibles (embeddings, `per_layer_token_embd`, `ssm_beta_alpha`, proyecciones de inyección) para preservar calidad, mientras que atención, expertos FFN, expertos compartidos, SSM, indexer y capa MTP pasan a NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (MoE con componentes SSM, indexer y capa MTP inline en `blk.40`) |
| Parametros totales | 56.376.754.192 |
| Parametros activos | ~3.000 millones (según model card) |
| Longitud de contexto | 1.048.576 tokens (máximo del modelo) |
| Tipos de cuantizacion | NVFP4 (451 tensores), Q8_0 (125 tensores), F32 (1237), F16 (1) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (un solo archivo, ~40 GB) |
| Dimension de embedding | 2048 |
| Pipeline | image-text-to-text |
| Tamano del repo | 43,6 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE experimental denominada `qwen4exp` con 56,4 B de parámetros totales y ~3 B activos por token. La model card de la recuantización indica la presencia de componentes SSM (`ssm_out`, `ssm_beta_alpha`), proyecciones de indexer (`indexer.q_proj`, `indexer.k_proj`), un tensor `per_layer_token_embd` (denominado "engram" en la receta) y una capa MTP inline en `blk.40` con 6 tensores `nextn` (decodificación especulativa multi-token prediction). La dimensión de embedding es 2048. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

El proceso de recuantización, documentado en la model card, consta de tres pasos: (1) generación de una imatrix nueva desde la fuente `UD-Q6_K` con un corpus de calibración de 1.293.436 bytes en 145 fragmentos, ~1,5 horas en CPU con `--device none`; (2) cuantización con `llama-quantize --allow-requantize` y la receta `qwen6-engram-q8.types`, aplicando `--nvfp4-input-scale-policy imatrix-rms`; (3) verificación estructural con 451 tensores NVFP4, 451 `.scale` y 451 `.input_scale`, 1814 tensores totales sin ausencias y capa MTP preservada. Se usó un fork de `advanced-gguf-quantizer` (AGQ) con el parche "Fix A" (commit `4b7c9cadd`) que asigna los slots de escala NVFP4 según el tipo destino; sin él faltaban 110 tensores de escala y el modelo no cargaba en Ollama. El proceso se ejecutó en 2× NVIDIA RTX 5060 Ti 16 GB (sm_120) y 16 hilos de CPU, y se validó con Ollama 0.40.23 (llama.cpp b13085).

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Entrada multimodal imagen-texto (`pipeline_tag: image-text-to-text`).
- Razonamiento y matemáticas (capacidad esperada del modelo base; sin benchmarks publicados en la información disponible).
- Generación de código y soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Decodificación especulativa mediante capa MTP inline (`nextn`), preservada en la cuantización.
- Contexto largo de hasta 1.048.576 tokens.
- Compatibilidad con endpoints y con `llama.cpp`/Ollama.

## Casos de uso

- Documentos largos con contexto masivo: el modelo puede procesar hasta 1.048.576 tokens, lo que permite resumir, extraer información o responder preguntas sobre libros completos, expedientes o bases de código extensas en una sola pasada sin troceado.
- Análisis de imágenes con texto asociado: gracias al pipeline image-text-to-text, se puede usar para describir capturas, extraer datos de gráficos o responder preguntas sobre diagramas dentro de un flujo conversacional.
- Despliegue en estaciones con GPU Blackwell: al ser NVFP4 nativo en sm_120, se ejecuta sin sobrecoste de dequantización en RTX 50-series, lo que lo hace adecuado para prototipado local en 2× RTX 5060 Ti 16 GB o hardware equivalente.
- Inferencia acelerada con MTP: la capa `nextn` preservada permite decodificación especulativa en llama.cpp/Ollama, útil para reducir latencia en generación interactiva.
- Chat multilingüe inglés-chino: atención al cliente o asistentes internos para equipos que operan en esos dos idiomas, con la advertencia de que no hay soporte declarado de español.
- Evaluación de cuantizaciones: sirve como referencia para medir la pérdida de calidad de NVFP4 frente a la fuente Q6_K en un modelo MoE con SSM y MTP, útil para investigadores que estudian formatos de cuantización.
- Integración en pipelines con Ollama: al cargar nativamente en Ollama 0.40.23, puede exponerse como endpoint compatible con la API de Ollama para prototipos de agentes o asistentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~40 GB de pesos en NVFP4 más KV cache; con contexto de 1 M tokens el KV cache puede crecer mucho, por lo que en la práctica se recomienda limitar el contexto según la VRAM disponible.
- El autor validó la carga y generación en 2× NVIDIA RTX 5060 Ti 16 GB (32 GB totales de VRAM) con 16 hilos de CPU; el modelo cabe repartido entre ambas GPU.
- GPU recomendadas: RTX 50-series (Blackwell, sm_120) para ejecución NVFP4 nativa; en GPU sin soporte NVFP4 se requeriría dequantización o soporte parcial de llama.cpp.
- No cabe en una única GPU consumer de 16 GB ni en RTX 4090 (24 GB) sin offload a CPU o sin dividir entre varias GPU.
- Opciones de despliegue: Ollama 0.40.23 (llama.cpp b13085) verificado por el autor; llama.cpp con soporte NVFP4; vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles; el autor solo reporta que las pruebas de carga en CPU y generación pasaron.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35b-Q6-NVFP4 (este) | 56,4 B totales / ~3 B activos | 1.048.576 | GGUF NVFP4 + Q8_0 | apache-2.0 | Recuantización desde UD-Q6_K, ~40 GB |
| Qwen4-35B-A3B-UD-Q6_K (fuente) | 56,4 B totales / ~3 B activos | 1.048.576 | GGUF Q6_K (2 partes) | apache-2.0 | ~48 GB, mayor precisión de pesos |
| Qwen/Qwen4-35B-A3B (base) | 56,4 B totales / ~3 B activos | 1.048.576 | safetensors (BF16/F32 presumible) | apache-2.0 | Modelo original sin cuantizar |
| Otras cuantizaciones NVFP4 del mismo base | 56,4 B totales / ~3 B activos | 1.048.576 | GGUF NVFP4 | apache-2.0 | No disponibles en la información proporcionada |

## Limitaciones y advertencias

- Idiomas declarados únicamente inglés y chino; el rendimiento en español no está garantizado ni evaluado.
- No hay benchmarks publicados que cuantifiquen la pérdida de calidad de NVFP4 frente a la fuente Q6_K; el autor afirma "near-source quality" sin métricas.
- NVFP4 requiere hardware Blackwell (sm_120) para ejecución nativa; en otras GPU el rendimiento y la compatibilidad pueden degradarse.
- El modelo base es experimental (`qwen4exp`), por lo que su estabilidad y soporte a largo plazo no están garantizados.
- Riesgo de alucinación no evaluado en la información disponible.
- La receta de tipos de tensor es sensible al orden y depende de un fork local de AGQ (commit `4b7c9cadd` no publicado upstream); reproducir la cuantización requiere ese parche.
- `per_layer_token_embd` no puede ir en NVFP4 con Ollama/llama.cpp actuales; se remapea a Q8_0, lo que introduce una desviación respecto a la receta nominal.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.
- La ventana de 1.048.576 tokens es el máximo del modelo; el KV cache a esa longitud puede exceder la VRAM disponible en configuraciones consumer.

## Enlaces

- Hugging Face: https://huggingface.co/AIconjured/Qwen4-35b-Q6-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantización (AGQ): https://github.com/michaelw9999/advanced-gguf-quantizer
