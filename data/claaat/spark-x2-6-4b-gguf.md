# claaat/Spark-X2.6-4B-GGUF

## Resumen
Spark-X2.6-4B-GGUF es la version cuantizada en formato GGUF del modelo base XHToken/Spark-X2.6-4B, publicada por el usuario claaat en Hugging Face. El repositorio ofrece cinco tamanos de cuantizacion (Q3_K_M, Q4_K_M, Q5_K_M, Q6_K y Q8_0) orientados a su uso con llama.cpp, Ollama y LM Studio, con un total de 4.112.079.360 parametros en el modelo original.

El valor diferencial de esta publicacion es el proceso de cuantizacion: el autor emplea una importance matrix optimizada (generada con llama.cpp b13865) en la que las capas sensibles reciben mas bits, reduciendo de forma medible la divergencia KL respecto al modelo original en comparacion con el mix estandar de llama.cpp. Para Q4_K_M, por ejemplo, la distancia frente al original es de 0,0624 frente a 0,1307 del mix habitual, con un tamano de archivo de 2,60 GB.

Es relevante para desarrolladores que necesitan desplegar un modelo de 4B en hardware de consumo o entornos con recursos limitados sin perder fidelidad respecto al modelo original, y que quieren disponer de metricas cuantitativas de esa perdida por cada nivel de cuantizacion. El repositorio ocupa 15,5 GB y su licencia es Apache-2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.112.079.360 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
La model card de este repositorio no describe la arquitectura del modelo original (transformer, MoE, SSM u otra), los datos de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas como RLHF o DPO. Tampoco se indica la longitud de contexto soportada. Toda esa informacion debe consultarse en la model card del modelo base XHToken/Spark-X2.6-4B, que no forma parte de la informacion disponible aqui.

En cuanto a la cuantizacion, el autor emplea llama.cpp (version b13865) y una importance matrix para todos los tamanos por debajo de Q8_0. Para los tamanos de la tabla publicada, se midio el dano provocado por cada matriz y se asignaron mas bits a las capas sensibles. La evaluacion se realizo sobre 20.440 tokens de texto que cubren articulos de Wikipedia, preguntas y respuestas en 7 idiomas, instrucciones en ingles y tareas de Python, y no se uso texto de prueba para generar los archivos. La distancia se midio en procesador mediante divergencia KL, donde 0 significa identico al original.

## Capacidades
- Generacion de texto conversacional, segun el pipeline declarado (`text-generation`) y la etiqueta `conversational`.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Ejecucion local mediante llama.cpp, Ollama y LM Studio.
- Metricas de fidelidad frente al modelo original por cada cuantizacion: distancia KL y porcentaje de siguiente palabra coincidente.
- Soporte multilingue: el conjunto de evaluacion incluye preguntas y respuestas en 7 idiomas, aunque la model card no detalla cuales.
- No se documentan capacidades de vision, audio, tool calling, uso de agentes ni modo de razonamiento en la informacion disponible.

## Casos de uso
- Inferencia local en portatil o estacion de trabajo de consumo: con el archivo Q4_K_M de 2,60 GB, el modelo cabe en GPU consumer de 8 GB de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 o RTX 3070) o incluso en CPU, permitiendo prototipar sin dependencia de un servidor.
- Servicio de generacion de texto en un endpoint HTTP: los archivos GGUF son compatibles con el servidor de llama.cpp, lo que permite exponer una API compatible con OpenAI en entornos sin GPU dedicada.
- Chat conversacional integrado en aplicaciones de escritorio: el modelo se carga directamente en Ollama o LM Studio, lo que encaja con asistentes locales que se distribuyen a usuarios finales sin infraestructura cloud.
- Seleccion de cuantizacion guiada por metricas en un pipeline de despliegue: al disponer de la distancia KL y del porcentaje de coincidencia del siguiente token para cada archivo, un equipo puede elegir el tamano segun la restriccion de memoria disponible y el presupuesto de perdida de fidelidad aceptable.
- Evaluacion comparativa de cuantizaciones en entornos con memoria restringida: los archivos Q6_K (3,38 GB) y Q8_0 (4,38 GB) permiten probar escenarios de casi-baja precision con muy poca divergencia respecto al original (0,0160 y 0,0063 respectivamente).
- Experimentacion academica reproducible sobre cuantizacion: el repositorio documenta explicitamente el proceso de generacion de la importance matrix y las puntuaciones medidas frente al mix estandar de llama.cpp, lo que facilita replicar la metodologia sobre otros modelos de 4B.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica publicada es la fidelidad frente al modelo original tras la cuantizacion, no el rendimiento de la tarea:

| Archivo | Tamano | Distancia al original (KL) | Siguiente palabra igual (%) |
|---|---|---|---|
| Q3_K_M | 2,17 GB | 0,2069 | 80,1% |
| Q4_K_M | 2,60 GB | 0,0624 | 88,8% |
| Q5_K_M | 2,98 GB | 0,0334 | 92,2% |
| Q6_K | 3,38 GB | 0,0160 | 94,6% |
| Q8_0 | 4,38 GB | 0,0063 | 97,1% |

Comparativa del mix propio frente al mix estandar de llama.cpp:

| Tamano | Distancia propio | Distancia mix estandar |
|---|---|---|
| Q3_K_M | 0,2069 | 0,2817 |
| Q4_K_M | 0,0624 | 0,1307 |
| Q5_K_M | 0,0334 | 0,0585 |
| Q6_K | 0,0160 | 0,0207 |

## Requisitos de hardware
- VRAM estimada para inferencia (pesos mas overhead aproximado): Q3_K_M alrededor de 2,2-2,5 GB, Q4_K_M alrededor de 2,6-3 GB, Q5_K_M alrededor de 3-3,4 GB, Q6_K alrededor de 3,4-3,8 GB y Q8_0 alrededor de 4,4-4,8 GB.
- GPU recomendadas: no se especifican; por tamano son suficientes GPUs consumer de 6-8 GB (RTX 3060, RTX 4060, RTX 3070) para Q3_K_M a Q5_K_M, y de 8 GB o mas para Q6_K y Q8_0.
- Cabe en GPU consumer: si, en todas las cuantizaciones listadas, asumiendo 8 GB o mas de VRAM; Q3 y Q4 pueden ir tambien en CPU.
- Opciones de despliegue: llama.cpp (victima recomendada por el autor), Ollama y LM Studio. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponible; la model card indica explicitamente que no se midio la velocidad ni se probaron textos largos.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Cuantizacion Q4_K_M | Licencia | Notas |
|---|---|---|---|---|---|
| claaat/Spark-X2.6-4B-GGUF (este) | 4,11B | no disponible | 2,60 GB, KL 0,0624, 88,8% coincidencia | Apache-2.0 | Mix propio con imatrix ajustada |
| XHToken/Spark-X2.6-4B-GGUF | 4,11B | no disponible | 3,54 GB, KL 0,0972, 86,3% coincidencia | Apache-2.0 | Cuantizacion oficial del autor original |
| XHToken/Spark-X2.6-4B | 4,11B | no disponible | no aplica (pesos originales) | Apache-2.0 | Modelo base sin cuantizar |

No se dispone de comparativas frente a modelos de otros autores de la misma categoria.

## Limitaciones y advertencias
- La metrica de distancia mide la semejanza con el modelo original tras cuantizar, no la calidad de las respuestas.
- No se midio velocidad de inferencia ni se probaron textos largos, por lo que no hay datos de latencia ni de comportamiento con contexto extendido.
- El modelo es solo de texto segun la model card; no hay archivos para imagenes ni audio.
- El autor advierte de que el modelo original puede haber aprendido de los textos publicos de evaluacion, lo que afecta por igual a todos los archivos.
- No es una publicacion oficial de los autores del modelo original; el credito del modelo corresponde a XHToken.
- La longitud de contexto, la arquitectura y los idiomas soportados no estan documentados en la informacion disponible, lo que limita su evaluacion en produccion.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar los terminos del modelo base XHToken/Spark-X2.6-4B en su propia model card.
- Al no existir datos de sesgos ni de tasas de alucinacion en la informacion disponible, no se puede caracterizar su fiabilidad en dominios sensibles.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/claaat/Spark-X2.6-4B-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Cuantizacion oficial del modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF
