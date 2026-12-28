# mradermacher/Qwen4-35B-A3B-Uncensored-Aggressive-i1-GGUF

## Resumen
El repositorio `mradermacher/Qwen4-35B-A3B-Uncensored-Aggressive-i1-GGUF` es una coleccion de cuantizaciones GGUF con calibracion imatrix del modelo `hletrd/Qwen4-35B-A3B-Uncensored-Aggressive`, una variante "abliterated" y sin censura de Qwen4 MoE, con capacidades multimodales (vision) y etiquetas asociadas a `qwen4_moe`, `uncensored` y `vllm`. El modelo base se publico como un MoE de 35B con aproximadamente 3B de parametros activos (denominacion A3B), mientras que los metadatos del Hub reportan 56.376.690.560 parametros en los pesos completos.

La utilidad principal de este repo no es el modelo en si, sino ofrecer formatos GGUF listos para consumir con llama.cpp y Ollama, ademas de un fichero imatrix para crear cuantizaciones propias. El rango de cuantizaciones abarca desde i1-IQ1_S (20,1 GB) hasta i1-Q6_K, cubriendo tanto escenarios de VRAM muy limitada como despliegues de mayor calidad.

Es relevante para desarrolladores que necesitan ejecutar localmente un MoE multimodal con vision, cuantizando agresivamente para reducir huella, o que desean un modelo sin censura para investigacion. La licencia declarada es Apache-2.0 y el idioma declarado es solo ingles. El repo completo ocupa 687,6 GB, por lo que conviene descargar solo las variantes necesarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer, `qwen4_moe`), con soporte multimodal de vision |
| Parametros totales | 56,38 mil millones (metadatos Hub); nombre comercial 35B-A3B |
| Parametros activos | ~3B (segun denominacion A3B; no detallado en la info) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, entre otras |
| Idiomas soportados | ingles (etiqueta `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (imatrix y cuantizaciones i1) |

## Arquitectura y entrenamiento
El modelo base es un Mixture of Experts de la familia Qwen4 (`qwen4_moe`), con un tamaño nominal de 35B y aproximadamente 3B de parametros activos, lo que permite un coste de inferencia por token cercano al de un modelo pequeno a pesar de tener una capacidad total grande. La model card indica que el modelo es multimodal (vision), y el repositorio proporciona un `imatrix` y cuantizaciones i1, generadas con calibracion imatrix para preservar mejor la calidad en bitrates bajos. La exactitud sobre datos de entrenamiento originales, composicion del dataset, uso de RLHF/DPO y tokenizer no estan disponibles en la informacion proporcionada.

El termino "abliterated" y "uncensored-Aggressive" indica que se trata de una variante editada para reducir los mecanismos de rechazo presente en el modelo original. La model card del repo cuantizado no documenta detalles de la tecnica de abliteracion, del proceso de entrenamiento ni de la evaluacion de calidad resultante; estos datos habria que buscarlos en el repositorio `hletrd/Qwen4-35B-A3B-Uncensored-Aggressive`. Tambien se indica que existe un repo paralelo de cuantizaciones estaticas en `mradermacher/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF`, donde residen los ficheros `mmproj` de vision.

## Capacidades
- Generacion de texto general y conversacion en ingles, orientada a respuestas en estilo abierto y sin censura.
- Capacidad multimodal de vision (el repo se declara como "vision model" y remite los ficheros `mmproj` al repo de cuantizaciones estaticas).
- Razonamiento y generacion de codigo heredados del modelo base Qwen4, aunque sin benchmarks en esta informacion.
- Posible soporte de tool calling y function calling derivado del modelo base (no confirmado en la model card de este repo).
- No se declara soporte multilingue; solo ingles.
- No se declara modo de razonamiento explicito ni etiquetas think en la informacion disponible.

## Casos de uso
- Ejecucion local en equipos con VRAM limitada: las cuantizaciones i1-Q2_K e i1-IQ3_S (25,7-28 GB) permiten cargar un MoE grande en GPUs de gama alta o en configuraciones CPU+GPU via llama.cpp, manteniendo el coste de inferencia bajo gracias a los ~3B parametros activos.
- Investigacion de seguridad y red teaming: el modelo abliterated permite estudiar comportamiento en ausencia de mecanismos de rechazo, revisando sesgos y respuestas extremas en entornos controlados.
- Prototipado de asistentesvisuales en local: usando los ficheros `mmproj` del repo de cuantizaciones estaticas junto a una cuantizacion i1-Q4_K_M (36,7 GB), se puede construir un pipeline de descripcion de imagenes o preguntas sobre imagenes en local con llama.cpp.
- Creacion de cuantizaciones propias: el fichero `Qwen4-35B-A3B-Uncensored-Aggressive.imatrix.gguf` (0,5 GB) permite generar variantes GGUF personalizadas con `llama-quantize`, ajustando el equilibrio calidada/VRAM para casos concretos.
- Inferencia via vLLM: el tag `vllm` sugiere compatibilidad con despliegues de servidor, util para pruebas de throughput de un MoE con 56B parametros totales y ~3B activos en una A100-80GB o H100.
- Despliegue en Ollama o llama.cpp para uso personal: las cuantizaciones de ~20-25 GB permiten ejecutar el modelo en una sola RTX 4090 de 24 GB usando i1-IQ2_XXS (22,2 GB) o i1-Q2_K (25,7 GB), o en un Mac Studio con memoria unificada.
- Analisis de sesgos en modelos sin censura: la combinacion de vision y texto sin filtros permite evaluar respuestas sensibles en contexto de investigacion academica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada segun cuantizacion: i1-IQ1_S ~20,1 GB; i1-IQ2_XXS ~22,2 GB; i1-Q2_K ~25,7 GB; i1-IQ3_S ~28,0 GB; i1-Q4_K_M ~36,7 GB; i1-Q5_K_M ~41,6 GB; i1-Q6_K no detallado pero superior a 42 GB (el rango listado llega a Q5_K_M).
- GPU recomendadas: H100 80GB o A100 80GB para cuantizaciones Q4-Q6; A6000/RTX 6000 Ada (48 GB) para Q4; RTX 4090 (24 GB) para cuantizaciones IQ2-IQ3; dos RTX 4090 en paralelo para Q4_K_M.
- Cabe en consumer GPU: si, con cuantizaciones IQ1/IQ2/IQ3 (20-28 GB). En una RTX 4090 de 24 GB entran i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M e i1-Q2_K_S (24,9 GB, al limite). En Mac con 32-64 GB de memoria unificada caben cuantizaciones Q3-Q4.
- Opciones de despliegue: llama.cpp y derivados (ejecucion CPU+GPU y `mmproj` para vision), Ollama, vLLM (tag `vllm`, aunque hay que verificar soporte de GGUF en vLLM), transformers (tag `transformers` con pesos GGUF no nativos), endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles en la informacion proporcionada; al tratarse de un MoE con ~3B activos, se espera un throughput notablemente superior al de un modelo denso de 56B, pero no hay cifras oficiales.

## Comparativa con modelos similares
No hay modelos comparables documentados en la informacion proporcionada. En terminos estructurales, las alternativas mas plausibles serian el modelo base original (no cuantizado) y la variante `mradermacher/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF` (cuantizaciones estaticas). La siguiente tabla resume la comparacion con los dos repositorios vinculados.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mradermacher/Qwen4-35B-A3B-Uncensored-Aggressive-i1-GGUF (este) | 56,38B totales, ~3B activos | no disponible | Apache-2.0 | GGUF i1 + imatrix |
| hletrd/Qwen4-35B-A3B-Uncensored-Aggressive | 35B-A3B (nominal) | no disponible | Apache-2.0 | pesos safetensors del base (no detallado) |
| mradermacher/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF | 56,38B totales | no disponible | Apache-2.0 | GGUF estatico + mmproj |

## Limitaciones y advertencias
- Solo se declara soporte de ingles; no hay evaluacion de capacidades en castellano ni en otros idiomas.
- El modelo es "uncensored" y "abliterated": los mecanismos de rechazo han sido reducidos o eliminados, lo que incrementa el riesgo de outputs ofensivos, ilegales o peligrosos y exige supervision en produccion.
- La abliteracion puede degradar la calidad general y la coherencia respecto al modelo base; no se han publicado benchmarks que cuantifiquen esa perdida en la informacion disponible.
- Riesgo de alucinacion elevado al usar cuantizaciones muito agresivas (IQ1, IQ2, Q2). Las notas de la model card advierten de calidad baja en i1-Q2_K_S ("very low quality"), i1-IQ3_XXS ("lower quality") e i1-Q4_0 ("fast, low quality").
- El repo completo ocupa 687,6 GB; descargar apenas las variantes necesarias para evitar costes de almacenamiento.
- La licencia Apache-2.0 permite uso comercial, pero el uso de un modelo sin censura puede implicar riesgos legales y reputacionales que conviene evaluar internamente.
- El soporte de vision implica ficheros `mmproj` adicionales, que no estan en este repo sino en el repo de cuantizaciones estaticas; hay que descargarlos por separado.
- No hay informacion de contexto maximo, tool calling, ni seguridad de la tokenizacion, por lo que estas capacidades deben validarse antes de usarlas en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Aggressive-i1-GGUF
- Modelo base: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive
- Repo de cuantizaciones estaticas (y `mmproj`): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF
- Lista de descargas y overview: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-Aggressive-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Fichero imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Aggressive-i1-GGUF/resolve/main/Qwen4-35B-A3B-Uncensored-Aggressive.imatrix.gguf
