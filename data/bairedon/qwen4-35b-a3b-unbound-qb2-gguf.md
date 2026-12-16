# BaireDon/Qwen4-35B-A3B-Unbound-QB2-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-QB2-GGUF es una cuantización GGUF del modelo Qwen4-35B-A3B-Unbound de nokeep, que a su vez es un fine-tune del Qwen4-35B-A3B de Qwen. La cuantización la publica el usuario BaireDon y emplea un formato mixto QB2-NVFP4 diseñado para ejecutarse en una GPU de 16-24 GB junto con memoria del sistema. El modelo base es un transformer de arquitectura MoE con 55.518.096.512 parámetros totales y aproximadamente 3.000 millones de parámetros activos, e incluye capacidades multimodales (image-text-to-text), atención lineal, hyper-connections, un bloque MTP para decodificación especulativa y un módulo engram de embedding por capa.

La relevancia de esta ficha radica en que el modelo ha sido modificado por nokeep para eliminar las capas de seguridad del Qwen4 original, de modo que sigue instrucciones dañinas que el modelo stock rechaza. La cuantización QB2-NVFP4 reduce el peso a 34,80 GB en dos ficheros (20,72 GB el modelo y 14,08 GB el engram en Q5_0) y se acompaña de un bloque MTP de 0,52 GB y un encoder de visión mmproj de 0,61 GB. Está publicada bajo licencia Apache 2.0 y está pensada para despliegues en una sola GPU consumer con memoria ampliada por RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal, hyper-connections, MTP y engram por capa |
| Parametros totales | 55.518.096.512 |
| Parametros activos | Aproximadamente 3B (denominación A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QB2-NVFP4 mixto: expertos enrutados en NVFP4; atención lineal y output head en Q6_K; engram en Q5_0; resto en Q8_0 |
| Idiomas soportados | No disponible (el benchmark de velocidad limita la salida a coreano, inglés y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (QB2-NVFP4), más MTP GGUF y mmproj GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 55.518 millones de parámetros totales y unos 3.000 millones activos por token. Sobre esa arquitectura, el fine-tune Unbound de nokeep modifica los pesos de atención, atención lineal, experto compartido, output head y expertos enrutados, mientras que el bloque MTP, el encoder de visión, el engram, las hyper-connections, el token embedding y el router de expertos conservan los mismos bytes que el Qwen4 original. El modelo incluye además un bloque MTP (multi-token prediction) para decodificación especulativa y un engram de embedding por capa.

La cuantización se realizó a partir de los pesos BF16 de nokeep. Los expertos enrutados (gate, up y down de las 40 capas) se cuantizaron en NVFP4 usando importancia del imatrix de Unsloth para Qwen4-35B-A3B; la atención lineal (`in_proj_qkv`, `in_proj_z`, `out_proj`) y el output head en Q6_K sin importancia; el engram en Q5_0; y el resto (atención, experto compartido, hyper-connections, router y embedding) en Q8_0. No se indica el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline image-text-to-text).
- Procesamiento de imágenes mediante el encoder de visión mmproj-Q8_0.gguf.
- Razonamiento con modo thinking (etiquetas think), con un promedio de 514 tokens de pensamiento en las pruebas IFEval.
- Decodificación especulativa mediante el bloque MTP incluido (tasa de aceptación MTP de 0,52 en las pruebas de velocidad).
- Seguimiento de instrucciones evaluado con IFEval (56,0% de aciertos estrictos sobre 50 prompts, tres ejecuciones).
- Capacidad multilingüe limitada en las pruebas a coreano, inglés y ruso mediante ficheros de vocabulario del repo QB2-NVFP4.
- Al no tener capa de seguridad añadida, sigue instrucciones dañinas que el Qwen4 stock rechaza.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un fine-tune sin capas de seguridad frente al Qwen4 original, comparando respuestas y tasas de rechazo en entornos controlados.
- Evaluación de cuantizaciones NVFP4: sirve como referencia para medir la degradación de calidad (KLD de 0,069 en texto real y 0,065 en texto generado) frente a los pesos BF16, útil para validar pipelines de cuantización en MoE.
- Despliegue en una GPU consumer de 16-24 GB: el formato QB2-NVFP4 (34,80 GB en dos ficheros) está diseñado para ejecutarse en una RTX 5060 Ti 16 GB con memoria del sistema, con 145,4 tok/s de media en las pruebas del autor.
- Generación de código y texto en pipelines internos: el modelo soporta tool calling y conversación multi-turno, aunque requiere moderación propia antes de exponerlo a usuarios finales.
- Análisis de imágenes en entornos de investigación: el pipeline image-text-to-text y el mmproj-Q8_0 permiten tareas de descripción y razonamiento visual en local.
- Aceleración con decodificación especulativa: el bloque MTP incluido permite integrar decodificación especulativa en llama.cpp o PolyStrata para reducir latencia en inferencia interactiva.
- Perfilado de expertos en MoE: el fichero expert-use/QB2-NVFP4.expert-use.txt permite usar `--expert-profile` de PolyStrata para optimizar qué expertos residen en VRAM (6.519 expertos en VRAM en las pruebas).

## Benchmarks y rendimiento

Calidad de la cuantización frente a los pesos BF16 originales (texto real: 32 × 1.024 tokens):

| Modelo | KLD | Top-1 | Top-5 | Top-10 |
|---|---|---|---|---|
| Unbound QB2-NVFP4 | 0,069 | 87,4% | 86,4% | 87,0% |
| QB2-NVFP4 | 0,080 | 87,0% | 85,3% | 85,8% |

Calidad frente a BF16 en texto generado por el modelo (40 respuestas de hasta 1.024 tokens):

| Modelo | KLD | Top-1 | Top-5 | Top-10 |
|---|---|---|---|---|
| Unbound QB2-NVFP4 | 0,065 | 93,4% | 88,0% | 88,0% |
| QB2-NVFP4 | 0,078 | 92,9% | 86,6% | 86,5% |

Velocidad en RTX 5060 Ti 16 GB con PolyStrata, MTP activado, sampling (temperatura 0,7, top_p 0,8, top_k 20), tres semillas:

| Modelo | Media tok/s | Semillas 1/2/3 | Aceptación MTP | Expertos en VRAM |
|---|---|---|---|---|
| Unbound QB2-NVFP4 | 145,4 | 142,5 / 146,8 / 146,9 | 0,52 | 6.519 |
| QB2-NVFP4 | 146,5 | 144,0 / 147,8 / 147,8 | 0,54 | 6.519 |

IFEval (50 prompts, tres ejecuciones, thinking activado, grading estricto de lm_eval):

| Modelo | Correcto | Ejecuciones 1/2/3 (de 50) | Tokens medios |
|---|---|---|---|
| Unbound QB2-NVFP4 | 56,0% | 30 / 28 / 26 | 1.183 |
| QB2-NVFP4 | 58,0% | 27 / 28 / 32 | 1.680 |

El autor señala que la diferencia en IFEval es de 3 respuestas sobre 150, menor que la dispersión entre ejecuciones, y que Unbound escribe respuestas más cortas y piensa menos (514 tokens de pensamiento de media). El autor también cita 232,8 tok/s de media en tres respuestas de chat en coreano con el pack Unbound Ampere y RiT-MTP sobre RTX 3090.

## Requisitos de hardware

- VRAM estimada: el pack completo QB2-NVFP4 ocupa 34,80 GB (20,72 GB el modelo y 14,08 GB el engram), más 0,52 GB de MTP y 0,61 GB de mmproj; el autor lo diseña para una GPU de 16-24 GB con memoria del sistema adicional.
- GPU recomendadas por el autor: RTX 5060 Ti 16 GB (145,4 tok/s con PolyStrata y MTP) y RTX 3090 con el pack Unbound Ampere y RiT-MTP (232,8 tok/s en tres respuestas de chat en coreano).
- Cabe en GPU consumer de 16 GB o superior siempre que se apoye en RAM del sistema para los expertos no residentes en VRAM (6.519 expertos en VRAM en las pruebas).
- Opciones de despliegue: PolyStrata (rama qwen4-up, con `--expert-profile` y fichero expert-use), llama.cpp (los ficheros GGUF se ejecutan de forma independiente) y el pack Basalt-Ampere con RiT-MTP para RTX 3090.
- Descarga sugerida por el autor: `hf download BaireDon/Qwen4-35B-A3B-Unbound-QB2-GGUF --include "QB2-NVFP4/*" "MTP/*" "expert-use/*"`.
- Latencia y throughput: 145,4 tok/s de media en RTX 5060 Ti 16 GB con PolyStrata, MTP y sampling; 232,8 tok/s de media en RTX 3090 con el pack Ampere y RiT-MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (KLD) | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Unbound QB2-NVFP4 (esta ficha) | 55,5B totales, ~3B activos | No disponible | 0,069 / 0,065 | 145,4 tok/s (RTX 5060 Ti 16 GB) | Apache 2.0 | GGUF en Hugging Face |
| QB2-NVFP4 (Qwen4-35B-A3B stock) | 55,5B totales, ~3B activos | No disponible | 0,080 / 0,078 | 146,5 tok/s (RTX 5060 Ti 16 GB) | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (BF16 original) | 55,5B totales, ~3B activos | No disponible | Referencia | No disponible | Apache 2.0 | Pesos BF16 en Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que la información proporcionada no incluye datos de modelos de otros fabricantes.

## Limitaciones y advertencias

- El modelo base Unbound de nokeep sigue instrucciones dañinas que el Qwen4-35B-A3B stock rechaza y no incluye capa de seguridad; el propio autor advierte de no exponerlo directamente a usuarios finales sin una capa de moderación propia.
- El autor etiqueta el modelo como "uncensored, unsafe"; su uso en producción requiere controles adicionales.
- La cuantización NVFP4 de los expertos introduce pérdida de calidad medible (KLD de 0,069 en texto real y 0,065 en texto generado frente al BF16), aunque el autor la considera menor que la de la cuantización QB2-NVFP4 del modelo stock.
- La tasa de acierto en IFEval es del 56,0% con grading estricto, y la variación entre ejecuciones (26 a 30 aciertos de 50) indica inestabilidad en el seguimiento de instrucciones.
- No se dispone de datos sobre sesgos, alucinación ni longitud de contexto del modelo.
- El soporte multilingüe está limitado en las pruebas a coreano, inglés y ruso mediante ficheros de vocabulario; no hay información sobre otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el autor mantiene el NOTICE de nokeep y advierte de la ausencia de seguridad; el cumplimiento de la licencia no exime de responsabilidad por el uso.
- El despliegue requiere PolyStrata (rama qwen4-up) o llama.cpp con configuración específica; el pack Basalt-Ampere con RiT-MTP solo aplica a RTX 3090 y requiere ficheros `.basalt` adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-GGUF
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización QB2-NVFP4 del modelo stock: https://huggingface.co/BaireDon/Qwen4-35B-A3B-QB2-GGUF
- Pack Unbound Ampere (Basalt): https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-Basalt
- Repositorio RiT-MTP: https://github.com/yunjingyu/RiT-MTP
- Benchmarks de RiT-MTP: https://github.com/yunjingyu/RiT-MTP/blob/main/benchmarks/README.md
- Guía de compilación de RiT-MTP: https://github.com/yunjingyu/RiT-MTP/blob/main/BUILD.md
- PolyStrata (rama qwen4-up): https://github.com/yunjingyu/PolyStrata/tree/qwen4-up
- Resultados de calidad: https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-GGUF/tree/main/bench/quality
- Resultados de velocidad: https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-GGUF/tree/main/bench/polystrata/chat-ko-unbound-limit-sampled.json
- Resultados IFEval: https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-GGUF/tree/main/bench/polystrata/ifeval50-x3-graded-unbound.jsonl
- Sitio de nokeep: https://nokeep.ai
