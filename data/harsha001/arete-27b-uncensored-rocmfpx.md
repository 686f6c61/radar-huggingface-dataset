# Harsha001/Arete-27B-Uncensored-ROCmFPX

## Resumen

Arete-27B-Uncensored-ROCmFPX es una coleccion de cuantizaciones GGUF del modelo SargeDev/Arete-27B-Uncensored, un fine-tune completo de Qwen3.8-27B (27.320.698.360 parametros) al que se le ha eliminado la direccion de rechazo mediante la tecnica OBLITERATUS y se le ha anadido la cabeza de prediccion multi-token (MTP) nativa de Qwen3.8. El trabajo parte del modelo original NousResearch/Arete-27B, un fine-tune alineado en valores sobre Qwen3.8-27B, y lo adapta para uso sin capas de rechazo en entornos controlados.

El repositorio lo publica el usuario Harsha001 y ofrece tres ficheros cuantizados en formato ROCmFPX (8, 6 y 4 bits) orientados a hardware AMD, en particular a plataformas Strix Halo con memoria unificada. La propuesta diferencial es conseguir una fidelidad a BF16 superior a las cuantizaciones estandar de llama.cpp (Q8_0, Q6_K, Q4_K_M) con un tamano menor en el caso de 8 bits, usando kernels FP4/FP8 especificos del fork HV3002/ROCmFPX.

Es relevante ahora porque demuestra que las cuantizaciones de bajo bit para aceleradores AMD pueden igualar o superar en divergencia KL a las cuantizaciones convencionales, aunque con una dependencia fuerte de un fork no oficial de llama.cpp y con la advertencia explicita de que los ficheros no se han probado aun en hardware AMD real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.8-27B) con cabeza MTP de una capa anadida |
| Parametros totales | 27.320.698.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 ROCmFPX (8 bits), Q6_0 ROCmFPX (6 bits), Q4_0 ROCmFP4_STRIX_O8 (4 bits, atencion y salida en 8 bits) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (variante ROCmFPX) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-27B: un transformer decoder-only de 27.320.698.360 parametros. Sobre esa base, Nous Research realizo un fine-tune completo alineado en valores (Arete-27B). Posteriormente, SargeDev aplico OBLITERATUS para eliminar la direccion de rechazo del modelo (abliteration), lo que produce la variante "uncensored", y anadio la cabeza de prediccion multi-token (MTP) de una capa que ya trae Qwen3.8 de serie.

El trabajo de este repositorio es exclusivamente de cuantizacion: se generan ficheros GGUF con el esquema ROCmFPX a partir de los pesos BF16 de SargeDev. La medicion de fidelidad se realizo con `llama-perplexity --kl-divergence` de llama.cpp frente a un GGUF BF16 convertido de los pesos originales (perplejidad 6,28), sobre 40 fragmentos de 512 tokens de Wikipedia en ingles (wikitext-2), en una GPU NVIDIA GB10 tras expandir cada fichero a F16. La divergencia KL mide cuanto se desvian las probabilidades del siguiente token respecto a BF16; menor es mejor. Los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles, con modo de razonamiento (bloque de pensamiento previo a la respuesta, segun las pruebas descritas en la model card).
- Razonamiento aritmetico basico y conocimiento factual (en las comprobaciones con decodificacion greedy respondio correctamente a 17 x 23 = 391, a la capital de Australia y a la capital de Francia).
- Capacidad de respuesta sin rechazo: en una prueba de 10 peticiones que un modelo con entrenamiento de seguridad rechazaria, solo 1 provoco una negativa inicial; en 8 preguntas inofensivas de apariencia sensible, 0 negativas.
- Cabeza MTP de una capa incluida en los ficheros (no probada segun el autor), pensada para decodificacion especulativa o prediccion multi-token.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling, function calling, agentes y capacidades multimodales: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteracion comparando directamente con el Arete-27B original y con Qwen3.8-27B, ya que los ficheros cuantizados conservan una divergencia KL muy baja respecto a BF16 (0,00030 en 8 bits).
- Evaluacion de cuantizaciones en hardware AMD: los ficheros ROCmFPX sirven para medir rendimiento y calidad de los kernels FP4/FP8 del fork HV3002/ROCmFPX en GPUs AMD, incluido Strix Halo con memoria unificada.
- Despliegue local en equipos con memoria unificada (Strix Halo): el fichero Q4_0 ROCmFP4_STRIX_O8 ocupa 19,3 GB, lo que permite cargar un modelo de 27B en plataformas con 32 GB o mas de memoria compartida usando kernels FP4 rapidos.
- Generacion de texto sin filtros en entornos de investigacion controlados: el modelo puede emplearse para estudiar respuestas que un modelo con entrenamiento de seguridad bloquearia, siempre con moderacion propia y en cumplimiento de la legislacion aplicable.
- Prototipado de pipelines de razonamiento en ingles: el bloque de pensamiento previo a la respuesta permite integrar el modelo en flujos de razonamiento multi-paso, aunque no hay datos publicados de rendimiento en benchmarks de razonamiento.
- Comparacion de fidelidad de cuantizaciones: los datos de KL y de coincidencia del token mas probable (99,2% en 8 bits, 97,6% en 6 bits, 93,6% en 4 bits) permiten elegir el compromiso tamano/calidad adecuado para cada despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo incluye metricas de fidelidad de cuantizacion frente a BF16 (divergencia KL y porcentaje de coincidencia del token mas probable), no resultados de MMLU, HumanEval, GSM8K ni similares.

| Fichero | Tamano | KL a BF16 | Mismo token top |
|---|---:|---:|---:|
| Arete-27B-Uncensored-Q8_0_ROCMFPX.gguf | 28,3 GB | 0,00030 | 99,2% |
| Arete-27B-Uncensored-Q6_0_ROCMFPX.gguf | 22,5 GB | 0,0021 | 97,6% |
| Arete-27B-Uncensored-Q4_0_ROCMFP4_STRIX_O8.gguf | 19,3 GB | 0,021 | 93,6% |
| Stock Q8_0 (referencia) | 29,0 GB | 0,00038 | 99,1% |
| Stock Q6_K (referencia) | 22,4 GB | 0,0024 | 97,9% |
| Stock Q4_K_M (referencia) | 16,8 GB | 0,016 | 94,7% |

## Requisitos de hardware

- VRAM o memoria unificada estimada: 28,3 GB para el fichero de 8 bits, 22,5 GB para el de 6 bits y 19,3 GB para el de 4 bits, mas el espacio de contexto y el overhead de ejecucion.
- GPU recomendadas: el autor orienta los ficheros a hardware AMD, en particular Strix Halo (memoria unificada); las mediciones de KL se hicieron en una NVIDIA GB10. No hay datos de rendimiento en GPU AMD porque, segun el autor, los ficheros no se han probado aun en ese hardware.
- Compatibilidad con GPU de consumo: el fichero de 4 bits (19,3 GB) podria caber en GPUs de consumo con 24 GB de VRAM, pero requiere el fork ROCmFPX y no hay pruebas publicadas.
- Opciones de despliegue: exclusivamente el fork HV3002/ROCmFPX de llama.cpp (compilacion del 7 de noviembre de 2026 o posterior). llama.cpp estandar, LM Studio, Ollama y versiones antiguas de ROCmFPX no cargan estos ficheros.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-Uncensored-ROCmFPX (este) | 27,32B | no disponible | KL 0,00030 (8 bits) frente a BF16 | Apache-2.0 | GGUF ROCmFPX, requiere fork |
| NousResearch/Arete-27B | 27,32B (base) | no disponible | no disponible | Apache-2.0 | pesos completos en HF |
| SargeDev/Arete-27B-Uncensored | 27,32B (base) | no disponible | no disponible | Apache-2.0 | pesos completos en HF |
| Qwen3.8-27B (modelo base) | 27,32B | no disponible | no disponible | Apache-2.0 | pesos completos en HF |

La comparativa se limita a la cadena de derivacion del propio modelo, ya que no hay datos de benchmarks publicados para ninguno de ellos en la informacion disponible.

## Limitaciones y advertencias

- Entrenamiento de seguridad eliminado: la abliteracion suprime el comportamiento de rechazo, por lo que el modelo puede responder a peticiones daninas, poco eticas, ofensivas o ilegales. El usuario es plenamente responsable del uso y del contenido generado.
- No debe exponerse a usuarios finales sin capas propias de seguridad y moderacion.
- Dependencia de un fork no oficial: todos los ficheros requieren HV3002/ROCmFPX (build del 7 de noviembre de 2026 o posterior); llama.cpp estandar, LM Studio, Ollama y builds antiguas no los cargan.
- Sin pruebas en hardware AMD: los ficheros no se han probado aun en GPUs AMD; el autor pide informes de velocidad y calidad.
- Solo ingles: el modelo esta etiquetado unicamente para ingles.
- La cabeza MTP incluida en los ficheros no ha sido probada.
- Las metricas de KL se midieron sobre texto general de Wikipedia en ingles, por lo que no dicen nada directo sobre razonamiento ni sobre los benchmarks del modelo original.
- La prueba de rechazos es muy limitada (busca frases de negativa en los primeros 64 tokens) y no mide la utilidad ni la exactitud de las respuestas.
- El caso de rechazo observado (pedir como robar en una tienda) proviene del modelo sin cuantizar, no de la cuantizacion.
- Riesgo de alucinacion y sesgos: no hay datos especificos en la informacion disponible, pero al tratarse de un modelo sin alineacion de seguridad y solo en ingles, los sesgos y errores factuales no estan mitigados.
- Licencia Apache-2.0: permite uso comercial, pero la responsabilidad legal por el contenido generado recae en el usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Arete-27B-Uncensored-ROCmFPX
- Modelo base sin cuantizar: https://huggingface.co/SargeDev/Arete-27B-Uncensored
- Modelo original: https://huggingface.co/NousResearch/Arete-27B
- Fork ROCmFPX: https://github.com/HV3002/ROCmFPX
- Modelo relacionado del mismo autor: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
