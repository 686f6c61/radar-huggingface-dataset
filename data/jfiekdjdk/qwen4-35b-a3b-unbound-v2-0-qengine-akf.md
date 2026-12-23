# jfiekdjdk/Qwen4-35B-A3B-Unbound-v2.0-QEngine-AKF

## Resumen

Qwen4-35B-A3B-Unbound-v2.0-QEngine-AKF es una conversión cuantizada no oficial del modelo nokeepai/Qwen4-35B-A3B-Unbound (revisión v2.0, BF16), un fine-tune sin censura ("uncensored") construido desde cero sobre el modelo base stock Qwen/Qwen4-35B-A3B. El checkpoint lo publica el usuario jfiekdjdk y emplea el formato propietario de pesos de QEngine en su variante A-KF, con un tamaño de repositorio de 46,1 GB y un perfil de tamaño y velocidad equivalente al A-KF oficial.

El modelo conserva la arquitectura MoE de Qwen4-35B-A3B (40 capas con expertos enrutados, atención, atención lineal y un experto compartido, además de torre de visión y capa MTP para decodificación especulativa), pero con los expertos enrutados modificados por el fine-tune de nokeep y re-cuantizados con GPTQ según la receta oficial A-KF. Se distribuye bajo licencia Apache-2.0, es de 8 bits y está pensado exclusivamente para ejecutarse en QEngine 2.2.0 o superior: no carga en llama.cpp, vLLM ni transformers.

Su relevancia es acotada: se trata de un build de uso personal publicado tal cual, sin benchmarks posteriores a la conversión, con cero descargas y cero likes en el momento de la consulta. Resulta útil únicamente para quien ya use QEngine y quiera una variante sin rechazos del modelo Unbound en el formato A-KF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con atención, atención lineal, experto compartido, torre de visión y capa MTP |
| Parametros totales | 35B según la denominación del modelo; recuento no verificado en la información disponible |
| Parametros activos | 3B según la denominación del modelo (A3B); no verificado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (GPTQ en expertos enrutados; INT4 RTN en expertos de la capa MTP; tensores densos en INT8 en el checkpoint base) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propietario de QEngine (variante A-KF), safetensors; no compatible con GGUF, transformers ni vLLM |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen4-35B-A3B: un modelo MoE de 40 capas con expertos enrutados, mecanismos de atención y atención lineal, un experto compartido, torre de visión, tabla de n-gramas, embeddings y capa MTP (multi-token prediction) para decodificación especulativa. El fine-tune Unbound v2.0 de nokeep es una reconstrucción desde cero sobre el Qwen4-35B-A3B stock (no una actualización de v1.4) que modifica los expertos enrutados de las 40 capas y elimina los rechazos en los propios pesos. Los detalles de datos de entrenamiento, número de tokens, composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada.

La conversión a QEngine se realizó con `tools/qengine_convert.py` (commit `5a8f041`, versión 2.2.0) en modo `--mode quality --hessians`, usando las matrices hessianas de media por capa incluidas, sin forward pass del fine-tune, con objetivo `qwen4:a-kf`. Se re-cuantizaron con GPTQ las 20.478 unidades modificadas por Unbound según la receta oficial A-KF. Los tensores no modificados (torre de visión, tabla de n-gramas, embeddings, norms y otros tensores pequeños) y los ficheros `token_rank.bin` y `expert_prior.bin` conservan los bytes oficiales del checkpoint base bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine (revisión del 11 de diciembre de 2026). La capa MTP procede del modelo fuente y sus expertos reciben además una copia INT4 RTN (520 unidades). Tokenizer, plantilla de chat y configuración de generación provienen del modelo fuente. El arreglo oficial del bucle de las capas 35 y 39 (`o_proj`) del 11 de diciembre de 2026 no se traslada, porque Unbound modificó esos tensores. La verificación posterior a la escritura del conversor pasó con 618 comprobaciones y 0 errores.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de la familia Qwen4; las capacidades concretas de Qwen4-35B-A3B no se detallan en la información disponible.
- Capacidad multimodal por la torre de visión incluida en el checkpoint (los tensores de visión no fueron modificados respecto al base).
- Decodificación especulativa mediante capa MTP y, opcionalmente, mediante un drafter DFlash2 que debe copiarse aparte en un directorio `dflash2/` junto a los pesos.
- Comportamiento sin rechazos ("uncensored"): los rechazos se eliminaron en los pesos, por lo que puede cumplir peticiones dañinas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Evaluación de modelos sin censura en investigación: el checkpoint permite estudiar el comportamiento de un modelo con los rechazos eliminados en los pesos dentro de QEngine, comparándolo con el BF16 de nokeep y con el Qwen4-35B-A3B stock.
- Inferencia local en el formato A-KF: para usuarios que ya ejecutan QEngine 2.2.0 o superior y quieren el modelo Unbound con el layout, tamaño y clase de velocidad del A-KF oficial (unos 46 GB), sin pasar por el BF16.
- Pruebas de decodificación especulativa: combinando la capa MTP incluida o un drafter DFlash2 de RadixArk/Qwen4-35B-A3B-Dflash2 copiado en `dflash2/`, se puede medir la tasa de aceptación sobre un modelo fine-tuneado frente al stock.
- Reproducción de pipelines de cuantización: el fichero `qengine_convert.json` documenta lo realizado por clase de tensor, lo que sirve para auditar o replicar el proceso de conversión con el conversor de bpx03/QEngine.
- Análisis de tareas con visión en local: la torre de visión conservada permite experimentar con entradas de imagen en QEngine, siempre que la versión del motor y la configuración del modelo lo habiliten.
- Servicio de chat interno experimental: el comando `server/run.sh 8080 --model ...` levanta un servidor local; es adecuado solo para entornos controlados por el riesgo de cumplimiento de peticiones dañinas y por la ausencia de benchmarks tras la conversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica expresamente que la calidad de salida, la velocidad y el comportamiento de rechazo no se han evaluado tras la conversión, y que las cifras publicadas por nokeep corresponden a sus pesos BF16, no a este build.

## Requisitos de hardware

- Tamaño del repositorio: 46,1 GB, lo que da una cota inferior del espacio en disco y de memoria necesario para cargar los pesos.
- VRAM estimada para inferencia: no disponible de forma verificada; el tamaño de pesos de 46,1 GB implica que no cabe en GPUs de consumo de 24 GB sin mecanismos de offload o particionado no documentados.
- GPU recomendadas: no disponible en la información proporcionada; por el volumen de pesos, el despliegue realista se sitúa en GPUs de clase servidor (A100 80 GB, H100 80 GB) o en configuraciones multi-GPU.
- Cabe en GPU de consumo: no hay datos que lo confirmen; con 46,1 GB de pesos no cabe en una RTX 4090 (24 GB) ni en tarjetas de 32 GB.
- Opciones de despliegue: exclusivamente QEngine 2.2.0 o superior mediante `server/run.sh`; no es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput estimados: no disponible. La model card afirma que la clase de velocidad es la del A-KF oficial, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jfiekdjdk/Qwen4-35B-A3B-Unbound-v2.0-QEngine-AKF (este) | 35B totales / 3B activos (no verificado) | no disponible | QEngine A-KF, 8 bits | Apache-2.0 | Hugging Face; solo QEngine 2.2.0+ |
| nokeepai/Qwen4-35B-A3B-Unbound (v2.0) | 35B totales / 3B activos (no verificado) | no disponible | BF16 | Apache-2.0 | Hugging Face; referencia del fine-tune |
| bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine | 35B totales / 3B activos (no verificado) | no disponible | QEngine A-KF, densos INT8 | Apache-2.0 | Hugging Face; checkpoint base de la conversión |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (no verificado) | no disponible | no disponible | Apache-2.0 | Hugging Face; modelo stock de Alibaba Cloud |

Las diferencias clave frente a los tres alternativos son el fine-tune sin rechazos (ausente en Qwen4-35B-A3B stock y en el checkpoint de bpx03) y el formato QEngine propietario (ausente en el BF16 de nokeep). Los datos de contexto y de rendimiento comparado no están disponibles para ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: los rechazos se eliminaron en los pesos, por lo que puede cumplir peticiones dañinas; la model card pide uso responsable.
- Build no oficial: no está hecho ni respaldado por nokeep; cualquier problema de calidad debe atribuirse a la conversión, no al fine-tune original.
- Sin benchmarks tras la conversión: calidad de salida, velocidad y comportamiento de rechazo no han sido evaluados en este checkpoint.
- Formato cerrado: solo carga en QEngine 2.2.0 o superior; no funciona en llama.cpp, vLLM ni transformers, lo que limita su integración en producción.
- Arreglo no trasladado: la corrección oficial del bucle de las capas 35 y 39 (`o_proj`) del 11 de diciembre de 2026 no está presente, porque Unbound modificó esos tensores.
- Drafter DFlash2 no incluido: sin él, el motor decodifica con MTP; si se copia el drafter de RadixArk, entrenado sobre Qwen4 stock, la tasa de aceptación sobre Unbound puede ser algo menor.
- Riesgo de alucinación: no disponible; no hay evaluación publicada para este build.
- Sesgos conocidos: no disponible.
- Idiomas y longitud de contexto: no disponibles en la información proporcionada.
- Licencia Apache-2.0 con atribución: el fichero `NOTICE` del repositorio original debe conservarse en cualquier redistribución y solicita que quien ofrezca el modelo o un derivado como servicio alojado, API o producto acredite "Qwen4-35B-A3B-Unbound by nokeep" con enlace a https://nokeep.ai.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta, creado el 22 de diciembre de 2026 y actualizado el 23 de diciembre de 2026.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/jfiekdjdk/Qwen4-35B-A3B-Unbound-v2.0-QEngine-AKF
- Modelo base del fine-tune: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Revisión v2.0 del modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/tree/v2.0
- Sitio de nokeep: https://nokeep.ai
- Conversión anterior v1.4: https://huggingface.co/jfiekdjdk/Qwen4-35B-A3B-Unbound-v1.4-QEngine-AKF
- Motor QEngine: https://github.com/bpx03/QEngine
- Checkpoint base de la conversión: https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo stock Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
