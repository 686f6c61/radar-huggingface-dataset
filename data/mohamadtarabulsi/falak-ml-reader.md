# mohamadtarabulsi/falak-ml-reader

## Resumen

Falak ML reader es un modelo encoder de 150 millones de parámetros derivado de Ettin 150M (jhu-clsp) y ajustado por mohamadtarabulsi para una tarea muy concreta: dada una pregunta en inglés sobre un conjunto de datos tabular, identificar qué columna de la tabla contiene la respuesta. El modelo se distribuye en un único archivo `reader.onnx` de 197 MB con pesos cuantizados a 8 bits y se integra en la herramienta Falak ML, que lo emplea para sugerir el objetivo de tareas como previsión o clasificación sobre CSV.

Su relevancia radica en que sustituye el uso de un modelo de lenguaje grande para la fase de comprensión de la pregunta por un encoder pequeño ejecutable en CPU, sin tarjeta gráfica y sin conexión a internet, con latencias inferiores al segundo. El autor reporta una precisión del 77 % en la primera columna sugerida sobre 256 preguntas de 128 tablas no vistas, frente al 82 % de Qwen3.5-9B, que ocupa 6,6 GB. La licencia Sustainable Use License 1.0 permite uso profesional pero prohíbe la reventa.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (Ettin 150M) con cabeza de lectura de columnas |
| Parametros totales | 150M (modelo base jhu-clsp/ettin-encoder-150m) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (pesos cuantizados en `reader.onnx`) |
| Idiomas soportados | EN |
| Licencia | Sustainable Use License 1.0 (Ettin bajo MIT) |
| Formato de pesos | ONNX (`reader.onnx`) |

## Arquitectura y entrenamiento

El modelo parte del encoder Ettin 150M y se ajusta para una tarea de selección de columna a partir de tres señales de entrada: el nombre del archivo, los nombres de las columnas y tres valores de cada columna. La salida permite ordenar las columnas candidatas por probabilidad, de modo que Falak ML puede entrenar con las tres primeras y señalar su nivel de confianza.

El conjunto de entrenamiento procede de tablas públicas de Hugging Face con licencias permisivas, en concreto 20.840 preguntas generadas por Qwen3.5-9B sobre 6.384 tablas. Las 128 tablas utilizadas para validación quedaron fuera de ese conjunto. No se documenta en la información disponible el uso de RLHF, DPO ni el número de tokens de pretraining.

## Capacidades

- Vinculación de pregunta a columna en tablas tabulares: enlaces de una pregunta en inglés con la columna que la responde.
- Ranking de candidatas: devuelve orden de las tres columnas más probables y una indicación de confianza.
- Inferencia en CPU y sin conexión: el archivo ONNX de 197 MB funciona sin tarjeta gráfica y sin internet.
- Latencia inferior a un segundo para una pregunta.
- Procesamiento de metadatos tabulares: nombre de archivo, nombres de columnas y tres valores por columna.
- Capacidades multilingües: únicamente inglés, según lengua declarada.
- Tool calling, agentes y razonamiento multi-paso: no disponible; el modelo está especializado en una única tarea.

## Casos de uso

- Automatización de tareas de previsión sobre CSV: Falak ML ejecuta `falak-ml customers.csv "who will leave?"` y usa este modelo para determinar la columna objetivo de la previsión, iterando después con las tres primeras sugerencias cuando la confianza es baja.
- Asistente de análisis exploratorio en local: un investigador lanza una pregunta sobre un CSV y el modelo señala la columna relevante sin depender de una API externa ni de conexión a internet.
- Entornos con recursos limitados o sin GPU: al ejecutarse en ONNX sobre CPU con 197 MB, permite integrar la selección de columnas en portátiles, contenedores ligeros o portátiles sin aceleración gráfica.
- Triaje de peticiones de usuario en BI: en una plataforma de cuadros de mando, se usa como primer paso para mapear una pregunta en lenguaje natural a una columna concreta antes de invocar una herramienta más pesada de análisis.
- Automatización de procesos de limpieza de datos: el modelo identifica que columna es la relevante en un fichero de clientes, facturas o inventario y alimenta pipelines de validación o etiquetado.
- Integración en pipelines de CI/CD de datos: se introduce como paso de sanity check que verifica que una tabla recién ingerida tiene columnas coherentes con las preguntas de negocio esperadas.
- Preprocesado de preguntas en agentes de datos: el modelo actúa como filtro rápido de bajo coste que reduce el espacio de búsqueda antes de pasar la consulta a un LLM de mayor capacidad.

## Benchmarks y rendimiento

| Subconjunto | Preguntas | Primera columna correcta | Entre las tres primeras |
|---|---:|---:|---:|
| Todas las preguntas | 256 | 77 % | 88 % |
| Confianza > 90 % | 179 | 90 % | 96 % |
| Menos seguro | 77 | 45 % | 68 % |
| Qwen3.5-9B (comparativa) | mismas 256 | 82 % | 95 % |

Datos sobre 128 tablas públicas no vistas, con unas 16 columnas por tabla, y preguntas generadas por otro modelo de lenguaje. El archivo de Falak ML reader ocupa 197 MB frente a los 6,6 GB de Qwen3.5-9B.

## Requisitos de hardware

- Inferencia en CPU: es el modo previsto; el archivo ONNX con pesos de 8 bits tiene 197 MB y no necesita GPU.
- VRAM estimada para ejecución en GPU: no disponible.
- GPU recomendadas: no disponibles porque el modelo está pensado para CPU.
- Cabe en un portátil sin GPU y en contenedores reducidos (197 MB de pesos).
- Opciones de despliegue: ONNX Runtime o integración vía Falk ML; vLLM, llama.cpp, Ollama y TGI no se contemplan para este formato y modelo.
- Latencia: inferior a un segundo por pregunta en CPU, según el autor.
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión reportada (1.ª columna / top 3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Falak ML reader | 150M (8 bits) | No disponible | 77 % / 88 % | Sustainable Use License 1.0 | Hugging Face (197 MB ONNX) |
| Qwen3.5-9B | 9B | No disponible | 82 % / 95 % | No disponible en la información | 6,6 GB |
| Ettin 150M base | 150M | No disponible | No aplica (encoder preentrenado) | MIT | Hugging Face |

## Limitaciones y advertencias

- Las preguntas de entrenamiento y evaluación están en inglés; no hay soporte verificado para castellano u otros idiomas.
- Solo lee el nombre del archivo, los nombres de las columnas y tres valores por columna; nombres como `x17` no aportan información útil y degradan la precisión.
- Las preguntas pueden encajar en varias columnas; el autor recomienda usar las tres primeras y mostrar cuándo el modelo no está seguro (en el subconjunto con confianza menor al 90 %, la precisión en la primera columna baja al 45 %).
- Riesgo de error elevado fuera de la distribución de tablas vistas; el autor no reporta métricas de calibración adicionales.
- Sesgos no documentados en la información disponible.
- La licencia Sustainable Use License 1.0 permite uso profesional pero prohíbe la reventa; el código de Ettin bajo MIT se incluye en `LICENSE-ettin`.
- El modelo solo realiza selección de columna; no responde preguntas ni genera texto, por lo que debe combinarse con otras herramientas para producir resultados analíticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mohamadtarabulsi/falak-ml-reader
- Repositorio y licencia de Falak ML: https://github.com/mohamadtarabulsi/falak-ml
- Licencia: https://github.com/mohamadtarabulsi/falak-ml/blob/main/LICENSE
- Modelo base Ettin 150M: https://huggingface.co/jhu-clsp/ettin-encoder-150m
