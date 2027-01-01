# claaat/Qwen3.5-9B-GGUF

## Resumen

Qwen3.5-9B-GGUF es una colección de ficheros cuantizados en formato GGUF del modelo base Qwen/Qwen3.5-9B, publicada por el usuario claaat. El problema que resuelve es permitir la ejecución del modelo original en hardware de consumo mediante llama.cpp, Ollama y LM Studio, reduciendo el peso de los pesos de aproximadamente 18 GB en precisión de 16 bits (inferido de los 8.953.803.264 parámetros) a un rango de entre 4,68 GB y 9,53 GB según el nivel de cuantización. El modelo base es un transformer denso de 8.953.803.264 parámetros, orientado a generación de texto conversacional.

La relevancia de esta publicación radica en la metodología de cuantización: el autor aplica una matriz de importancia (importance matrix) y redistribuye los bits entre las capas más sensibles, consiguiendo en Q4_K_M una divergencia KL de 0,0194 frente al original, un 35 % inferior a la del mix estándar de llama.cpp del mismo tamaño. Además, publica métricas objetivas de fidelidad (distancia KL y porcentaje de coincidencia en el siguiente token) para cada fichero, lo que facilita decisiones de despliegue informadas.

La ficha cubre únicamente los artefactos GGUF; la arquitectura, el entrenamiento y los benchmarks del modelo base no se detallan en la información proporcionada y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base: Qwen/Qwen3.5-9B, transformer) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No aplica (modelo denso; no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q6_K, Q8_0 (los tres primeros con importance matrix; Q8_0 sin ella) |
| Idiomas soportados | No disponible en la metadata del repositorio; el test de fidelidad usa preguntas y respuestas en 7 idiomas, instrucciones en inglés y tareas de Python |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Tamano por fichero:

| Fichero | Tamano | Distancia KL al original | Coincidencia siguiente token |
|---|---|---|---|
| Qwen3.5-9B-Q3_K_M.gguf | 4,68 GB | 0,0497 | 90,6 % |
| Qwen3.5-9B-Q4_K_M.gguf | 5,68 GB | 0,0194 | 94,1 % |
| Qwen3.5-9B-Q6_K.gguf | 7,36 GB | 0,0078 | 96,5 % |
| Qwen3.5-9B-Q8_0.gguf | 9,53 GB | 0,0032 | 98,4 % |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Qwen/Qwen3.5-9B en los metadatos ni en la model card proporcionada: no se indican tipo de bloque, mecanismo de atención, número de capas, dimensión oculta ni longitud de contexto. Los únicos datos estructurales disponibles son el recuento de parámetros (8.953.803.264), la naturaleza densa del modelo y su uso para generación de texto conversacional.

En cuanto al proceso de cuantización sí hay detalle técnico: los ficheros se generaron con llama.cpp (build b13865) y, para todos los tamaños inferiores a Q8_0, se empleó una importance matrix. El autor midió el daño introducido por cada matriz y asignó más bits a las capas consideradas sensibles. El tamaño Q5_K_M se descartó deliberadamente porque ni su fichero ni el mix estándar de llama.cpp mostraban una ventaja clara de fidelidad respecto a Q4_K_M. La evaluación de fidelidad se realizó sobre 20.440 tokens de texto (artículos de Wikipedia, preguntas y respuestas en 7 idiomas, instrucciones en inglés y tareas de Python), midiendo la divergencia KL respecto al modelo original y el porcentaje de coincidencia en el siguiente token; ningún texto de test se usó para construir los ficheros. Se desconoce si el modelo base incorporó RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Generación de texto conversacional en formato de chat (la metadata incluye la etiqueta `conversational` y el pipeline es `text-generation`).
- Ejecución en llama.cpp, Ollama y LM Studio mediante ficheros GGUF estándar.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- Capacidad multilingüe: el conjunto de evaluación de la cuantización incluye preguntas y respuestas en 7 idiomas, aunque no se enumeran los idiomas soportados oficialmente.
- Capacidad de código en Python: las tareas de Python forman parte del conjunto de evaluación, lo que indica que el modelo base maneja código.
- Capacidad de seguir instrucciones en inglés.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, modo thinking, visión ni audio para estos ficheros; la model card indica explícitamente que el repositorio es solo texto y "no hay fichero para imágenes ni sonido".

## Casos de uso

- Despliegue local en sobremesa con GPU de consumo: con Q4_K_M (5,68 GB) el modelo puede cargarse completo en GPUs de 8 GB de VRAM, cubriendo el caso de uso más habitual de esta publicación: ejecutar un modelo de ~9B de parámetros sin depender de la nube ni de hardware profesional.
- Integración en aplicaciones de chat mediante Ollama: el comando `ollama run hf.co/claaat/Qwen3.5-9B-GGUF:Q4_K_M` permite levantar un endpoint conversacional con una sola instrucción, adecuado para prototipos, herramientas internas y asistentes personales.
- Aplicaciones de escritorio y asistentes locales con LM Studio: al estar buscable por `claaat/Qwen3.5-9B-GGUF` dentro de la interfaz, el modelo es apropiado para usuarios que necesitan un asistente de texto offline con privacidad de datos.
- Validación de calidad de cuantización en pipelines de MLOps: las métricas publicadas (KL y coincidencia de siguiente token por fichero) permiten fijar un umbral de fidelidad aceptable antes de promover una cuantización a producción, por ejemplo exigiendo Q6_K en tareas sensibles y Q4_K_M en tareas generales.
- Generación de código asistida en entornos con RAM/VRAM limitada: dado que el conjunto de evaluación incluye tareas de Python y las cuantizaciones Q3_K_M (4,68 GB) y Q4_K_M (5,68 GB) reducen el peso a menos de un tercio del original, se puede usar como autocompletador o asistente en portátiles.
- Evaluación comparativa de cuantizaciones: el repositorio sirve como referencia metodológica para ingenieros que quieran reproducir el pipeline de importance matrix ajustada en llama.cpp y comparar ficheros propios con el mix estándar del mismo tamaño (los datos de Q3_K_M, Q4_K_M y Q6_K frente al mix estándar están publicados).
- Despliegue en entornos air-gapped o con requisitos de soberanía de datos: al ser Apache-2.0 y funcionar con llama.cpp sin llamadas externas, encaja en escenarios donde los datos no pueden salir de la organización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K ni similares) en la información disponible. Las únicas métricas publicadas son de fidelidad de cuantización frente al modelo original:

| Fichero | Tamano | Distancia KL (menor es mejor) | Coincidencia siguiente token | Mix estándar llama.cpp (distancia KL) |
|---|---|---|---|---|
| Q3_K_M | 4,68 GB | 0,0497 | 90,6 % | 0,0962 |
| Q4_K_M | 5,68 GB | 0,0194 | 94,1 % | 0,0300 |
| Q6_K | 7,36 GB | 0,0078 | 96,5 % | 0,0133 |
| Q8_0 | 9,53 GB | 0,0032 | 98,4 % | No medido |

Comparación con ficheros de `unsloth/Qwen3.5-9B-GGUF` sobre los mismos 20.440 tokens:

| Fichero | Tamano | Distancia KL | Coincidencia siguiente token |
|---|---|---|---|
| Q4_K_M (claaat) | 5,68 GB | 0,0194 | 94,1 % |
| Q4_K_M (unsloth) | 5,68 GB | 0,0305 | 93,2 % |
| UD-Q4_K_XL (unsloth) | 5,97 GB | 0,0226 | 93,7 % |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente el tamaño del fichero más una sobrecarga de contexto y buffers; en la práctica, 5 GB (Q3_K_M), 6 GB (Q4_K_M), 7,5 GB (Q6_K) y 10 GB (Q8_0) de margen.
- GPU adecuadas: cualquier GPU con 8 GB o más de VRAM para Q4_K_M (por ejemplo RTX 3060 Ti, RTX 4060, RTX 4070); 12 GB o más para Q6_K y Q8_0 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080); en hardware de datacenter, A100/H100 no son necesarios para este modelo y solo tendrían sentido por agregación de concurrencia. CPU: ejecución íntegra en RAM es viable en equipos con 8-16 GB.
- Cabe en GPU de consumo: sí, todas las cuantizaciones publicadas caben en GPUs de consumo con 8 GB o más de VRAM, seleccionando el fichero según ese presupuesto (Q3_K_M para 6 GB, Q4_K_M para 8 GB, Q6_K/Q8_0 para 12 GB).
- Opciones de despliegue: llama.cpp (build posterior al 12 de noviembre de 2026, requisito explícito del autor por las matrices unidas del modelo), Ollama, LM Studio y cualquier frontend compatible con GGUF.
- Latencia y throughput: no medidos ni publicados por el autor ("no medimos velocidad").
- Contexto largo: no probado según la documentación ("no probamos textos largos").

## Comparativa con modelos similares

| Modelo / repositorio | Parametros | Contexto | Calidad de cuantizacion (KL Q4_K_M) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| claaat/Qwen3.5-9B-GGUF | 8.953.803.264 | No disponible | 0,0194 | Apache-2.0 | Hugging Face, 0 descargas al momento de la consulta |
| unsloth/Qwen3.5-9B-GGUF | 8.953.803.264 (mismo base) | No disponible | 0,0305 (UD-Q4_K_XL: 0,0226 a 5,97 GB) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B | 8.953.803.264 | No disponible | No aplica (original) | Apache-2.0 | Hugging Face (modelo base oficial) |

## Limitaciones y advertencias

- La distancia KL mide fidelidad respecto al modelo original, no la calidad final de las respuestas; un fichero más fiel no es necesariamente mejor para una tarea concreta.
- No se han medido velocidad de inferencia ni comportamiento en textos largos; las decisiones de producción basadas en contexto extenso requieren pruebas propias.
- Solo texto: no hay ficheros para imágenes, audio ni modalidades adicionales en este repositorio.
- Riesgo de contaminación del conjunto de evaluación: el autor advierte de que el modelo pudo aprender de los textos públicos usados como test, lo que afecta por igual a cada fichero.
- Requisito de versión: es necesario un llama.cpp posterior al 12 de noviembre de 2026; versiones anteriores no pueden leer las matrices unidas del modelo. Esto también puede afectar a wrappers que empaqueten versiones antiguas de llama.cpp.
- Licencia Apache-2.0 heredada del original; uso comercial permitido, pero el crédito del modelo corresponde a los autores de Qwen.
- Publicación no oficial: no es una release de los autores del modelo base, con el riesgo de mantenimiento y soporte que ello implica.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; carece de validación por parte de la comunidad.
- La longitud de contexto y los idiomas oficialmente soportados no están documentados en esta ficha, por lo que no deberían asumirse en producción sin consultar la model card del modelo base.
- La información sobre sesgos del modelo base no está disponible; al tratarse de una cuantización, los sesgos del original se conservan.

## Enlaces

- Repositorio GGUF: https://huggingface.co/claaat/Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantizaciones de referencia para comparación: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
