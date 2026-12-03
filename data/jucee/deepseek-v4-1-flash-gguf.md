# jucee/DeepSeek-V4.1-Flash-GGUF

## Resumen

DeepSeek-V4.1-Flash-GGUF es una distribucion de cuantizaciones GGUF del modelo DeepSeek V4.1 Flash, desarrollada por el usuario jucee y optimizada especificamente para su ejecucion en Apple Silicon mediante la aplicacion Jucee (Apache 2.0) de Bitnaut, LLC. El modelo base es deepseek-ai/DeepSeek-V4.1-Flash, publicado por DeepSeek bajo licencia MIT. Esta ficha cubre la variante cuantizada, no el modelo original.

El repositorio incluye dos niveles de cuantizacion: una version "Squeezed" en IQ2_XXS/Q2_K con imatrix (341 GiB en disco, 152 GiB de pesos residentes con Engram en streaming desde SSD) y una version "Pure" en MXFP4 dividida en nueve shards (467 GiB unidos, 278 GiB residentes). Ademas se distribuyen un sidecar de vision (0.9 GiB) y un drafter especulativo DSpark Q8_0 (7.4 GiB). El objetivo es permitir la ejecucion de un modelo de gran escala en hardware de consumo Apple, incluyendo configuraciones en cluster mediante Thunderbolt 5 RDMA.

La relevancia de esta publicacion radica en la combinacion de decodificacion especulativa sin perdida (DFly2), soporte de vision y un esquema de streaming de pesos desde disco (Engram) que reduce los requisitos de memoria residente. No obstante, el tamano del repositorio (876,3 GB) y los requisitos de hardware lo sitúan fuera del alcance de la mayoria de equipos convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, segun nomenclatura estandar de DeepSeek) |
| Parametros totales | 485.268.480 (dato de safetensors del repo; discrepancia con el tamano de pesos, ver limitaciones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks citan ventanas de 4K, 16K y 32K) |
| Tipos de cuantizacion | IQ2_XXS/Q2_K con imatrix; MXFP4; Q8_0 (drafter); vision sidecar sin especificar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base DeepSeek V4.1 Flash en la documentacion proporcionada. La model card de esta variante cuantizada no describe la arquitectura (transformer, MoE, hibrida u otra), el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detallan innovaciones de atencion o de capa.

Lo que si documenta la model card es la infraestructura de inferencia: el modelo se ejecuta mediante Jucee v0.1.0 con el motor DFly2 para decodificacion especulativa sin perdida, construido a partir de AngelSlim/DS-V4.1-Flash-DFly2-B6 (Apache 2.0). Se emplea un drafter DSpark Q8_0 (7.4 GiB) derivado de unsloth/DeepSeek-V4.1-Flash-1017-GGUF. El esquema Engram permite mantener parte de los pesos en disco y transmitirlos en streaming, reduciendo la memoria residente a 152 GiB en la variante Q2 y 278 GiB en MXFP4. El soporte de vision se implementa mediante un sidecar independiente de 0.9 GiB.

## Capacidades

- Generacion de texto y razonamiento: el modelo base esta orientado a tareas de lenguaje general, aunque la model card no detalla capacidades especificas.
- Vision: se distribuye un sidecar de vision (0.9 GiB) que habilita el procesamiento de imagenes junto al modelo principal.
- Decodificacion especulativa: integra DFly2 para acelerar la generacion sin perdida de calidad, con un drafter DSpark Q8_0 dedicado.
- Ejecucion en cluster: soporta despliegue distribuido mediante Thunderbolt 5 RDMA, con reparto asimetrico de shards entre equipos (por ejemplo, Mac Studio + MacBook Pro).
- Streaming de pesos: el mecanismo Engram permite ejecutar el modelo con menos memoria residente que el tamano total de los pesos, leyendo desde SSD.
- Tool calling, function calling y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se especifican idiomas soportados.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon de gama alta: un Mac Studio con 256 GB de memoria unificada puede ejecutar la variante Q2 (152 GiB residentes) a velocidades de 68-71 tok/s en ventanas de 4K a 32K, lo que permite usar el modelo para tareas de generacion de texto de forma local sin depender de la nube.
- Despliegue en cluster de dos equipos: la variante MXFP4 (278 GiB residentes) se reparte entre un Mac Studio y un MacBook Pro de 128 GB mediante Thunderbolt 5 RDMA, logrando 50,9-64,8 tok/s en ventanas de 16K-32K. Adecuado para laboratorios o equipos que ya dispongan de varios Macs de gama alta.
- Procesamiento de imagenes con el sidecar de vision: integrable en flujos donde se requiera describir, analizar o extraer informacion de imagenes junto a texto, aprovechando el sidecar de 0.9 GiB.
- Investigacion y evaluacion de modelos a gran escala: el repositorio permite reproducir mediciones de throughput y latencia en hardware Apple, util para comparar estrategias de cuantizacion (Q2 frente a MXFP4) y de decodificacion especulativa (DFly2 frente a DwarfStar).
- Prototipado de pipelines con contexto largo: las ventanas de 16K y 32K documentadas permiten probar tareas de resumen, extraccion o analisis de documentos extensos en local.
- Pruebas de streaming de pesos desde SSD: el esquema Engram hace posible experimentar con modelos que exceden la memoria disponible en un Mac de 128 GB, evaluando el compromiso entre latencia y throughput.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a mediciones de inferencia (no a benchmarks de calidad como MMLU o HumanEval), realizadas en Jucee v0.1.0 con DFly2 y DwarfStar, cache KV en frio, 128 tokens de salida y Thunderbolt 5 RDMA verificado.

| Configuracion | Jucee v0.1.0 | Comparacion |
|---|---|---|
| Q2, 1x Mac Studio, prompt 20.319 tokens | 70,2 tok/s dec; 2.193 PF (1,6x PF, 1,2x dec) | DwarfStar (mismo GGUF): 57,4 tok/s dec; 1.406 PF |
| Q2, 1x Mac Studio, 4K / 16K / 32K | 68,8 / 70,8 / 71,5 tok/s dec; 1.860 / 2.339 / 2.769 PF | 152 GiB residentes (Engram en streaming desde disco) |
| MXFP4 (278 GiB), TB5 Tensor, 16K / 32K | 64,8 / 50,9 tok/s dec; 2.209 / 2.446 PF | Reparto asimetrico TB5 RDMA entre Studio y MBP de 128 GB |

Hardware de medida: Mac Studio (M5 Ultra, 256 GB) y MacBook Pro (M5 Max, 128 GB). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 152 GiB residentes para la variante Q2 (con Engram en streaming desde SSD) y 278 GiB para MXFP4. El sidecar de vision requiere 0,9 GiB y el drafter DSpark Q8_0 otros 7,4 GiB.
- GPU recomendadas: Apple Silicon de gama alta. Las mediciones se realizaron en Mac Studio con M5 Ultra (256 GB) y MacBook Pro con M5 Max (128 GB).
- Cabe en GPU de consumo: no en el sentido habitual; requiere Macs con 128-256 GB de memoria unificada. La variante Q2 puede ejecutarse en un Mac de 192/256 GB, o en uno de 128 GB con streaming desde SSD, o en dos Macs.
- La variante MXFP4 requiere dos Macs en conjunto (o un Mac de 512 GB).
- Opciones de despliegue: aplicacion Jucee (macOS, Apache 2.0) con motor DFly2; el formato GGUF es compatible con otros runners GGUF, aunque la model card solo documenta y verifica Jucee.
- Latencia y throughput: 68,8-71,5 tok/s (Q2, un Mac Studio) y 50,9-64,8 tok/s (MXFP4, dos Macs) para 128 tokens de salida, segun las mediciones citadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-GGUF (jucee) | 485.268.480 (dato del repo) | no disponible (hasta 32K medido) | 70,2 tok/s dec (Q2, M5 Ultra) | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1017-GGUF (unsloth) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| deepseek-v4.1-flash-gguf (antirez) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| DwarfStar (mismo GGUF) | no disponible | no disponible | 57,4 tok/s dec; 1.406 PF | no disponible | Referenciado en la model card |

No se dispone de datos suficientes para comparar calidad, arquitectura o contexto con alternativas de la misma categoria. Las comparaciones disponibles se limitan a throughput de inferencia en el mismo hardware.

## Limitaciones y advertencias

- Discrepancia en el recuento de parametros: el dato de safetensors (485.268.480) es incompatible con un repositorio de 876,3 GB y con pesos residentes de 152-278 GiB; debe tratarse con cautela y verificarse antes de cualquier uso en produccion.
- Requisitos de hardware extremos: no es ejecutable en GPUs de consumo convencionales ni en Macs con menos de 128 GB de memoria unificada; el streaming desde SSD introduce latencia adicional.
- Dependencia de la aplicacion Jucee: las mediciones y el flujo de descarga, verificacion y union de shards estan documentados exclusivamente para Jucee; otros runners GGUF pueden no soportar el esquema Engram ni la union automatica de los nueve shards MXFP4.
- Idiomas no declarados: no se especifican los idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- Riesgo de alucinacion: no documentado en la model card; aplicable el riesgo habitual de los modelos generativos, sin datos especificos.
- Sesgos: no documentados.
- Licencia MIT: permite uso comercial, pero la atribucion corresponde al modelo base de DeepSeek; el sidecar de vision y el drafter DSpark tienen procedencias distintas (antirez y unsloth) que conviene verificar.
- Contexto maximo no confirmado: los benchmarks miden hasta 32K, pero la longitud de contexto oficial no se declara.
- La model card no documenta capacidades de tool calling, agentes ni modo thinking, por lo que no deben asumirse en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jucee/DeepSeek-V4.1-Flash-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Drafter DFly2: https://huggingface.co/jucee/DeepSeek-V4.1-Flash-DFly2
- Origen del drafter DFly2: https://huggingface.co/AngelSlim/DS-V4.1-Flash-DFly2-B6
- GGUF original (antirez): https://huggingface.co/antirez/deepseek-v4.1-flash-gguf
- GGUF del drafter DSpark (unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Aplicacion Jucee: https://jucee.ai
- Releases de Jucee (DMG): https://github.com/bitnautlabs/jucee/releases/latest
- Codigo fuente de Jucee: https://github.com/bitnautlabs/jucee
