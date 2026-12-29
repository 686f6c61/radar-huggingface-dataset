# leafiy/mia-punctuation-zh-100m

## Resumen

Mia Punctuation ZH 100M es un modelo de clasificación de tokens en chino desarrollado por el autor leafiy, diseñado para dos tareas complementarias con un único modelo: añadir puntuación a texto chino sin puntuar y corregir la puntuación incorrecta de texto que ya la tiene. Se construye sobre el encoder BERT `hfl/chinese-roberta-wwm-ext` de HFL y cuenta con aproximadamente 100 millones de parámetros, por lo que su huella en disco es de solo 407 MB en fp32.

El modelo resuelve un problema recurrente en pipelines de ASR (transcripción de voz) y en el postprocesado de texto: las salidas de los reconocedores de voz carecen de puntuación y los grandes modelos de lenguaje resultan demasiado costosos para esta tarea. La propuesta de Mia es un modelo pequeño que ofrece F1 superior a un LLM de 27B con prompting en todos los conjuntos de prueba de adición de puntuación, manteniendo la velocidad de procesamiento en CPU (unos 2.900 caracteres por segundo con 8 hilos).

Su relevancia inmediata radica en la combinación de tamaño reducido, velocidad en CPU y licencia Apache-2.0, lo que permite desplegarlo en entornos sin GPU y sustituir llamadas a modelos de lenguaje para esta tarea concreta. La fecha de creación del repositorio es del 29 de diciembre de 2026 y el modelo aún no registra descargas ni interacciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder con una capa de embedding para la puntuación original (10 clases) y salida de 8 clases |
| Parametros totales | Aproximadamente 100 M |
| Parametros activos | No aplicable (no es MoE) |
| Longitud de contexto | Ventana de 400 caracteres con solapamiento entre ventanas |
| Tipos de cuantizacion | Pesos en fp32 (407 MB); no se documentan otras cuantizaciones |
| Idiomas soportados | Chino (zh); los términos y cifras en ingles dentro de texto chino se procesan sin cambios |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del encoder `hfl/chinese-roberta-wwm-ext` (Apache-2.0) y añade una capa de embedding de 10 clases para codificar el estado de la puntuación original en cada posición, seguida de una cabeza de clasificación de 8 clases cuya salida decide qué signo va tras cada carácter: nada, coma, punto, interrogación, exclamación, enumerativa, punto y coma o dos puntos. La arquitectura resultante no genera texto, sino etiquetas por posición, garantizando que los caracteres de la entrada no se modifican.

El entrenamiento se realizó en dos fases con un total de 1,68 millones de tokens y requirió aproximadamente 2,4 horas en una única RTX 3080 Ti: primero se entrena la adición de puntuación y después se incorporan ejemplos con puntuación errónea para aprender a corregir. Los datos provienen del corpus MNBVC (MIT) con deformaciones aplicadas por reglas y, para el caso de microblog chino, de 34.532 pares etiquetados por Qwen3.8-27B que contienen la puntuación original y la versión corregida. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Adición de puntuación a texto chino sin marcas, prediciendo una etiqueta por carácter entre 8 categorías.
- Corrección de la puntuación existente sin necesidad de indicar al modelo si el texto ya estaba puntuado.
- Procesamiento de texto largo mediante ventanas solapadas de 400 caracteres que mantienen coherencia entre fragmentos.
- Respeto de estructuras que no debe alterar: comillas, paréntesis, títulos de libro, puntos suspensivos, rayas, decimales, versiones, URL y numeración de línea.
- Conversión de comas y puntos de medio ancho integrados en texto chino a ancho completo.
- Opciones de control: detección de titulares sin puntuación en textos multilínea (`headings`), lista de palabras protegidas (`words`), rangos de longitud de frase (`min_length`, `max_length`) y ajuste de la agresividad en la modificación de puntuación existente (`keep`).
- Contexto de referencia opcional (`before`, `after`) que no se incluye en la salida.
- Salida con traza de cambios (`edits`) que indica posición, valor anterior y valor posterior de cada modificación.
- Interfaz Python (`Punctuator`) y línea de comandos para procesar archivos línea a línea.

## Casos de uso

- Postprocesado de transcripciones ASR: un sistema de reconocimiento de voz en chino suele devolver texto sin puntuar; Mia añade comas, puntos y puntos de interrogación manteniendo literalmente cada carácter transcrito, y lo hace a unos 2.900 caracteres por segundo en CPU.
- Normalización de subtítulos y guiones: los subtítulos generados automáticamente pueden puntuarse antes de su publicación sin necesidad de GPU y con latencia de milisegundos por frase.
- Limpieza de texto para datasets de entrenamiento: textos provenientes de fuentes heterogéneas pueden normalizarse y corregirse antes de consolidar un corpus, dejando un registro de los cambios efectuados.
- Sustitución de llamadas a LLM en pipelines de revisión: en lugar de enviar cada texto a un modelo de 27B con prompting, el pipeline puede ejecutarse con un modelo de 100 millones de parámetros que obtiene mayor F1 en adición de puntuación, reduciendo coste y latencia.
- Revisión editorial asistida: la funcionalidad de corrección restaura puntuación defectuosa en textos ya escritos; con `keep` ajustado a 1 o 2 se reduce la modificación de marcas ya correctas, lo que encaja en flujos de corrección de pruebas.
- Indexación y búsqueda documental: al separar frases mediante puntuación restaurada, un motor de búsqueda puede indexar por unidades de oración con mayor precisión.
- Herramientas de lectura para accesibilidad: lectores de pantalla y sistemas TTS pueden recibir pausas y entonación mediante los signos añadidos.
- Procesamiento en servidores de bajo coste: con 407 MB de pesos en fp32 y sin dependencia de CUDA, el modelo cabe en contenedores con poca memoria y puede servirse con llamadas HTTP estándar (`endpoints_compatible`).

## Benchmarks y rendimiento

### Adición de puntuación (F1)

| Test | Mia ZH 100M | FireRedPunc 100M | Qwen3.8-27B (prompt) |
|---|---:|---:|---:|
| Preguntas y respuestas, 100 muestras | 0.884 | 0.86 | 0.78 |
| Microblog corto, 100 muestras | 0.706 | 0.65 | 0.70 |
| Microblog largo, 100 muestras | 0.723 | 0.71 | 0.70 |
| Noticias, 100 muestras | 0.870 | 0.74 | 0.83 |
| Microblog concatenado largo, 4 piezas | 0.704 | 0.61 | 0.69 |
| Noticias concatenadas largas, 4 piezas | 0.836 | 0.65 | 0.83 |

### Corrección de puntuación (F1)

| Test | Original | Mia ZH 100M | Qwen3.8-27B (prompt) |
|---|---:|---:|---:|
| Preguntas y respuestas | 0.754 | 0.925 | 0.938 |
| Microblog corto | 0.715 | 0.791 | 0.808 |
| Microblog largo | 0.800 | 0.843 | 0.846 |

Las pruebas proceden del corpus público CDCPP (Liu Pengyuan et al., CCL 2020); los segmentos solapados con el entrenamiento se eliminaron del dataset. La métrica F1 por posición cuenta exclamación como punto y dos puntos como coma, excluyendo comillas, paréntesis y títulos de libro. La columna "Original" refleja la puntuación anotada manualmente frente a la etiqueta de referencia. Los datos de velocidad indican aproximadamente 1.700 caracteres por segundo con 4 hilos de CPU y 2.900 con 8 hilos; el modelo de 27B empleó 61 segundos para un texto de 13.000 caracteres en una configuración con GPU, mientras Mia utilizó menos de 5 segundos en 8 hilos de CPU. Sobre 20.671 caracteres de periódicos y preguntas correctamente puntuados el modelo introdujo 21 cambios, en torno a una edición por cada mil caracteres.

## Requisitos de hardware

- Pesos de 407 MB en fp32; la inferencia no requiere GPU.
- Cabe en cualquier equipo con memoria suficiente para cargar el modelo y procesar ventanas de 400 caracteres, incluidos portátiles y contenedores de 1 GB.
- Velocidad medida: aproximadamente 1.700 caracteres por segundo con 4 hilos y 2.900 con 8 hilos en CPU.
- En GPU (opción documentada mediante `device="cuda"`) no se publican cifras de throughput.
- Formatos de despliegue documentados: librería `transformers` (token-classification), `Punctuator` de la interfaz Python y script de línea de comandos; compatible con endpoints de inferencia (`endpoints_compatible`).
- No se documenta soporte para vLLM, llama.cpp u Ollama; el formato publicado es safetensors, no GGUF.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento (F1 adición de puntuación) | Disponibilidad |
|---|---:|---|---|---|---|
| Mia Punctuation ZH 100M | ~100 M | Ventana de 400 caracteres | Apache-2.0 | 0.704-0.884 según conjunto | Hugging Face, ModelScope, GitHub |
| FireRedPunc | ~100 M | no disponible | no disponible en la información | 0.61-0.86 | Comparado en la model card; disponibilidad no documentada |
| Qwen3.8-27B con prompting | 27 B | no disponible | no disponible | 0.69-0.83 (adición); 0.808-0.938 (corrección) | LLM general, no específico de puntuación |
| mia-punctuation-en-140m | ~140 M | no disponible | Apache-2.0 (mismo autor) | no disponible | Hugging Face; especializado en inglés |

En adición de puntuación, el modelo de 100 millones supera a ambos competidores en todos los conjuntos, con una ventaja media de 3 puntos frente al LLM de 27B y hasta 10 puntos en preguntas y respuestas (0,884 frente a 0,78). En corrección, el LLM de 27B obtiene entre 0,3 y 1,7 puntos más, aunque con un coste computacional incomparablemente mayor.

## Limitaciones y advertencias

- Solo procesa chino; el texto íntegramente en inglés debe ir a `mia-punctuation-en-140m`. Los términos y cifras en ingles embebidos en texto chino sí se mantienen.
- No añade comillas ni títulos de libro; esas marcas se preservan tal como aparecen en la entrada.
- No corrige erratas ni añade o elimina caracteres; únicamente puede modificar la puntuación.
- El espacio de salida se limita a ocho clases: nada, coma, punto, interrogación, exclamación, enumerativa, punto y coma y dos puntos. Otros signos no se generan.
- En textos correctamente puntuados introduce aproximadamente una edición por cada mil caracteres (21 en 20.671), lo que puede ser inaceptable en flujos de revisión estricta; conviene usar el parámetro `keep`.
- El F1 de corrección queda por debajo del LLM de 27B en todos los conjuntos evaluados, con una diferencia de hasta 1,7 puntos en microblog corto.
- El modelo no ha sido validado más allá de los conjuntos CDCPP y las seis pruebas documentadas; no se dispone de evaluación en dominios técnicos, jurídicos o médicos ni de análisis de sesgos.
- Aunque la licencia es Apache-2.0, la model card remite a un archivo `NOTICE` que conviene revisar para conocer las condiciones exactas del uso comercial.
- Aunque se menciona `endpoints_compatible`, los detalles del contrato de API y del esquema de entrada/salida no se documentan, por lo que la integración en producción debe verificarse contra el repositorio.
- El entrenamiento ha utilizado etiquetas generadas por otro modelo (Qwen3.8-27B) en 34.532 pares de microblog, por lo que el modelo puede heredar estilos o sesgos de ese anotador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/leafiy/mia-punctuation-zh-100m
- Repositorio en ModelScope: https://modelscope.cn/models/leafiy2/mia-punctuation-zh-100m
- Repositorio GitHub del proyecto: https://github.com/leafiy/mia
- Modelo base: https://huggingface.co/hfl/chinese-roberta-wwm-ext
- Modelo complementario para inglés: https://huggingface.co/leafiy/mia-punctuation-en-140m
