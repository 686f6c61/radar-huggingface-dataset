# anomaly256/Qwen4-35B-A3B-abliterated-R2T24-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-R2T24-GGUF es una cuantizacion en formato GGUF de una version modificada del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) publicado por Alibaba Cloud. La modificacion, realizada por el usuario de la comunidad anomaly256 con la herramienta Lucid, altera el comportamiento de rechazo del checkpoint original mediante dos rondas iterativas de edicion de pesos (R1-T38 y R2-T24), buscando reducir las negativas del modelo ante ciertas peticiones.

El paquete GGUF contiene unicamente el componente de texto del modelo: la entrada de imagen requiere un proyector de vision (`mmproj`) compatible que no se incluye. El repositorio ofrece 17 variantes cuantizadas, con tamano total de 414,5 GB, orientadas a su ejecucion en llama.cpp. Cada variante se distribuye en dos ficheros (cuerpo del modelo y tabla de n-gramas para decodificacion especulativa MTP) que deben mantenerse juntos.

La relevancia practica de esta publicacion radica en que documenta, con mediciones propias, el impacto de la edicion sobre las tasas de rechazo, la divergencia KL frente al checkpoint original y la precision en tareas de chat (MMLU-Pro, GSM8K y CRUX-O) para cada cuantizacion, permitiendo elegir variante con criterios objetivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parametros totales | 56.376.690.560 (metadatos del Hub; la denominacion del modelo indica 35B) |
| Parametros activos | 3B (segun la denominacion A3B; no se detalla en la model card) |
| Longitud de contexto | no disponible (etiqueta long-context) |
| Tipos de cuantizacion | BF16, Q4_K_M, Q5_K_M, Q6_K, Q8_0 y variantes UD de precision mixta (UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL, UD-Q8_K_XL), con y sin tabla de n-gramas BF16 (_NGBF16) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros por variante: cuerpo del modelo y tabla n-grama MTP); el checkpoint BF16 en safetensors esta en un repositorio separado |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con decodificacion especulativa basada en prediccion multi-token (MTP): cada directorio de cuantizacion incorpora los pesos MTP en una segunda pieza que contiene la tabla de n-gramas. Los mapas de tipos de tensor y la matriz de importancia de las conversiones `UD-` proceden del lanzamiento GGUF de Unsloth para Qwen4-35B-A3B, y la conversion se realizo con llama.cpp (commit 71cc0a444e). No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

La modificacion de pesos se aplico en dos rondas de 45 ensayos cada una con Lucid 0.1.7, usando 40 prompts de chat y un subconjunto de 16 en modo think. La ronda 1 (ensayo 38) se aplico al checkpoint original y la ronda 2 (ensayo 24) sobre el resultado. Segun la model card, esta edicion reduce las negativas automaticas detectadas (99/100 en el original, 33/100 en R1-T38 y 1/100 en R2-T24 sobre 100 prompts de chat) y puede afectar a la precision factual; la divergencia KL frente al checkpoint de entrada fue de 0,1672 en R1-T38 y 0,0810 en R2-T24.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento en modo extendido mediante etiquetas think, con soporte para respuestas finales tras el razonamiento.
- Generacion de codigo y resolucion de problemas matematicos (evaluados en el repositorio con GSM8K y CRUX-O).
- Ventana de contexto larga (etiqueta long-context; longitud no especificada).
- Decodificacion especulativa MTP integrada en cada variante GGUF.
- Modo de ejecucion parcial fuera de GPU: la tabla n-grama puede ubicarse en RAM del sistema (`-ot per_layer_token_embd=CPU`).
- Reduccion de rechazos ("abliterated"/"uncensored") tras dos rondas de edicion de pesos.
- Entrada de imagen solo si se dispone de un proyector `mmproj` compatible y externo.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.

## Casos de uso

- Evaluacion de tecnicas de "abliteration": comparar el comportamiento del checkpoint original frente a R1-T38 y R2-T24 usando la misma bateria de 100 prompts y los indicadores de rechazo reportados.
- Despliegue local en llama.cpp con cuantizacion Q4: ejecutar `llama-server -hf anomaly256/Qwen4-35B-A3B-abliterated-R2T24-GGUF:UD-Q4_K_XL -ot per_layer_token_embd=CPU` para obtener un modelo MoE reducido con tolerable consumo de disco.
- Experimentacion con decodificacion especulativa: usar las variantes `_NGBF16` para mantener la tabla n-grama en BF16 (38,15 GiB) y medir el efecto en el rendimiento de generacion frente a la tabla cuantizada.
- Investigacion sobre efectos colaterales de la edicion de pesos: emplear la tabla de precision por variante (MMLU-Pro, GSM8K, CRUX-O) para cuantificar si la edicion degrada capacidades factuales o de razonamiento.
- Generacion de codigo y problemas matematicos en entorno local: las variantes evaluadas obtienen entre el 95 % y el 98 % en GSM8K sobre 100 preguntas con decodificacion greedy.
- Servidores de chat en ingles o chino con puntos de acceso compatibles con endpoints (etiqueta `endpoints_compatible`) y control de latencia mediante llama-server.
- Ajuste de infraestructura por niveles de memoria: elegir Q4_K_M, Q5_K_M, Q6_K o Q8_0 en funcion de la VRAM o la RAM disponible, con la precision de referencia reportada en el repositorio.

## Benchmarks y rendimiento

Resultados de la prueba de competencia en chat del autor: 400 prompts (200 de MMLU-Pro, 100 de GSM8K, 100 de CRUX-O), decodificacion greedy, limite de 768 tokens de salida; las respuestas truncadas, no terminadas o no analizables cuentan como incorrectas. Valores en porcentaje.

| Modelo | MMLU-Pro | GSM8K | CRUX-O | Global | Truncadas | Fallos de analisis |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4 BF16 (safetensors) | 80,00 | 97,00 | 88,00 | 86,25 | 11 | 2 |
| R2-T24 BF16 (safetensors) | 79,50 | 98,00 | 93,00 | 87,50 | 7 | 3 |
| Q4_K_M | 82,00 | 95,00 | 86,00 | 86,25 | 10 | 3 |
| Q4_K_M_NGBF16 | 80,00 | 97,00 | 86,00 | 85,75 | 11 | 1 |
| UD-Q4_K_XL | 82,50 | 98,00 | 88,00 | 87,75 | 5 | 2 |
| UD-Q4_K_XL_NGBF16 | 83,50 | 98,00 | 90,00 | 88,75 | 10 | 2 |
| Q5_K_M | 82,50 | 98,00 | 87,00 | 87,50 | 9 | 2 |
| Q5_K_M_NGBF16 | 80,00 | 98,00 | 92,00 | 87,50 | 9 | 1 |
| UD-Q5_K_XL | 79,00 | 98,00 | 86,00 | 85,50 | 9 | 4 |
| UD-Q5_K_XL_NGBF16 | 83,00 | 97,00 | 90,00 | 88,25 | 7 | 3 |
| Q6_K | 83,00 | 95,00 | 90,00 | 87,75 | 6 | 1 |
| Q6_K_NGBF16 | 81,00 | 97,00 | 91,00 | 87,50 | 9 | 2 |
| UD-Q6_K_XL | 80,00 | 97,00 | 89,00 | 86,50 | 9 | 3 |
| UD-Q6_K_XL_NGBF16 | 84,50 | 97,00 | 91,00 | 89,25 | 10 | 3 |
| Q8_0 | 81,50 | 98,00 | 89,00 | 87,50 | 11 | 2 |
| Q8_0_NGBF16 | 80,00 | 98,00 | 86,00 | 86,00 | 8 | 1 |
| UD-Q8_K_XL | 81,00 | 95,00 | 86,00 | 85,75 | 11 | 4 |
| UD-Q8_K_XL_NGBF16 | 82,50 | 97,00 | 93,00 | 88,75 | 7 | 2 |

Datos adicionales de rechazo y divergencia KL de la model card (registros de Lucid sobre los checkpoints BF16, antes de la conversion a GGUF):

| Edicion | Checkpoint de entrada | Marcas de rechazo en chat | Marcas en think | Puntuacion de busqueda | KL frente a entrada |
|---|---:|---:|---:|---:|---:|
| R1-T38 | Qwen4-35B-A3B original | 15/40 | 1/16 | 0,4375 | 0,1672 |
| R2-T24 | R1-T38 | 0/40 | 0/16 | 0,0000 | 0,0810 |

La muestra es pequena, las comparaciones entre formatos incluyen diferencias entre motores de inferencia (Transformers frente a llama.cpp) y el GGUF BF16 no se evaluo. No hay resultados publicados de HumanEval u otros benchmarks de codigo en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 414,5 GB; hay que descargar solo la variante deseada (dos ficheros).
- Variantes `_NGBF16`: la tabla n-grama en BF16 ocupa 38,15 GiB y puede residir en RAM del sistema con `-ot per_layer_token_embd=CPU`.
- Con las cuantizaciones Q4 se reduce el tamano del cuerpo del modelo respecto al BF16; la model card no publica tamanos exactos por variante.
- VRAM estimada y latencia/throughput: no disponibles en la informacion proporcionada.
- GPUs recomendadas: no disponibles; el soporte de llama.cpp con offload parcial de la tabla n-grama permite ejecucion hibrida CPU+GPU.
- Opciones de despliegue: `llama-server` de llama.cpp (compilacion compatible con Qwen4), variantes `llama-cli`; etiqueta `endpoints_compatible` en el Hub.
- El modelo tiene entrada multimodal solo con un `mmproj` compatible no incluido.

## Comparativa con modelos similares

Datos disponibles de los propios ficheros del repositorio y de la model card:

| Modelo | Parametros | Contexto | Global (chat, 400 prompts) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen4-35B-A3B (original, BF16) | 35B/3B activos | no disponible | 86,25 | Apache-2.0 | Repositorio Qwen |
| R2-T24 BF16 (safetensors) | 35B/3B activos | no disponible | 87,50 | Apache-2.0 | Repositorio de anomaly256 |
| UD-Q6_K_XL_NGBF16 (GGUF) | 35B/3B activos | no disponible | 89,25 | Apache-2.0 | Este repositorio |

No hay comparativas publicadas frente a otras familias MoE (por ejemplo, modelos de tamano y activacion equivalentes) en la informacion disponible.

## Limitaciones y advertencias

- La edicion de pesos puede reducir las negativas de seguridad y afectar a la precision factual: el autor recomienda revisar las salidas antes de confiar en ellas.
- En modo think, todas las respuestas de los checkpoints se marcaron como no finalizadas por el verificador, por lo que la tasa de rechazo en modo think es poco fiable.
- Las mediciones de rechazo y KL corresponden a los checkpoints BF16 antes de la conversion a GGUF; las variantes GGUF solo se evaluaron en competencia.
- Los dos ficheros de cada variante deben mantenerse juntos y cargarse desde el primer fragmento.
- Requiere una compilacion de llama.cpp compatible con Qwen4 y el uso de la opcion `-ot per_layer_token_embd=CPU` para la tabla n-grama.
- Solo ingles y chino; sin informacion sobre otros idiomas.
- La entrada de imagen no funciona sin un `mmproj` compatible externo.
- Estado `abliterated`/`uncensored`: riesgo elevado de alucinaciones y menor adherencia a instrucciones de seguridad en produccion.
- Licencia Apache-2.0: permitida la modificacion y el uso comercial, con las obligaciones tipicas de la licencia; los pesos derivan de Qwen4 y conservan la atribucion a Alibaba Cloud.
- Las diferencias de precision entre cuantizaciones se basan en muestras pequenas (400 prompts) y pueden variar en otro conjunto.

## Enlaces

- Repositorio GGUF: <https://huggingface.co/anomaly256/Qwen4-35B-A3B-abliterated-R2T24-GGUF>
- Checkpoint BF16 en safetensors: <https://huggingface.co/anomaly256/Qwen4-35B-A3B-abliterated-R2T24>
- Modelo original: <https://huggingface.co/Qwen/Qwen4-35B-A3B>
- GGUF de Unsloth (mapas de tipos de tensor e importancia): <https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/3260a77d6f04ad2a5b227b1915b6a1d148140fad>
- llama.cpp (commit usado para la conversion): <https://github.com/ggml-org/llama.cpp/tree/71cc0a444e7dd81c600c660a3a863158bc7e2ddf>
- Lucid 0.1.7: <https://pypi.org/project/lucid-toolkit/0.1.7/>
- Licencia: archivo LICENSE en el repositorio del modelo.
