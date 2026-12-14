# mradermacher/Gemma-4-31B-JP-VanillaChan-v3-GGUF

## Resumen

Gemma-4-31B-JP-VanillaChan-v3-GGUF es la distribucion en formato GGUF del modelo musashi2026/Gemma-4-31B-JP-VanillaChan-v3, un ajuste fino del modelo Gemma 4 de 31B de Google orientado a japones, roleplay y escritura creativa. La cuantizacion la realiza mradermacher, un perfil conocido en Hugging Face por publicar versiones GGUF de modelos populares para su uso con llama.cpp y herramientas compatibles. El modelo base pesa aproximadamente 30.000 millones de parametros (30.044.828.220 segun los metadatos del Hub) y se distribuye bajo licencia Apache 2.0.

La particularidad de este ajuste es que se presenta como "abliterated" y "uncensored", es decir, se ha aplicado la tecnica de abliteration para eliminar la direccion de rechazo en el espacio de activaciones, lo que reduce los comportamientos de negativa del modelo. Ademas, incorpora la etiqueta "vocab-pruned", lo que sugiere que el vocabulario original de Gemma se ha recortado, probablemente para centrarse en japones e ingles y reducir el tamano del embedding. El resultado es un modelo conversacional enfocado a generar roleplay y ficcion sin las restricciones habituales del modelo original.

Este repositorio concreto no contiene los pesos originales en safetensors, sino una coleccion de cuantizaciones estaticas en GGUF que van desde Q2_K (11,5 GB) hasta Q8_0 (32,0 GB), ademas de dos ficheros mmproj (Q8_0 y f16) que indican soporte multimodal de vision. Es relevante para quienes quieran ejecutar un modelo de 31B en hardware de consumo o en servidores modestos con llama.cpp, Ollama o similares, y para quienes necesiten un modelo de roleplay en japones sin filtros de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4), con soporte multimodal segun los ficheros mmproj |
| Parametros totales | 30.044.828.220 (aprox. 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | japones (ja) e ingles (en) segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en safetensors/bf16 |
| Tamano del repositorio | 207,8 GB |
| Descargas | 2.270 |
| Fecha de creacion | 2026-12-10 |

## Arquitectura y entrenamiento

El modelo base es un Gemma 4 de 31B, es decir, un transformer decoder-only de la familia Gemma de Google, del que no se detallan en la informacion disponible ni el numero de capas, ni las dimensiones ocultas, ni la longitud de contexto nativa. La model card del repositorio GGUF no incluye informacion sobre el dataset de entrenamiento del ajuste fino, el numero de tokens utilizados, ni si se emplearon tecnicas de RLHF o DPO. Lo que si se declara es que el modelo ha sido sometido a abliteration (eliminacion de la direccion de rechazo) y que el vocabulario ha sido podado ("vocab-pruned"), lo que probablemente reduce el embedding a los idiomas japones e ingles.

La innovacion tecnica mas destacable de este repositorio no esta en el modelo en si, sino en el trabajo de cuantizacion: mradermacher publica cuantizaciones estaticas (no ponderadas por imatrix, segun indica la propia model card) en todos los niveles habituales de llama.cpp, incluidos los IQ-quants. La presencia de ficheros mmproj confirma que el modelo conserva la torre de vision del Gemma 4 original, por lo que puede procesar imagenes ademas de texto. No se dispone de informacion sobre el proceso de entrenamiento del ajuste fino ni sobre la composicion del corpus utilizado.

## Capacidades

- Generacion de texto conversacional multi-turno en japones e ingles.
- Roleplay y escritura creativa sin las restricciones de contenido del modelo original (abliterated/uncensored).
- Procesamiento multimodal de imagenes gracias a los ficheros mmproj incluidos (Q8_0 y f16).
- Generacion de codigo y matematicas heredada del modelo Gemma 4 base, aunque sin datos especificos de rendimiento en este ajuste.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Multilingue limitado a japones e ingles segun la model card; el resto de idiomas probablemente degradados por la poda de vocabulario.

## Casos de uso

- Roleplay conversacional en japones: el modelo esta ajustado especificamente para mantener personajes y estilo narrativo en conversaciones largas, y la version abliterated evita las negativas que romperian la inmersion en escenarios de ficcion adultos.
- Escritura creativa y generacion de ficcion en japones: util para autores que necesiten borradores de novelas ligeras, dialogos o tramas, aprovechando el ajuste fino sobre el Gemma 4 base.
- Traduccion y adaptacion japones-ingles: aunque no es su objetivo principal, el modelo maneja ambos idiomas y puede usarse para localizacion de contenido creativo.
- Asistente de personaje en videojuegos o aplicaciones de chat: la cuantizacion Q4_K_M (18,2 GB) permite desplegarlo en una sola GPU de 24 GB o en dos de 16 GB, con latencia adecuada para respuestas interactivas.
- Procesamiento de imagenes con contexto conversacional: gracias a los ficheros mmproj, puede describir o comentar imagenes dentro de una conversacion de roleplay o narrativa.
- Experimentacion en investigacion sobre alineacion y abliteration: el modelo sirve como caso de estudio de como la eliminacion de la direccion de rechazo afecta al comportamiento conversacional en un modelo de 31B.
- Despliegue local en hardware de consumo: las cuantizaciones Q2_K (11,5 GB) y Q3_K_S (13,3 GB) caben en GPUs de 16 GB o incluso en configuraciones con RAM del sistema mediante llama.cpp, lo que facilita pruebas sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF no incluye metricas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, ni para el modelo base ni para las cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~11,5 GB, Q3_K_S ~13,3 GB, Q3_K_M ~14,8 GB, Q3_K_L ~16,2 GB, IQ4_XS ~16,4 GB, Q4_K_S ~17,3 GB, Q4_K_M ~18,2 GB, Q5_K_S ~20,9 GB, Q5_K_M ~21,4 GB, Q6_K ~24,8 GB, Q8_0 ~32,0 GB. A estas cifras hay que sumar el fichero mmproj (~0,9 GB en Q8_0 o ~1,3 GB en f16) si se usa la parte multimodal, y el espacio para el contexto KV cache.
- GPU recomendadas: para Q8_0, una A100 40 GB o H100; para Q6_K, una RTX 4090 de 24 GB o A6000; para Q4_K_M y Q5, una RTX 4090, RTX 3090 o dos GPUs de 16 GB; para Q2_K y Q3, una RTX 4080/4090 o una GPU de 16 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones hasta Q6_K, y en GPUs de 16 GB con Q2_K o Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-31B-JP-VanillaChan-v3 (este) | ~30B | no disponible | Apache 2.0 | GGUF, safetensors | Ajuste japones, abliterated, roleplay, multimodal |
| Gemma 4 31B base (Google) | ~30B | no disponible | Gemma license | safetensors | Modelo original con alineacion estandar |
| Modelos de roleplay japoneses de 7B-13B | 7B-13B | variable | variable | GGUF, safetensors | Menor calidad pero mucho mas ligeros |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este ajuste con alternativas de la misma categoria. La comparacion se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Modelo abliterated y uncensored: puede generar contenido violento, sexual o de otro tipo que el modelo original rechazaria. No es apto para aplicaciones dirigidas a menores ni para entornos sin moderacion.
- Riesgo de alucinacion: como cualquier LLM, puede inventar hechos, citas o referencias, especialmente en contextos de roleplay donde la coherencia narrativa prima sobre la veracidad.
- La poda de vocabulario puede degradar el rendimiento en idiomas distintos del japones y el ingles, incluido el castellano.
- No hay informacion sobre la longitud de contexto nativa ni sobre el rendimiento en tareas de razonamiento o codigo tras el ajuste fino.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma de Google tiene sus propios terminos de uso que pueden aplicar en cadena; conviene revisarlos antes de un despliegue comercial.
- Las cuantizaciones son estaticas y no ponderadas por imatrix; segun la propia model card, las versiones ponderadas no estan disponibles por el momento, lo que puede suponer una ligera perdida de calidad frente a cuantizaciones imatrix.
- No se han publicado evaluaciones de sesgo ni de seguridad para este ajuste concreto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Gemma-4-31B-JP-VanillaChan-v3-GGUF
- Modelo base: https://huggingface.co/musashi2026/Gemma-4-31B-JP-VanillaChan-v3
- Pagina de descargas del autor: https://hf.tst.eu/model#Gemma-4-31B-JP-VanillaChan-v3-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
