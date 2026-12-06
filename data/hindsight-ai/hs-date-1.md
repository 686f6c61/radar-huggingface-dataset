# hindsight-ai/hs-date-1

## Resumen

hs-date-1 es un modelo especializado en la extraccion de expresiones temporales a partir de texto libre. Lo desarrolla Hindsight AI para su sistema de memoria y recuperacion de contexto Hindsight, y funciona a traves del paquete Python text2date. No es un modelo generativo de proposito general: es un parser semantico que recibe los bytes UTF-8 de una pregunta (hasta 256 bytes) y emite un codigo de significado corto (hasta 24 tokens) que despues se traduce a fechas concretas mediante logica en Python.

La arquitectura es un transformer encoder-decoder a nivel de byte, con dos convoluciones de reduccion (4x), 6 capas de encoder, 1 capa de decoder, anchura 256 y 4 cabezas de atencion. Con 4,8 millones de parametros y un fichero de 9,7 MB en FP16, esta disenado para ejecutarse en CPU con numpy, sin torch ni GPU, a aproximadamente 1 ms por consulta.

Su relevancia practica esta en la precision: frente a dateparser (la libreria que usaba Hindsight anteriormente), el modelo pasa del 55,9% al 98,7% de exactitud en ingles y reduce drasticamente las fechas falsas positivas (del 24,4% al 1,1%). Cubre 16 idiomas y sabe distinguir cuando una pregunta no contiene ninguna referencia temporal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder a nivel de byte (parser semantico), 2 convoluciones (4x), 6 capas de encoder, 1 capa de decoder, anchura 256, 4 cabezas |
| Parametros totales | 4.831.499 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 bytes de entrada UTF-8; salida de hasta 24 tokens |
| Tipos de cuantizacion | FP16 (pesos publicados); checkpoint FP32 disponible en `training/checkpoint.safetensors` |
| Idiomas soportados | en, zh (simplificado y tradicional), es, de, ar, ja, ko, it, pt, fr, vi, id, th, hi, ru |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16) |
| Vocabulario de salida | 1.271 palabras (`vocab.json`) |
| Entrada | Bytes UTF-8 de la pregunta, hasta 256 |
| Salida | Codigo de significado corto, hasta 24 tokens (p. ej. `week -1`, `last 6 month`, `2025-05 ; 2026-06`, `none`) |
| Libreria | text2date |
| Dataset de entrenamiento | hindsight-ai/hs-date-1-data (940k preguntas) |

## Arquitectura y entrenamiento

El modelo es un encoder-decoder transformer que opera directamente sobre bytes UTF-8, sin tokenizador de subpalabras. Dos capas convolucionales reducen la secuencia a una cuarta parte antes de las 6 capas de encoder; una unica capa de decoder genera el codigo de significado con un vocabulario cerrado de 1.271 palabras. Esta restriccion del espacio de salida es clave: el modelo no escribe fechas, escribe codigos como `week -1` o `2025-05 ; 2026-06`, y es text2date quien los convierte a fechas con Python puro, garantizando el tratamiento correcto de anos bisiestos, longitud de meses e inicio de semana, y resolviendo expresiones relativas respecto al dia en que se formula la pregunta (parametro `anchor`).

El entrenamiento partio de preguntas generadas por un LLM en 16 idiomas (Gemma 4), cada una validada convirtiendo su codigo de vuelta a fechas, mas preguntas de plantilla y ejemplos dificiles en los que el modelo fallaba. Se realizaron 20 pasadas desde cero, seguidas de ajustes finos cortos y una poda de unidades feed-forward no utilizadas. Segun la model card, las correcciones se incorporan siempre via datos de entrenamiento, nunca mediante reglas en el codigo. El dataset completo consta de 940.000 preguntas.

## Capacidades

- Extraccion de expresiones temporales en lenguaje natural: "last week", "上上周", "since March", "the 3rd of last month".
- Deteccion de ausencia de fecha: preguntas como "install Office 2019" o "remind me what June said" devuelven `none` sin falsos positivos.
- Cobertura multilingue en 16 idiomas, incluidos chino simplificado y tradicional, arabe, tailandes, hindi y ruso.
- Soporte de rangos temporales compuestos y multiples (p. ej. `2025-05 ; 2026-06`).
- Resolucion dependiente de la fecha de referencia (`anchor`) y de zona horaria (`tz`).
- Ejecucion en CPU sin dependencias de red, torch ni GPU.
- Integracion como componente de recuperacion en sistemas de memoria (Hindsight recall).
- No soporta tool calling, agentes, vision ni generacion de texto libre; su alcance es exclusivamente el parsing temporal.

## Casos de uso

- Recuperacion aumentada en asistentes de memoria: en un sistema tipo Hindsight, el modelo traduce "que decidi la semana pasada" a un rango de fechas concreto que se usa como filtro en la busqueda de recuerdos almacenados.
- Busqueda documental con filtros temporales: en un motor de busqueda sobre correos o notas, hs-date-1 extrae el rango implicito en la consulta del usuario y lo aplica como metadato de filtrado, evitando que el usuario tenga que introducir fechas a mano.
- Agentes conversacionales multi-turno: al resolver expresiones relativas ("el mes pasado", "hace tres dias") contra la fecha de la conversacion, permite mantener referencias temporales coherentes a lo largo de la sesion.
- Analitica de logs y tickets: extraccion del periodo mencionado en descripciones de incidencias para acotar la ventana de busqueda en sistemas de observabilidad.
- Procesamiento de encuestas y formularios en varios idiomas: normalizacion de respuestas de texto libre con referencias temporales a rangos de fecha estructurados, con soporte para 16 idiomas en un unico modelo de 9,7 MB.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU con numpy a ~1 ms por consulta, es viable en funciones serverless, dispositivos edge o pipelines de alto volumen donde cargar un LLM seria inviable.
- Preprocesamiento en pipelines de LLM: usar hs-date-1 como etapa previa que resuelve la parte temporal de la consulta antes de pasarla a un modelo mayor, reduciendo errores de calculo de fechas.

## Benchmarks y rendimiento

Evaluacion sobre preguntas reservadas (unas 3.000 por idioma). **Exact** = todos los rangos de fecha correctos. **False dates** = fechas detectadas en preguntas que no contienen ninguna.

| Idioma | dateparser exact | hs-date-1 exact | dateparser false dates | hs-date-1 false dates |
|---|---|---|---|---|
| Ingles | 55,9% | 98,7% | 24,4% | 1,1% |
| Chino | 66,9% | 97,7% | 3,1% | 0,4% |
| Chino (tradicional) | 63,4% | 96,9% | 1,8% | 0,6% |
| Espanol | 50,3% | 96,4% | 19,6% | 0,0% |
| Aleman | 48,1% | 97,9% | 18,4% | 0,8% |
| Arabe | 42,2% | 94,6% | 4,3% | 1,1% |
| Japones | 47,0% | 96,2% | 8,9% | 1,6% |
| Coreano | 46,4% | 97,6% | 5,4% | 1,6% |
| Italiano | 49,9% | 96,5% | 10,4% | 1,0% |
| Portugues | 41,4% | 96,7% | 18,3% | 0,7% |
| Frances | 54,2% | 95,6% | 14,2% | 0,9% |
| Vietnamita | 40,4% | 95,0% | 11,3% | 1,3% |
| Indonesio | 40,0% | 95,5% | 21,9% | 1,6% |
| Tailandes | 43,2% | 95,6% | 10,0% | 1,2% |
| Hindi | 46,9% | 95,2% | 16,9% | 1,3% |
| Ruso | 53,3% | 95,4% | 16,9% | 1,0% |
| Tests propios de Hindsight (834) | 91,0% | 98,7% | 5,2% | 1,5% |

Latencia: dateparser entre 0,1 y 16 ms (p95 hasta 57 ms); hs-date-1 aproximadamente 1 ms (p95 1,5 ms).

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo pesa 9,7 MB en FP16 y se ejecuta en CPU con numpy.
- GPU recomendadas: ninguna necesaria. Funciona en cualquier CPU.
- Cabe holgadamente en cualquier dispositivo consumer, incluidos moviles y entornos serverless.
- Opciones de despliegue: paquete Python text2date (incluye los pesos embebidos, sin descarga en tiempo de ejecucion) o carga manual via `huggingface_hub` con la clase `Parser`.
- Latencia: ~1 ms por consulta en CPU (p95 1,5 ms).
- Throughput: no se han publicado cifras de throughput agregado en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Idiomas | Exactitud (ingles) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| hs-date-1 | Parser neuronal byte-level | 4,8M | 16 | 98,7% | MIT | Hugging Face, paquete text2date |
| dateparser | Reglas heuristicas | no aplica | amplio | 55,9% | BSD-3 (segun proyecto) | PyPI |
| LLM de proposito general | Generativo | miles de millones | amplio | no disponible | variable | APIs y pesos abiertos |

Frente a dateparser, hs-date-1 mejora la exactitud en todos los idiomas evaluados y reduce en un orden de magnitud los falsos positivos temporales. Frente a usar un LLM generico para la misma tarea, el modelo especializado ofrece latencia de milisegundos, ejecucion local sin GPU y un espacio de salida cerrado que evita fechas inventadas, a costa de no cubrir capacidades generales.

## Limitaciones y advertencias

- Solo resuelve dias completos: "yesterday at 3pm" devuelve el dia de ayer, sin la hora.
- No reconoce festividades del calendario hindu (Diwali, Holi) ni eventos personales como "my birthday", que devuelven `none`.
- Los idiomas fuera de los 16 entrenados no provocan errores (lee bytes crudos), pero no estan entrenados ni evaluados.
- El modelo emite codigos de significado, no fechas; cualquier uso requiere el paquete text2date para la conversion final.
- La resolucion de expresiones relativas depende de que se proporcione correctamente el parametro `anchor` y, cuando aplique, la zona horaria.
- Riesgo de alucinacion acotado por el vocabulario cerrado de salida, pero pueden producirse codigos incorrectos en expresiones ambiguas o poco frecuentes.
- No se han publicado analisis de sesgos en la informacion disponible.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero se recomienda revisar el texto completo de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hindsight-ai/hs-date-1
- Dataset de entrenamiento: https://huggingface.co/datasets/hindsight-ai/hs-date-1-data
- Repositorio text2date: https://github.com/hindsightai/text2date
- Receta de entrenamiento: https://github.com/hindsightai/text2date/blob/main/TRAINING.md
- Proyecto Hindsight: https://github.com/vectorize-io/hindsight
