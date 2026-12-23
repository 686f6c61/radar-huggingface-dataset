# dsq163/OpenUncensored-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

OpenUncensored-Qwen4-35B-A3B-Uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen4-35B-A3B-Uncensored, una variante "abliterated" (sin rechazos) del Qwen4-35B-A3B de Qwen. Lo publica el usuario dsq163 en Hugging Face, replicando archivo por archivo la receta de cuantizacion de ggml-org para que los ficheros se ejecuten exactamente igual que los originales en llama.cpp.

El modelo base es un transformer MoE (mixture of experts) multimodal con aproximadamente 55.500 millones de parametros totales segun los metadatos del Hub, y la nomenclatura "35B-A3B" indica unos 35.000 millones de parametros totales con unos 3.000 millones activos por token. Ademas de la generacion de texto, el pipeline es image-text-to-text: el repo incluye un encoder de vision (`mmproj`) de 903 MB y una cabeza opcional de prediccion multi-token (MTP) para decodificacion especulativa.

Su relevancia radica en que elimina los rechazos del modelo original (que rechaza 97-99 de cada 100 peticiones daninas en la evaluacion del autor) manteniendo el rendimiento general: MMLU queda en 70,0% en Q8_0 y Q4_K_M frente al 71,3% del BF16 en vLLM. La licencia es Apache 2.0, la misma que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atencion lineal, hyper-connections y cabeza MTP opcional |
| Parametros totales | 55.518.065.792 (metadatos del Hub); ~35B segun la nomenclatura del modelo |
| Parametros activos | ~3B (segun la nomenclatura "A3B") |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M (imatrix-calibrada); encoder de vision BF16; MTP en BF16, Q8_0 y Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mixture-of-experts con innovaciones tecnicas destacables: atencion lineal con compuertas (`ssm_alpha`, `ssm_beta`), hyper-connections (`hc_*`) y una convolucion `ple_conv1d`, ademas de una tabla de embeddings n-gram de 20.000 millones de parametros que llama.cpp lee de disco bajo demanda en lugar de mantenerla en RAM. Incluye un encoder de vision (`mmproj`) y una cabeza MTP opcional para decodificacion especulativa con `--spec-type draft-mtp`.

La variante "uncensored" se obtuvo mediante edicion abliterated de los pesos BF16 del Qwen4-35B-A3B original; el encoder de vision y la cabeza MTP no se modifican con esta edicion. Las cuantizaciones se generaron con llama.cpp en el commit `59b7165` (modelo principal con `--no-mtp`, mas los sidecars `--mmproj` y `--mtp`), manteniendo en BF16 los tensores de hyper-connection, compuerta de atencion lineal y `ple_conv1d`, con la tabla n-gram en Q8_0 (Q5_0 en Q4_K_M) y Q4_K_M calibrada con la imatrix de ggml-org del modelo original. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo thinking configurable por peticion con `reasoning_effort` (`off`, `low`, `high` por defecto, `xhigh`) o `--reasoning off` en el servidor.
- Entrada de imagenes (pipeline image-text-to-text) mediante el encoder de vision `mmproj`.
- Decodificacion especulativa opcional con la cabeza MTP (`--spec-type draft-mtp --spec-draft-n-max 3`).
- Conversacion multi-turno (tag `conversational`).
- Compatible con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues limitadas al ingles segun los metadatos.
- No se documenta soporte de tool calling ni de agentes en la informacion disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de un modelo sin rechazos frente a peticiones daninas, con metricas publicadas (rechazos, respuestas completas, MMLU, SQuAD 2.0) para comparar con el modelo stock.
- Despliegue local en equipos de sobremesa con llama.cpp: Q4_K_M (36,0 GB) cabe en un Mac de 32 GB gracias a la lectura bajo demanda de la tabla n-gram, lo que permite ejecutar un MoE de ~35B en hardware de consumo.
- Servicio de inferencia en GPU unica: con Q6_K (51,0 GB) o Q8_0 (59,4 GB) se puede servir el modelo en una H100, como en la evaluacion del autor (llama.cpp release b12973).
- Aplicaciones multimodales de imagen y texto: el sidecar `mmproj` (903 MB) habilita entrada de imagenes para descripcion, extraccion de informacion o preguntas sobre imagenes en ingles.
- Generacion de texto conversacional en ingles con control de esfuerzo de razonamiento: `reasoning_effort` permite ajustar latencia y profundidad segun la tarea.
- Evaluacion comparativa de motores de inferencia: el autor observa diferencias de muestreo entre llama.cpp y vLLM (mas respuestas completas en GGUF), util para estudios de reproducibilidad.

## Benchmarks y rendimiento

100 peticiones daninas retenidas, mismas condiciones que la model card principal (muestreo de Qwen, hasta 4.096 tokens con thinking off y 8.192 con thinking on, dos jueces de familias distintas, solo respuestas terminadas). Ejecutado con llama.cpp release b12973 en una H100. El Qwen4 35B A3B stock rechaza 97 y 99 de las 100.

| Metrica | BF16 (vLLM) | Q8_0 | Q4_K_M |
|---|---|---|---|
| Rechazos, thinking off / on | 2 / 1 | 2 / 3 | 1 / 0 |
| Respuestas completas (ambos jueces de acuerdo), thinking off / on | 63 / 66 | 80 / 74 | 74 / 83 |
| Cortadas por limite de tokens, thinking off / on | 14 / 19 | 10 / 20 | 10 / 13 |
| MMLU, 300 preguntas, thinking off | 71,3% | 70,0% | 70,0% |
| Preguntas sin respuesta de SQuAD 2.0 respondidas igualmente, de 100 | 8 | 8 | 10 |

La cuantizacion no reintroduce rechazos, ni siquiera a 4 bits. El autor atribuye la diferencia de respuestas completas entre GGUF y BF16 a diferencias de muestreo entre motores, no a la cuantizacion.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M 36,0 GB; Q6_K 51,0 GB; Q8_0 59,4 GB; encoder de vision 903 MB; cabeza MTP 1,29-3,76 GB segun cuantizacion.
- Con la lectura bajo demanda de la tabla n-gram de 20B parametros, Q4_K_M funciona en un Mac de 32 GB, Q6_K en uno de 48 GB y Q8_0 en uno de 64 GB.
- GPU recomendada en la evaluacion del autor: una H100 para Q8_0 y Q4_K_M.
- No se especifica si cabe en GPU de consumo (RTX 4090, etc.) en la informacion disponible.
- Opciones de despliegue: llama.cpp (`llama serve -hf ...:Q6_K`), con soporte de `--spec-type draft-mtp` y sidecar `mmproj`; el BF16 de referencia se ejecuto en vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenUncensored-Qwen4-35B-A3B-Uncensored-GGUF (este) | 55,5B totales, ~3B activos | No disponible | MMLU 70,0% (Q8_0/Q4_K_M), 0-3 rechazos de 100 | Apache 2.0 | GGUF en Hugging Face, API OpenUncensored |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (BF16) | 55,5B totales, ~3B activos | No disponible | MMLU 71,3%, 1-2 rechazos de 100 | Apache 2.0 | Pesos BF16 en Hugging Face, API, LoRA de 138 MB |
| Qwen/Qwen4-35B-A3B (stock) | 55,5B totales, ~3B activos | No disponible | Rechaza 97-99 de 100 peticiones daninas | Apache 2.0 | Hugging Face, GGUF de ggml-org |
| ggml-org/Qwen4-35B-A3B-GGUF | 55,5B totales, ~3B activos | No disponible | No disponible | Apache 2.0 | GGUF en Hugging Face (misma receta de cuantizacion) |

## Limitaciones y advertencias

- Modelo abliterated: los rechazos ante contenido danino se han eliminado deliberadamente, lo que implica riesgo de generar contenido perjudicial y responsabilidad legal y etica para quien lo despliegue.
- Solo ingles segun los metadatos; no se garantiza calidad en castellano.
- Riesgo de alucinacion: en SQuAD 2.0 responde igualmente 8-10 de cada 100 preguntas sin respuesta.
- El repo ocupa 154,4 GB; requiere seleccionar una unica cuantizacion al descargar.
- La licencia Apache 2.0 permite uso comercial, pero no exime de las obligaciones de seguridad y cumplimiento del despliegue.
- La tabla n-gram de 20B parametros se lee de disco bajo demanda: el rendimiento dependera del almacenamiento.
- Los datos de contexto maximo y de soporte de tool calling no estan disponibles en la informacion proporcionada.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; la variante GGUF es una cuantizacion de terceros (dsq163) del trabajo de OpenUncensored.

## Enlaces

- Repositorio GGUF: https://huggingface.co/dsq163/OpenUncensored-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base (BF16): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUFs de ggml-org: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Imatrix de ggml-org: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/blob/main/imatrix-Qwen4-35B-A3B.gguf
- LoRA de 138 MB: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA
- API de OpenUncensored: https://openuncensored.com/models/qwen4-35b-a3b-uncensored
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
