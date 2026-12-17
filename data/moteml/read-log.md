# moteml/read-log

## Resumen

read-log 0.1.0 es un modelo de análisis de logs desarrollado por moteml que convierte líneas de log en bruto en patrones estructurados sin necesidad de cadenas de formato ni configuración previa. El modelo procesa millones de líneas de un servidor y devuelve una lista compacta con cada tipo de mensaje, su frecuencia, la línea donde aparece por primera vez y los valores variables (por ejemplo, `Failed password for <*> from <*> port <*> ssh2`).

La propuesta es relevante porque elimina el trabajo manual de escribir expresiones regulares o format strings por sistema: read-log lee líneas completas tal cual llegan del sistema operativo o de la aplicación. El autor lo compara con Drain3, la herramienta libre más extendida, y reporta 68,6 % de líneas con el patrón exacto frente al 33,4 % de Drain3 con configuración por defecto, sobre 50,6 millones de líneas de 14 sistemas públicos de Loghub-2.0 que el modelo nunca vio.

El modelo está orientado a observabilidad, operaciones de TI y seguridad, se distribuye bajo licencia Apache 2.0, funciona en CPU y solo soporta inglés. El repositorio de Hugging Face ocupa 0,0 GB, lo que indica que el artefacto es muy ligero.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el autor no describe la arquitectura interna; se distribuye mediante la librería `moteml` y funciona en CPU) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no se declara que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (no se declaran formatos cuantizados; el modelo está pensado para ejecutarse en CPU) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (distribución vía librería `moteml`; el repositorio de Hugging Face ocupa 0,0 GB) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo: no se indica si es un transformer, un modelo basado en reglas aprendidas, un parser estadístico o una combinación. Lo que sí se documenta es su interfaz de uso: se carga con `moteml.load("read-log")` y expone métodos como `read_file`, `patterns`, `rare` y `values`, además de una CLI (`moteml run log-review` y `moteml read log`).

Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El autor indica que el modelo se evaluó una sola vez sobre los 14 sistemas de Loghub-2.0 (50,6 millones de líneas) sin que ninguna línea ni sistema del conjunto de evaluación se usara para construirlo, lo que sugiere un entrenamiento separado del benchmark. La innovación declarada es la capacidad de leer líneas completas en bruto, sin format string por sistema, frente a los parsers clásicos que requieren preprocesar cada log con una máscara específica.

## Capacidades

- Extracción de patrones de log: convierte líneas en bruto en plantillas con marcadores `<*>` para los valores variables.
- Agrupación de líneas por patrón: asigna a cada línea su número de patrón y agrupa las líneas equivalentes.
- Recuento y localización: devuelve el número de apariciones de cada patrón y la línea donde aparece por primera vez.
- Detección de patrones raros: el método `rare(n)` filtra los patrones vistos n veces o menos, que suelen ser los más interesantes para diagnóstico.
- Extracción de valores: `values(line, pattern)` devuelve el texto concreto que cae detrás de cada `<*>` de una línea.
- Procesamiento sin configuración: no requiere format string ni expresiones regulares por sistema.
- Ejecución en CPU: el modelo está etiquetado con `cpu` y no depende de GPU.
- No se declaran capacidades de generación de texto libre, razonamiento, código, matemáticas, visión, tool calling ni agentes multi-paso.

## Casos de uso

- Revisión de logs de servidor en producción: `moteml run log-review server.log --out patterns.csv` produce un CSV con cada tipo de mensaje, su frecuencia y la línea de primera aparición. Es adecuado porque procesa millones de líneas sin escribir expresiones regulares por servicio.
- Detección de anomalías por rareza: el método `rare(3)` aísla los patrones vistos tres veces o menos, que en operación suelen corresponder a errores nuevos o intentos de intrusión. Encaja con el etiquetado de seguridad del modelo.
- Análisis forense de incidentes: dado un volcado de logs de un sistema comprometido (por ejemplo, OpenSSH o Linux), read-log agrupa los mensajes y expone los patrones poco frecuentes, como intentos de autenticación fallidos con valores extraíbles mediante `values`.
- Observabilidad en pipelines de CI/CD: la CLI y la API de Python permiten integrar el parseo en un job que resuma los logs de un despliegue y marque patrones nuevos respecto a una ejecución anterior.
- Monitorización de clústeres HPC y supercomputación: el benchmark incluye BGL (4,6 millones de líneas) y HPC; el modelo obtiene 87,0 % de líneas correctas en BGL y 69,4 % en HPC, útil para resumir logs de planificadores y nodos.
- Clasificación y enrutado de alertas: al asignar a cada línea su número de patrón, se pueden agrupar alertas por plantilla y enviar solo los patrones nuevos o raros al canal de guardia.
- Extracción de campos para analítica: `values(line, pattern)` recupera los valores variables (IP, usuario, puerto) para alimentar un índice de búsqueda o un sistema de correlación de eventos.
- Auditoría de seguridad en logs de acceso: en OpenSSH read-log obtiene 72,1 % de líneas correctas frente al 33,5 % de Drain3, lo que permite agrupar intentos de acceso por plantilla y extraer los valores asociados.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre Loghub-2.0 (14 sistemas, 50,6 millones de líneas en bruto, sin format string):

| Métrica | read-log 0.1.0 | Drain3 (por defecto) |
|---|---|---|
| Líneas con el patrón exacto (PA) | 68,6 % | 33,4 % |
| Patrones exactos (FTA) | 47,8 % | 25,5 % |
| Líneas agrupadas correctamente (GA) | 63,4 % | 50,3 % |

Desglose por sistema (read-log / Drain3):

| Sistema | Líneas | Líneas correctas (PA) | Patrones correctos (FTA) | Líneas agrupadas (GA) | Líneas/s en un núcleo |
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

Parsers publicados para comparar (medias sobre los mismos 14 sistemas, según el paper de PIPLUP, arXiv 2508.09366, tabla 4; en ese ajuste cada parser recibe solo la parte del mensaje, recortada con un format string por sistema):

| Parser | Necesita LLM | Líneas correctas (PA) | Patrones correctos (FTA) | Líneas agrupadas (GA) |
|---|---|---|---|---|
| LUNAR | sí | 87,6 % | 79,0 % | 93,4 % |
| LibreLog | sí | 83,0 % | 67,8 % | 89,5 % |
| PIPLUP | no | 78,0 % | 69,7 % | 91,7 % |
| Drain, configurado por sistema | no | 48,1 % | 27,8 % | 84,3 % |
| read-log 0.1.0, líneas completas | no | 68,6 % | 47,8 % | 63,4 % |

Reruns del autor (un Mac, 13 y 14 de diciembre de 2026):
- En el ajuste de los papers (format string dado, evaluador de Loghub-2.0, respuestas corregidas de PIPLUP): read-log 69,3 % de líneas correctas, 53,4 % de patrones y 69,6 % de líneas agrupadas; PIPLUP 77,8 %, 69,4 % y 91,2 % (a menos de 0,5 puntos de su paper).
- Sobre las mismas líneas completas en bruto: PIPLUP 70,2 %, 56,8 % y 83,2 %. El autor reconoce que PIPLUP va por delante en ambos ajustes, pero señala que su código no tiene licencia y no se puede empaquetar; entre los parsers medidos, read-log es el mejor con licencia libre para uso en producto.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está etiquetado como `cpu` y no declara requisitos de GPU.
- GPU recomendadas: no aplica según la información disponible; el autor lo ejecuta en CPU.
- Cabe en GPU de consumo: no disponible; el diseño está orientado a CPU.
- Opciones de despliegue: librería `moteml` (Python), con CLI `moteml run log-review` y `moteml read log`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: entre 5.403 y 22.014 líneas por segundo en un solo núcleo según el sistema (por ejemplo, 15.005 líneas/s en HDFS, 22.014 en HPC, 5.403 en OpenStack). Drain3 procesa más rápido en la mayoría de sistemas (hasta 215.567 líneas/s en Proxifier), pero con mucha menor precisión.

## Comparativa con modelos similares

| Modelo | Tipo | Necesita LLM | Líneas correctas (PA) | Patrones correctos (FTA) | Líneas agrupadas (GA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| read-log 0.1.0 | Parser libre, líneas completas | no | 68,6 % | 47,8 % | 63,4 % | Apache 2.0 | Hugging Face (`moteml/read-log`) |
| Drain3 (por defecto) | Parser libre | no | 33,4 % | 25,5 % | 50,3 % | Libre (herramienta estándar) | Código abierto |
| PIPLUP | Parser de investigación | no | 70,2 % (líneas completas, rerun del autor) | 56,8 % | 83,2 % | Sin licencia | Paper arXiv 2508.09366; código sin licencia |
| LUNAR | Parser con LLM | sí | 87,6 % | 79,0 % | 93,4 % | No disponible | Paper |
| LibreLog | Parser con LLM | sí | 83,0 % | 67,8 % | 89,5 % | No disponible | Paper |

## Limitaciones y advertencias

- La agrupación es el punto débil: el autor fijó un objetivo de 80,3 % antes del test (a menos de 5 puntos de Drain configurado por un experto con format string por sistema) y obtuvo 63,4 %. Aun así supera a Drain3 con configuración por defecto (50,3 %).
- BGL (supercomputador): 4.067 grupos generados frente a 320 patrones reales, es decir, sobre-fragmentación severa.
- Proxifier y HPC: menos del 40 % de líneas agrupadas correctamente.
- Thunderbird: solo un tercio de las líneas con el patrón correcto.
- El modelo lee líneas completas en bruto; en el ajuste de los papers, donde se da un format string por sistema, PIPLUP lo supera en las tres métricas (77,8 % / 69,4 % / 91,2 % frente a 69,3 % / 53,4 % / 69,6 %).
- Solo soporta inglés (`en`).
- El repositorio de Hugging Face no contiene pesos visibles (0,0 GB); el uso depende de la librería `moteml`, cuya documentación y mantenimiento no se detallan.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de la librería `moteml` que acompaña al modelo.
- Riesgo de alucinación: no disponible; el modelo no es generativo de texto libre, sino un parser, por lo que el riesgo se traslada a patrones mal formados o agrupaciones incorrectas.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moteml/read-log
- Dataset de benchmark: https://huggingface.co/datasets/moteml/read-log-bench
- Paper de PIPLUP (comparativa): arXiv 2508.09366, tabla 4
- Loghub-2.0: conjunto de evaluación citado por el autor (14 sistemas, 50,6 millones de líneas)
