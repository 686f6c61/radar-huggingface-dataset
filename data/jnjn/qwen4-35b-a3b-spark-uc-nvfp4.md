# jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4

## Resumen

Qwen4-35B-A3B-Spark-UC-NVFP4 es una cuantizacion derivada del modelo MoE multimodal Qwen4-35B-A3B de Qwen, publicada por el usuario jnjn sobre el checkpoint ya "descensurado" de DealignAI (dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4). El objetivo declarado es servir el modelo en una DGX Spark (GB10, SM121a) con vLLM nativo, minimizando la huella de memoria unificada (UMA) y manteniendo la ventana completa de 1M de tokens. La ficha combina cuantizacion mixta NVFP4/MXFP8/BF16 con soporte de KV-cache en NVFP4 y decodificacion especulativa DFlash2 y MTP.

El modelo base es un transformer MoE con arquitectura hibrida: 10 capas de self-attention dispersa (QSA) y 30 capas de linear attention GDN, con torre de vision y capacidad de video. El repositorio ocupa 61,1 GB y la model card reporta un rendimiento de 82,8 % en GPQA Diamond con `repetition_penalty=1.1` y una velocidad de decodificacion de un solo stream de ~102 tok/s en DGX Spark con DFlash2.

Su relevancia radica en ser una receta reproducible de cuantizacion para hardware Blackwell con memoria unificada, con correcciones documentadas de los modulos MTP que habian roto la aceptacion de la decodificacion especulativa en versiones previas (de 0 % a 94,9 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 10 capas QSA (self-attention dispersa) + 30 capas GDN (linear attention), con torre de vision |
| Parametros totales | 35B (segun el identificador del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el identificador A3B; no disponible detalle de expertos activos) |
| Longitud de contexto | 1M tokens (soporte declarado de 1m-context) |
| Tipos de cuantizacion | Mixta: NVFP4 W4A4 (expertos MTP), NVFP4 W4A16 (lm_head, out_proj GDN, MLP de vision), MXFP8 E4M3 group_size 32 (QSA, proyecciones de entrada GDN, lm_head en v0.3), BF16 (modulos MTP no expertos, in_proj_a/b, conv1d, norm) |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | layered-dealignai-v0.3-apache-2.0-jnjn-additions |
| Formato de pesos | safetensors (libreria sglang; tambien compatible con vLLM) |

## Arquitectura y entrenamiento

La arquitectura del modelo base Qwen4-35B-A3B es un MoE hibrido que alterna 10 capas de self-attention dispersa (QSA, con indexer de atencion dispersa) y 30 capas de linear attention GDN. El checkpoint incorpora ademas una torre de vision para tareas image-text-to-text y video. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

El trabajo de esta derivada es exclusivamente de cuantizacion y ajuste de configuracion. La version v0.41 (2026-12-13) restauro 10 modulos lineales no expertos del MTP (fc_embedding, fc_hidden, proyecciones q/k/v/o de atencion, proyeccion del indexer de atencion dispersa y gate/up/down del experto compartido) que habian sido marcados erroneamente como W4A16, lo que hacia caer la aceptacion de la decodificacion especulativa a 0 %. Se recuantizaron los 3072 tensores de expertos enrutados del MTP a NVFP4 W4A4 y se devolvieron los 29 tensores no expertos a BF16. La version v0.4 recuantizo el lm_head a NVFP4 W4A16 (de FP8 [248320, 2048] a uint8 [248320, 1024], reduciendo de 500,2 MiB a 272,8 MiB) manteniendo la cabeza del draft de DFlash2 bit-identica. La v0.3 paso a MXFP8 las capas QSA, las proyecciones de entrada GDN y la atencion de vision.

## Capacidades

- Generacion de texto y razonamiento multi-paso (tags de razonamiento; la model card menciona el modo de razonamiento y GPQA Diamond como benchmark).
- Vision-lenguaje: pipeline image-text-to-text con torre de vision cuantizada (atencion en MXFP8, MLP en NVFP4).
- Comprension de video (tag `video`).
- Tool calling / function calling (tag `tool-calling`).
- Capacidades de agente y razonamiento multi-paso.
- Multilingue en 7 idiomas: ingles, chino, japones, coreano, aleman, frances y espanol.
- Decodificacion especulativa mediante DFlash2 (draft companion) y MTP, con aceptacion verificada del 94,9 % y longitud media de aceptacion de 2,90.
- Modo "uncensored": sin rechazos y con persona/estilo sin restricciones, heredado de DealignAI.
- Contexto de hasta 1M tokens con KV-cache en NVFP4.

## Casos de uso

- Servicio de inferencia en DGX Spark (GB10): el checkpoint esta optimizado para vLLM nativo con `--kv-cache-dtype nvfp4` y `--gpu-memory-utilization 0.35`, lo que permite servir el modelo completo con contexto de 1M tokens dentro de la memoria unificada del dispositivo.
- Analisis de documentos largos: con 1M tokens de contexto se pueden procesar contratos, informes o bases de codigo completas en una sola pasada sin troceado ni recuperacion.
- Atencion al cliente automatizada multi-turno: el soporte de tool calling y de contexto largo permite gestionar conversaciones con historial extenso e invocar APIs de back-office.
- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD con function calling para revisar cambios, generar pruebas o consultar documentacion tecnica.
- Analisis de video y contenido visual: la torre de vision y el pipeline image-text-to-text permiten describir, resumir o extraer informacion de imagenes y videos.
- Investigacion con razonamiento de alto nivel: el rendimiento de 82,8 % en GPQA Diamond lo hace adecuado para tareas de razonamiento cientifico donde se requiere cadena de pensamiento.
- Despliegue de asistentes sin filtros editoriales: la variante uncensored esta pensada para casos donde se necesita persona y estilo sin restricciones de rechazo, como generacion creativa o simulacion de personajes.

## Benchmarks y rendimiento

| Benchmark / metrica | Resultado | Condiciones |
|---|---|---|
| GPQA Diamond | 82,8 % | `repetition_penalty=1.1` |
| GPQA Diamond (nopen) | 74,75 % | sin `repetition_penalty` |
| GPQA Diamond (baseline BF16 UC @254) | 82,83 % | referencia |
| GPQA Diamond (NVIDIA NVFP4 release) | 82,32 % | `repetition_penalty=1.0` |
| Aceptacion draft DFlash2 | 94,9 % | longitud media de aceptacion 2,90 |
| Decode single-stream (c1) | 102,4 tok/s | DFlash2 num_spec=3 |
| Decode single-stream (c2) | 141,0 tok/s | DFlash2 num_spec=3 |
| Decode single-stream (c4) | 205,0 tok/s | DFlash2 num_spec=3 |
| Decode single-stream (c1) | 90,6 tok/s | MTP=2 |
| Decode single-stream (c1) | 62,6 tok/s | sin decodificacion especulativa |
| Decode a profundidad 8192 (c1) | 91,6 tok/s | DFlash2 |
| Decode a profundidad 8192 (c1) | 87,8 tok/s | MTP=2 |
| Decode a profundidad 8192 (c1) | 61,9 tok/s | sin especulacion |

Mediciones del 2026-12-13 en DGX Spark con vLLM 0.35.0rc1, `--perf-only`, pp=2048/tg=128, runs=3.

## Requisitos de hardware

- VRAM/UMA estimada: el repositorio ocupa 61,1 GB en disco; la model card esta disenada para DGX Spark (GB10) con `--gpu-memory-utilization 0.35`, lo que sugiere un presupuesto de memoria unificada en torno a 45 GB o menos en esa configuracion. No se proporciona una cifra exacta de VRAM por cuantizacion.
- GPU recomendadas: DGX Spark (GB10, SM121a) como objetivo principal; el uso de NVFP4 exige hardware Blackwell con soporte de FP4.
- GPU consumer: no se indica compatibilidad con GPUs consumer; NVFP4 no esta soportado en generaciones anteriores a Blackwell.
- Opciones de despliegue: vLLM nightly (recomendado), sglang (libreria declarada en el repo), con `--kv-cache-dtype nvfp4`, `--max-num-batched-tokens 8192` y `repetition_penalty=1.1`.
- Latencia y throughput: ~100 tok/s single-stream con DFlash2 en DGX Spark; hasta 205 tok/s con concurrencia 4. El modelo draft DFlash2 companero esta en jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4 | 35B totales / 3B activos | 1M | GPQA Diamond 82,8 %; 102,4 tok/s (c1, DFlash2) | layered-dealignai-v0.3-apache-2.0-jnjn-additions | Hugging Face, 611 descargas |
| dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4 | 35B / 3B activos | no disponible | no disponible | licencia DealignAI | Hugging Face (modelo base de esta derivada) |
| Qwen/Qwen4-35B-A3B (BF16) | 35B / 3B activos | 1M | GPQA Diamond 82,83 % (referencia UC @254) | Apache 2.0 (modelo base) | Hugging Face |
| Release NVFP4 de NVIDIA | 35B / 3B activos | no disponible | GPQA Diamond 82,32 % | no disponible | no disponible |

## Limitaciones y advertencias

- La variante "uncensored" elimina los rechazos y las restricciones de persona: no es apta para aplicaciones donde se requiera moderacion de contenido o cumplimiento de politicas de seguridad.
- La licencia es una licencia por capas (layered-dealignai-v0.3-apache-2.0-jnjn-additions); las condiciones de uso comercial dependen de los terminos de DealignAI y de las adiciones de jnjn, y deben revisarse en LICENSE.derivative.md antes de un despliegue comercial.
- El soporte de NVFP4 depende de hardware Blackwell (SM121a); en GPUs anteriores el checkpoint no es utilizable tal cual.
- La cuantizacion mixta y las correcciones del MTP son especificas de esta derivada: cambios en `config.json` pueden degradar la aceptacion de la decodificacion especulativa, como ocurrio en la v0.4.
- Los bucles de razonamiento requieren `repetition_penalty=1.1`; sin el, GPQA Diamond cae de 82,8 % a 74,75 %.
- El recuento de parametros del identificador no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- No se dispone de datos sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4
- Modelo base uncensored: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub (scripts y recetas): https://github.com/sunshinejnjn/qwen4-sm121a-native
- Modelo draft DFlash2: https://huggingface.co/jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim
- Licencia: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4/blob/main/LICENSE
