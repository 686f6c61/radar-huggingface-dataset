# moteml/read-log

## Resumen

MoteML read-log 0.1.0 es una herramienta de *log parsing* y análisis de logs desarrollada por moteml, empaquetada como modelo ligero (5,4 MB de pesos, solo numpy) con licencia Apache 2.0. Convierte líneas de log en bruto en patrones (plantillas) sin necesidad de cadenas de formato ni configuración previa, agrupando cada tipo de mensaje con su recuento, primera aparición y los valores variables marcados como `<*>`. Está orientada a observabilidad, operaciones IT y seguridad.

El modelo se compone de dos modelos lineales pequeños: uno marca los fragmentos que cambian dentro de cada línea (números, identificadores, rutas, nombres de host y usuario) y otro detecta dónde termina la cabecera; después una pasada global sobre el fichero consolida patrones (convierte en `<*>` las palabras con muchos valores, revierte `<*>` invariantes y fusiona variantes raras). Se entrenó con 326.010 líneas derivadas de 256.712 sentencias de log extraídas del código fuente de 99 proyectos Apache 2.0 o MIT.

Es relevante porque ofrece una alternativa determinista y sin LLM al parsing de logs, ejecutable en CPU, con un rendimiento publicado en Loghub-2.0 (50,6 millones de líneas, 14 sistemas) de 68,6 % de líneas correctas frente al 33,4 % de Drain3 con configuración por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos lineales pequeños (marcado de valores variables y detección de fin de cabecera) más una pasada global de consolidación de patrones; no es un transformer |
| Parametros totales | no disponible (pesos: 5,4 MB en dos ficheros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa ficheros completos mediante pasada global; una entrada por línea) |
| Tipos de cuantizacion | no aplica (solo numpy, sin cuantización) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (dos ficheros de pesos, 5,4 MB, cargados con numpy) |

## Arquitectura y entrenamiento

No es un modelo de lenguaje generativo ni un transformer: es un pipeline de parsing compuesto por dos modelos lineales pequeños y una fase de agregación global sobre el fichero. El primer modelo recorre cada línea por fragmentos y marca los que cambian (números, identificadores, rutas, hosts y usuarios); el segundo determina el límite de la cabecera. La pasada global corrige lo que una sola línea no puede mostrar: una palabra con muchos valores se convierte en `<*>` y un `<*>` invariante vuelve a texto.

El entrenamiento utilizó 326.010 líneas generadas a partir de 256.712 sentencias de log del código fuente de 99 proyectos con licencia Apache 2.0 o MIT (listado en NOTICE). Como el código fuente indica qué partes del mensaje son fijas y cuáles son variables, las etiquetas son exactas. No se menciona RLHF ni DPO (no aplica). El resultado es determinista: el mismo fichero produce los mismos patrones. Velocidad de entre 8.000 y 25.000 líneas por segundo en un núcleo de portátil, mayor cuando se repiten tipos de línea.

## Capacidades

- Parsing de logs en bruto a patrones sin cadena de formato ni configuración previa.
- Detección y extracción de valores variables por línea (`model.values(line, pattern)`).
- Identificación de patrones raros (`res.rare(n)`), útil para anomalías y seguridad.
- Recuento de ocurrencias, primera línea de aparición y numeración de patrón por línea.
- Ejecución en CPU con numpy, sin GPU ni LLM.
- Salida a CSV y API de Python (`moteml.load("read-log")`, `read_file`).
- CLI: `moteml run log-review`, `moteml read log`.
- Determinismo: misma entrada, mismos patrones.
- No soporta tool calling, agentes, visión ni audio.
- No maneja JSON-lines de forma especial; las trazas de pila se leen línea a línea.

## Casos de uso

- Triaje de incidentes en producción: parsear un `server.log` con `read-log` para obtener la lista de tipos de mensaje con recuentos y aislar con `rare()` los patrones de baja frecuencia, que suelen ser los que indican el fallo.
- Detección de fuerza bruta SSH: los patrones `Failed password for <*> from <*> port <*> ssh2` permiten extraer usuario, IP y puerto por línea y agregar intentos por origen.
- Observabilidad en pipelines de logs: integrar `model.read_file()` en un proceso que resuma millones de líneas (8.000–25.000 líneas/s por núcleo) antes de enviar a un sistema de métricas.
- Análisis forense y de seguridad: agrupar líneas de un host comprometido y revisar las variantes raras de un patrón común para localizar comandos o rutas atípicas.
- Monitorización de clústeres HPC y Hadoop: parsear logs de sistemas como BGL, HDFS o Spark para extraer plantillas y contar errores por tipo.
- Normalización previa a indexación: generar `patterns.csv` y `lines.csv` para alimentar un buscador o un almacén de logs con plantillas ya extraídas.
- Validación en CI: ejecutar el parser sobre logs de prueba y comparar patrones entre versiones para detectar cambios en el formato de mensajes.

## Benchmarks y rendimiento

Evaluado una vez sobre los 14 sistemas de Loghub-2.0 (50,6 millones de líneas, todas etiquetadas con su patrón corregido), sin usar ninguna línea ni sistema para construir el modelo. Cada herramienta recibió solo los ficheros en bruto.

| Herramienta | Líneas correctas (PA) | Patrones correctos (FTA) | Líneas agrupadas correctas (GA) |
|---|---|---|---|
| read-log 0.1.0 | 68,6 % | 47,8 % | 63,4 % |
| Drain3 (por defecto) | 33,4 % | 25,5 % | 50,3 % |

Resultados por sistema (read-log / Drain3):

| Sistema | Líneas | PA | FTA | GA | Líneas/s, un núcleo |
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
| Promedio | 50,6 M | 68,6 / 33,4 | 47,8 / 25,5 | 63,4 / 50,3 | — |

Comparación con parsers publicados (medias en los mismos 14 sistemas, PIPLUP, arXiv 2508.09366, Tabla 4; no ejecutados por el autor y con un ajuste distinto: reciben solo la parte de mensaje extraída con cadena de formato, mientras read-log lee líneas completas):

| Parser | Requiere LLM | PA | FTA | GA |
|---|---|---|---|---|
| LUNAR | sí | 87,6 % | 79,0 % | 93,4 % |
| LibreLog | sí | 83,0 % | 67,8 % | 89,5 % |
| PIPLUP | no | 78,0 % | 69,7 % | 91,7 % |
| Drain (ajustado por sistema) | no | 48,1 % | 27,8 % | 84,3 % |
| read-log 0.1.0 (líneas completas) | no | 68,6 % | 47,8 % | 63,4 % |

## Requisitos de hardware

- VRAM: no requiere GPU; los pesos ocupan 5,4 MB y solo se usa numpy.
- CPU: entre 8.000 y 25.000 líneas por segundo en un núcleo de portátil; más rápido cuando se repiten tipos de línea.
- GPU recomendadas: no aplica (ejecución en CPU).
- Cabe en cualquier equipo: portátil, contenedor o servidor sin acelerador.
- Despliegue: paquete Python `moteml` (`pip install moteml`), CLI y API de Python; no se mencionan servidores de inferencia (vLLM, TGI, Ollama, llama.cpp).
- Latencia: procesado secuencial por línea; el coste escala linealmente con el número de líneas.

## Comparativa con modelos similares

| Modelo | Tipo | Requiere LLM | PA | FTA | GA | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| read-log 0.1.0 | Parser determinista en CPU (numpy) | no | 68,6 % | 47,8 % | 63,4 % | Apache 2.0 | Hugging Face (moteml/read-log) |
| Drain3 (por defecto) | Parser heurístico | no | 33,4 % | 25,5 % | 50,3 % | no disponible en la información | no disponible en la información |
| PIPLUP | Parser sin LLM | no | 78,0 % | 69,7 % | 91,7 % | no disponible en la información | arXiv 2508.09366 |
| LUNAR | Parser con LLM | sí | 87,6 % | 79,0 % | 93,4 % | no disponible en la información | arXiv 2508.09366 |
| LibreLog | Parser con LLM | sí | 83,0 % | 67,8 % | 89,5 % | no disponible en la información | arXiv 2508.09366 |

Nota: los resultados de PIPLUP, LUNAR y LibreLog proceden de la Tabla 4 del paper de PIPLUP con la parte de mensaje preextraída; read-log y Drain3 se evaluaron sobre líneas completas.

## Limitaciones y advertencias

- El agrupamiento es el punto débil: 63,4 % de líneas agrupadas correctas frente a un objetivo interno de 80,3 %; aun así supera a Drain3 por defecto (50,3 %).
- BGL: 4.067 grupos para 320 patrones reales; Proxifier y HPC quedan por debajo del 40 % de agrupación correcta; Thunderbird solo acierta un tercio de las líneas.
- Los valores que contienen espacios (textos de error, listas) pueden dividir un mensaje en varios patrones.
- Solo logs en inglés y una entrada por línea; las trazas de pila se leen línea a línea y JSON-lines no tiene tratamiento especial.
- La cabecera (hora, nivel, host) se recorta pero aún no se separa en campos con nombre.
- PIPLUP, sin LLM, supera a read-log en las tres métricas en el ajuste del paper; está prevista una ejecución de read-log en ese mismo ajuste.
- Licencia Apache 2.0: uso comercial permitido con atribución y avisos; revisar NOTICE por los proyectos de origen.
- El repositorio tiene 37 descargas y 0 likes; es una versión 0.1.0 con soporte comunitario limitado.
- No se han documentado sesgos específicos más allá de la cobertura limitada a logs en inglés.

## Enlaces

- Hugging Face: https://huggingface.co/moteml/read-log
- Dataset de benchmark: https://huggingface.co/datasets/moteml/read-log-bench
- Paper de PIPLUP (comparativa): https://arxiv.org/abs/2508.09366
