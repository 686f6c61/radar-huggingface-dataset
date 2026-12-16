# Harsha001/Groot-19B-A3B-261023-ROCmFPX

## Resumen

Groot-19B-A3B-261023-ROCmFPX es una cuantizacion en formato GGUF del modelo Groot-19B-A3B-261023 de GrootTeam, publicada por el usuario Harsha001. El modelo base es un transformer de mezcla de expertos (MoE) con 19.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (128 expertos, 8 activos por token), derivado de Qwen3.6-35B-A3B. Se trata de un modelo multimodal de tipo image-text-to-text con modo de razonamiento, soporte de herramientas y una ventana de contexto de 256K tokens.

La relevancia de esta publicacion radica en que ofrece pesos cuantizados en los formatos ROCmFPX y ROCmFP4, disenados para GPUs AMD (Vulkan y HIP/ROCm) mediante un fork de llama.cpp, con recetas especificas para hardware Strix Halo. El repositorio incluye cuatro variantes de pesos (8 bits, 6 bits y dos de 4 bits) mas dos encoders de vision en F16 y Q8_0, con medidas de divergencia KL frente al modelo BF16 y pruebas de matemeticas sobre GSM8K.

Es importante senalar que estos archivos no han sido probados en hardware AMD y requieren una version especifica del fork ROCmFPX (commit `642acd395` del 29 de octubre de 2026 o posterior); llama.cpp estandar, LM Studio, Ollama y otras compilaciones de ROCmFPX pueden no cargarlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), 128 expertos, 8 activos por token; derivada de Qwen3.6-35B-A3B |
| Parametros totales | 18.985.738.950 (aproximadamente 19B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | ROCmFPX Q8_0, Q6_K (pesos Q6_0_ROCMFPX), ROCmFP4 Q4_0 STRIX_O8, ROCmFP4 Q4_0 FAST; encoder de vision en F16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp fork ROCmFPX) |
| Tamano del repositorio | 57.5 GB |
| Pipeline | image-text-to-text |
| Libreria | gguf |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 128 expertos y 8 activos por token, lo que da un total de aproximadamente 19B parametros con unos 3B activos por token. Segun la model card, parte de Qwen3.6-35B-A3B, lee imagenes, usa herramientas y razona antes de responder por defecto, con una ventana de contexto de 256K tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta publicacion no reside en el modelo base sino en la cuantizacion: los cuatro archivos ROCmFPX emplean escalas por tensor, de modo que cada matriz de pesos se multiplica por una potencia de dos antes de cuantizar y la inversa se almacena como `<name>.scale`, que el fork vuelve a multiplicar tras el producto de matrices. Esto evita que los pesos pequenos queden atrapados en la escala de bloque minima de ROCmFPX. El embedding de tokens usa un tipo estandar de llama.cpp (Q8_0 en los archivos de 8 bits y STRIX_O8, Q6_K en el de 6 bits, y ROCmFP4 en el archivo FAST por velocidad).

## Capacidades

- Generacion de texto y razonamiento: el modelo piensa antes de responder por defecto, con modo de pensamiento desactivable (`enable_thinking: false`).
- Vision: procesa entradas de imagen y texto (pipeline image-text-to-text) mediante un encoder de vision separado (mmproj en F16 o Q8_0).
- Codigo y matematicas: la model card reporta resultados en GSM8K (hasta 99/100 en la variante FAST con pensamiento desactivado).
- Soporte de herramientas (tool calling / function calling): mencionado en la model card ("uses tools").
- Capacidades multilingues: no disponible (los idiomas no estan listados en el repositorio).
- Modo conversacional: etiqueta `conversational` en los tags del Hub.
- Razonamiento multi-paso: etiqueta `reasoning` en los tags.

## Casos de uso

- Razonamiento matematico en produccion: el modelo resuelve problemas de aritmetica de varios pasos (98/100 en GSM8K con BF16 y pensamiento desactivado) y puede integrarse en pipelines de tutoria o verificacion de calculos donde se requiera una ventana de contexto amplia.
- Analisis de documentos con imagenes: al combinar el encoder de vision (mmproj) con los 256K tokens de contexto, puede procesar paginas escaneadas, capturas de pantalla o tablas junto con texto largo, por ejemplo para extraccion de datos de informes o facturas.
- Asistentes conversacionales con herramientas: el soporte de tool calling permite construir agentes que consulten APIs o bases de datos y razonen sobre los resultados antes de responder.
- Despliegue en hardware AMD de gama alta: las variantes ROCmFPX estan pensadas para GPUs AMD con Vulkan o HIP/ROCm, incluido Strix Halo; la variante Q4_0_ROCMFP4_STRIX_O8 (10.4 GB) es la receta especifica para ese hardware.
- Generacion de codigo asistida: el modelo base deriva de Qwen3.6-35B-A3B, una familia con buen rendimiento en codigo, y el soporte de herramientas facilita su integracion en editores o pipelines de CI/CD.
- Investigacion sobre cuantizacion de bajo bit en MoE: la publicacion incluye metricas de divergencia KL, coincidencia de token principal, perplejidad y GSM8K por variante, lo que la convierte en un caso de estudio para evaluar el impacto de ROCmFP4 frente a Q4_K_M estandar.
- Prototipado en equipos con poca memoria: la variante FAST (10.1 GB) permite cargar el modelo en GPUs de consumo o en CPU con memoria limitada, a costa de una mayor divergencia respecto a BF16 (KL 0.0663 frente a 0.0319 de Q4_K_M estandar).

## Benchmarks y rendimiento

La model card proporciona metricas de cuantizacion (divergencia KL frente a BF16, coincidencia de token principal y perplejidad sobre wikitext-2, 40 fragmentos de 512 tokens) y resultados en GSM8K:

| Archivo | Tamano | KL a BF16 | Mismo token principal | PPL | GSM8K (de 100) |
|---|---:|---:|---:|---:|---:|
| BF16 (referencia) | no disponible | 0 | 100% | 11.60 | 98 |
| Q8_0_ROCMFPX | 19.6 GB | 0.0100 | 95.0% | 11.64 | 96 |
| Q6_K_ROCMFPX | 15.7 GB | 0.0127 | 94.4% | 11.64 | 36 de 37 (prueba interrumpida) |
| Q4_0_ROCMFP4_STRIX_O8 | 10.4 GB | 0.0623 | 86.6% | 12.05 | 98 |
| Q4_0_ROCMFP4_FAST | 10.1 GB | 0.0663 | 86.1% | 12.10 | 99 |
| Q8_0 estandar | 20.2 GB | 0.0075 | 96.1% | 11.60 | no disponible |
| Q6_K estandar | 15.6 GB | 0.0141 | 94.0% | 11.63 | no disponible |
| Q4_K_M estandar | 11.7 GB | 0.0319 | 90.8% | 11.76 | 97 |

En GSM8K con 200 preguntas, BF16 obtuvo 192 aciertos, Q4_K_M estandar 191 y el archivo de 8 bits 190. La model card senala que con 100 preguntas una diferencia de uno o dos es ruido. Las pruebas de GSM8K se hicieron con pensamiento desactivado, decodificacion greedy y un maximo de 1024 tokens por respuesta.

Velocidad medida con `llama-bench` en CPU ARM (DGX Spark, 20 hilos, prompt de 512 tokens, 128 tokens generados):

| Archivo | Prompt (tok/s) | Generacion (tok/s) |
|---|---:|---:|
| Q4_K_M estandar | 108.9 | 24.7 |
| Q8_0_ROCMFPX | 99.1 | 19.3 |
| Q6_K_ROCMFPX | 2.9 | 0.8 |
| Q4_0_ROCMFP4_STRIX_O8 | 22.9 | 2.3 |
| Q4_0_ROCMFP4_FAST | 22.3 | 2.2 |

No hay datos de velocidad en GPU AMD.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 10.1 GB (Q4_0_ROCMFP4_FAST) y 19.6 GB (Q8_0_ROCMFPX) para los pesos de texto, mas 0.6 GB (mmproj Q8_0) o 0.9 GB (mmproj F16) si se usa vision, mas la memoria de contexto KV para 256K tokens.
- GPU recomendadas: no hay datos especificos; la model card indica que los formatos estan disenados para GPUs AMD (Vulkan y HIP/ROCm), con receta especifica para Strix Halo.
- Cabe en GPU de consumo: las variantes de 4 bits (10.1-10.4 GB) y la de 6 bits (15.7 GB) podrian caber en GPUs de consumo con 12-16 GB de VRAM, aunque no hay pruebas publicadas en esas tarjetas.
- Opciones de despliegue: fork ROCmFPX de HarshaVardhan3002 (compilacion del 29 de octubre de 2026 o posterior, commit `642acd395`). llama.cpp estandar, LM Studio, Ollama y otras compilaciones de ROCmFPX pueden no cargar estos archivos.
- Latencia y throughput: solo medidos en CPU ARM; el archivo de 6 bits es muy lento en CPU (0.8 tok/s de generacion) y la model card recomienda usar el de 8 bits o un archivo estandar si se ejecuta en CPU. No hay datos en GPU AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Groot-19B-A3B-261023-ROCmFPX (este) | 19B totales, ~3B activos | 256K | Apache 2.0 | Hugging Face (GGUF ROCmFPX) | Cuantizacion para AMD, sin probar en GPU AMD |
| Groot-19B-A3B-261023 (oficial) | 19B totales, ~3B activos | 256K | Apache 2.0 | Hugging Face (BF16 y GGUF Q4_K_M) | Modelo base; su Q4_K_M tiene mejor KL que las variantes ROCmFP4 |
| Qwen3.6-35B-A3B | 35B totales (MoE) | no disponible | no disponible | Hugging Face | Ancestro del que deriva Groot; mayor numero de parametros |
| Q4_K_M estandar de Groot | 19B totales, ~3B activos | 256K | Apache 2.0 | GrootTeam/Groot-19B-A3B-261023-GGUF | 11.7 GB, KL 0.0319, recomendado si prima la calidad sobre la velocidad en AMD |

## Limitaciones y advertencias

- Los archivos no han sido probados en hardware AMD; todas las medidas de velocidad son en CPU ARM y no son representativas del rendimiento en GPU.
- Requieren una compilacion especifica del fork ROCmFPX (commit `642acd395` o posterior); llama.cpp estandar, LM Studio, Ollama y otras compilaciones pueden no cargarlos.
- En 4 bits, las variantes ROCmFP4 tienen peor divergencia KL (0.0623-0.0663) que un Q4_K_M estandar (0.0319) con solo 1.3-1.6 GB mas; la model card recomienda el Q4_K_M estandar si la calidad importa mas que la velocidad.
- En CPU, el archivo de 6 bits es extremadamente lento (0.8 tok/s de generacion); usar el de 8 bits o un archivo estandar en ese caso.
- No es una publicacion oficial de GrootTeam; el credito del modelo corresponde a GrootTeam.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion en la documentacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las herramientas del fork ROCmFPX deben verificarse por separado.
- El contexto de 256K requiere memoria KV adicional considerable, no cuantificada en los tamanos de archivo indicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Groot-19B-A3B-261023-ROCmFPX
- Modelo base: https://huggingface.co/GrootTeam/Groot-19B-A3B-261023
- GGUF oficial de GrootTeam: https://huggingface.co/GrootTeam/Groot-19B-A3B-261023-GGUF
- Fork ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- Repositorio ROCmFPX (referencia de formatos): https://github.com/charlie12345/ROCmFPX
- Publicacion relacionada del autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
