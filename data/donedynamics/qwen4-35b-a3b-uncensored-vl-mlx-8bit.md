# donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-8bit

## Resumen

`donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-8bit` es una conversion cuantizada a 8 bits en formato MLX de `OpenUncensored/Qwen4-35B-A3B-Uncensored`, un modelo MoE multimodal de 35.000 millones de parametros (3.000 millones activos por token) derivado de `Qwen/Qwen4-35B-A3B` mediante edicion de rechazo (abliteration). Lo publica el usuario `donedynamics` y esta pensado para ejecutarse en Apple Silicon mediante `mlx-lm` y/o oMLX.

El modelo conserva la torre de vision del original, una ventana de contexto de 1.048.576 tokens y una cabeza de prediccion multi-token (MTP) con 31 tensores que permite decodificacion especulativa. La aportacion principal del repositorio es doble: por un lado, una receta de cuantizacion medida (perplejidad 8,993 frente a 9,035 del bf16); por otro, la medicion de la tasa de rechazo retenida tras la abliteration en cada precision, algo que los editores originales no habian comprobado.

Es relevante porque demuestra un flujo de trabajo para llevar un MoE multimodal de 35B a un Mac de escritorio con perdida de calidad despreciable, pero tambien porque documenta los riesgos de la abliteration cuando se combina con cuantizacion: el autor advierte explicitamente de que cuantizar los expertos editados puede debilitar la edicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con torre de vision, cuatro flujos residuales con mezcladores de hiperconexion y cabeza MTP |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | 8 bits (8,5 bits por peso); la familia incluye builds 4bit, 6bit y bf16 |
| Idiomas soportados | No disponible (la model card no lista idiomas; el sanity check incluye turco y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`, 60,9 GB en disco) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de 35B con 3B parametros activos por token, con mezcladores de hiperconexion que combinan cuatro flujos residuales. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO: esa informacion no esta disponible. Si se documenta que la edicion es una abliteration (eliminacion de direcciones de rechazo) sobre el modelo Qwen4-35B-A3B original, y que la torre de vision se mantiene intacta en el build cuantizado.

La innovacion tecnica mas destacada de esta conversion es la receta de cuantizacion. La model card explica que una cuantizacion uniforme a 4 bits hace perder un tercio de la perplejidad a esta arquitectura, y que el dano se concentra en modulos pequenos que apenas ahorran espacio al cuantizarse, sobre todo los mezcladores de hiperconexion. La receta final para 4 bits los mantiene en bf16, pone embeddings y `lm_head` a 8 bits y usa tamano de grupo 32 en el resto; los builds de 6 y 8 bits son uniformes porque ya igualan a bf16. El build de 8 bits que nos ocupa obtiene perplejidad 8,993 frente a 9,035 del bf16, dentro del ruido estadistico (desviacion tipica de 0,153).

Ademas, el checkpoint incorpora la cabeza de prediccion multi-token de Qwen4-35B-A3B (una capa MoE, 31 tensores) en el layout de ejecucion de oMLX. La rama fijada de `mlx-lm` lee ese layout pero ignora la cabeza; oMLX la aprovecha para decodificacion especulativa, subiendo la velocidad de decodificacion de 113,2 a 194,4 tok/s en un M3 Ultra.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (la plantilla de chat razona por defecto; se puede desactivar con `enable_thinking=False`).
- Comprension de imagenes: pipeline `image-text-to-text`, con la torre de vision conservada en bf16. Cada marcador `<|image_pad|>` consume una imagen en orden.
- Codigo, matematicas y salida estructurada (el sanity check cubre aritmetica, codigo, JSON e instrucciones, con 6/6 aciertos).
- Multilingue parcial: el sanity check incluye turco y ruso, aunque no se publica una lista de idiomas soportados.
- Decodificacion especulativa mediante cabeza MTP (solo con oMLX; la rama de `mlx-lm` la ignora).
- Conversacion multi-turno con plantilla de chat (`apply_chat_template`).
- Comportamiento sin rechazo (abliterated/uncensored), con tasa de rechazo medida por el autor en cada precision.
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente local en Mac de escritorio: con 35B totales y 3B activos, el modelo cabe en un M3 Ultra de 512 GB (62,5 GB de pico a 16K de contexto) y ofrece 52,2 tok/s de decodificacion, suficiente para chat interactivo sin salida a la nube.
- Analisis de documentos extensos: la ventana de 1.048.576 tokens permite cargar libros tecnicos, expedientes o repositorios completos en una sola pasada sin troceado ni recuperacion.
- Procesamiento de imagenes con instrucciones: el pipeline `image-text-to-text` con torre de vision en bf16 sirve para describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas; el autor verifica 4/4 aciertos en una imagen sintetica con formas y texto.
- Generacion de codigo y JSON estructurado: el sanity check confirma salida de codigo y JSON valida, util para pipelines que necesitan respuestas parseables.
- Investigacion sobre seguridad y abliteration: el repositorio publica la tasa de rechazo retenida por precision, lo que lo convierte en material para estudiar como la cuantizacion afecta a las ediciones de rechazo.
- Prototipado de decodificacion especulativa: con la cabeza MTP y oMLX se puede medir el rendimiento de speculative decoding sobre un MoE real (194,4 tok/s frente a 113,2 tok/s).
- Evaluacion comparativa de cuantizaciones: la familia 4bit/6bit/8bit/bf16 con perplejidad, memoria y velocidad medidas en la misma maquina permite elegir el punto de equilibrio calidad/recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si publica mediciones propias de perplejidad, velocidad y memoria en un Mac Studio con Apple M3 Ultra de 512 GB, macOS 26.5.2 y `mlx` 0.32.5. La decodificacion es generacion greedy de 128 tokens; la perplejidad se mide sobre 64 muestras fijas de 512 tokens con la misma semilla.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,0 tok/s | 54,9 tok/s | 2604,7 tok/s | 39,2 GB | 9,098 (+0,063) | 6/6 |
| 6bit | 46,1 GB | 53,5 tok/s | 48,2 tok/s | 2537,4 tok/s | 48,7 GB | 9,033 (-0,002) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,3 tok/s | 2594,1 tok/s | 62,5 GB | 8,993 (-0,042) | 6/6 |
| bf16 | 112,0 GB | 46,9 tok/s | 42,9 tok/s | 2603,0 tok/s | 114,4 GB | 9,035 (+0,000) | 6/6 |

La perplejidad de referencia bf16 de esta familia es 9,035 ± 0,153, de modo que las diferencias inferiores a un error estandar son ruido. El autor advierte de que son ejecuciones unicas en una sola maquina: una guia, no una suite de benchmarks.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 62,5 GB de pico a 16K de contexto para el build de 8 bits; 59,9 GB en disco. El bf16 requiere 114,4 GB de pico y 112 GB en disco.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; las mediciones se hicieron en M3 Ultra de 512 GB. No hay datos de NVIDIA en la informacion disponible.
- No cabe en GPU de consumo tipo RTX 4090 (24 GB) ni en Macs de 32 o 64 GB con holgura: el build de 8 bits necesita mas de 62 GB. El build de 4 bits (39,2 GB de pico) es la opcion mas realista para equipos de 64 GB.
- Opciones de despliegue: `mlx-lm` (rama `qwen4-moe-vision` del PR ml-explore/mlx-lm#2141, fijada al commit 9e1accb) y oMLX. La version publicada de `mlx-lm` (0.32.2) no conoce la arquitectura `qwen4_moe`. El tokenizador es codigo remoto: hay que pasar `trust_remote_code`.
- Latencia y throughput: 52,2 tok/s de decodificacion a contexto corto y 47,3 tok/s a 16K; prefill de 2594,1 tok/s a 16K. Con MTP en oMLX la decodificacion sube a 113,2 tok/s sin MTP y 194,4 tok/s con MTP (M3 Ultra, prompt de 4K, thinking desactivado).
- Nota sobre el recuento de parametros: el campo de alcance de parametros del repositorio no esta verificado; el tamano de 35B proviene de la model card.

## Comparativa con modelos similares

No se han publicado datos de modelos comparables en la informacion disponible. La propia familia de builds del autor permite una comparacion interna (ver tabla de benchmarks): el 8bit iguala la perplejidad del bf16 con la mitad de memoria y algo mas de velocidad, mientras que el 4bit ahorra 23 GB a costa de +0,063 de perplejidad. Frente al modelo base sin editar (`Qwen/Qwen4-35B-A3B`), la diferencia es la abliteration, no la arquitectura ni el contexto.

## Limitaciones y advertencias

- La abliteration elimina el rechazo de forma deliberada: el modelo puede producir contenido que otros modelos rechazarian. No es apto para aplicaciones donde se requiera moderacion por defecto.
- La model card advierte de que cuantizar los expertos editados puede debilitar la edicion; el autor mide la tasa de rechazo retenida por precision, pero no se ofrecen cifras concretas en la informacion disponible.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de fidelidad ni de tasas de error.
- Dependencia de una rama no fusionada de `mlx-lm` (PR #2141) y de codigo remoto en el tokenizador: cualquier cambio en esa rama puede romper la carga.
- El modo thinking esta activado por defecto; con `max_tokens` bajo se puede devolver solo razonamiento sin respuesta final.
- La cabeza MTP solo se aprovecha en oMLX; con `mlx-lm` se ignora.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo deriva de un modelo base editado y conviene revisar las condiciones del modelo original de Qwen.
- El recuento de parametros del repositorio no esta verificado; los requisitos de memoria deben calcularse a partir del tamano en disco y las mediciones del autor.
- No hay lista de idiomas soportados publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-8bit
- Modelo base editado: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pull request de soporte en `mlx-lm`: https://github.com/ml-explore/mlx-lm/pull/2141
- Rama fijada de `mlx-lm`: https://github.com/jundot/mlx-lm (commit 9e1accb772d078c8702a5173b0ba4dfc3d50d030)
- Script de conversion: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Scripts y resultados de medicion: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts y https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
- Build 4bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-4bit
- Build 6bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-6bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-bf16
