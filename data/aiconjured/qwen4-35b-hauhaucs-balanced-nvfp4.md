# AIconjured/Qwen4-35b-HauhauCS-Balanced-NVFP4

## Resumen

Qwen4-35B-A3B-HauhauCS-Balanced-NVFP4 es una cuantizacion en formato NVFP4 (coma flotante de 4 bits) de un fine-tune sin censura de la comunidad HauhauCS sobre el modelo base Qwen4-35B-A3B, publicado por el usuario AIconjured. El modelo emplea una arquitectura MoE experimental (`qwen4exp`) con 56,4B parametros totales y aproximadamente 3B parametros activos, lo que permite una inferencia mucho mas ligera que un modelo denso del mismo tamano. El pipeline declarado es image-text-to-text, lo que indica soporte multimodal de entrada, y la longitud de contexto maxima del modelo base alcanza 1.048.576 tokens.

La relevancia de esta publicacion reside en la combinacion de tres factores: el formato NVFP4 optimizado para GPUs Blackwell (RTX 50-series, sm_120), una receta de cuantizacion guiada por importance matrix (`imatrix-rms`) que preserva la precision con pesos de 4 bits, y una reduccion de tamano del 33% respecto al cuantizado Q8_K_P de origen (60,5 GB a 40 GB). El resultado es un GGUF de ~40 GB que cabe en configuraciones de dos GPUs de consumo de 16 GB (RTX 5060 Ti), algo notable para un modelo de 56,4B parametros.

Es importante senalar que el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y que el propio autor documenta que la cuantizacion se realizo sobre un modelo base experimental de Qwen. Se trata, por tanto, de una publicacion reciente y poco validada por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE experimental (`qwen4exp`), con capas SSM e indexer |
| Parametros totales | 56,4B (segun model card; el ID del repo indica 35B) |
| Parametros activos | ~3B (segun model card) |
| Longitud de contexto | Hasta 1.048.576 tokens (maximo del modelo base) |
| Tipos de cuantizacion | NVFP4 (4 bits, 1 signo + 2 exponente + 1 mantisa, escala compartida por tensor) con `per_layer_token_embd`, embeddings y salida en Q8_0 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (unico archivo de 42.683.354.784 bytes, ~40 GB) |
| Dimension de embedding | 2048 |
| MTP | Capa MTP inline (`blk.40`, `nextn_predict_layers=1`) preservada |
| Tensores | 912 tensores; 451 pesos NVFP4 con `.scale` y `.input_scale` |
| Tamano del repo | 0,9 GB (segun Hugging Face; el archivo GGUF declarado en la model card es de ~40 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, una arquitectura MoE experimental denominada `qwen4exp` que combina expertos FFN dispersos (gate/up/down_exps), expertos compartidos (`shexp`), proyecciones de atencion (q/k/v/qkv_gate/output), un modulo SSM (state space model) y un indexer. Incluye una capa MTP (multi-token prediction) inline en `blk.40` con `nextn_predict_layers=1`, lo que habilita decodificacion especulativa nativa. Destaca un tensor `per_layer_token_embd` de 20,75 GB, denominado "engram" por el autor, que se mantiene en Q8_0 porque Ollama y llama.cpp no soportan NVFP4 para ese tensor.

El proceso de cuantizacion parte del cuantizado Q8_K_P del fine-tune HauhauCS-Balanced (un fine-tune de la comunidad orientado a seguir instrucciones sin restricciones de contenido, estructuralmente identico al base). Se genero una importance matrix nueva con `llama-imatrix` sobre un corpus de calibracion de 1.293.436 bytes (145 chunks, contexto 2048), y se aplico `llama-quantize` con `--nvfp4-input-scale-policy imatrix-rms` y la receta `hauhau-engram-q8.types`. La herramienta es un fork de advanced-gguf-quantizer (AGQ) con un parche ("Fix A") que asigna las ranuras `.scale` y `.input_scale` a cada tensor NVFP4; sin el, faltaban 110 tensores de escala y el modelo no cargaba en Ollama. La verificacion estructural confirmo 451 pesos NVFP4, 451 escalas y 451 escalas de entrada. No se dispone de informacion sobre el dataset de entrenamiento original del modelo base ni sobre el proceso de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1.048.576 tokens.
- Procesamiento multimodal de entrada (pipeline `image-text-to-text`), con proyector multimodal (`mmproj`) en el cuantizado de origen.
- Generacion de codigo y matematicas (capacidades heredadas del modelo base Qwen4, no verificadas en esta publicacion).
- Decodificacion especulativa mediante la capa MTP inline (`blk.40`).
- Fine-tune "uncensored": el autor indica que esta ajustado para seguir instrucciones sin restricciones de contenido.
- Soporte multilingue limitado a ingles y chino.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Inferencia local en GPUs Blackwell de consumo: el formato NVFP4 se ejecuta de forma nativa en RTX 50-series (sm_120) sin sobrecoste de dequantizacion, lo que permite servir un modelo de 56,4B en dos RTX 5060 Ti de 16 GB, configuracion usada por el propio autor.
- Procesamiento de documentos largos: con 1.048.576 tokens de contexto, el modelo puede analizar libros completos, codebases extensas o expedientes legales en una sola pasada, util para resumen y extraccion de informacion.
- Analisis de imagenes con texto asociado: el pipeline image-text-to-text permite describir, clasificar o extraer datos de imagenes acompanadas de instrucciones en ingles o chino.
- Generacion de codigo en entornos con restricciones de privacidad: al ejecutarse en local via Ollama o llama.cpp, el modelo no envia datos a terceros, adecuado para pipelines internos de CI/CD o asistencia de programacion en entornos regulados.
- Experimentacion con decodificacion especulativa: la capa MTP preservada permite medir ganancias de throughput en research sobre tecnicas de aceleracion de inferencia.
- Evaluacion de cuantizacion NVFP4: el repositorio documenta el pipeline completo (imatrix, receta de tipos, verificacion estructural), lo que lo convierte en referencia practica para quien quiera reproducir cuantizaciones NVFP4 de modelos MoE.
- Chat y asistencia conversacional sin filtros de contenido, para casos donde el fine-tune uncensored sea un requisito explicito (con las advertencias legales y eticas correspondientes).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~40 GB en NVFP4 (tamano del archivo GGUF), mas overhead de contexto KV; con 1M de contexto el consumo adicional es significativo y no esta cuantificado en la model card.
- GPU recomendadas: NVIDIA Blackwell (RTX 50-series, sm_120) para ejecucion nativa de NVFP4; el autor uso 2x RTX 5060 Ti 16 GB.
- Cabe en GPU de consumo: si, en configuraciones multi-GPU de 16 GB (2x RTX 5060 Ti) o GPUs de 48 GB o mas (RTX A6000, RTX 6000 Ada, H100, A100 80 GB).
- Opciones de despliegue: Ollama 0.40.23 (llama.cpp b13085) verificado por el autor; llama.cpp con soporte NVFP4; no se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput: no disponibles. El autor indica que las pruebas de carga en CPU y generacion pasaron, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HauhauCS-Balanced-NVFP4 (este) | 56,4B totales / ~3B activos | 1.048.576 | GGUF NVFP4 (~40 GB) | Apache 2.0 | Fine-tune uncensored; 0 descargas |
| Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-Q8_K_P (origen) | 56,4B totales / ~3B activos | 1.048.576 | GGUF Q8_K_P (~60,5 GB) | Apache 2.0 | Mayor precision, 33% mas grande |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales / ~3B activos | 1.048.576 | safetensors / GGUF | Apache 2.0 | Modelo oficial con filtros de contenido |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El fine-tune "uncensored" elimina restricciones de contenido; su uso en produccion exige revision legal y de politica de contenido.
- La cuantizacion NVFP4 introduce perdida de precision frente al Q8_K_P de origen; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- El modelo base es experimental (`qwen4exp`) y la publicacion tiene 0 descargas y 0 likes: no hay validacion independiente de la comunidad.
- El `per_layer_token_embd` (20,75 GB) se mantiene en Q8_0 por limitaciones de Ollama/llama.cpp, de modo que el ahorro de la cuantizacion NVFP4 no se aplica a ese tensor.
- El soporte de NVFP4 esta ligado a builds recientes de llama.cpp (b13085) y a hardware Blackwell; en GPUs anteriores el rendimiento puede degradarse o no ser compatible.
- Idiomas limitados a ingles y chino; no hay soporte declarado de espanol.
- Riesgo de alucinacion no evaluado; no hay benchmarks publicados.
- El repositorio declara 0,9 GB de tamano frente a los ~40 GB del GGUF descrito en la model card; conviene verificar la integridad del archivo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/AIconjured/Qwen4-35b-HauhauCS-Balanced-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion (AGQ): https://github.com/michaelw9999/advanced-gguf-quantizer
- Ollama: https://ollama.com
- llama.cpp: https://github.com/ggerganov/llama.cpp
