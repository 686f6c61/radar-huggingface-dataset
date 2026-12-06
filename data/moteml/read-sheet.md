# moteml/read-sheet

## Resumen

read-sheet 0.1.0 es un modelo de detección de tablas en hojas de cálculo, desarrollado por moteml dentro de su familia de utilidades MoteML para pipelines de datos. Resuelve un problema muy concreto del trabajo con Excel: los libros reales contienen filas de título, notas, filas en blanco, subtotales y varias tablas en una misma hoja, lo que impide cargar los datos de forma automática en una base de datos o un data frame. read-sheet devuelve el rango exacto de cada tabla para que el resto del pipeline pueda consumirlo sin intervención manual.

Técnicamente no es una red neuronal profunda: es un modelo de árboles potenciados (197 árboles) que puntúa rangos candidatos a partir de 91 características extraídas de una rejilla de hechos por celda (tipo de contenido, negrita, bordes, relleno, celdas combinadas, longitud de texto, palabras como "total"). El modelo pesa 0,3 MB, se ejecuta en CPU de portátil y procesa una hoja en unos 12 ms, incluida la apertura del fichero.

Su relevancia está en el binomio coste/privacidad: no requiere clave de API ni llamada de red, el libro nunca sale de la máquina, y cubre `.xlsx` y `.xls` con licencia Apache 2.0. Frente a modelos de chat grandes, que según el propio autor alcanzan un 88-90 % de acierto exacto en un piloto de 60 hojas frente al 71 % de read-sheet, la propuesta es velocidad (menos de una décima de segundo por hoja) y coste cero por hoja.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Árboles potenciados (197 árboles) sobre características de rejilla por celda; no es un transformer |
| Parámetros totales | No disponible (modelo de 0,3 MB; no se publica recuento de parámetros) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa hojas de hasta 3.000 filas y 300 columnas (por encima se recorta y se marca como clipped) |
| Tipos de cuantización | No aplica (árboles serializados como JSON comprimido en `read-sheet-0.1.0.json.gz`) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON comprimido (`.json.gz`); el paquete `moteml` ya lo incluye |

## Arquitectura y entrenamiento

El pipeline convierte una hoja en una rejilla de hechos por celda: vacía, texto, número o fecha; negrita; bordes; relleno; combinada; longitud de texto; presencia de palabras como "total". A partir de esa rejilla se generan rangos candidatos cortando por filas y columnas en blanco, por grupos de celdas contiguas y recortando bordes finos. Un modelo de árboles potenciados puntúa cada candidato con 91 números y se conservan los mejores rangos no solapados.

El entrenamiento usa tres fuentes: 1.401 hojas de entrenamiento de TableSense anotadas por personas (las hojas de test quedaron reservadas); 700 hojas generadas por código propio con tablas largas seccionadas y tablas apiladas; y 638 hojas de Sheetpedia (CC BY-SA 4.0) etiquetadas por modelos grandes, aceptando una hoja solo cuando al menos tres de Claude, Codex, Gemini y qwen3.8:27b coincidían exactamente en los rangos. Ninguna hoja de entrenamiento coincide con las de test, y los hiperparámetros se eligieron únicamente con material de entrenamiento.

## Capacidades

- Detección de rangos de tabla en hojas de cálculo `.xlsx` y `.xls`, devolviendo las cuatro esquinas exactas de cada tabla.
- Manejo de hojas desordenadas: filas de título, notas, filas en blanco, subtotales y varias tablas por hoja.
- Ejecución local en CPU sin clave de API ni llamada de red; el libro no sale de la máquina.
- Integración como pipeline de clasificación tabular (`tabular-classification`) y como utilidad de línea de comandos (`moteml read sheet fichero.xlsx --csv-dir tables/`).
- API de Python que devuelve, por tabla, la hoja, el rango y opcionalmente los valores (`values=True`).
- Exportación de cada tabla detectada a CSV.
- Marcado de hojas recortadas cuando superan los límites de 3.000 filas o 300 columnas.
- No soporta: lectura de CSV, interpretación de gráficos o imágenes, identificación de filas de cabecera o de totales, ni descripción semántica del contenido de cada columna.

## Casos de uso

- Ingesta automatizada de libros financieros: procesar facturas, cuentas por pagar y extractos en los que cada hoja mezcla títulos y tablas, obteniendo el rango exacto para cargarlo en una base de datos sin limpieza manual.
- Pipelines ETL en producción: integrar read-sheet como primer paso que aísla las tablas antes de pasarlas a un dataframe o a un sistema de validación, con un coste de unos 12 ms por hoja y sin dependencia de servicios externos.
- Procesamiento por lotes de informes de organismos públicos: manejar hojas de oficinas de estadística (tipo StatSheets) con estructura irregular, donde el modelo alcanza un 63,8 % de acierto exacto, para extraer tablas de forma masiva.
- Despliegue en entornos con restricciones de privacidad: sectores como banca, sanidad o administración donde los ficheros no pueden enviarse a una API en la nube; el modelo corre íntegramente en local.
- Herramientas de escritorio y notebooks de analistas: asistir en la carga de hojas de cálculo dentro de una aplicación o un Jupyter, señalando qué rangos contienen tablas reales antes de la exploración manual.
- Preprocesado para modelos de lenguaje: usar read-sheet como filtro barato que recorta las tablas y reduce el número de tokens enviados a un LLM, reservando el modelo grande para tareas semánticas.
- Automatización de conciliaciones y auditorías: localizar de forma determinista las tablas de un lote de libros de una empresa para comparar periodos, con resultados reproducibles y verificables mediante `score.py`.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre dos conjuntos de test no vistos en entrenamiento. "Exacto" exige que los cuatro bordes de la tabla sean correctos; "within 2" permite un error de hasta dos filas o columnas por borde. La métrica es F1. El rival es ExcelTableCNN (MIT, 201 MB), ejecutado por el autor sobre las mismas hojas.

**TableSense (219 hojas anotadas por personas; Enron, EUSES, FUSE)**

| Subconjunto | read-sheet exacto | ExcelTableCNN exacto | Diferencia | read-sheet within 2 | ExcelTableCNN within 2 |
|---|---|---|---|---|---|
| Todas (219) | 52,3 % | 41,6 % | +10,7 | 65,3 % | 60,0 % |
| Una tabla (159) | 66,0 % | 42,6 % | +23,5 | 84,6 % | 60,6 % |
| Varias tablas (60) | 39,3 % | 40,7 % | -1,4 | 46,9 % | 59,5 % |

**StatSheets (516 hojas de 14 oficinas de estadística, anotadas por Gauquier, Manolescu y Senellart, CIKM 2025)**

| Subconjunto | read-sheet exacto | ExcelTableCNN exacto | Diferencia | read-sheet within 2 | ExcelTableCNN within 2 |
|---|---|---|---|---|---|
| Todas (516) | 63,8 % | 58,0 % | +5,8 | 76,3 % | 73,5 % |
| Ficheros .xlsx (263) | 64,2 % | 52,9 % | +11,3 | 75,1 % | 67,2 % |
| Ficheros .xls (253) | 63,4 % | 63,3 % | +0,1 | 77,6 % | 80,2 % |
| Una tabla (478) | 70,4 % | 61,9 % | +8,5 | 82,9 % | 76,0 % |
| Varias tablas (38) | 21,6 % | 38,4 % | -16,7 | 33,8 % | 61,1 % |

En un piloto de 60 hojas, Gemini, Codex y Claude encontraron entre el 88 % y el 90 % de las tablas de forma exacta, frente al 71 % de read-sheet. Todos los números son reproducibles con `score.py` incluido en el repositorio.

## Requisitos de hardware

- CPU de portátil estándar; no requiere GPU. El modelo ocupa 0,3 MB y procesa una hoja en unos 12 ms, incluida la apertura del fichero.
- VRAM: no aplica (inferencia en CPU).
- GPU: no aplica; no hay versión acelerada por GPU publicada.
- Cabe en cualquier equipo consumer; no hay requisitos de memoria relevantes más allá de la del propio fichero Excel abierto.
- Despliegue mediante el paquete `moteml` (`pip install "moteml[read]"`), con interfaz de línea de comandos y API de Python.
- Latencia estimada: menos de una décima de segundo por hoja según el autor; el throughput depende del tamaño de los libros y de la E/S de disco.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Enfoque | Licencia | Punto fuerte frente a read-sheet |
|---|---|---|---|---|---|
| read-sheet 0.1.0 | Árboles potenciados | 0,3 MB | Detección de rangos de tabla | Apache 2.0 | Velocidad, coste cero, ejecución local |
| ExcelTableCNN | CNN | 201 MB | Detección de tablas | MIT | Mejor en hojas con varias tablas apiladas (within 2) |
| Gemini / Codex / Claude | LLM de chat | No disponible | Detección de tablas vía prompt | Propietaria | Mayor exactitud (88-90 % en piloto de 60 hojas) |

## Limitaciones y advertencias

- Varias tablas apiladas en una misma hoja: ExcelTableCNN supera a read-sheet, sobre todo en la métrica within 2; read-sheet tiende a fusionar tablas próximas. Es la principal línea de mejora declarada para la próxima versión.
- Los modelos de chat grandes son más exactos (88-90 % frente al 71 % en el piloto de 60 hojas); la ventaja de read-sheet es la velocidad, el coste y la privacidad.
- Hojas de más de 3.000 filas o 300 columnas se leen hasta ese límite y se marcan como recortadas.
- Solo devuelve rangos: no identifica filas de cabecera ni de totales, ni describe el contenido de cada columna.
- No lee CSV (por diseño, un CSV contiene una sola tabla) ni interpreta gráficos o imágenes.
- Soporte únicamente en inglés para las palabras clave usadas como características (por ejemplo "total"); el rendimiento en hojas con terminología en otros idiomas no está documentado.
- Modelo de versión 0.1.0 con 0 descargas y 0 likes en el momento de la consulta; sin validación independiente más allá de la publicada por el autor.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datos de entrenamiento derivados (TableSense con anotaciones MIT, Sheetpedia CC BY-SA 4.0) si se redistribuye el modelo.
- Riesgo de falsos positivos o negativos en hojas con formato muy irregular; el autor recomienda reproducir la evaluación con `score.py` antes de adoptarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moteml/read-sheet
- Organización MoteML: https://huggingface.co/moteml
- ExcelTableCNN (modelo comparado): https://huggingface.co/flagro/exceltablecnn-venron2
- Dataset Sheetpedia: https://huggingface.co/datasets/tianzl66/Sheetpedia_xlsx
- Contacto del autor: support@vigilguard.com
