# moteml/read-log

## Resumen

read-log 0.1.0 es un modelo de la librería `moteml`, desarrollado por el usuario `moteml`, especializado en parsing y análisis de logs. Convierte líneas crudas de log en patrones (plantillas con marcadores `<*>`) sin necesidad de una cadena de formato previa ni configuración manual, devolviendo además el recuento de cada patrón, la línea de primera aparición y los valores variables extraídos.

El modelo se presenta como alternativa a herramientas clásicas como Drain3 para tareas de observabilidad, operaciones IT y seguridad. Su relevancia radica en que funciona en CPU, se distribuye bajo licencia Apache 2.0 y, según los datos del autor, obtiene un 68,6 % de líneas con el patrón exacto frente al 33,4 % de Drain3 con configuración por defecto sobre 50,6 millones de líneas de 14 sistemas de Loghub-2.0.

No se dispone de información sobre arquitectura interna, número de parámetros ni longitud de contexto; el repositorio ocupa 0,0 GB y la model card no detalla la naturaleza del modelo más allá de su librería y su tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (librería `moteml`; tamaño del repo 0,0 GB) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo (no se indica si es transformer, MoE, SSM u otra). La model card solo especifica que se carga mediante la librería `moteml` (`moteml.load("read-log")`) y que se ejecuta en CPU, lo que sugiere un modelo ligero, aunque no se confirma ni el número de parámetros ni el tipo de red.

Respecto al entrenamiento, el autor declara que el modelo no vio ninguna línea ni sistema de Loghub-2.0 durante su construcción, y que la evaluación se realizó una sola vez sobre los 14 sistemas del conjunto (50,6 millones de líneas etiquetadas con su patrón corregido). No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se mencionan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Parsing automático de líneas de log en patrones sin cadena de formato ni configuración previa.
- Extracción de valores variables por línea (`model.values(line, pattern)`), es decir, el texto que sustituye a cada marcador `<*>`, por ejemplo `Failed password for <*> from <*> port <*> ssh2`.
- Agregación de patrones con recuento, línea de primera aparición y filtrado de patrones raros (`res.rare(3)` para patrones vistos tres veces o menos).
- Salida por línea con el número de patrón asignado (`moteml read log server.log --lines lines.csv`).
- Ejecución en CPU sin dependencia de GPU.
- Interfaz de línea de comandos (`moteml run log-review server.log --out patterns.csv`) y API de Python (`moteml.load`, `read_file`).
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión, tool calling, agentes ni modo de pensamiento.

## Casos de uso

- **Monitorización de servidores en producción**: procesar ficheros de log de gran volumen (millones de líneas) para obtener una lista corta de patrones con sus recuentos y localizar los patrones raros, que suelen ser los eventos anómalos o de interés operativo.
- **Detección de incidentes en operaciones IT**: aislar patrones poco frecuentes (`rare(3)`) en logs de sistemas como OpenSSH, Hadoop o Spark para priorizar la revisión humana de eventos atípicos.
- **Análisis de seguridad y auditoría**: extraer los valores variables de líneas de autenticación (por ejemplo, usuarios, direcciones IP y puertos en mensajes de OpenSSH) para construir inventarios de accesos y detectar intentos fallidos.
- **Integración en pipelines de observabilidad**: usar la CLI o la API de Python para convertir logs crudos en CSV de patrones y de asignaciones por línea, que alimenten dashboards o alertas sin depender de expresiones regulares mantenidas a mano.
- **Procesamiento en entornos sin GPU**: ejecutar el modelo en CPU en servidores de bastión o contenedores ligeros, con velocidades declaradas de entre 5.403 y 22.014 líneas por segundo en un núcleo según el sistema evaluado.
- **Evaluación comparativa de parsers**: reproducir los resultados publicados con el script y los ficheros de `moteml/read-log-bench` para validar el rendimiento en los propios logs antes de adoptar la herramienta.
- **Análisis forense de logs históricos**: agrupar logs de sistemas heterogéneos (Linux, Mac, OpenStack, Zookeeper, Thunderbird) sin escribir cadenas de formato específicas para cada uno.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` y en la model card (no verificados, `verified: false`), evaluados sobre Loghub-2.0 (14 sistemas, 50,6 millones de líneas crudas):

| Metrica | read-log 0.1.0 | Drain3 (por defecto) |
|---|---|---|
| Líneas con el patrón exacto (PA) | 68,6 % | 33,4 % |
| Patrones exactos (FTA) | 47,4 % | 25,5 % |
| Líneas agrupadas correctamente (GA) | 63,2 % | 50,3 % |

Desglose por sistema (read-log / Drain3), con líneas por segundo en un núcleo:

| Sistema | Líneas | PA (%) | FTA (%) | GA (%) | Líneas/s |
|---|---|---|---|---|---|
| Apache | 51.978 | 97,5 / 27,0 | 66,7 / 27,1 | 84,3 / 75,6 | 10.571 / 175.083 |
| BGL | 4.631.261 | 87,0 / 40,1 | 5,4 / 19,3 | 52,5 / 45,2 | 11.871 / 61.879 |
| HDFS | 11.167.740 | 99,9 / 96,7 | 56,5 / 58,4 | 99,9 / 99,9 | 15.005 / 191.155 |
| HPC | 429.988 | 69,4 / 41,4 | 28,9 / 19,5 | 36,5 / 47,2 | 22.014 / 178.383 |
| Hadoop | 179.993 | 73,7 / 22,1 | 60,3 / 41,6 | 90,2 / 36,8 | 10.806 / 82.113 |
| HealthApp | 212.394 | 78,2 / 28,0 | 59,7 / 12,6 | 93,4 / 51,2 | 14.575 / 329 |
| Linux | 23.921 | 29,6 / 7,1 | 47,9 / 16,7 | 31,0 / 55,3 | 10.012 / 191.604 |
| Mac | 100.314 | 45,3 / 23,7 | 34,8 / 19,6 | 71,4 / 55,2 | 9.439 / 35.305 |
| OpenSSH | 638.947 | 72,1 / 33,5 | 67,5 / 39,5 | 52,8 / 40,6 | 10.829 / 14.048 |
| OpenStack | 207.632 | 43,6 / 2,0 | 68,0 / 5,1 | 44,6 / 13,6 | 5.403 / 95.187 |
| Proxifier | 21.320 | 63,3 / 12,8 | 18,2 / 6,9 | 2,4 / 1,5 | 10.803 / 215.567 |
| Spark | 16.075.117 | 85,3 / 41,9 | 52,3 / 37,6 | 72,2 / 72,6 | 13.181 / 44.013 |
| Thunderbird | 16.601.745 | 33,6 / 25,6 | 35,6 / 8,3 | 54,2 / 27,3 | 8.912 / 1.901 |
| Zookeeper | 74.273 | 81,6 / 65,3 | 62,0 / 45,4 | 98,8 / 82,4 | 11.029 / 153.471 |
| **Media** | 50,6 M | **68,6 / 33,4** | **47,4 / 25,5** | **63,2 / 50,3** | — |

Referencias publicadas (paper de PIPLUP, arXiv 2508.09366, Tabla 4), en un ajuste distinto: cada parser recibe solo la parte de mensaje cortada con una cadena de formato escrita para cada sistema, mientras que read-log lee líneas crudas completas:

| Parser | Requiere LLM grande | PA (%) | FTA (%) | GA (%) |
|---|---|---|---|---|
| LUNAR | sí | 87,6 | 79,0 | 93,4 |
| LibreLog | sí | 83,0 | 67,8 | 89,5 |
| PIPLUP | no | 78,0 | 69,7 | 91,7 |
| Drain, configurado por sistema | no | 48,1 | 27,8 | 84,3 |
| read-log 0.1.0, líneas completas | no | 68,6 | 47,4 | 63,2 |

Reruns declarados por el autor (un Mac, 13 y 14 de diciembre de 2026): en el ajuste del paper, read-log obtiene 69,3 % de PA, 53,4 % de FTA y 69,6 % de GA; PIPLUP 77,8 %, 69,4 % y 91,2 %. Sobre líneas crudas completas, PIPLUP obtiene 70,2 %, 56,8 % y 83,2 %. El autor indica que PIPLUP va por delante en ambos ajustes, pero su código no tiene licencia y no puede empaquetarse.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en CPU según la documentación.
- GPU recomendadas: no se requiere GPU; no se documentan requisitos de GPU.
- Cabe en GPU de consumo: no procede (ejecución en CPU).
- Opciones de despliegue: librería `moteml` (`pip install moteml`), con CLI (`moteml run log-review`, `moteml read log`) y API de Python (`moteml.load("read-log")`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: entre 5.403 y 22.014 líneas por segundo en un núcleo de CPU según el sistema de Loghub-2.0 evaluado. La latencia no se documenta.

## Comparativa con modelos similares

| Modelo | Enfoque | PA (%) | FTA (%) | GA (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| read-log 0.1.0 | Líneas crudas completas, CPU | 68,6 | 47,4 | 63,2 | Apache 2.0 | Hugging Face (`moteml/read-log`) |
| Drain3 (por defecto) | Parser de plantillas | 33,4 | 25,5 | 50,3 | no disponible en la información | Herramienta libre ampliamente usada |
| PIPLUP | Parser de investigación, sin LLM | 70,2 (líneas crudas) / 78,0 (ajuste paper) | 56,8 / 69,7 | 83,2 / 91,7 | sin licencia | Código de investigación |
| LUNAR | Requiere LLM grande | 87,6 (ajuste paper) | 79,0 | 93,4 | no disponible | Paper |
| LibreLog | Requiere LLM grande | 83,0 (ajuste paper) | 67,8 | 89,5 | no disponible | Paper |

El autor destaca que, entre los parsers medidos que se pueden empaquetar en un producto, read-log es el de mejor resultado, al no tener licencia PIPLUP.

## Limitaciones y advertencias

- El agrupamiento es el punto débil: el autor fijó antes del test un objetivo de 80,3 % de GA y obtuvo 63,2 %.
- BGL (supercomputador): 4.067 grupos generados frente a 320 patrones verdaderos.
- Proxifier y HPC: menos del 40 % de líneas agrupadas correctamente.
- Thunderbird: solo un tercio de las líneas con el patrón exacto.
- Linux: 29,6 % de PA, el peor resultado entre los sistemas evaluados.
- Los resultados del `model-index` figuran como no verificados (`verified: false`); proceden del propio autor.
- Solo se declara soporte de inglés; el comportamiento en logs con texto en otros idiomas no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan cláusulas adicionales, garantías ni limitaciones de responsabilidad más allá de la propia licencia.
- No se dispone de información sobre sesgos, riesgo de alucinación ni comportamiento fuera de la tarea de parsing de logs.
- No se documentan la arquitectura, el tamaño ni el proceso de entrenamiento, lo que dificulta auditar el modelo.
- El repositorio ocupa 0,0 GB y la versión es 0.1.0, lo que indica un proyecto en fase temprana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moteml/read-log
- Dataset de evaluación: https://huggingface.co/datasets/moteml/read-log-bench
- Paper de PIPLUP (referencia comparativa): arXiv 2508.09366
