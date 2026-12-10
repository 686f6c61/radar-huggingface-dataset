# Me-Daniel/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B-GGUF es la versión cuantizada en formato GGUF del modelo Nanbeige4.3-3B, publicada por el usuario Me-Daniel para su uso con llama.cpp. El modelo base lo desarrolla Nanbeige y emplea una arquitectura de transformer con bucles (looped transformer): sus 22 capas se ejecutan dos veces por cada token, de modo que un modelo de 3B realiza el trabajo efectivo de uno de 6B. Esta ficha cubre la cuantización, no el modelo original, y su interés principal reside en que ofrece dos ficheros de muy alta calidad relativa —2,46 GB y 2,07 GB— que superan en fidelidad a cuantizaciones estándar del mismo tamaño.

La relevancia de esta publicación es doble. Por un lado, demuestra que es posible mejorar la relación tamaño/fidelidad mediante una re-codificación selectiva de componentes (embedding, cabeza de salida y atención) a partir de los pesos BF16 con datos de importancia propios, en lugar de aplicar una receta genérica. Por otro, valida el resultado con métricas objetivas de divergencia KL frente al modelo original, con intervalos de confianza del 95 % y con tareas funcionales (tool calling, JSON schema, IFEval, GSM8K), lo que permite decidir con criterio qué fichero usar en producción.

El modelo base tiene 4.169.800.704 parámetros reales según safetensors, licencia Apache 2.0 y está orientado a generación de texto conversacional con soporte de tool calling. La cuantización conserva esa licencia y está pensada para despliegue en entornos con recursos limitados, incluidos dispositivos móviles en el caso del fichero de 2,07 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), 22 capas ejecutadas dos veces por token |
| Parametros totales | 4.169.800.704 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (2,46 GB) e IQ3_S (2,07 GB); el embedding en Q5_K |
| Idiomas soportados | No disponible en la informacion proporcionada (los conjuntos de evaluacion incluyen ingles y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con bucles: las mismas 22 capas se aplican dos veces por cada token, lo que duplica el cómputo efectivo sin duplicar el número de parámetros. Esta decisión de diseño explica que un modelo de aproximadamente 4,17 mil millones de parámetros reales pueda comportarse, según el autor de la cuantización, como uno de 6B en términos de capacidad efectiva. La model card de la cuantización no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO; esa información correspondería a la model card del modelo base, que no se incluye en la información disponible.

El proceso de cuantización sí está documentado con detalle. Para el fichero de 2,46 GB, los pesos de las capas feed-forward se toman bit a bit del Q4_K_M que entrenó Nanbeige, mientras que la cabeza de salida, el embedding y la atención se re-codifican a partir de los pesos BF16 usando datos de importancia propios, con tamaños elegidos midiendo cada cambio. El embedding se codifica en Q5_K porque reside en memoria de CPU y sus bytes no consumen VRAM. Para el fichero de 2,07 GB, la atención se reduce en todas las capas (−52 MB) y las puertas gate y up del feed-forward se elevan en las capas 4 a 17 (+43 MB), lo que deja el fichero 8,6 MB más pequeño que el IQ3_XXS de referencia. La metodología de evaluación fija los textos de prueba antes de construir los ficheros y define la regla de aceptación antes de puntuar.

## Capacidades

- Generación de texto conversacional multi-turno, con modo de razonamiento (thinking) activable; la model card menciona etiquetas think para el modo de pensamiento.
- Tool calling y function calling: evaluado con BFCL v3 simple sobre 200 llamadas a herramientas.
- Generación de salidas estructuradas conformes a JSON Schema: evaluado con 60 esquemas de JSONSchemaBench.
- Seguimiento de instrucciones: evaluado con IFEval sobre 300 prompts en modo estricto.
- Razonamiento matemático: evaluado con GSM8K sobre 300 problemas.
- Capacidades multilingües parciales: los conjuntos de evaluación incluyen Wikipedia en inglés y en chino, y prosa de libros.
- Generación de código: el conjunto de evaluación de código muestra divergencia KL frente al BF16, lo que indica que el modelo base maneja código.
- No se documentan capacidades de visión ni de audio en la información disponible.

## Casos de uso

- Asistentes conversacionales en dispositivos móviles: el fichero IQ3_S de 2,07 GB cabe en la memoria de un teléfono de gama alta y permite ejecutar un modelo de 4,17 mil millones de parámetros con tool calling, JSON y matemáticas dentro del ruido del original; es la opción cuando cada gigabyte cuenta.
- Despliegue en portátiles sin GPU dedicada: el fichero Q4_K_M de 2,46 GB se ejecuta en CPU con llama.cpp y mantiene el seguimiento de instrucciones al nivel del modelo BF16 (IFEval 56,0 % frente a 55,7 %), lo que lo hace apto para asistentes de escritorio locales.
- Automatización de llamadas a herramientas en pipelines internos: con un 85,0 % en BFCL simple y un 83,3 % en JSON schema, el fichero de 2,46 GB puede actuar como planificador de tool calls en flujos de automatización donde no se justifica una GPU de datacenter.
- Extracción de datos estructurados: la conformidad con JSON Schema (83,3 % en el fichero grande) permite usarlo para convertir texto libre en objetos JSON validables en procesos ETL o de ingesta.
- Tutoría y resolución de problemas matemáticos: con un 92,7 % en GSM8K en el fichero de 2,46 GB, es adecuado para asistentes educativos que resuelven problemas aritméticos de varios pasos en local.
- Prototipado rápido de agentes con razonamiento multi-paso: el modo thinking permite cadenas de razonamiento antes de responder, útil para experimentar con agentes en entornos de desarrollo sin coste de API.
- Evaluación comparativa de cuantizaciones: los datos de KL por conjunto (Wikipedia, código, chino, prosa, tool calls) sirven como referencia para decidir qué cuantización usar en un dominio concreto antes de desplegar.

## Benchmarks y rendimiento

Resultados de tareas funcionales en modo greedy y thinking desactivado, según la model card (10 de diciembre):

| Tarea | Original (BF16) | 2,46 GB (Q4_K_M) | 2,07 GB (IQ3_S) | IQ3_XXS (AtomicChat), 2,08 GB | IQ3_M (prithivMLmods), 2,08 GB |
|---|---|---|---|---|---|
| BFCL simple | 86,0 % | 85,0 % | 87,0 % | 85,5 % | 84,5 % |
| JSON schema | 80,0 % | 83,3 % | 85,0 % | 76,7 % | 83,3 % |
| IFEval | 55,7 % | 56,0 % | 45,7 % | 50,0 % | 48,7 % |
| GSM8K | 91,7 % | 92,7 % | 91,0 % | 90,3 % | 89,3 % |

Divergencia KL media frente al BF16 en texto retenido (16 ventanas de 2.048 tokens por conjunto; menor es mejor):

| Conjunto | 2,46 GB | IQ4_XS (2,48 GB) | 2,07 GB | IQ3_XXS (2,08 GB) | IQ3_M (2,08 GB) |
|---|---|---|---|---|---|
| Wikipedia ingles | 0,168 | 0,195 | 0,383 | 0,423 | 0,449 |
| Codigo | 0,211 | 0,250 | 0,490 | 0,477 | 0,575 |
| Wikipedia chino | 0,287 | 0,319 | 0,697 | 0,710 | 0,875 |
| Prosa de libros | 0,120 | 0,166 | 0,303 | 0,323 | 0,346 |
| Chats con tool calls | 0,214 | 0,284 | 0,600 | 0,593 | 0,722 |
| Tool calls escritos por el modelo | 0,015 | 0,021 | 0,043 | 0,052 | 0,055 |
| Chat escrito por el modelo (thinking on) | 0,033 | 0,051 | 0,096 | 0,115 | 0,114 |
| Mismo token superior que BF16 (documentos) | 81–91 % | 79–90 % | 69–86 % | 68–85 % | 67–85 % |

El fichero de 2,46 GB presenta entre un 12 % y un 36 % menos de KL que el IQ4_XS en los siete conjuntos, con todos los intervalos del 95 % por debajo de la paridad. En respuestas generadas por el propio modelo, su KL es 0,64 veces la del IQ4_XS en 24 prompts de tool calling (0,53–0,79) y 0,65 veces en 42 prompts de chat (0,62–0,70). El fichero de 2,07 GB queda entre un 3,6 % y un 16,4 % por debajo del IQ3_XXS en los conjuntos donde la mejora es significativa, y empata en código, chino y chats con tool calls.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M de 2,46 GB requiere aproximadamente 2,5 GB de VRAM para los pesos en GPU, más la caché KV; el IQ3_S de 2,07 GB requiere unos 2,1 GB. El embedding en Q5_K reside en CPU y no consume VRAM.
- GPU de consumo: ambos ficheros caben en GPUs de consumo con 4 GB o más de VRAM, como la RTX 3050, la GTX 1650 o la RTX 4060; el fichero pequeño está pensado explícitamente para teléfonos.
- GPU de datacenter: A100, H100 y L40S pueden ejecutar el modelo con holgura, aunque su tamaño hace que el despliegue tenga más sentido en entornos de borde o en CPU.
- Despliegue: llama.cpp es la librería de referencia; también es compatible con Ollama y con servidores compatibles con la API de endpoints (la etiqueta endpoints_compatible aparece en el repositorio).
- Latencia y throughput: no disponibles en la información proporcionada.
- CPU: el fichero de 2,46 GB puede ejecutarse íntegramente en CPU en portátiles modernos, con el embedding en memoria del sistema.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-GGUF (2,46 GB) | 4,17 B reales, 22 capas x2 | No disponible | Apache 2.0 | GGUF | Menor KL que IQ4_XS en los siete conjuntos evaluados |
| Nanbeige4.3-3B-GGUF (2,07 GB) | 4,17 B reales, 22 capas x2 | No disponible | Apache 2.0 | GGUF | Menor KL que IQ3_XXS en la mayoría de conjuntos; IFEval cae 10 puntos |
| IQ4_XS de maternion (2,48 GB) | Mismo modelo base | No disponible | Apache 2.0 | GGUF | Referencia de cuantización estándar a 4 bits |
| IQ3_XXS de AtomicChat (2,08 GB) | Mismo modelo base | No disponible | Apache 2.0 | GGUF | Referencia de cuantización estándar a 3 bits |
| IQ3_M de prithivMLmods (2,08 GB) | Mismo modelo base | No disponible | Apache 2.0 | GGUF | Peor KL que las otras dos opciones de 2 GB en la mayoría de conjuntos |

No se dispone de datos para comparar con modelos de otros desarrolladores del mismo tamaño, como Qwen2.5-3B o Llama-3.2-3B, en la información proporcionada.

## Limitaciones y advertencias

- El fichero de 2,07 GB pierde capacidad de seguimiento de instrucciones: cae 10 puntos en IFEval respecto al original (45,7 % frente a 55,7 %) y la model card advierte de que sigue peor las instrucciones de formato.
- En el fichero de 2,07 GB, la mejora frente al IQ3_XXS no es significativa en código, chino y chats con tool calls, ya que los intervalos de confianza incluyen la paridad.
- La model card no documenta sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas del modelo base; esa información no está disponible en la fuente consultada.
- La longitud de contexto no se especifica, lo que impide planificar despliegues con ventanas largas sin consultar la model card del modelo base.
- El repositorio de la cuantización tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados reportados.
- Los benchmarks de tareas se ejecutaron en modo greedy y con thinking desactivado; el rendimiento con thinking activado no se reporta en términos de exactitud, solo de KL.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y las condiciones del modelo base Nanbeige4.3-3B antes de producción.
- El modelo es una cuantización, no un modelo nuevo: hereda cualquier limitación del original y añade la degradación propia de la compresión.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/Me-Daniel/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Cuantización IQ4_XS de referencia (maternion): no disponible en la información proporcionada
- Cuantización IQ3_XXS de referencia (AtomicChat): no disponible en la información proporcionada
- Cuantización IQ3_M de referencia (prithivMLmods): no disponible en la información proporcionada
- Papers, blogs o demos adicionales: no disponibles en la información proporcionada
