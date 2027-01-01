# claaat/Phi-4-mini-instruct-GGUF

## Resumen

`claaat/Phi-4-mini-instruct-GGUF` es una recopilacion de cuantizaciones GGUF del modelo `microsoft/Phi-4-mini-instruct`, generadas por el usuario claaat para su uso en llama.cpp, Ollama y LM Studio. El modelo base pertenece a la familia Phi-4 de Microsoft y cuenta con 3.836.021.856 parametros (aproximadamente 3,8 mil millones). Esta publicacion no es una version oficial de Microsoft, sino una conversion comunitaria con licencia MIT.

La propuesta diferencial del autor es un proceso de cuantizacion con matriz de importancia (imatrix) optimizada, en el que se midio la "distancia" respecto al modelo original (divergencia KL) y se asigno mas bits a los tensores mas sensibles. Segun la model card, el archivo Q5_K_M (2,81 GB) queda mas cerca del original que un Q6_K convencional (3,16 GB), lo que permite reducir el espacio en disco manteniendo mayor fidelidad.

El repositorio ocupa 14,7 GB e incluye archivos desde 2,12 GB (Q3_K_M) hasta 4,08 GB (Q8_0). El modelo esta orientado a generacion de texto conversacional y es relevante para desarrolladores que quieren ejecutar un modelo de ~3,8B parametros en hardware modesto con un compromiso bien documentado entre tamano y fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: microsoft/Phi-4-mini-instruct) |
| Parametros totales | 3.836.021.856 (~3,8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (imatrix para todos los tamanos inferiores a Q8_0) |
| Idiomas soportados | no disponible (la evaluacion de calidad del autor uso texto en 7 idiomas, sin especificar cuales) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la informacion proporcionada. Se conoce unicamente el numero de parametros (3.836.021.856) y que el modelo esta etiquetado como `conversational` y orientado a generacion de texto. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

En cuanto al proceso de cuantizacion, el autor empleo llama.cpp (build b13865) con una matriz de importancia para todos los tamanos inferiores a Q8_0. Para cada tamano se midio el "dano" de la matriz y se asignaron mas bits a los tensores sensibles. La evaluacion se realizo sobre 20.440 tokens de texto (articulos de Wikipedia, preguntas y respuestas en 7 idiomas, instrucciones en ingles y tareas de Python), sin usar texto de prueba para construir los archivos. La metrica "distancia" corresponde a divergencia KL respecto al original (menor es mejor) y se acompana de la tasa de coincidencia en la siguiente palabra.

Comparativa de distancia reportada por el autor:

| Tamano | Archivo propio | Mezcla usual de llama.cpp |
|---|---|---|
| Q3_K_M | 0,1249 | 0,1523 |
| Q4_K_M | 0,0537 | 0,0788 |
| Q5_K_M | 0,0246 | 0,0482 |
| Q6_K | 0,0162 | 0,0428 |

Frente a los archivos de `unsloth/Phi-4-mini-instruct-GGUF`, el autor reporta: Q3_K_M 0,2524 (73,5% misma siguiente palabra); Q4_K_M 0,0763 (84,3%); Q5_K_M 0,0452 (86,9%); Q6_K 0,0374 (87,7%).

## Capacidades

- Generacion de texto conversacional en formato instruct.
- Razonamiento y respuesta a instrucciones en ingles y otros idiomas (el test del autor incluye QA en 7 idiomas no especificados).
- Generacion y resolucion de tareas de codigo en Python (incluidas en la evaluacion de fidelidad del autor).
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible` segun los tags).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Cualquier capacidad especial (thinking mode, vision, audio): no disponible; la model card indica explicitamente "Text only: there is no file for pictures or sound here".

## Casos de uso

- Ejecucion local en portatiles y equipos de sobremesa: los archivos Q3_K_M (2,12 GB) y Q4_K_M (2,49 GB) caben en GPU de consumo de 6-8 GB de VRAM y permiten un asistente conversacional offline sin dependencia de la nube, dado que el modelo tiene ~3,8B parametros.
- Asistencia a la programacion en entornos con recursos limitados: el Q5_K_M (2,81 GB) mantiene una distancia de 0,0246 respecto al original y la evaluacion del autor incluyo tareas de Python; puede usarse como autocompletado conversacional o generador de scripts dentro de editores que integren llama.cpp u Ollama.
- Prototipado rapido de chat con Ollama: con el comando `ollama run hf.co/claaat/Phi-4-mini-instruct-GGUF:Q4_K_M` se obtiene un modelo conversacional listo para usar en minutos, util para demos y pruebas internas.
- Integracion en LM Studio para investigacion cualitativa: la disponibilidad del repo en LM Studio (busqueda `claaat/Phi-4-mini-instruct-GGUF`) facilita pruebas de prompt y comparativas de cuantizacion sin infraestructura adicional.
- Pipelines de generacion de texto en CPU: el formato GGUF esta pensado para llama.cpp y permite desplegar el modelo en servidores sin GPU cuando la latencia no es critica.
- Evaluacion de compromiso tamano/calidad en cuantizaciones: las metricas de divergencia KL y coincidencia de siguiente palabra publicadas por el autor permiten auditar el impacto de cada cuantizacion antes de decidir el archivo a desplegar, algo poco comun en repos de GGUF comunitarios.
- Seleccion de respuestas en entornos multilingues: el autor valido la cuantizacion con QA en 7 idiomas, lo que sirve como indicio de que la cuantizacion no degrada de forma desproporcionada el comportamiento multilingue, si bien la model card no enumera los idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa publicada es la fidelidad de la cuantizacion respecto al modelo original, descrita en la seccion de arquitectura.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato medido; por tamano de archivo, el Q3_K_M (2,12 GB) y el Q4_K_M (2,49 GB) deberian utilizarse con GPUs de 6-8 GB de VRAM, el Q5_K_M (2,81 GB) y el Q6_K (3,16 GB) con GPUs de 8-12 GB, y el Q8_0 (4,08 GB) con GPUs de 12 GB o superiores. (Estimacion por tamano de pesos, no una medicion del autor.)
- GPU recomendadas: no disponible; no se indican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabida en GPU de consumo: comprobado el autor solo por tamano de archivo; cabe el Q4_K_M en GPUs de 8 GB y el Q8_0 en GPUs de 12 GB o superiores (valoracion razonada, no medida).
- Opciones de despliegue: llama.cpp, Ollama y LM Studio (soportadas explicitamente). vLLM y TGI no se mencionan, aunque el modelo base esta en formato safetensors con esos frameworks disponibles.
- Latencia y throughput estimados: no disponible; la model card indica explicitamente "We did not measure speed, and we did not test long texts."

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Distancia KL Q4_K_M |
|---|---|---|---|---|---|
| claaat/Phi-4-mini-instruct-GGUF | ~3,8B | no disponible | MIT | GGUF | 0,0537 |
| unsloth/Phi-4-mini-instruct-GGUF | ~3,8B | no disponible | MIT (modelo base) | GGUF | 0,0763 |
| microsoft/Phi-4-mini-instruct (original) | ~3,8B | no disponible | MIT | safetensors | 0 (referencia) |

Los tres repositorios comparten el mismo modelo base; la diferencia es la cuantizacion. La model card solo compara directamente con la version de unsloth en terminos de distancia y coincidencia de siguiente palabra. No se han proporcionado datos de rendimiento de tareas que permitan comparar con modelos de distinto origen y tamano como Qwen 2.5 3B o Llama 3.2 3B.

## Limitaciones y advertencias

- La metrica de "distancia" solo indica proximidad al modelo original; no mide la calidad de las respuestas. El propio autor lo advierte.
- No se midio velocidad de inferencia ni comportamiento con textos largos.
- Modelo solo de texto: no hay archivos para imagen ni audio.
- La calidad de la cuantizacion puede verse afectada si el modelo base aprendio de los textos de prueba publicos (limitacion reconocida por el autor).
- No es una version oficial de Microsoft; el credito del modelo corresponde a sus autores originales.
- Posible riesgo de alucinacion inherente a un modelo de 3,8B parametros; no hay datos especificos en la model card.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible (no se especifica la longitud de contexto ni los idiomas exactos soportados).
- Restricciones de licencia: MIT, uso comercial permitido bajo los terminos del modelo base; el autor no anade restricciones.
- En produccion conviene usar llama.cpp build b13865 o posterior, ya que los archivos se generaron con esa version.
- Aviso adicional: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria de los resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/claaat/Phi-4-mini-instruct-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Cuantizacion alternativa: https://huggingface.co/unsloth/Phi-4-mini-instruct-GGUF
