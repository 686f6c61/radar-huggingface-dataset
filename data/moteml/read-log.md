# moteml/read-log

## Resumen

read-log 0.1.0 es una herramienta de parsing y agrupacion de logs desarrollada por MoteML que convierte lineas de log en bruto en patrones normalizados sin necesidad de cadenas de formato ni configuracion previa. A partir de millones de lineas de un servidor, el modelo produce una lista corta: cada tipo de mensaje una sola vez, con su recuento, la linea donde aparece por primera vez y los valores que cambian (por ejemplo, `Failed password for <*> from <*> port <*> ssh2`). Los patrones que aparecen pocas veces suelen ser los mas relevantes para diagnostico.

El modelo no es un transformer generativo al uso, sino un conjunto de dos modelos lineales pequenos (5,4 MB en total, solo numpy) que marcan los fragmentos variables de cada linea y detectan donde termina la cabecera; una segunda pasada sobre el fichero completo consolida patrones, elimina variantes raras y descarta palabras de cabecera. Esta disenado para ejecutarse en CPU, con un rendimiento de entre 8.000 y 25.000 lineas por segundo en un nucleo de portatil.

Su relevancia actual radica en que supera de forma clara al algoritmo de referencia gratuito, Drain3, en la evaluacion sobre Loghub-2.0 (50,6 millones de lineas): 68,6% de lineas correctas frente a 33,4%, y 47,8% de patrones correctos frente a 25,5%. Es una alternativa ligera, determinista y sin dependencias de GPU para tareas de observabilidad y operaciones IT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos lineales pequenos con pasada global de consolidacion de patrones (no transformer) |
| Parametros totales | no disponible (dos ficheros de pesos de 5,4 MB en total) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (procesa linea a linea y el fichero completo en una pasada global) |
| Tipos de cuantizacion | no disponible (pesos ligeros en numpy, sin cuantizacion documentada) |
| Idiomas soportados | Ingles (logs en ingles, una entrada por linea) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (dos ficheros de pesos cargados con numpy; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura se compone de dos etapas. En la primera, un modelo lineal pequeno lee cada linea fragmento a fragmento y marca los trozos que cambian (numeros, identificadores, rutas, nombres de host y de usuario); un segundo modelo lineal localiza donde termina la cabecera. En la segunda etapa, una pasada sobre el fichero completo corrige lo que una sola linea no puede mostrar: una palabra con muchos valores distintos se convierte en `<*>`, un `<*>` que nunca cambia vuelve a ser texto, las variantes raras se unen al patron comun al que encajan y se descarta una palabra de cabecera que haya quedado delante del mensaje. El resultado es determinista: el mismo fichero de entrada produce los mismos patrones.

El entrenamiento uso 326.010 lineas generadas a partir de 256.712 sentencias de log extraidas del codigo fuente de 99 proyectos con licencia Apache 2.0 o MIT. Como el codigo indica que partes del mensaje son fijas y cuales se rellenan, cada etiqueta es exacta; los valores son sustitutos realistas elegidos a partir del codigo (un hueco rellenado por `port` recibe un numero de puerto) y las cabeceras siguen estilos genericos. Se excluyeron los proyectos asociados a los 14 sistemas de prueba (Hadoop, Spark, ZooKeeper, OpenStack, OpenSSH, Apache httpd, Linux, entre otros) y se descartaron 280 lineas de entrenamiento cuyo patron coincidia con algun patron de test.

## Capacidades

- Parseo de logs sin cadena de formato ni configuracion previa: identifica automaticamente los fragmentos variables de cada linea.
- Agrupacion de lineas en patrones con recuento, linea de primera aparicion y valores variables.
- Deteccion de patrones raros: `res.rare(n)` devuelve los patrones vistos n veces o menos, utiles para diagnostico.
- Extraccion de valores: `model.values(line, pattern)` devuelve el texto que hay detras de cada `<*>` de una linea.
- Deteccion y recorte de cabecera (hora, nivel, host), aunque sin separacion en campos con nombre.
- Salida a CSV de patrones y de numero de patron por linea, mediante CLI (`moteml run log-review`, `moteml read log`).
- Ejecucion en CPU con numpy, sin GPU ni dependencias pesadas.
- Determinismo: misma entrada, misma salida.
- No soporta tool calling, agentes, vision, audio ni razonamiento multi-paso; no es un modelo generativo.

## Casos de uso

- Revision de logs de servidor en produccion: agrupar millones de lineas en un CSV de patrones para identificar rapidamente los tipos de mensaje mas frecuentes y los raros, sin escribir expresiones regulares ni cadenas de formato.
- Deteccion de anomalias operativas: usar `rare(n)` para aislar patrones vistos una o dos veces, que suelen corresponder a errores nuevos o incidentes poco comunes.
- Analisis forense de seguridad: normalizar lineas de autenticacion (por ejemplo, de OpenSSH) para extraer los valores variables (usuario, IP, puerto) y localizar intentos de acceso fallidos agrupados por patron.
- Enriquecimiento de pipelines de observabilidad: integrar la salida CSV de patrones por linea en sistemas de agregacion o dashboards para clasificar mensajes sin mantenimiento manual de reglas.
- Reduccion de ruido en soporte y SRE: condensar un fichero de log grande en una lista corta de patrones que un operador pueda revisar en minutos.
- Preprocesado para modelos de lenguaje: generar plantillas normalizadas de log que sirvan como entrada compacta a un LLM o a un sistema de clasificacion posterior.
- Analisis de logs de aplicaciones Java o de sistemas distribuidos (Hadoop, Spark, ZooKeeper) en entornos donde no hay GPU disponible y se requiere procesamiento local en CPU.

## Benchmarks y rendimiento

Evaluacion sobre los 14 sistemas de Loghub-2.0 (50,6 millones de lineas, todas etiquetadas con su patron corregido), sin usar ninguna linea ni sistema en la construccion del modelo. Comparacion con Drain3 con ajustes por defecto:

| Metrica | read-log 0.1.0 | Drain3 (defaults) |
|---|---|---|
| Lineas correctas (PA) | 68,6% | 33,4% |
| Patrones correctos (FTA) | 47,8% | 25,5% |
| Lineas agrupadas correctamente (GA) | 63,4% | 50,3% |

Resultados por sistema (read-log / Drain3):

| Sistema | Lineas | Lineas correctas (PA) | Patrones correctos (FTA) | Agrupadas (GA) | Lineas/s por nucleo |
|---|---|---|---|---|---|
| Apache | 51.978 | 97,5 / 27,0 | 66,7 / 27,1 | 84,3 / 75,6 | 10.571 / 175.083 |
| BGL | 4.631.261 | 87,0 / 40,1 | 5,4 / 19,3 | 52,5 / 45,2 | 11.871 / 61.879 |
| HDFS | 11.167.740 | 99,9 / 96,7 | 56,5 / 58,4 | 99,9 / 99,9 | 15.005 / 191.155 |
| HPC | 429.988 | 69,4 / 41,4 | 29,4 / 19,5 | 36,5 / 47,2 | 22.014 / 178.383 |
| Hadoop | 179.993 | 73,7 / 22,1 | 60,8 / 41,6 | 92,2 / 36,8 | 10.806 / 82.113 |
| HealthApp | 212.394 | 78,2 / 28,0 | 59,7 / 12,6 | 93,4 / 51,2 | 14.575 / 329 |
| Linux | 23.921 | 29,6 / 7,1 | 47,9 / 16,7 | 31,0 / 55,3 | 10.012 / 191.604 |
| Mac | 100.314 | 45,4 / 23,7 | 38,4 / 19,6 | 71,9 / 55,2 | 9.439 / 35.305 |
| OpenSSH | 638.947 | 72,1 / 33,5 | 67,5 / 39,5 | 52,8 / 40,6 | 10.829 / 14.048 |
| OpenStack | 207.632 | 43,6 / 2,0 | 68,0 / 5,1 | 44,6 / 13,6 | 5.403 / 95.187 |
| Proxifier | 21.320 | 63,3 / 12,8 | 18,2 / 6,9 | 2,4 / 1,5 | 10.803 / 215.567 |
| Spark | 16.075.117 | 85,3 / 41,9 | 52,3 / 37,6 | 72,2 / 72,6 | 13.181 / 44.013 |
| Thunderbird | 16.601.745 | 33,6 / 25,6 | 37,1 / 8,3 | 54,3 / 27,3 | 8.912 / 1.901 |
| Zookeeper | 74.273 | 81,6 / 65,3 | 62,0 / 45,4 | 98,8 / 82,4 | 11.029 / 153.471 |
| Media | 50,6M | 68,6 / 33,4 | 47,8 / 25,5 | 63,4 / 50,3 | — |

## Requisitos de hardware

- VRAM: no requiere GPU; los dos ficheros de pesos ocupan 5,4 MB en total y se cargan con numpy.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU.
- Cabe en cualquier CPU de consumo: el rendimiento medido va de 8.000 a 25.000 lineas por segundo en un nucleo de portatil, mayor cuando se repiten tipos de linea.
- Opciones de despliegue: paquete Python `moteml` (`pip install moteml`), con CLI (`moteml run log-review`, `moteml read log`) y API Python (`moteml.load("read-log")`, `model.read_file(...)`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: deterministas; el mismo fichero produce la misma salida. El throughput depende del sistema de log y de la repeticion de patrones.

## Comparativa con modelos similares

| Herramienta | Tipo | Configuracion requerida | Lineas correctas (Loghub-2.0) | Patrones correctos | Licencia |
|---|---|---|---|---|---|
| read-log 0.1.0 | Modelos lineales + pasada global | Ninguna | 68,6% | 47,8% | Apache 2.0 |
| Drain3 (defaults) | Algoritmo de mineria de plantillas | Ninguna | 33,4% | 25,5% | no disponible en la informacion |
| Drain ajustado por experto | Algoritmo con cadena de formato | Cadena de formato y ajustes por sistema | no disponible como cifra global; objetivo de referencia del 80,3% en agrupacion | no disponible | no disponible |

El autor fija como referencia un Drain ajustado por un experto con cadena de formato y ajustes por sistema, con un objetivo de 80,3% en agrupacion correcta (a 5 puntos); read-log alcanzo 63,4%, por debajo del objetivo pero por encima de Drain3 con ajustes por defecto (50,3%).

## Limitaciones y advertencias

- La agrupacion es el punto debil: 63,4% de lineas agrupadas correctamente frente al objetivo interno del 80,3%.
- BGL (supercomputador): genera 4.067 grupos para 320 patrones reales. Proxifier y HPC quedan por debajo del 40% de agrupacion correcta; Thunderbird acierta un tercio de las lineas.
- Los valores que contienen espacios (un texto de error, una lista) pueden dividir un mensaje en varios patrones.
- Solo logs en ingles y una entrada por linea; las trazas de pila se leen linea a linea y los logs JSON-lines no reciben tratamiento especial.
- La cabecera (hora, nivel, host) se recorta pero no se separa en campos con nombre.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de agrupacion incorrecta: patrones mal consolidados pueden ocultar diferencias entre mensajes.
- Licencia Apache 2.0, permisiva para uso comercial; conviene revisar el fichero NOTICE con la lista de proyectos de entrenamiento.
- Version: las cifras de test corresponden al modelo congelado antes de la prueba; tras la prueba se anadio un paso (union de una palabra de cabecera al patron del mensaje) que no cambio de forma medible el conjunto de desarrollo, y `score.py` del banco de pruebas ejecuta la version publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moteml/read-log
- Dataset de evaluacion read-log-bench: https://huggingface.co/datasets/moteml/read-log-bench
- Perfil del autor: https://huggingface.co/moteml
