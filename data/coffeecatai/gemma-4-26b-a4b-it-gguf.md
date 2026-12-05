# coffeecatai/gemma-4-26b-a4b-it-gguf

## Resumen

Gemma 4 26B-A4B instruct es un modelo de lenguaje de gran tamano desarrollado por Google, distribuido en este repositorio como cuantizaciones GGUF por el usuario coffeecatai. Se trata de la variante instruct (ajustada para seguir instrucciones) de la familia Gemma 4, con una arquitectura de mezcla de expertos (MoE) en la que el modelo cuenta con 26 mil millones de parametros totales y aproximadamente 4 mil millones de parametros activos por token, de ahi la denominacion "A4B".

Este repositorio no contiene los pesos originales, sino conversiones a formato GGUF pensadas para inferencia eficiente en CPU y GPU mediante llama.cpp y herramientas compatibles. Se ofrecen dos variantes: una cuantizacion Q8_0 y una cuantizacion UD-Q4_K_XL con cuantizacion consciente del entrenamiento (QAT, quantization-aware training). Los ficheros de mas de 1 MB estan comprimidos con zstd y deben descomprimirse antes de su uso.

La relevancia de esta publicacion radica en que facilita el despliegue local del modelo en hardware de consumo gracias a la reduccion de precision, manteniendo la licencia Apache 2.0 del modelo base. No obstante, la informacion publicada en el repositorio es muy escasa: no se detallan idiomas, resultados de benchmarks ni instrucciones de uso mas alla de la nomenclatura de los ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun la denominacion A4B del modelo base |
| Parametros totales | 26 mil millones (26B) |
| Parametros activos | aproximadamente 4 mil millones (4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y UD-Q4_K_XL (QAT) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ficheros comprimidos con zstd, extension .zst) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B-it emplea una arquitectura de mezcla de expertos con 26 mil millones de parametros totales y unos 4 mil millones activos por token, lo que permite un coste computacional de inferencia mucho menor que el de un modelo denso del mismo tamano. La variante "it" indica que ha sido ajustada para seguir instrucciones. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas del modelo base.

En cuanto a este repositorio, el trabajo realizado consiste en la conversion de los pesos originales a formato GGUF y su cuantizacion en dos variantes: Q8_0, de alta fidelidad, y UD-Q4_K_XL con QAT, orientada a reducir el espacio en disco y la memoria necesaria con una perdida de calidad controlada. Los ficheros se distribuyen comprimidos con zstd.

## Capacidades

- Generacion de texto y seguimiento de instrucciones, al ser la variante instruct del modelo base.
- Razonamiento y respuesta conversacional multi-turno, segun la naturaleza del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo: gracias a la cuantizacion UD-Q4_K_XL, el modelo puede ejecutarse en equipos con GPU de consumo o incluso en CPU, lo que permite experimentar con un modelo de 26B sin infraestructura de centro de datos.
- Prototipado de asistentes conversacionales: la variante Q8_0 conserva mayor fidelidad respecto a los pesos originales, adecuada para evaluar el comportamiento del modelo antes de pasar a produccion.
- Inferencia en entornos con memoria limitada: la naturaleza MoE con unos 4B de parametros activos reduce el coste por token, lo que resulta util para servir peticiones en hardware modesto mediante llama.cpp.
- Investigacion y evaluacion de cuantizaciones: la disponibilidad de dos variantes (Q8_0 y QAT Q4) permite comparar la degradacion de calidad entre precisiones en tareas concretas.
- Integracion en pipelines offline: al no requerir conexion a servicios en la nube, el modelo puede emplearse en entornos aislados o con requisitos de privacidad estrictos.
- Educacion y experimentacion: sirve como caso practico para estudiar el funcionamiento de un modelo MoE cuantizado y su despliegue con herramientas de codigo abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 13,1 GB en total entre ambas variantes comprimidas. La variante Q8_0 requiere del orden de 26 GB de memoria para los pesos, mientras que la UD-Q4_K_XL ronda los 13-14 GB, aunque estas cifras son estimaciones basadas en el tamano del modelo y no datos confirmados en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: probable para la variante Q4 en GPUs con 16-24 GB de VRAM, si bien no se confirma en la informacion disponible.
- Opciones de despliegue: llama.cpp y herramientas compatibles con GGUF (Ollama, entre otras), dado el formato de los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B it (este repo, GGUF) | 26B | ~4B | no disponible | Apache 2.0 | GGUF |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- La informacion publicada en el repositorio es minima: no se documentan idiomas, contexto, benchmarks ni instrucciones de uso detalladas.
- Los ficheros estan comprimidos con zstd; es necesario descomprimirlos antes de cargarlos en llama.cpp u otras herramientas.
- Al tratarse de una cuantizacion, la variante Q4 puede presentar degradacion de calidad respecto a los pesos originales; la variante Q8_0 reduce este riesgo a costa de mayor memoria.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan medidas de mitigacion especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe revisarse el fichero LICENSE y NOTICE del repositorio y las condiciones del modelo base de Google.
- No se garantiza el soporte ni el mantenimiento del repositorio por parte del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/coffeecatai/gemma-4-26b-a4b-it-gguf
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
