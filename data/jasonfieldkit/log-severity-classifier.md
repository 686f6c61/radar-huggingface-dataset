# jasonfieldkit/log-severity-classifier

## Resumen

`jasonfieldkit/log-severity-classifier` es un clasificador de texto experimental que asigna a cada línea de log una de tres etiquetas: `error`, `warning` o `info`. Lo publica el usuario `jasonfieldkit` en Hugging Face y no es una red neuronal: se trata de un modelo multinomial de naive Bayes de tamano minimo, entrenado sobre frases sinteticas generadas a partir de plantillas escritas a mano.

El objetivo declarado es un primer triaje aproximado de salidas sin nivel asociado (scripts de shell, cron antiguos, subprocesos capturados), de modo que los fallos probables queden arriba en la lista. Es un ejemplo didactico de clasificacion de texto, no un sustituto de registrar niveles en origen. Sus pesos viven en un unico fichero JSON legible y el predictor solo requiere la biblioteca estandar de Python.

Su relevancia es practica y acotada: ilustra el ciclo completo de un clasificador de texto (tokenizacion, conteo por clase, suavizado add-one, log-probabilidades) en un formato auditable sin dependencias. No hay datos de arquitectura neuronal, parametros en el sentido habitual ni contexto, porque no es un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Naive Bayes multinomial (bolsa de palabras, sin orden) |
| Parametros totales | No aplica (modelo estadistico; vocabulario de 103 palabras con log-probabilidades por clase) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (clasifica una linea de texto de forma independiente) |
| Tipos de cuantizacion | No disponible (pesos en JSON de texto legible) |
| Idiomas soportados | Ingles unicamente |
| Licencia | No disponible |
| Formato de pesos | JSON (`model.json`) |

## Arquitectura y entrenamiento

El modelo es un naive Bayes multinomial clasico. El preprocesado pasa el texto a minusculas y lo divide en secuencias de letras de la `a` a la `z`, descartando numeros y puntuacion. Sobre ese vocabulario de 103 palabras se calculan las probabilidades por palabra y clase con suavizado add-one, junto con las probabilidades a priori de cada clase. La inferencia suma los logaritmos de las probabilidades de las palabras presentes y elige la clase con mayor suma; si ninguna palabra de la linea aparece en el vocabulario, devuelve `unknown` con un guion en lugar de forzar una de las tres etiquetas.

Los datos de entrenamiento son sinteticos: nueve plantillas de frase por clase, rellenadas con nombres de componente (base de datos, planificador, cargador) y sustantivos (peticion, lote). Tras eliminar duplicados quedan 360 frases unicas, divididas al azar en 288 de entrenamiento y 72 de prueba. No hay RLHF, DPO ni ajuste fino adicional. Los ficheros distribuidos son `model.json` (priors, log-probabilidades y patron de tokenizacion), `predict.py` (carga y clasifica) y `train_data.tsv` (frases marcadas como `train` o `test`).

## Capacidades

- Clasificacion de una linea de log en `error`, `warning` o `info`, con la probabilidad asociada a la etiqueta elegida.
- Deteccion de entrada fuera de vocabulario: devuelve `unknown` en lugar de asignar una clase.
- Uso por linea de comandos (`python3 predict.py "texto" ...`) con salida separada por tabuladores: etiqueta, probabilidad y texto original.
- Uso como biblioteca Python mediante `predict(text)`, que devuelve la etiqueta y un diccionario de probabilidades, o `(None, {})` si la entrada es desconocida.
- Filtrado de ficheros de log por umbral de probabilidad, segun el ejemplo de la model card.
- Sin dependencias externas: solo la biblioteca estandar de Python.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Triaje previo de logs sin nivel: pasar las lineas de un script de shell o de un cron antiguo por el clasificador para separar las que probablemente son fallos y revisarlas primero, aprovechando que el modelo no necesita infraestructura ni dependencias.
- Filtrado rapido de ficheros de log: el ejemplo de la model card recorre un fichero y conserva solo las lineas clasificadas como `error` con probabilidad superior a 0,8, util para reducir el volumen antes de una inspeccion manual.
- Etiquetado asistido en pipelines de ingestion: usar la salida como etiqueta preliminar en un colector de logs y marcar las lineas para revision humana cuando la probabilidad sea baja o la etiqueta sea `unknown`.
- Material didactico: el modelo cabe entero en un JSON y el predictor en un fichero, lo que permite leer el ciclo completo de entrenamiento e inferencia de un naive Bayes sin librerias de machine learning.
- Base para reentrenamiento con datos propios: la model card indica que el metodo se reimplementa en pocas lineas (contar palabras por clase, sumar uno, tomar logaritmos, sumar y elegir el maximo), por lo que sirve de plantilla para etiquetar unas cientos de lineas reales y reentrenar.
- Clasificacion de mensajes cortos en ingles: funciona razonablemente en frases breves del dominio cubierto por las plantillas, como mensajes de conexion, reintentos o arranque de workers.

## Benchmarks y rendimiento

Datos publicados en la model card (clasificacion en tres clases):

| Prueba | Tamano | Precision | Comentario |
|---|---|---|---|
| Test aleatorio de las mismas plantillas | 72 frases | 100 % | Poco informativo: mismas plantillas que el entrenamiento |
| Plantillas completas retenidas (dos por clase) | 71 frases | 24 % | Equivalente a azar entre tres clases; metrica realista |
| Mensajes escritos a mano por el autor | 10 mensajes | 90 % (9/10) | El fallo fue "login attempt blocked", devuelto como `unknown` |

La propia model card recomienda tomar el 24 % como referencia realista para logs con una formulacion distinta de las plantillas.

## Requisitos de hardware

- VRAM: no aplica; el modelo no usa GPU. Los pesos son un JSON de texto y el calculo es aritmetico sobre un vocabulario de 103 palabras.
- GPU recomendadas: ninguna; funciona en CPU.
- Cabe en cualquier maquina con Python 3, incluidos equipos de gama baja y contenedores minimos.
- Opciones de despliegue: ejecucion directa con `python3 predict.py` o importacion de `predict` desde Python. No hay integracion con vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles como cifras publicadas; al ser un naive Bayes sobre 103 palabras, el coste por linea es despreciable frente a cualquier modelo neuronal.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Como referencia conceptual, un clasificador de logs en produccion suele resolverse con modelos de lenguaje pequenos ajustados o con clasificadores supervisados entrenados sobre logs reales; este modelo se distingue por su ausencia total de dependencias y su trazabilidad, a costa de un dominio muy limitado.

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| log-severity-classifier | Naive Bayes multinomial, 103 palabras | No aplica | 24 % en plantillas retenidas | No disponible | Hugging Face, 0 descargas |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo ingles y solo las pocas centenares de formulaciones vistas en las plantillas; el rendimiento cae al nivel del azar con frases nuevas (24 % en la prueba de plantillas retenidas).
- No modela orden de palabras ni negacion: "no errors found" puede leerse como un problema.
- El tokenizador descarta numeros y puntuacion, de modo que las trazas de pila, los logs JSON estructurados y los codigos como estados HTTP pierden la informacion que les da sentido.
- Las probabilidades son sobreconfiadas, como es habitual en naive Bayes, y no deben interpretarse como calibradas.
- Sesgos: no hay evaluacion de sesgos; el vocabulario y las plantillas son sinteticos y escritos por el autor.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si el riesgo de etiquetar como `info` una linea que no contiene ninguna palabra conocida de fallo.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Estado experimental: la model card advierte de que el modelo puede cambiar o retirarse sin aviso.
- Para uso real, la recomendacion del autor es etiquetar unas cientos de lineas de los propios sistemas, anadirlas al conjunto de entrenamiento y reentrenar.

## Enlaces

- Hugging Face: https://huggingface.co/jasonfieldkit/log-severity-classifier
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
