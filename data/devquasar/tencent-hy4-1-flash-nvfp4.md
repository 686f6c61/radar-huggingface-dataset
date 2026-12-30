# DevQuasar/tencent.Hy4.1-flash-NVFP4

## Resumen

DevQuasar/tencent.Hy4.1-flash-NVFP4 es un checkpoint cuantizado en NVFP4 del modelo tencent/Hy4.1-flash, desarrollado por Tencent y distribuido por DevQuasar. Se trata de un modelo multimodal de tipo imagen-texto-a-texto con arquitectura Mixture-of-Experts (MoE) de aproximadamente 220.000 millones de parametros totales y unos 12.000 millones activos, con una ventana de contexto de 1.048.576 tokens y soporte para texto e imagenes. El repositorio ocupa 137,2 GB frente a los 227 GB de la misma variante con tablas Engram en BF16.

Su relevancia radica en la cuantizacion agresiva de las cuatro tablas Engram (4 x 165 millones de filas) a 4 bits con formato E2M1, escalas FP8 cada 16 valores y escala BF16 por fila, con un error RMS relativo del 8,6 % frente a BF16 medido sobre todas las filas. Los expertos enrutados se mantienen en NVFP4 (W4A4) tal como se tomaron de RadixArk/Hy4.1-flash-NVFP4, mientras que la atencion, el codificador de vision y el drafter DFly de decodificacion especulativa permanecen en BF16. El objetivo es ejecutar el modelo con el contexto completo de 1M tokens en dos DGX Spark con TP=2 para vLLM sobre Blackwell (SM12x), con espacio para 1.573.979 tokens de cache KV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con capas Engram, modelo multimodal imagen-texto-a-texto |
| Parametros totales | 128.194.044.317 segun metadatos del Hub (model card indica ~220B) |
| Parametros activos | ~12.000 millones (segun model card) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | NVFP4 (W4A4 en expertos enrutados, calibrado con NVIDIA ModelOpt), tablas Engram en 4 bits E2M1 con escalas FP8 y BF16, resto en BF16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Tencent Hy License 1.0 (other) |
| Formato de pesos | safetensors (con SHA256SUMS por archivo), libreria vllm |

## Arquitectura y entrenamiento

La arquitectura es un modelo de mezcla de expertos con capas Engram de tablas de embeddings multi-cabeza (multi_head_embedding) en las capas 1, 11, 21 y 31 de 165 millones de filas cada una. Los expertos enrutados estan cuantizados en NVFP4 con activaciones y pesos a 4 bits (W4A4), calibrados con NVIDIA ModelOpt. Todo lo demas, incluyendo atencion, codificador de vision y el drafter DFly integrado para decodificacion especulativa, se mantiene en BF16. DevQuasar solo modifico las tablas Engram (renombradas y cuantizadas a 4 bits), la division en archivos de peso con su indice y el `config.json`, donde anade la clave `engram_fp4_embedding`; los ajustes de cuantizacion residen unicamente en `hf_quant_config.json`.

No se dispone en la informacion proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni otros procedimientos de alineacion del modelo base. Si se sabe que el checkpoint incorpora un modo de razonamiento (thinking) activado por defecto y desactivable mediante el parametro `chat_template_kwargs.reasoning_effort` con valor `no_think`. La decodificacion especulativa con drafter DFly es una innovacion tecnica destacable: incrementa la generacion de un usuario de 18,6 tok/s a 45,1 tok/s con 4 tokens de borrador.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1.048.576 tokens.
- Comprension de imagenes y texto conjunto (tarea image-text-to-text); se ha verificado con peticiones simples.
- Razonamiento en modo thinking activado por defecto, desactivable con `reasoning_effort: no_think`.
- Codigo, matematicas, prosa y generacion de JSON (se han medido velocidades diferenciadas por tipo de texto: prosa 29,9, codigo 45,8, matematicas 57,6, JSON 47,6 tok/s).
- Soporte de tool calling / function calling: verificado con peticiones simples.
- Capacidades multilingues limitadas a ingles y chino en la model card.
- Decodificacion especulativa integrada mediante drafter DFly, sin configuracion adicional.
- Extraccion de hechos en prompts largos: se encontraron 3 de 3 hechos ocultos en prompts de 31K, 127K, 399K y 999K tokens.
- Multimodalidad mediante codificador de vision integrado.

## Casos de uso

- Procesado de documentos extensos con extraccion de hechos: el modelo localizo correctamente 3 de 3 hechos ocultos en prompts de hasta 999K tokens, lo que permite analizar contratos, informes o expedientes completos de centenares de paginas sin chunking.
- Atencion al cliente automatizada multi-turno: la ventana de 1M tokens y la cache KV de 1.573.979 tokens permiten mantener historiales largos por usuario en un servidor de dos DGX Spark.
- Generacion de codigo asistida con integracion via tool calling: se ha medido 45,8 tok/s en codigo y soporta function calling, lo que permite conectarlo a pipelines de CI/CD o IDEs self-hosted.
- Analisis de imagenes y texto combinados: la tarea image-text-to-text admite casos de lectura de tablas, capturas y documentos escaneados junto a consultas en ingles o chino.
- Razonamiento matematico por lotes: en GSM8K con 150 preguntas, este build obtiene 146 aciertos en ambas ejecuciones, suficiente para tareas de resolucion matematica en modo greedy.
- Despliegue on-premise en hardware de escritorio AI (DGX Spark): el recetario oficial permite levantar el servicio con vLLM en dos equipos conectados por un cable de 200G y obtener hasta 191,3 tok/s agregados con 32 peticiones paralelas.
- Evaluacion de modelos e investigacion: al ser un checkpoint NVFP4 con sha256 por archivo, sirve para reproducir comparativas de cuantizacion frente a la variante con tablas BF16.

## Benchmarks y rendimiento

Los datos de calidad publicados por el autor corresponden a subconjuntos reducidos y no al original sin cuantizar:

| Build | GSM8K (150 preguntas) | MMLU (175 preguntas) |
|---|---:|---:|
| Este build (tablas Engram en 4 bits) | 146, 146 | 159, 162 |
| RadixArk NVFP4 (tablas Engram BF16) | 147, 147 | 159, 160 |

No se han publicado resultados del modelo original sin cuantizar en la informacion disponible.

Rendimiento en dos DGX Spark con contexto de 1.048.576 tokens, thinking desactivado (diciembre de 2026):

| Metrica | Valor |
|---|---:|
| Generacion, un usuario (media de prosa, codigo, matematicas, JSON) | 45 tok/s |
| Generacion sin decodificacion especulativa | 18,6 tok/s |
| 32 peticiones paralelas, total | 191 tok/s |
| Cache KV | 1.573.979 tokens |
| Memoria libre minima por Spark | ~15 GiB |
| Arranque | ~4 minutos (~8 la primera vez) |

| Usuarios | Por usuario (tok/s) | Total (tok/s) | Primer token (s) |
|---:|---:|---:|---:|
| 1 | 24,0 | 22,9 | 0,6 |
| 2 | 22,2 | 41,9 | 0,5 |
| 4 | 17,4 | 58,1 | 1,7 |
| 8 | 14,2 | 88,7 | 2,9 |
| 16 | 11,4 | 128,6 | 5,3 |
| 32 | 8,4 | 191,3 | 7,6 |

| Prompt (tokens) | Hechos encontrados | Procesado (tok/s) | Primer token | Generacion (tok/s) |
|---:|---:|---:|---:|---:|
| 31K | 3 de 3 | 2.641 | 12 s | 38,7 |
| 127K | 3 de 3 | 2.313 | 55 s | 37,3 |
| 399K | 3 de 3 | 2.150 | 3,1 min | 35,9 |
| 999K | 3 de 3 | 1.355 | 12,3 min | 32,4 |

## Requisitos de hardware

- VRAM estimada: el repo pesa 137,2 GB en pesos; el despliegue de referencia ocupa dos DGX Spark con ~15 GiB libres por equipo en el punto minimo con 1M de contexto y 1.573.979 tokens de cache KV.
- GPU recomendadas: dos NVIDIA DGX Spark (Blackwell SM12x) con TP=2 y cable de 200G. El formato NVFP4 requiere soporte Blackwell (SM12x) en vLLM.
- Cabe en GPU consumer: no disponible en la informacion proporcionada; el checkpoint esta orientado a DGX Spark.
- Opciones de despliegue: vLLM sobre la imagen oficial `vllm/vllm-openai:hy41-flash` con el mod `hy41-engram4` (cuatro archivos Python) para leer las tablas Engram en 4 bits, ya que vLLM no las lee de forma nativa. El recetario `spark-vllm-docker` proporciona el YAML `hy4.1-flash-nvfp4-tp2.yaml` y los comandos de arranque.
- Latencia y throughput: primer token de 0,6 s con un usuario y 7,6 s con 32 peticiones paralelas; generacion de 45 tok/s con un usuario y 191 tok/s agregados con 32. Arranque de ~4 minutos (~8 la primera vez).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| DevQuasar/tencent.Hy4.1-flash-NVFP4 | ~220B totales, ~12B activos | 1M | NVFP4 + Engram 4 bits, 137 GB | Tencent Hy License 1.0 | Hugging Face |
| RadixArk/Hy4.1-flash-NVFP4 | ~220B totales, ~12B activos | 1M | NVFP4 + Engram BF16, 227 GB | Tencent Hy License 1.0 | Hugging Face |
| tencent/Hy4.1-flash | ~220B totales, ~12B activos | 1M | Original (no cuantizado) | Tencent Hy License 1.0 | Hugging Face |

La unica diferencia entre los dos checkpoints NVFP4 es la cuantizacion de las tablas Engram y el consiguiente ahorro de 90 GB, con una variacion de calidad dentro del ruido en GSM8K y MMLU segun los subconjuntos publicados.

## Limitaciones y advertencias

- vLLM no lee de forma nativa las tablas Engram en 4 bits: sin el mod `hy41-engram4` el modelo no funciona correctamente.
- El formato NVFP4 requiere GPU Blackwell (SM12x) y acceso a la imagen oficial `vllm/vllm-openai:hy41-flash`.
- Las evaluaciones de calidad son subconjuntos reducidos (150 preguntas de GSM8K y 175 de MMLU) y el autor no ha ejecutado el modelo original sin cuantizar, por lo que la perdida debida a la cuantizacion no esta plenamente caracterizada.
- La cuantizacion de las tablas Engram introduce un error RMS relativo del 8,6 % frente a BF16, lo que puede afectar a tareas de recuperacion de informacion a largo plazo.
- El modo thinking esta activado por defecto y consume tokens adicionales; para desactivarlo hay que anadir `chat_template_kwargs.reasoning_effort: no_think` en cada peticion.
- Idiomas soportados limitados a ingles y chino; no se documenta el comportamiento en castellano.
- La licencia es Tencent Hy License 1.0 (other), con restricciones adicionales a la licencia open source estandar; conviene revisar el archivo LICENSE antes de uso comercial.
- No se han documentado sesgos, tasas de alucinacion ni comportamiento en tool calling o vision mas alla de verificaciones simples.
- El modelo es un derivado en cascada (tencent/Hy4.1-flash -> RadixArk/Hy4.1-flash-NVFP4 -> este checkpoint), lo que anade dependencias de mantenimiento.
- El despliegue de referencia necesita dos DGX Spark y un cable de 200G; no hay datos de despliegue en una sola GPU.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/DevQuasar/tencent.Hy4.1-flash-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Checkpoint NVFP4 original: https://huggingface.co/RadixArk/Hy4.1-flash-NVFP4
- Mod hy41-engram4: https://github.com/devquasar-ai/spark-vllm-recipes/tree/main/mods/hy41-engram4
- Recetario spark-vllm-recipes: https://github.com/devquasar-ai/spark-vllm-recipes
- Receta TP=2 para dos DGX Spark: https://github.com/devquasar-ai/spark-vllm-recipes/blob/main/recipes/2x-spark-pair/hy4.1-flash-nvfp4-tp2.yaml
- Proyecto spark-vllm-docker: https://github.com/eugr/spark-vllm-docker
- Web de DevQuasar: https://devquasar.com
