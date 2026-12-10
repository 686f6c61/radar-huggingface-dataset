# mmmnnn2026/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB es una cuantizacion extrema del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. La publica el usuario mmmnnn2026 (el runtime y el linaje de cuantizaciones pertenecen a shinmegamiboson) mediante la tecnica LookAtMyQuant, que combina un checkpoint dividido en pesos calientes residentes en RAM y expertos frios almacenados en flash y leidos bajo demanda con `os.pread`. El objetivo es ejecutar un MoE de 35B dentro de un presupuesto de 8 GB de memoria, propio de un movil o un portatil de gama media.

El checkpoint ocupa 18,5 GB en disco, pero solo requiere 3,5 GB de RAM en pico (2,90 GB de pesos calientes y routers conmutables, 0,256 GB de cache LRU de expertos frios y unos 0,45 GB de cache KV y sobrecarga del runtime). Los 15,62 GB restantes viven en flash como ficheros `layer_XX_cold.bin` alineados a 4.096 bytes y se transmiten por streaming. Incluye dos modos de router conmutables (`stock` y `fast`) y una tabla n-gram/embedding de 100 millones de tokens.

Es relevante porque demuestra que un modelo MoE grande puede servirse en hardware de consumo con una penalizacion de precision medible y acotada: el modo `stock` conserva el 85,17% de precision combinada del modelo destilado de 11,4 GB, mientras que el modo `fast` reduce el trafico de flash por token un 2,4x a cambio de bajar al 74,90%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), base Qwen4-35B-A3B, con capas densas destiladas, expertos enrutados y tabla n-gram/embedding de capa 1 |
| Parametros totales | 35.000 millones (modelo base) |
| Parametros activos | 3.000 millones por token (modelo base) |
| Longitud de contexto | no disponible (se miden divergencias en el rango 0-16K y pruebas multi-hop de 8K-32K) |
| Tipos de cuantizacion | Destilacion a 2 bits del checkpoint de 11,4 GB, precision de cola de 2-3 bits en expertos frios, adaptadores densos de rango 16 en 16 bits, drafter especulativo de 4 bits (51,9 MB) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (`layer_XX_packed.safetensors`, `head_packed.safetensors`, `embed_packed.safetensors`, `steering.safetensors`, `luts.safetensors`) y binario alineado (`layer_XX_cold.bin`, `ple_ngram.bin`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parametros totales y 3B activos. Esta ficha no dispone de informacion sobre el dataset de preentrenamiento, el numero de tokens, ni si hubo RLHF o DPO; esos datos corresponden a la model card del modelo base, no incluida aqui. Lo que si documenta esta cuantizacion es el proceso de compresion: se parte del checkpoint destilado a 2 bits de 11,4 GB y se reempaqueta en un formato dividido (`qwen4-packed-1-split`) que separa pesos calientes (capas densas, cabeza de salida, embeddings y los expertos enrutados mas solicitados) de expertos frios.

La innovacion central es el streaming de expertos frios desde flash con lecturas alineadas de 4.096 bytes mediante `os.pread`, apoyado en una cache LRU de 256 MB y en una tabla n-gram de capa 1 de cero RAM con lecturas paralelas de 16 vias. La tabla n-gram/embedding se amplia a 100 millones de tokens (7,07 GB) y la precision de cola de 2-3 bits recupera 6,4 puntos porcentuales de recall factual en PopQA y SimpleQA sin coste adicional de RAM. Se incluyen dos conjuntos de routers en `steering.safetensors`: `stock` (141,0 MB de lectura de flash por token) y `fast` (59,3 MB por token). El runtime LookAtMyQuant soporta Apple Silicon (MLX) y NVIDIA CUDA, y admite un drafter especulativo de 4 bits que verifica 1,87 tokens por paso.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento matematico: resuelve problemas de competicion (71,67% en el conjunto de 60 problemas con router `stock`) y MATH-500 nivel 5 (97,01%).
- Razonamiento cientifico de nivel graduado (68,75% en el conjunto de 64 items).
- Razonamiento multi-hop sobre contextos largos de 8K a 32K tokens (100% en el conjunto de 72 items con router `stock`).
- Recuperacion factual: la tabla n-gram de 100 millones de tokens mejora el recall en PopQA y SimpleQA.
- Modo de pensamiento (thinking) expuesto en la API de streaming (`thinking=True`).
- Decodificacion especulativa opcional con drafter de 4 bits en Apple Silicon.
- Conmutacion instantanea entre modos de router para equilibrar precision y trafico de E/S.
- No se documenta soporte de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de razonamiento matematico en movil: con 3,5 GB de RAM en pico y el router `stock`, el modelo resuelve problemas de algebra y calculo paso a paso dentro de un telefono de 8 GB, usando el modo thinking para mostrar el desarrollo.
- Tutor de ciencias en portatil de gama media: los 68,75% de acierto en ciencia graduada permiten desplegar un tutor que explica conceptos de fisica y quimica sin conexion a un servidor, leyendo los expertos frios desde el SSD.
- Analisis de documentos largos: la ventana de contexto permite procesar informes de hasta 32K tokens con razonamiento multi-hop, util para resumir contratos o articulos tecnicos en un portatil con 8 GB de RAM.
- Verificacion factual ligera: la tabla n-gram de 100 millones de tokens y la recuperacion de +6,4 puntos en PopQA/SimpleQA lo hacen adecuado para tareas de control de hechos en entornos con recursos limitados.
- Prototipado e investigacion en cuantizacion: sirve como banco de pruebas para estudiar el compromiso entre precision y trafico de flash, comparando los modos `stock` y `fast` sobre el mismo checkpoint.
- Despliegue en el borde (edge) con CUDA: en una GPU H100 alcanza 157-163 tokens/s en decodificacion de un solo flujo, lo que permite servir el modelo en un nodo con poca RAM pero con almacenamiento NVMe rapido.
- Evaluacion de decodificacion especulativa: combinado con el drafter de 4 bits, sube de 60,4 a 61,5 tokens/s en M5 Max con router `stock` y de 64,3 a 74,8 con `fast`, util para medir el impacto de la verificacion especulativa en hardware Apple.

## Benchmarks y rendimiento

Resultados publicados en la model card para los dos modos de router (263 items combinados):

| Prueba | Router `stock` | Router `fast` |
|---|---:|---:|
| Matematicas de competicion (60) | 71,67% | 55,00% |
| MATH-500 nivel 5 (67) | 97,01% | 95,52% |
| Ciencia graduada (64) | 68,75% | 46,88% |
| Multi-hop 8K-32K (72) | 100,00% | 97,22% |
| Precision combinada (263) | 85,17% | 74,90% |
| Divergencia next-token 0-16K (nats/token) | 0,0922 | 0,1284 |
| Lectura de flash por token | 141,0 MB | 59,3 MB |

Velocidad de decodificacion de un solo flujo (suma de kernels GPU y lecturas NVMe/PCIe solapadas, `bs=1`):

| Modo | H100 (tokens/s) | Apple M5 Max (tokens/s) | M5 Max + drafter 4 bits (tokens/s) |
|---|---:|---:|---:|
| `stock` | 157,0 | 60,4 | 61,5 |
| `fast` | 163,0 | 64,3 | 74,8 |

Comparativa dentro de la propia familia LookAtMyQuant (263 items):

| Version | RAM | Almacenamiento | Precision combinada | Divergencia (nats/token) |
|---|---:|---:|---:|---:|
| 19,1 GB | 19,1 GB | 26,13 GB | 90,11% | 0,0206 |
| 14,7 GB | 14,7 GB | 21,69 GB | 88,59% | 0,0495 |
| 11,4 GB | 11,4 GB | 18,45 GB | 85,17% | 0,0922 |
| Split 5,3-13,5 GB | 5,3 GB pico | 17,07 GB frio | 84,41% / 88,59% | 0,0813 / 0,0495 |
| Split 3,5-10,6 GB (esta ficha) | 3,5 GB pico | 15,62 GB frio | 85,17% / 74,90% | 0,0922 / 0,1284 |

## Requisitos de hardware

- RAM en pico: 3,5 GB (2,90 GB de pesos calientes, 0,256 GB de cache LRU de expertos frios y unos 0,45 GB de cache KV y sobrecarga).
- Almacenamiento: 18,5 GB en disco, de los cuales 15,62 GB son flash frio; se recomienda NVMe por el streaming de 59,3-141,0 MB por token.
- GPU soportadas: NVIDIA CUDA (medido en H100) y Apple Silicon con MLX (medido en M5 Max, extrapolado desde los splits de 5,3 GB y 11,4 GB).
- Cabe en consumer GPU y en moviles de 8 GB de RAM; el objetivo declarado es un smartphone o portatil de 8 GB.
- Despliegue: runtime propio LookAtMyQuant (`lamq generate`), con API Python `runtime_mlx.Runtime` para Apple Silicon; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 157-163 tokens/s en H100 y 60,4-74,8 tokens/s en M5 Max segun modo de router y uso de drafter; son medidas de decodificacion de un solo flujo, no throughput de servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (split 3,5-10,6 GB) | 35B totales / 3B activos | no disponible | 85,17% (`stock`) / 74,90% (`fast`) en 263 items | no disponible | Hugging Face, runtime LookAtMyQuant |
| Qwen4-35B-A3B LookAtMyQuant 11,4 GB | 35B totales / 3B activos | no disponible | 85,17% en 263 items | no disponible | Hugging Face |
| Qwen4-35B-A3B LookAtMyQuant 19,1 GB | 35B totales / 3B activos | no disponible | 90,11% en 263 items | no disponible | Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | referencia de la destilacion | no disponible | Hugging Face (Qwen) |

No se dispone de datos de benchmarks de modelos de otros autores para una comparacion cruzada; las cifras anteriores corresponden a la propia familia de cuantizaciones.

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan otros idiomas.
- La precision cae respecto al modelo base: 85,17% con router `stock` y 74,90% con `fast` en el conjunto combinado de 263 items, con divergencia de 0,0922 y 0,1284 nats/token respectivamente.
- El modo `fast` degrada especialmente ciencia graduada (46,88% frente a 68,75%) y matematicas de competicion (55,00% frente a 71,67%); no es adecuado para tareas que exijan maxima precision.
- Riesgo de alucinacion factual: la propia model card mide recall en PopQA y SimpleQA y aplica una recuperacion de solo +6,4 puntos, lo que indica que la cuantizacion agresiva afecta al conocimiento factual.
- Dependencia fuerte de la E/S: el rendimiento depende del almacenamiento NVMe y del ancho de banda de lectura; con almacenamiento lento la latencia se degrada.
- Requiere un runtime especifico (LookAtMyQuant); no es compatible con ecosistemas estandar como llama.cpp, Ollama o vLLM.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que verificar la licencia del modelo base Qwen4-35B-A3B antes de desplegarlo en produccion.
- El repositorio no registra descargas ni likes y fue creado y actualizado el mismo dia (2026-12-10), por lo que no hay validacion independiente de las cifras.
- Las velocidades en Apple M5 Max son interpoladas, no medidas directamente sobre este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmmnnn2026/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint destilado de 11,4 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.4GB
- Version de 19,1 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-19.1GB
- Version de 14,7 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB
- Split de 5,3-13,5 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB
- Drafter especulativo de 4 bits: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-drafter
- Runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
