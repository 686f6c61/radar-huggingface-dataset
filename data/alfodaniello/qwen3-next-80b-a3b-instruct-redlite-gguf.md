# alfodaniello/Qwen3-Next-80B-A3B-Instruct-RedLite-GGUF

## Resumen
Esta ficha describe una coleccion de cuantizaciones GGUF de baja precision (clase 2 bits y 3 bits) del modelo Qwen3-Next-80B-A3B-Instruct, publicadas por el usuario alfodaniello bajo el esquema denominado Red Lite. El modelo base es un transformer MoE de Qwen con 79.674.391.296 parametros totales y 3.000 millones activos (de ahi el sufijo A3B), disenado para generacion de texto conversacional. La aportacion de esta publicacion no es el modelo en si, sino una asignacion no uniforme de bits por tensor: en lugar de aplicar una regla fija, coloca mayor precision en las capas cuyos expertos reciben mas energia en la matriz de importancia (imatrix) y en los tensores densos que se leen en cada token.

El resultado son ficheros de 19,30-19,32 GB (F2 y E3) y 33,54 GB (G2) que, segun las mediciones del autor, igualan el tamano del IQ2_XXS de Bartowski pero con mejor perplejidad (15,379 frente a 16,370 en F2, una reduccion del 6,1 %). Estan pensados para Red Lite, un runtime nativo de Metal para Apple Silicon, aunque son GGUF estandar y cargan tambien en llama.cpp. La relevancia actual reside en que permiten ejecutar un MoE de 80B en Macs de 24 GB y 48 GB de memoria unificada con calidad medible y verificable mediante pruebas emparejadas por fragmento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3-Next), con capas DeltaNet y de atencion, expertos enrutados y expertos compartidos |
| Parametros totales | 79.674.391.296 (segun metadatos del Hub) |
| Parametros activos | 3.000 millones (sufijo A3B del modelo base) |
| Longitud de contexto | no disponible (el autor menciona pruebas con prompts de 25K tokens) |
| Tipos de cuantizacion | GGUF mixta: IQ2_XS, IQ1_M, IQ2_XXS, IQ3_S, IQ3_XXS, Q2_K, Q4_K, Q5_K, Q6_K, Q8_0 segun tensor y fichero |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no incluido en este repo) |

Ficheros publicados:

| Fichero | Tamano | Perplejidad | SHA-256 |
|---|---:|---:|---|
| Qwen3-Next-80B-A3B-Instruct-RedLite-F2.gguf (recomendado) | 19,32 GB | 15,379 | d22dbbc4e96ede01a028789d281992b758b817742d2842b82f2e3ce5a9a948c5 |
| Qwen3-Next-80B-A3B-Instruct-RedLite-E3.gguf | 19,30 GB | 16,216 | b62067d6f28c52c07f8fca55196e8a63916264e40c6641f6a8d2e710768d291c |
| Qwen3-Next-80B-A3B-Instruct-RedLite-G2.gguf (Macs de 48 GB) | 33,54 GB | 14,199 | f0b05ae3cd98946fb35d0d5412253920cf3da14664159c026fa9f4deed321c1f |

## Arquitectura y entrenamiento
El modelo base Qwen3-Next-80B-A3B-Instruct es un transformer de mezcla de expertos con 80B parametros totales y 3B activos por token, que combina capas DeltaNet con capas de atencion clasica, expertos enrutados (512 expertos, de los que cada token lee 10 por capa segun la model card) y expertos compartidos. La model card de esta publicacion no detalla el corpus de entrenamiento, el numero de tokens ni si hubo RLHF o DPO; esos datos corresponden a la documentacion del modelo base, no disponible aqui.

La innovacion tecnica de esta publicacion es el metodo de cuantizacion. Partiendo de la version Q8_0 de Bartowski y de su imatrix.gguf, el autor redistribuye la precision: en E3 las 11 capas de expertos en IQ2_XS se desplazan a las capas 37-47, que son las que reciben mayor energia de entrada en la matriz de importancia (la energia de entrada de la proyeccion down crece de 1,3 en la capa 0 a 565 en la capa 47). En F2, ademas, los tensores densos que estaban en IQ2_XXS pasan a Q4_K (solo unos 290 MiB, pero se leen en cada token), compensando el mayor tamano con IQ2_XS en las capas 40-47. G2 aplica IQ3_S (3,44 bits) a ffn_down en todas las capas y a ffn_gate/ffn_up en las capas 24-47, manteniendo IQ3_XXS en el resto. El autor tambien probo variantes descartadas: densos en IQ3_XXS con IQ2_XS en 38-47 (15,419, indistinguible de F2), IQ2_XS en 0-2 y 40-47 (16,326) y IQ2_XS en todas las down projections (3 % mayor, 16,423).

## Capacidades
- Generacion de texto conversacional en modo instruct, con plantilla de chat del modelo base.
- Razonamiento multi-paso y seguimiento de instrucciones, heredado de Qwen3-Next Instruct.
- Generacion de codigo: el autor publica mediciones especificas de perplejidad sobre codigo (90 fragmentos) para G2.
- Soporte de decodificacion especulativa mediante MTP (multi-token prediction) en Red Lite, con ganancias de velocidad medidas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.
- Etiquetas think: la model card de esta publicacion no las menciona.

## Casos de uso
- Ejecucion local de un MoE de 80B en Macs de 24 GB: el fichero F2 (19,32 GB) permite cargar el modelo completo en Apple Silicon de 24 GiB con todos los expertos residentes, algo inviable con cuantizaciones de mayor tamano.
- Macs de 48 GB con mayor margen de contexto: G2 (33,54 GB) deja espacio para el sistema y para prompts largos, con perplejidad inferior (14,199 en texto, 1,948 en codigo).
- Asistentes conversacionales en local sin conexion: el modelo base es instruct y conversacional, y el runtime Red Lite ofrece `redlite chat` como interfaz directa.
- Generacion de codigo asistida en estacion de trabajo: G2 reduce la perplejidad en codigo un 1,4 % frente a IQ3_XXS de Bartowski (t = -5,5), lo que lo hace adecuado para autocompletado y explicacion de codigo en local.
- Integracion en pipelines existentes con llama.cpp: al ser GGUF estandar, los ficheros cargan en llama.cpp ademas de en Red Lite, lo que permite reutilizar infraestructura de inferencia ya desplegada.
- Experimentacion con decodificacion especulativa MTP: en un M4 Pro de 24 GiB, F2 con MTP iguala o supera a E3 (54,8 / 58,2 / 48,9 frente a 50,8 / 58,0 / 47,0 tok/s en tres prompts), util para estudiar tecnicas de aceleracion.
- Evaluacion de metodos de cuantizacion no uniforme: la publicacion incluye perplejidad, pruebas t emparejadas por fragmento y comparaciones con el esquema de Bartowski, lo que sirve como caso de estudio reproducible.

## Benchmarks y rendimiento
El autor no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Publica perplejidad y comparaciones emparejadas:

| Metrica | Esquema Bartowski reproducido | E3 | F2 |
|---|---:|---:|---:|
| Tamano | 19,30 GB | 19,30 GB | 19,32 GB |
| Perplejidad (111 fragmentos, contexto 512) | 16,370 | 16,216 | 15,379 (-6,1 %) |
| Prueba t emparejada por fragmento | - | t = -3,91 vs Bartowski (mejor en 72/111) | t = -14,9 vs E3 (mejor en 103/111) |
| Respuestas greedy identicas a la API de Qwen | 2 | 4 | 5 |
| Proporcion media de palabras coincidentes con la API desde el inicio | 12,6 % | 13,6 % | 15,2 % |

| Metrica | IQ3_XXS de Bartowski | G2 |
|---|---:|---:|
| Tamano | 31,73 GB | 33,54 GB |
| Perplejidad en texto (111 fragmentos) | 14,292 | 14,199 (-0,65 %, t = -3,5) |
| Perplejidad en codigo (90 fragmentos) | 1,975 | 1,948 (-1,4 %, t = -5,5) |
| Decodificacion con MTP en M4 Max (mediana de seis prompts) | 89,3 tok/s | 90,7 tok/s |

Rendimiento de decodificacion con Red Lite (todos los expertos residentes):
- F2 en M4 Max de 48 GiB: 94,3 a 108,4 tok/s al pasar de Red Lite 0.9.1 a 0.9.3.
- IQ2_XXS de Bartowski en M4 Max: 83,5 a 90,9 tok/s en el mismo cambio.
- IQ2_XXS de Bartowski en M4 Pro de 24 GiB: 46,3 a 53,3 tok/s con todos los expertos residentes y 33,9 a 37,6 tok/s con cache de expertos de 4 GiB (Red Lite 0.9.3).
- Decodificacion simple: F2 es un 3 % mas lento que E3 (M4 Max 82,8 frente a 85,2 tok/s; M4 Pro de 24 GiB 44,5 frente a 45,8 tok/s).

## Requisitos de hardware
- VRAM o memoria unificada: F2 y E3 ocupan 19,30-19,32 GB, por lo que requieren un Mac de 24 GiB o superior; G2 ocupa 33,54 GB y esta pensado para Macs de 48 GB.
- GPU recomendadas: Apple Silicon M4 Max (48 GiB) y M4 Pro (24 GiB) son los equipos medidos por el autor.
- GPU consumer NVIDIA: no hay datos en la informacion proporcionada; al ser GGUF, podria cargarse en llama.cpp con VRAM suficiente, pero no se documenta.
- Despliegue: Red Lite (`redlite download 24gb` para F2, `redlite download 48gb-g2` para G2) y llama.cpp. En Macs de 24 GiB, el autor indica ejecutar `redlite gpu-limit --boot` una vez con Red Lite 0.9.5.
- Throughput estimado: 108,4 tok/s en M4 Max con F2 (Red Lite 0.9.3, todos los expertos residentes); 90,7 tok/s con G2 y MTP en M4 Max; 54,8 / 58,2 / 48,9 tok/s con F2 y MTP en M4 Pro de 24 GiB.
- Limitacion de contexto largo: con prompts de 25K tokens, un Mac de 48 GB con otras aplicaciones abiertas hizo swap y la ingestion de prompt de G2 vario entre 401 y 676 tok/s, frente a 596-638 tok/s de IQ3_XXS; para prompts muy largos, IQ3_XXS es mas estable.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano de fichero | Perplejidad | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| RedLite F2 (esta publicacion) | 80B MoE, 3B activos | 19,32 GB | 15,379 (texto) | apache-2.0 | GGUF en Hugging Face |
| RedLite E3 (esta publicacion) | 80B MoE, 3B activos | 19,30 GB | 16,216 (texto) | apache-2.0 | GGUF en Hugging Face |
| RedLite G2 (esta publicacion) | 80B MoE, 3B activos | 33,54 GB | 14,199 (texto) / 1,948 (codigo) | apache-2.0 | GGUF en Hugging Face |
| IQ2_XXS de Bartowski (modelo base Qwen3-Next-80B-A3B-Instruct) | 80B MoE, 3B activos | 19,30 GB | 16,370 (texto) | apache-2.0 | GGUF de terceros |
| IQ3_XXS de Bartowski (modelo base Qwen3-Next-80B-A3B-Instruct) | 80B MoE, 3B activos | 31,73 GB | 14,292 (texto) / 1,975 (codigo) | apache-2.0 | GGUF de terceros |

No se dispone de datos de comparativas frente a modelos de otros tamanos o familias en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos: no disponibles en la informacion proporcionada; el modelo base Qwen3-Next puede heredar sesgos de su corpus de entrenamiento.
- Alucinacion: no hay evaluaciones de factualidad en la model card; las cuantizaciones de 2 bits pueden degradar la fidelidad de las respuestas (solo 5 de 235 respuestas greedy de F2 coinciden exactamente con la API de Qwen).
- Contexto e idioma: la longitud de contexto no se documenta y los idiomas soportados no estan disponibles. Con prompts de 25K tokens, G2 puede provocar swap en un Mac de 48 GB y su velocidad de ingestion es menos estable que IQ3_XXS.
- Licencia: apache-2.0, permisiva para uso comercial, aunque conviene verificar la licencia del modelo base Qwen3-Next-80B-A3B-Instruct.
- Dependencia de runtime: las mediciones de velocidad y las comprobaciones de paridad se hicieron con Red Lite (0.9.2-0.9.5) en Apple Silicon; en llama.cpp o en GPU NVIDIA el rendimiento no esta documentado.
- Robustez: F2 y E3 son cuantizaciones de clase 2 bits; el autor recomienda F2 sobre E3 y advierte de que las diferencias de argmax en contexto largo de G2 frente a llama.cpp son empates cercanos.
- Ficheros de 19 GB y 33 GB: el repo completo ocupa 72,2 GB, por lo que la descarga requiere espacio en disco y tiempo considerables.
- Reputacion del autor: la publicacion tiene 854 descargas y 1 like, y las metricas de calidad provienen del propio autor, no de una evaluacion independiente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/alfodaniello/Qwen3-Next-80B-A3B-Instruct-RedLite-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct
- Runtime Red Lite: https://github.com/alfofire2/red-lite
- Documento de metodo de mezcla de cuantizacion (dev54): https://github.com/alfofire2/red-lite/blob/main/docs/REDLITE_DEV54_QUANT_MIX.md
- Documento de precision de tensores densos (dev58): https://github.com/alfofire2/red-lite/blob/main/docs/REDLITE_DEV58_DENSE_PRECISION.md
- Documento de la variante G2 para 48 GB (dev64): https://github.com/alfofire2/red-lite/blob/main/docs/REDLITE_DEV64_48GB.md
- Documento de kernels de decodificacion (dev74): https://github.com/alfofire2/red-lite/blob/main/docs/REDLITE_DEV74_DECODE_KERNELS.md
