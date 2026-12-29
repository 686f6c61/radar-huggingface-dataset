# MouseWurX/Wicked-Dory2.0-4B-Nvidia-GGUF

## Resumen

Wicked-Dory2.0-4B-Nvidia-GGUF es una coleccion de cuantizaciones GGUF del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicada por el usuario MouseWurX mediante su metodo propio de cuantizacion denominado WickTrim. El modelo base lo desarrolla NVIDIA y es un transformer denso de 4.116.202.816 parametros con capacidad de razonamiento previo a la respuesta (etiquetas think), pensado para tareas de generacion de texto y llamadas a herramientas.

La relevancia de esta publicacion radica en que reduce un modelo de 4B a ficheros de entre 1,5 GB y 3,0 GB, lo que permite ejecutarlo en tarjetas graficas de consumo. El autor documenta la fidelidad de cada cuantizacion frente al modelo BF16 original mediante la coincidencia del siguiente token, con valores que van del 87,0% en IQ2_S al 93,8% en IQ3_M. No es una publicacion oficial de NVIDIA y el autor declara explicitamente que NVIDIA no la respalda.

El modelo esta orientado unicamente a texto e ingles, se distribuye bajo licencia OpenMDW-1.1 y se integra en el ecosistema llama.cpp. A fecha de actualizacion (29 de diciembre de 2026) acumula 24.053 descargas y 1 like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, modelo con bucles (looped model), segun etiquetas del autor |
| Parametros totales | 4.116.202.816 |
| Parametros activos | No aplica (modelo denso, sin mezcla de expertos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_S, IQ2_M, IQ3_XXS, IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M (mixed-precision con imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 (campo license: other en el Hub) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 4B parametros etiquetado por el autor como "looped", es decir, con reutilizacion de capas en bucle, y con modo de razonamiento previo a la respuesta mediante etiquetas think. Al ser denso, todos los parametros participan en cada token generado, lo que implica que la totalidad de los pesos (salvo los embeddings) debe residir en memoria de GPU para inferencia a velocidad completa.

Esta publicacion no incluye informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica propia de esta ficha es WickTrim, un metodo de cuantizacion mixta con imatrix desarrollado por MouseWurX que busca minimizar la divergencia respecto al modelo BF16 original; el autor publica un informe tecnico y el codigo correspondiente. El autor advierte que en texto de Wikipedia las cuantizaciones de Xylolabs son superiores a las suyas en los tamanos de 1,8, 2,1, 2,7 y 3,0 GB, con entre un 8% y un 26% menos de error.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento previo a la respuesta (etiquetas think).
- Llamadas a herramientas y funciones: el autor reporta fidelidad del 93,6% al 96,9% en la categoria "tool calls" frente al modelo BF16.
- Razonamiento matemático: fidelidad del 89,9% al 95,1% en la categoria "math" segun cuantizacion.
- Codigo: fidelidad del 88,4% al 94,4% en la categoria "code".
- Dominio cientifico y de ingenieria, y medicina, con fidelidades reportadas del 83,8% al 92,6% y del 84,8% al 92,6% respectivamente.
- Conversacional, con soporte de formato de chat y compatibilidad con endpoints.
- Solo texto: el modelo no procesa imagenes.

## Casos de uso

- Asistente conversacional local en tarjetas de consumo: con la cuantizacion IQ2_S (1,4 GB de VRAM) o IQ3_M (1,9 GB) se puede desplegar un asistente con razonamiento en equipos con 4-8 GB de VRAM, aceptando una perdida de fidelidad del 12,9% o del 6,2% respectivamente frente al BF16.
- Generacion de codigo asistida en IDE: la cuantizacion Q4_K_M o Q5_K_M (2,5-2,8 GB) mantiene calidad alta en codigo y cabe en GPUs de gama media, permitiendo autocompletado y explicacion de codigo sin salida a la nube.
- Agentes con llamadas a herramientas en entornos con recursos limitados: la fidelidad del 93,6-96,9% en tool calls hace viable usar el modelo como planificador de agentes en pipelines locales.
- Razonamiento matemático y educativo: usar el modo de razonamiento (etiquetas think) para resolver problemas paso a paso en un cuaderno o entorno de estudio, con la cuantizacion IQ3_M si se prioriza calidad.
- Procesamiento de documentacion tecnica en ingles: el modelo mantiene fidelidad del 83,8-89,8% en textos cientificos y de ingenieria, adecuado para resumenes y preguntas sobre manuales.
- Integracion en pipelines de CI/CD para revision de codigo o generacion de changelogs, ejecutando llama.cpp en runners con GPU o, en el caso de IQ2_S, incluso en entornos muy restringidos.
- Clasificacion y extraccion de informacion en ingles con salida estructurada via function calling, aprovechando la alta fidelidad reportada en tool calls.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta la tasa de coincidencia del siguiente token frente al modelo BF16 original (no es un benchmark estandar como MMLU o HumanEval):

| Fichero | Descarga | VRAM | Media | Wikipedia | Codigo | Medicina | Ciencia e ing. | Matematicas | Tool calls |
|---|---|---|---|---|---|---|---|---|---|
| 1.5GB-IQ2_S | 1,5 GB | 1,4 GB | 87,0% | 81,4% | 88,4% | 84,8% | 83,8% | 89,9% | 93,6% |
| 1.6GB-IQ2_M | 1,6 GB | 1,5 GB | 88,9% | 84,0% | 90,0% | 87,0% | 86,3% | 91,4% | 94,5% |
| 1.8GB-IQ3_XXS | 1,8 GB | 1,7 GB | 91,6% | 88,1% | 92,4% | 90,0% | 89,8% | 93,5% | 95,7% |
| 2.1GB-IQ3_M | 2,1 GB | 1,9 GB | 93,8% | 91,2% | 94,4% | 92,6% | 92,6% | 95,1% | 96,9% |
| 2.4GB-IQ4_XS | 2,4 GB | 2,2 GB | No disponible | | | | | | |
| 2.7GB-Q4_K_M | 2,7 GB | 2,5 GB | No disponible | | | | | | |
| 3.0GB-Q5_K_M | 3,0 GB | 2,8 GB | No disponible | | | | | | |

## Requisitos de hardware

- VRAM para el fichero de pesos: de 1,4 GB (IQ2_S) a 2,8 GB (Q5_K_M), mas margen para el contexto y el chat.
- Al ser un modelo denso sin expertos, todos los pesos salvo los embeddings deben caber en GPU para velocidad completa.
- Compatible con tarjetas de consumo: funciona en GPUs de 4 GB o menos con IQ2_S/IQ2_M; con 6-8 GB se recomiendan IQ3_M, IQ4_XS o Q4_K_M.
- GPUs recomendadas: RTX 3060, RTX 4060, RTX 4090 o cualquier GPU con al menos 4 GB de VRAM; en A100/H100 funciona pero es sobredimensionado.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y servidores compatibles con endpoints (Ollama a partir de GGUF, entre otros; no se listan opciones como vLLM/TGI de forma explicita).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Wicked-Dory2.0-4B (WickTrim) | 4,12B denso | No disponible | OpenMDW-1.1 | Hugging Face, GGUF | Cuantizaciones alternativas |
| Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF | 4,12B denso | No disponible | OpenMDW-1.1 (modelo base) | Hugging Face, GGUF | Mejor en Wikipedia en 1,8-3,0 GB segun el autor |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4,12B denso | No disponible | OpenMDW-1.1 | Hugging Face, BF16 | Modelo base de referencia |

## Limitaciones y advertencias

- No es una publicacion oficial de NVIDIA; el autor indica que NVIDIA no respalda esta version.
- Solo soporta ingles; cualquier uso en castellano u otros idiomas degradara la calidad.
- Las cuantizaciones pequenas introducen divergencia medible: IQ2_S reduce la coincidencia media al 87,0% respecto al BF16.
- El autor advierte que, en Wikipedia, las cuantizaciones de Xylolabs son mejores en 1,8, 2,1, 2,7 y 3,0 GB (hasta un 26% menos de error).
- No hay benchmarks estandar (MMLU, HumanEval, GSM8K) publicados; la calidad solo puede inferirse por la fidelidad al BF16.
- Licencia OpenMDW-1.1: revisar el fichero LICENSE antes de uso comercial, ya que no es una licencia estandar abierta tipo Apache/MIT.
- El modelo razona antes de responder (etiquetas think), lo que incrementa la latencia y el consumo de tokens frente a respuestas directas.
- Al ser denso, no ahorra memoria con expertos; si no todos los pesos estan en GPU la velocidad cae.
- Riesgo de alucinacion inherente a modelos de 4B: no se ha publicado informacion sobre sesgos o evaluaciones de seguridad.

## Enlaces

- Pagina en Hugging Face: https://huggingface.co/MouseWurX/Wicked-Dory2.0-4B-Nvidia-GGUF
- Modelo base en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Cuantizaciones alternativas (Xylolabs): https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Informe tecnico WickTrim: https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Codigo WickTrim en GitHub: https://github.com/MouseWurX/WickTrim
- Repositorio Lamplight: https://github.com/MouseWurX/lamplight
- Repositorio Lightsmith: https://github.com/MouseWurX/Lightsmith
- Perfil del autor: https://huggingface.co/MouseWurX
- Video explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Informe Lightwell: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Fichero de licencia: https://huggingface.co/MouseWurX/Wicked-Dory2.0-4B-GGUF/blob/main/LICENSE
- Historial de subidas: https://huggingface.co/MouseWurX/Wicked-Dory2.0-4B-GGUF/commits/main
