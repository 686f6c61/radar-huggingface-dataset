# dev-syncx/code-t5-csv-header

## Resumen

Code T5 csv-header es un ajuste fino de Salesforce/codet5-small (modelo encoder-decoder T5 para codigo, en su variante small de 60,5 millones de parametros) especializado en una tarea muy acotada: localizar la fila de cabecera de un fragmento de CSV. Dado el inicio de un fichero CSV, el modelo devuelve un entero: 0 si la primera fila es cabecera, un indice mayor si la cabecera aparece mas abajo (por ejemplo, tras filas de titulo o notas), o -1 si no encuentra cabecera. Lo publica el usuario dev-syncx con licencia Apache 2.0, hereda la arquitectura T5 de 12 capas (6 encoder + 6 decoder) con atencion completa y decodificacion autoregresiva estandar, con una ventana maxima practica de 512 tokens contando el prefijo de instruccion.

El modelo es relevante no por su rendimiento —no hay benchmarks publicados— sino como ejemplo de ajuste fino ultraespecializado de un transformer pequeno para una subtarea concreta de limpieza y parser de datos. Encaja en pipelines donde los CSV llegan con filas de titulo, cabeceras desplazadas o ausencia de cabecera, y el parser necesita un primer paso barato antes de validar columnas.

Sin embargo, el propio autor lo marca como deprecated: se uso internamente en SyncX de forma limitada, ya no se mantiene, se libera tal cual y sin garantias, y su entrenamiento se hizo con un dataset propietario no publico, aparentemente en ingles y con separadores convencionales. Conviene tratarlo como un modelo de referencia o como base de prototipo, no como componente de produccion sin evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder T5 (CodeT5-small), 6 capas de encoder + 6 de decoder, atencion completa |
| Parametros totales | 60.492.288 (metadatos del Hub: 60,5 M) |
| Parametros activos | No aplica (modelo denso, no es MoE) |
| Longitud de contexto | 512 tokens practicos, incluido el prefijo "Get header row: " |
| Tipos de cuantizacion | No disponibles (el modelo se publica en safetensors FP32/FP16; cuantizaciones GGUF/INT8 no estan provistas por el autor) |
| Idiomas soportados | Ingles en los datos de entrenamiento; el ajuste se limita a CSV |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers), tamano del repo 0,2 GB |
| Modelo base | Salesforce/codet5-small |
| Etiqueta de tarea | text2text-generation (genera un entero como texto) |

## Arquitectura y entrenamiento

La arquitectura es la de CodeT5-small: un transformer encoder-decoder tipo T5 con codificador y decodificador de 6 capas cada uno, dimension oculta de 512, 8 cabezas de atencion, atencion completa (no usa variantes sparse ni linear) y vocabulario compartido de codigo y lenguaje natural de 32.000 tokens. El ajuste fino se realizo sobre un dataset propietario de ficheros CSV que no se ha publicado, con contenido en ingles segun la model card del autor. No hay informacion sobre numero de ejemplos, composicion del dataset, uso de RLHF/DPO (no aplica, T5 es un modelo encoder-decoder pre-entrenado con denoising objetivo) ni sobre tecnicas de decodificacion especulativa o eficiencia adicional.

El formato de entrada es rigido: el texto CSV debe empezar con el prefijo literal "Get header row: " seguido del contenido comenzando por la primera fila del fichero. La salida es texto libre que el usuario debe parsear a entero. La model card advierte que el modelo puede devolver valores fuera de rango o texto no numerico, y que la calidad se degrada con layouts de CSV, idiomas o delimitadores distintos a los de entrenamiento. No hay datos publicados sobre hiperparametros de ajuste fino, epochs, learning rate ni si se uso un esquema de instruccion consistente en todo el dataset.

## Capacidades

- Localizacion de la fila de cabecera en fragmentos de CSV, devolviendo un indice basado en 0 o -1.
- Deteccion de filas de titulo, notas o metadatos previos a la cabecera real (ejemplo de la model card: "Monthly report" y "Generated 2026-01-31" antes de `id,name,amount`).
- Reconocimiento de ausencia de cabecera (devuelve -1 cuando el fichero empieza directamente con datos).
- Generacion de texto libre a traves de T5ForConditionalGeneration, con decodificacion autoregresiva estandar.
- No dispone de tool calling, function calling, soporte de agentes ni razonamiento multi-paso.
- No tiene modo thinking ni etiquetas think.
- No dispone de capacidades de vision, audio ni multimodalidad.
- No esta diseñado para identificar tipos de columna, validar o limpiar datos CSV ni detectar cabeceras que abarcan varias filas.

## Casos de uso

- Preprocesado de CSV en pipelines ETL: antes de cargar un CSV en un dataframe, el modelo indica que fila es la cabecera para que el parser la use con `header=N`; es barato (60 M de parametros) y evita fallos de parsers rigidos ante fichas con titulos.
- Ingesta de ficheros generados por sistemas legacy: CSV que empiezan con lineas de nombre de informe, fecha y usuario antes de la cabecera real; el modelo devuelve el indice 2, 3 o el que corresponda.
- Validacion en notebooks y herramients de analisis: detectar rapidamente si un CSV tiene cabecera o no antes de aplicar heuristica basada en tipos de datos, y marcar ficheros sospechosos para revision manual.
- Clasificacion de ficheros en un data lake: procesar lotes de CSV heterogeneos y emitir un flag sobre cual es la fila de cabecera para que un orquestador decida si los datos son tabulares o necesitan otro tratamiento.
- Prototipos de RAG sobre tablas: al indexar CSV en un sistema de recuperacion, el modelo ayuda a normalizar la estructura de cabecera antes de convertir filas a documentos o embeddings.
- Generacion de datos sinteticos y tests de parsers: usar el modelo como oraculo de referencia (con validacion humana) para etiquetar automaticamente CSV de ejemplo con la cabecera correcta y construir suites de test.
- Evaluacion como base para otros ajustes: al ser un CodeT5-small de 60 M con Apache 2.0, puede servir de punto de partida para fine-tuning en tareas relacionadas de parsing, siempre que se añada un dataset publico propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultados de benchmark publicados para este modelo y recomienda probarlo con los propios ficheros antes de confiar en el. No se proporcionan metricas de precision, recall, exactitud de indice ni latencia.

## Requisitos de hardware

- Memoria de inferencia: el modelo tiene 60,5 millones de parametros, aproximadamente 242 MB en FP32 y 121 MB en FP16; en la practica cabe en menos de 1 GB de VRAM sumando tokenizador y buffers de atencion.
- GPU recomendadas: cualquier GPU moderna; funciona en una NVIDIA T4, L4, A10, RTX 3060, RTX 4090 o incluso en CPU (es un modelo muy pequeno, con 6+6 capas y dimension oculta 512).
- Cabe en GPU de consumo: si, en cualquier GPU consumer con al menos 1-2 GB de VRAM libre; tambien es viable en CPU con `torch` en unos cientos de milisegundos por inferencia.
- Opciones de despliegue: transformers (tal como aparece en la model card), Text Generation Inference (etiqueta `text-generation-inference` presente en el Hub) y cualquier runtime compatible con T5 en formato safetensors; llama.cpp/Ollama no tienen un formato GGUF oficial publicado por el autor, aunque es tecnicamente convertible.
- Latencia y throughput estimados: no disponibles como datos publicados; con 512 tokens de entrada maxima y una salida de hasta 8 tokens, la latencia esperada es baja en GPU y suele estar en el orden de decenas de milisegundos a unos pocos segundos en CPU, pero no hay mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Estado |
|---|---|---|---|---|---|
| dev-syncx/code-t5-csv-header | 60,5 M | 512 tokens | Localizar fila de cabecera en CSV | Apache 2.0 | Deprecated, sin mantenimiento |
| Salesforce/codet5-small (base) | 60,5 M | 512 tokens | Generacion y comprension de codigo, text2text general | Apache 2.0 | Activo |
| Salesforce/codet5-base | 220 M | 512 tokens | Generacion y comprension de codigo | Apache 2.0 | Activo |
| Gpt-4o / Claude / Gemini como modelo general | No aplica (API cerrada) | Decenas de miles de tokens | Deteccion de cabecera via prompt | Comercial | Activo |

La alternativa obvia es usar el propio Salesforce/codet5-small con un prompt o ajustarlo en un dataset propio: el modelo de dev-syncx cubre solo la tarea de cabecera y no se ha comparado publicamente con el base. Para CSV con layouts muy distintos, heuristicos como `csv.Sniffer` de Python o la deteccion basada en tipos de dato suelen ser suficientes y mas predecibles; el modelo aporta valor cuando hay filas de titulo o metadatos previos. Modelos generales via prompt (GPT-4o, Claude, Gemini) resuelven mejor CSV heterogeneos y soportan contextos mucho mas largos, pero tienen coste por token, riesgos de privacidad y no son locales. No hay datos de rendimiento comparativo publicados por el autor.

## Limitaciones y advertencias

- Modelo marcado como deprecated por el autor: no se mantiene, se publica como esta, sin garantias de soporte ni actualizaciones.
- Dataset de entrenamiento propietario y no publico, en ingles; no se puede auditar sesgo ni reproducir el ajuste.
- El modelo puede devolver una fila incorrecta o texto que no sea un entero; siempre hay que validar que la salida es un entero dentro del rango de filas enviadas.
- No hay benchmarks publicados: la utilidad en produccion debe verificarse con un conjunto propio de CSV representativos.
- La fiabilidad decrece con layouts de CSV, idiomas o delimitadores distintos a los de entrenamiento (el autor cita layouts, idiomas y delimitadores diferentes).
- La longitud maxima recomendada es de 512 tokens (incluido el prefijo); entradas mas largas no se cortan pero producen resultados poco fiables.
- Riesgo de alucinacion en la forma de un indice plausible pero incorrecto, especialmente en CSV con cabeceras repetidas o con filas de datos que parecen nombres de columna.
- Uso comercial permitido por Apache 2.0, pero sin garantia de exactitud ni de idoneidad; en procesos automatizados con riesgo de perdida de datos hay que revisar o validar la salida.
- No sirve para identificar tipos de columna, validar datos, limpiar CSV ni detectar cabeceras multirfila.
- Riesgo de que el modelo herede sesgos del pre-entrenamiento de CodeT5 (corpus de codigo, mayoritariamente ingles), relevantes si los CSV contienen contenido no anglosajon.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dev-syncx/code-t5-csv-header
- Modelo base: https://huggingface.co/Salesforce/codet5-small
- Paper de CodeT5 (Wang et al., EMNLP 2021): https://aclanthology.org/2021.emnlp-main.685/
- Contacto del autor: dev@syncx.com
