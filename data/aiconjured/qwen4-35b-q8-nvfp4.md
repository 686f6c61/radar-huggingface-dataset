# AIconjured/Qwen4-35b-Q8-NVFP4

## Resumen

Qwen4-35B-A3B-Q8-NVFP4 es una recuantizacion a formato NVFP4 del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario AIconjured. El modelo base es una variante experimental de Qwen de arquitectura `qwen4exp` con mezcla de expertos (MoE), 56,4B parametros totales y aproximadamente 3B activos, disenada para tareas de imagen-texto-a-texto. La recuantizacion parte del GGUF Q8_0 original (60 GB en dos partes) y lo comprime a un unico archivo NVFP4 de 42.683.337.760 bytes (~40 GB), una reduccion del 33% en almacenamiento.

El interes de esta ficha radica en que NVFP4 es un formato de coma flotante de 4 bits (1 bit de signo, 2 de exponente, 1 de mantisa, con escala compartida por tensor) pensado para las GPU Blackwell de NVIDIA (RTX 50-series, sm_120), donde la inferencia se ejecuta de forma nativa sin sobrecoste de de-cuantizacion. La recuantizacion emplea escalas de entrada derivadas de una matriz de importancia (imatrix) calculada especificamente sobre el modelo fuente, y preserva la capa MTP inline (`blk.40`, `nextn_predict_layers=1`) para decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (MoE con componentes SSM, indexer y PLE; capa MTP inline) |
| Parametros totales | 56,4B (modelo base); ~3B activos |
| Parametros activos | ~3B |
| Longitud de contexto | Hasta 1.048.576 tokens (maximo del modelo) |
| Tipos de cuantizacion | NVFP4 (mayoria de pesos), Q8_0 (embeddings, output, tensores sensibles) |
| Idiomas soportados | Ingles, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Qwen4-35B-A3B-Q8_0-NVFP4-EngramQ8.gguf`, ~40 GB) |

Datos adicionales del repo: dimension de embedding 2048, tamano del repo 0,9 GB (no coincide con el archivo descrito en la model card), descargas 0, likes 0, creado el 2026-12-18.

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura `qwen4exp` que combina capas de mezcla de expertos (FFN con expertos gate/up/down y expertos compartidos `shexp`), proyecciones de atencion (q, k, v, qkv_gate, output), proyecciones de estado SSM (`ssm_out`, `ssm_beta_alpha`), un indexer (`indexer.q_proj`, `indexer.k_proj`), tensores PLE (`ple_key`, `ple_value`) y una capa MTP inline (`blk.40`) con `nextn_predict_layers=1` para decodificacion especulativa. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La recuantizacion se realizo con un fork de `advanced-gguf-quantizer` (AGQ) que incorpora un parche denominado Fix A, responsable de asignar las ranuras `.scale` y `.input_scale` a cada tensor NVFP4; sin el, 110 tensores de escala faltaban y el modelo no cargaba en Ollama. El proceso consta de tres pasos: generacion de una imatrix nueva desde el modelo fuente Q8_0 con un corpus de calibracion de 1.293.436 bytes (145 fragmentos, 14 puntos de guardado, ~1,5 horas en CPU con 16 hilos), cuantizacion a NVFP4 con la politica `--nvfp4-input-scale-policy imatrix-rms`, y verificacion estructural (451 pesos NVFP4 con sus 451 `.scale` y 451 `.input_scale`, MTP presente). La receta de tipos de tensor mantiene en Q8_0 `output.weight`, `token_embd.weight`, `ssm_beta_alpha`, `hc_*_down_inject` y `output_hc_*`, y remapea `per_layer_token_embd` a Q8_0 en tiempo de cuantizacion porque Ollama no soporta NVFP4 para ese tensor.

## Capacidades

- Generacion de texto y conversacion multimodal imagen-texto-a-texto (pipeline `image-text-to-text`).
- Razonamiento y generacion de codigo (capacidades inferidas del modelo base; la model card no las detalla).
- Soporte multilingue limitado a ingles y chino.
- Capa MTP inline para decodificacion especulativa, con una capa de prediccion siguiente (`blk.40`).
- Contexto de hasta 1.048.576 tokens, adecuado para documentos extensos y conversaciones multi-turno largas.
- Ejecucion nativa en GPU Blackwell mediante NVFP4, sin de-cuantizacion en el camino de computo.
- Compatibilidad con Ollama 0.40.23 (llama.cpp b13085) y llama.cpp.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: el contexto de hasta 1.048.576 tokens permite procesar libros, expedientes o bases de codigo completas en una sola pasada sin tecnicas de troceado, manteniendo coherencia entre secciones.
- Atencion al cliente multi-turno: las conversaciones largas con historial extenso caben en la ventana de contexto, y la capa MTP acelera la generacion en despliegues sobre Blackwell.
- Procesamiento de imagenes con texto asociado: el pipeline `image-text-to-text` sirve para extraer informacion de capturas, formularios o documentacion escaneada y responder preguntas sobre ellas.
- Despliegue en estaciones de trabajo con RTX 50-series: al ser NVFP4 nativo en sm_120, el modelo se ejecuta en Ollama o llama.cpp sin conversion adicional, reduciendo el espacio en disco un 33% frente al Q8_0.
- Evaluacion de tecnicas de cuantizacion: este repo sirve como referencia reproducible para comparar NVFP4 con escalas imatrix frente a Q8_0 y otros formatos de 4 bits en la misma familia de modelos.
- Inferencia en entornos con memoria limitada: el archivo unico de ~40 GB simplifica el reparto entre dos GPU de 16 GB (como las 2x RTX 5060 Ti usadas por el autor) frente a las dos partes del Q8_0 original.
- Generacion asistida con decodificacion especulativa: la preservacion de la capa MTP permite reducir la latencia en tareas de generacion larga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~40 GB de pesos en NVFP4, mas memoria para el contexto KV y el `mmproj` multimodal; el autor lo ejecuto en 2x NVIDIA RTX 5060 Ti de 16 GB (32 GB totales), por lo que el reparto entre GPU es necesario.
- GPU recomendadas: NVIDIA Blackwell (RTX 50-series, sm_120) para ejecucion nativa de NVFP4; en arquitecturas anteriores el formato requerira de-cuantizacion y perdera la ventaja de rendimiento.
- No cabe en una unica GPU de consumo de 16 GB ni de 24 GB; si cabe en configuraciones multi-GPU de 2x16 GB o en GPU de centro de datos con 48 GB o mas.
- Opciones de despliegue: Ollama 0.40.23 (llama.cpp b13085) y llama.cpp con soporte NVFP4 `get_rows`; vLLM, TGI y otros motores no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles; el autor solo confirma que las pruebas de carga en CPU y generacion pasaron.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Q8-NVFP4 | 56,4B totales / ~3B activos | 1.048.576 | GGUF NVFP4 + Q8_0 | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen4-35B-A3B (Q8_0 fuente) | 56,4B totales / ~3B activos | 1.048.576 | GGUF Q8_0 (60 GB, 2 partes) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 56,4B totales / ~3B activos | 1.048.576 | Pesos originales del modelo base | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes de la misma familia presentes en la informacion; no se dispone de datos de modelos de otros desarrolladores para contrastar.

## Limitaciones y advertencias

- La model card esta truncada en la seccion sobre `per_layer_token_embd`, por lo que la explicacion completa de esa decision no esta disponible.
- El tamano del repo en Hugging Face (0,9 GB) no coincide con el archivo de ~40 GB descrito en la model card; conviene verificar los archivos antes de descargar.
- El modelo solo soporta ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion: no evaluado; no hay benchmarks publicados.
- La receta de tipos de tensor tiene 14 lineas y el orden es critico segun el autor; reordenarla puede romper la carga.
- El fork de AGQ con Fix A es local y no se ha subido a upstream, lo que dificulta reproducir exactamente la cuantizacion.
- NVFP4 solo es nativo en GPU Blackwell; en otras arquitecturas el rendimiento puede degradarse.
- El modelo base es experimental (`qwen4exp`), lo que implica menor madurez que versiones estables.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y sus pesos originales deben cumplir sus propios terminos.
- La imatrix se genero con un corpus de calibracion de solo 1,29 MB (145 fragmentos), lo que puede sesgar las escalas hacia ese dominio.
- El autor indica que la cuantizacion se verifico estructuralmente y con pruebas de generacion, pero no se publican resultados de calidad frente al Q8_0 fuente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AIconjured/Qwen4-35b-Q8-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion (fork AGQ): https://github.com/michaelw9999/advanced-gguf-quantizer
