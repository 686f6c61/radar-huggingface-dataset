# AIconjured/Qwen4-35b-Q5-NVFP4

## Resumen

Qwen4-35B-A3B-Q5-NVFP4 es una requantizacion del modelo Qwen4-35B-A3B (familia experimental Qwen4 de Alibaba), un modelo de mezcla de expertos (MoE) de 56.400 millones de parametros totales con aproximadamente 3.000 millones activos por token. La ficha corresponde a una cuantizacion NVFP4 (formato de punto flotante de 4 bits disenado por NVIDIA para GPU Blackwell) generada por el usuario AIconjured a partir de una fuente GGUF UD-Q5_K_M, usando un pipeline de cuantizacion consciente de imatrix (AGQ, advanced-gguf-quantizer).

El modelo es multimodal de tipo image-text-to-text, con una longitud de contexto maxima de 1.048.576 tokens, dimension de embedding de 2048 y soporte para ingles y chino. Su interes radica en que NVFP4 ofrece mejor calidad por bit que los formatos enteros de 4 bits, y se ejecuta de forma nativa en GPU RTX 50-series (sm_120) sin sobrecoste de descompresion. El repositorio ocupa 42,7 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas SSM, indexer y MTP inline (arquitectura `qwen4exp`) |
| Parametros totales | 56.376.754.192 (~56,4B) |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (maximo del modelo) |
| Tipos de cuantizacion | NVFP4 (pesos principales), Q8_0 (embeddings, output, tensores sensibles), F32/F16 (escalas y metadatos) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo, ~40 GB / 42.683.353.792 bytes) |
| Dimension de embedding | 2048 |
| Repo total | 42,7 GB |
| Capa MTP | Inline (`blk.40`, 6 tensores nextn) preservada |
| Tensores totales | 1814 (125 Q8_0, 1237 F32, 451 NVFP4, 1 F16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es `qwen4exp`, una mezcla de expertos con capas de atencion y modulos SSM (state space model), proyecciones de indexer, expertos compartidos (`shexp`) y una capa MTP (multi-token prediction) inline en `blk.40` con 6 tensores nextn. El modelo base Qwen4-35B-A3B es experimental y sus datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

El proceso de cuantizacion si esta documentado en detalle. Se partio de la fuente `Qwen4-35B-A3B-UD-Q5_K_M` (GGUF en dos partes) y se genero una imatrix nueva con `llama-imatrix` sobre un corpus de calibracion de 1.293.436 bytes (145 chunks), con contexto 2048, batch 2048 y ubatch 1024, en CPU (16 hilos, ~1,5 horas). La cuantizacion se ejecuto con `llama-quantize` usando `--nvfp4-input-scale-policy imatrix-rms` y una receta de tipos de tensor (`qwen5-engram-q8.types`) que asigna NVFP4 a atencion, expertos FFN, expertos compartidos, salida SSM, proyecciones del indexer, PLE key/value y proyecciones del cabezal MTP, y mantiene en Q8_0 los embeddings (`per_layer_token_embd`, `token_embd`, `output.weight`) y tensores sensibles (`ssm_beta_alpha`, `hc_*_down_inject`, `output_hc_*`). El parche "Fix A" del fork AGQ garantiza que cada tensor NVFP4 reciba su `.scale` y `.input_scale`; la verificacion estructural confirmo 451 pesos NVFP4 con 451 `.scale` y 451 `.input_scale`, y 0 tensores ausentes.

## Capacidades

- Generacion de texto conversacional y multimodal image-text-to-text (pipeline declarado `image-text-to-text`).
- Razonamiento y generacion de codigo: no hay evaluaciones publicadas en la informacion disponible que lo confirmen cuantitativamente.
- Soporte de contexto muy largo: hasta 1.048.576 tokens, adecuado para documentos extensos y conversaciones multi-turno largas.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos.
- Compatibilidad con endpoints (`endpoints_compatible`) y con los ecosistemas Ollama y llama.cpp.
- Capa MTP inline para decodificacion especulativa / prediccion multi-token.
- Tool calling y modo agente: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de codigo y responder preguntas sobre ellos sin troceado previo.
- Procesamiento de imagenes con texto asociado (OCR, descripcion de capturas, extraccion de datos de formularios): el pipeline image-text-to-text permite combinar entrada visual y textual en una misma conversacion.
- Asistencia conversacional multi-turno en ingles o chino: el formato GGUF y la compatibilidad con Ollama facilitan desplegar un chatbot local con historial largo.
- Generacion de codigo asistida en local: la cuantizacion NVFP4 reduce el coste de inferencia en GPU Blackwell, permitiendo ejecutar el modelo en estaciones de trabajo con dos RTX 5060 Ti de 16 GB.
- Investigacion sobre cuantizacion: el repositorio documenta la receta de tipos de tensor, la generacion de imatrix y la verificacion estructural, sirviendo como referencia reproducible para requantizar modelos MoE a NVFP4.
- Evaluacion comparativa de formatos de 4 bits: util para medir calidad por bit de NVFP4 frente a IQ4 o Q4_K_M en el mismo modelo base.
- Despliegue en pipelines de inferencia con llama.cpp u Ollama: el modelo carga y genera de forma nativa en Ollama 0.40.23 (llama.cpp b13085).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pruebas de carga en CPU y pruebas de generacion superadas, sin metricas de calidad (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa ~40 GB (42.683.353.792 bytes); se necesita al menos esa cantidad de VRAM o memoria combinada GPU/CPU para cargarlo completo. Con offload parcial a CPU, el requisito de VRAM baja proporcionalmente a las capas descargadas.
- GPU recomendadas: NVIDIA Blackwell (RTX 50-series, sm_120) para ejecucion nativa de NVFP4 sin descompresion; el autor lo probo con 2x RTX 5060 Ti de 16 GB (32 GB de VRAM en total) mas 16 hilos de CPU.
- GPU consumer: cabe en configuraciones de dos GPU consumer de 16 GB o en una GPU de 48 GB; no cabe en una unica GPU consumer de 16-24 GB sin offload a CPU.
- Opciones de despliegue: Ollama 0.40.23 (llama.cpp b13085) verificado por el autor; llama.cpp con soporte NVFP4 `get_rows`; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Q5-NVFP4 (este) | 56,4B totales / ~3B activos | 1.048.576 | GGUF NVFP4 + Q8_0 | Apache 2.0 | Requantizacion de la fuente UD-Q5_K_M |
| Qwen4-35B-A3B (base) | 56,4B totales / ~3B activos | 1.048.576 | safetensors (original) | Apache 2.0 | Modelo original sin cuantizar |
| Qwen4-35B-A3B-UD-Q5_K_M | 56,4B totales / ~3B activos | 1.048.576 | GGUF Q5_K_M | Apache 2.0 | Fuente de esta requantizacion, ~40 GB |

No hay datos de rendimiento comparativo disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion no evaluado: no hay benchmarks publicados de fidelidad.
- La cuantizacion NVFP4 a 4 bits introduce perdida de precision frente al modelo base; la model card no cuantifica esa perdida.
- `per_layer_token_embd` se fuerza a Q8_0 porque Ollama/llama.cpp no soporta NVFP4 en ese tensor; la receta declara NVFP4 pero el build AGQ lo remapea, lo que puede confundir a quien reproduzca el proceso manualmente.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026: no hay validacion comunitaria independiente.
- Requiere GPU Blackwell para aprovechar NVFP4 de forma nativa; en GPU anteriores se ejecutara con descompresion o no sera compatible.
- El modelo base es experimental (Qwen4 experimental), por lo que su estabilidad y soporte a largo plazo no estan garantizados.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/AIconjured/Qwen4-35b-Q5-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion (AGQ): https://github.com/michaelw9999/advanced-gguf-quantizer
