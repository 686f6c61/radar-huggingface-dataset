# mradermacher/Mixtral-8x7B-v0.1-instruct-pruned-random-1-experts-GGUF

## Resumen

Mixtral-8x7B-v0.1-instruct-pruned-random-1-experts es una variante podada del conocido Mixtral-8x7B de Mistral AI, en la que se ha eliminado un experto de cada capa del mezclador de expertos (MoE) de forma aleatoria, pasando de 8 a 7 expertos por capa. El modelo resultante conserva la arquitectura transformer con mezcla de expertos, pero con un total de 41.065.517.056 parametros (frente a los 46.7B del Mixtral original). El autor del modelo podado es Na0s, y esta ficha corresponde a la version cuantizada en formato GGUF publicada por mradermacher.

Se trata de un experimento de poda estructural orientado a reducir el tamano del modelo manteniendo gran parte de su capacidad. Al eliminar un experto por capa, se reduce el numero de parametros totales y el coste de inferencia, aunque el efecto sobre la calidad no esta documentado en la informacion disponible. La poda se realizo sobre una version instruct del Mixtral-8x7B-v0.1, lo que sugiere que el modelo base fue ajustado para seguir instrucciones antes de la poda.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de poda de MoE aplicada a un modelo ampliamente conocido; por otro, ofrece cuantizaciones GGUF listas para usar en llama.cpp y entornos compatibles, lo que facilita su evaluacion en hardware de consumo. No obstante, la informacion publicada es muy limitada: no hay datos de benchmarks, ni de licencia, ni de composicion del dataset de entrenamiento, por lo que muchas especificaciones se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), podado a 7 expertos por capa |
| Parametros totales | 41.065.517.056 |
| Parametros activos | no disponible (el Mixtral original activa ~12.9B; tras la poda no se documenta) |
| Longitud de contexto | no disponible (el Mixtral original soporta 32.768 tokens; tras la poda no se confirma) |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un Mixtral-8x7B-v0.1, un transformer decoder-only con capas de mezcla de expertos (MoE) en las que cada capa de feed-forward se sustituye por 8 expertos y un router que selecciona los 2 expertos mas probables por token. La variante aqui descrita ha sido podada eliminando de forma aleatoria 1 experto por capa, quedando 7 expertos por capa. El numero total de parametros resultante es de 41.065.517.056, lo que confirma una reduccion respecto al Mixtral original.

No se dispone de informacion sobre el proceso de poda (criterio de seleccion del experto eliminado, si hubo reentrenamiento posterior, fine-tuning de recuperacion o ajuste de instrucciones). Tampoco se documentan los datos de entrenamiento del modelo base ni de la variante instruct: numero de tokens, composicion del dataset, uso de RLHF o DPO. La model card del autor de la cuantizacion no aporta detalles tecnicos adicionales; solo lista los ficheros GGUF generados y enlaces a la pagina del modelo base. La innovacion principal es, por tanto, la poda estructural de un MoE, una tecnica que busca reducir coste de inferencia y huella de memoria a costa de una posible perdida de calidad que no esta cuantificada.

## Capacidades

- Generacion de texto conversacional: el modelo base es una variante instruct, por lo que se espera que siga instrucciones y mantenga dialogos multi-turno.
- Razonamiento y conocimiento general: heredado del Mixtral-8x7B, aunque la poda puede degradar capacidades no documentadas.
- Generacion de codigo: el Mixtral original tiene buen rendimiento en tareas de codigo; se desconoce el impacto de la poda.
- Matematicas: capacidad esperada por herencia del modelo base, sin datos especificos tras la poda.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card solo declara ingles (en); no se confirman otros idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Evaluacion de tecnicas de poda en MoE: investigadores pueden comparar esta variante de 7 expertos con el Mixtral-8x7B original para medir la perdida de calidad y la ganancia en eficiencia, usando las cuantizaciones GGUF en un entorno controlado.
- Despliegue en hardware de consumo con llama.cpp: las cuantizaciones Q4_K_M (25.0 GB) o Q4_K_S (23.4 GB) permiten ejecutar el modelo en equipos con 32 GB de RAM o GPUs con 24 GB de VRAM, algo inviable con el Mixtral completo en precision completa.
- Prototipado de asistentes conversacionales en ingles: al ser una variante instruct, puede usarse para generar respuestas en dialogos de prueba, aunque la calidad tras la poda debe validarse empiricamente.
- Generacion de texto en pipelines de bajo presupuesto: la cuantizacion Q2_K (15.1 GB) reduce el requisito de memoria a niveles de GPU de gama media-alta, permitiendo experimentar con un modelo de 41B parametros en entornos limitados.
- Benchmarking de cuantizaciones: el repositorio ofrece 14 variantes GGUF, lo que permite estudiar el compromiso entre tamano, velocidad y calidad en un modelo MoE podado.
- Educacion y experimentacion: util para cursos o talleres sobre arquitecturas MoE, cuantizacion y despliegue local, dado que el modelo es abierto en formato GGUF y se integra con herramientas estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Q2_K ~15.1 GB, Q4_K_M ~25.0 GB, Q8_0 ~43.7 GB. Hay que anadir memoria para el contexto y overhead del runtime.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) puede quedarse justa; se recomienda A100 40 GB, H100 o RTX 6000 Ada. Para Q2_K, una RTX 3090/4090 de 24 GB es suficiente.
- Cabe en consumer GPU: si, en GPUs de 24 GB con cuantizaciones Q2_K a Q4_K_S; para Q4_K_M y superiores se recomienda 32 GB o mas, o usar CPU offloading.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python o text-generation-webui). vLLM y TGI no soportan GGUF de forma nativa para este modelo.
- Latencia y throughput estimados: no disponibles. Al ser un MoE podado, se espera menor coste por token que el Mixtral completo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mixtral-8x7B-v0.1-instruct-pruned-random-1-experts (este) | 41.07B | no disponible | no disponible | GGUF | 7 expertos por capa, poda aleatoria |
| Mixtral-8x7B-v0.1 (Mistral AI) | 46.7B | 32.768 | Apache 2.0 | safetensors, GGUF | 8 expertos, modelo original |
| Mixtral-8x7B-Instruct-v0.1 (Mistral AI) | 46.7B | 32.768 | Apache 2.0 | safetensors, GGUF | Version instruct del original |

La comparativa se limita al modelo original porque no se dispone de datos de rendimiento de esta variante podada. No se conocen otros modelos podados de MoE comparables en la informacion disponible.

## Limitaciones y advertencias

- La poda aleatoria de un experto por capa puede degradar la calidad de forma no uniforme; no hay evaluacion publicada que cuantifique la perdida.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay datos especificos para esta variante.
- Sesgos conocidos: no documentados; se heredan los del modelo base, no evaluados aqui.
- Limitaciones de idioma: la model card solo declara ingles; el uso en castellano no esta validado.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar el modelo base y la licencia de Mixtral (Apache 2.0) antes de usarlo en produccion.
- Contexto no confirmado: aunque el Mixtral original soporta 32.768 tokens, no se garantiza que la poda conserve esta configuracion.
- Modelo experimental: el nombre indica una poda aleatoria sin reentrenamiento documentado; no se recomienda para produccion sin validacion previa.
- El repositorio GGUF tiene 331.1 GB y multiples ficheros; es necesario descargar solo la cuantizacion deseada.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/Mixtral-8x7B-v0.1-instruct-pruned-random-1-experts-GGUF
- Modelo base podado: https://huggingface.co/Na0s/Mixtral-8x7B-v0.1-instruct-pruned-random-1-experts
- Pagina de resumen del autor de cuantizaciones: https://hf.tst.eu/model#Mixtral-8x7B-v0.1-instruct-pruned-random-1-experts-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
