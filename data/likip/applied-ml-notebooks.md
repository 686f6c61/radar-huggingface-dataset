# likip/applied-ml-notebooks

## Resumen

`likip/applied-ml-notebooks` no es un modelo de lenguaje ni un checkpoint de pesos, sino un repositorio de cuadernos Jupyter publicado en Hugging Face que recoge tres experimentos de aprendizaje automatico clasico sobre datos abiertos: clasificacion de imagenes con Fashion-MNIST, deteccion de spam en mensajes SMS y pronostico de series temporales de temperatura minima diaria. El autor, `likip`, lo presenta como material reproducible en Python 3.12, con codigo de entrenamiento, comparativa de modelos sobre el mismo split, graficas y analisis de errores en cada cuaderno.

El pipeline declarado en la ficha de Hugging Face es `text-classification`, aunque el alcance real del repositorio abarca tambien `image-classification` y `time-series-forecasting`, segun las etiquetas del autor. No se publican pesos ni datasets dentro del repositorio: las tarjetas indican explicitamente que los datos y los modelos entrenados no estan incluidos, y que hace falta conexion a internet en la primera ejecucion para descargar los conjuntos de datos.

Su relevancia es limitada frente a checkpoints de modelos fundacionales, pero resulta util como referencia docente y como plantilla reproducible de comparativas entre modelos de distinto tipo sobre un mismo particionado. Conviene subrayar que no existe informacion sobre arquitectura de red, numero de parametros, longitud de contexto ni cuantizacion, por lo que las filas correspondientes se completan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de cuadernos, no de pesos; incluye modelos de clasificacion de imagen, clasificacion de texto y pronostico de series temporales) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | No disponible |
| Formato de pesos | No disponible (los pesos no se incluyen en el repositorio) |

## Arquitectura y entrenamiento

El repositorio contiene tres cuadernos independientes, cada uno con su propio flujo de entrenamiento y evaluacion. El cuaderno `02-fashion.ipynb` trabaja sobre Fashion-MNIST y reporta un 91,29 % de exactitud en la prueba local; `04-sms.ipynb` usa el corpus SMS Spam Collection y alcanza un F1 de 0,945; y `06-temps.ipynb` modela la temperatura minima diaria con un error absoluto medio de 1,73 grados centigrados.

No se detalla en la model card la arquitectura concreta de cada modelo (familias, capas, funciones de perdida, optimizador ni hiperparametros), ni el numero de ejemplos de entrenamiento, ni si hubo tecnicas de ajuste fino o regularizacion especificas. El autor senala que el codigo se preparo con ayuda de Codex, que cada cuaderno compara varios modelos sobre el mismo split y que los resultados pueden variar ligeramente segun el dispositivo de computo empleado. Recomienda GPU para Fashion-MNIST.

## Capacidades

- Clasificacion de imagenes de prendas de vestir sobre Fashion-MNIST, con analisis de errores y graficas.
- Clasificacion de texto binaria para deteccion de spam en mensajes SMS, evaluada con F1.
- Pronostico de series temporales univariantes de temperatura minima diaria, evaluado con MAE.
- Comparativa de multiples modelos sobre el mismo particionado de datos en cada cuaderno.
- Ejecucion reproducible en Jupyter con Python 3.12, con la lista de dependencias al inicio de cada cuaderno.
- No se declaran capacidades de generacion de texto libre, razonamiento multi-paso, tool calling, agentes, vision general ni audio.
- El unico idioma declarado es el ruso, y se refiere a la documentacion del repositorio, no a un soporte multilingue del modelo.

## Casos de uso

- Docencia de aprendizaje automatico: los cuadernos sirven como material de clase para comparar modelos sobre un mismo split con graficas y analisis de errores ya resueltos.
- Plantilla de evaluacion reproducible: el flujo de cada cuaderno (carga de datos, entrenamiento, comparativa, metricas) puede copiarse como esqueleto para nuevos experimentos en otros conjuntos de datos tabulares o de texto.
- Prototipado rapido de deteccion de spam: el cuaderno de SMS puede adaptarse a filtros de mensajeria corporativa con un F1 de referencia de 0,945 sobre SMS Spam Collection.
- Clasificacion de imagenes de bajo coste: el cuaderno de Fashion-MNIST sirve como punto de partida para tareas de clasificacion de imagenes con un 91,29 % de exactitud de referencia, ejecutable en GPU de consumo.
- Pronostico de series temporales sencillas: el cuaderno de temperaturas (MAE de 1,73 grados) es un ejemplo aplicable a demanda energetica, meteorologia o mantenimiento predictivo con datos univariantes.
- Revision de buenas practicas de reproducibilidad: los cuadernos ilustran como fijar el particionado y documentar dependencias y versiones de Python para que un experimento sea replicable.
- Base para analisis de errores en produccion: las graficas y el desglose de fallos incluidos en cada cuaderno pueden reutilizarse como plantilla de informes de calidad de modelo.

## Benchmarks y rendimiento

Los unicos resultados publicados son los del test local reportado por el autor en la model card:

| Cuaderno | Conjunto de datos | Metrica | Resultado local |
|---|---|---|---|
| `02-fashion.ipynb` | Fashion-MNIST (`zalando-datasets/fashion_mnist`) | Accuracy | 91,29 % |
| `04-sms.ipynb` | SMS Spam Collection (`ucirvine/sms_spam`) | F1 | 0,945 |
| `06-temps.ipynb` | Temperatura minima diaria | MAE | 1,73 grados centigrados |

No se han publicado resultados comparativos frente a modelos externos ni detalles del procedimiento de evaluacion (split exacto, semilla, numero de epocas) en la informacion disponible.

## Requisitos de hardware

- No se dispone de cifras de VRAM ni de parametros del modelo, por lo que no es posible estimar consumo de memoria.
- El autor recomienda GPU para el cuaderno de Fashion-MNIST; no especifica modelo de GPU.
- Los cuadernos de SMS y de series temporales son ligeros y previsiblemente ejecutables en CPU, aunque esta afirmacion no se detalla en la model card.
- No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que no hay pesos publicados que servir.
- No se publican datos de latencia ni de throughput.
- Entorno de ejecucion requerido: Jupyter con Python 3.12 y conexion a internet en la primera ejecucion para descargar los conjuntos de datos.

## Comparativa con modelos similares

No disponible. El repositorio no compite con checkpoints de modelos fundacionales y no se han identificado en la informacion proporcionada alternativas comparables publicadas con las mismas caracteristicas (coleccion de cuadernos reproducibles con tres tareas distintas).

## Limitaciones y advertencias

- No se incluyen pesos ni conjuntos de datos en el repositorio: cualquier uso requiere reentrenar desde cero.
- La licencia no esta declarada, por lo que no puede asumirse permiso de uso comercial; conviene contactar con el autor antes de reutilizar el codigo en produccion.
- El idioma declarado es unicamente el ruso, y se refiere a la documentacion; los conjuntos de datos (Fashion-MNIST, SMS Spam) no son especificamente rusos.
- Los resultados reportados son de un test local y el propio autor advierte de que pueden variar segun el dispositivo de computo; no hay validacion externa.
- No se documentan sesgos, riesgos de alucinacion ni comportamiento fuera de distribucion, porque no hay modelo de lenguaje implicado.
- El codigo se preparo con asistencia de Codex; no se detalla el grado de revision manual, lo que exige auditar el codigo antes de reutilizarlo.
- El pipeline etiquetado como `text-classification` no refleja el alcance completo del repositorio, que incluye clasificacion de imagen y series temporales; esto puede confundir a quien filtre por pipeline en Hugging Face.
- Los cuadernos requieren acceso a internet en la primera ejecucion, lo que puede ser un obstaculo en entornos aislados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/likip/applied-ml-notebooks
- Cuaderno de Fashion-MNIST: https://huggingface.co/likip/applied-ml-notebooks/blob/main/02-fashion.ipynb
- Cuaderno de filtro de spam: https://huggingface.co/likip/applied-ml-notebooks/blob/main/04-sms.ipynb
- Cuaderno de temperatura: https://huggingface.co/likip/applied-ml-notebooks/blob/main/06-temps.ipynb
- Conjunto de datos Fashion-MNIST: https://huggingface.co/datasets/zalando-datasets/fashion_mnist
- Conjunto de datos SMS Spam Collection: https://huggingface.co/datasets/ucirvine/sms_spam
- Conjunto de datos de temperatura minima diaria: https://huggingface.co/datasets/relaxsean/public/blob/main/daily-min-temperatures.csv
