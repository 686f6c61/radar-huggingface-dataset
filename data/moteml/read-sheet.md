# moteml/read-sheet

## Resumen

read-sheet 0.1.0 es un modelo de detección de tablas en hojas de cálculo desarrollado por moteml, publicado bajo el identificador `moteml/read-sheet` en Hugging Face. Su tarea es localizar todas las tablas presentes en un libro de Excel realista —con filas de título, notas, filas en blanco, subtotales y varias tablas en una misma hoja— y devolver el rango exacto de cada una para que las filas puedan cargarse en una base de datos, un data frame u otra herramienta sin corrección manual.

No es un modelo de lenguaje: es un clasificador tabular (pipeline `tabular-classification`) implementado como un conjunto de 197 árboles de decisión potenciados (boosted trees) serializados en JSON, con un tamaño de 0,3 MB. Se ejecuta en CPU de portátil con latencias de 12 ms para hojas pequeñas y por debajo de 0,1 s para una hoja de test típica, incluyendo la apertura del fichero. Soporta `.xlsx` y `.xls`, no requiere clave de API ni conexión de red, y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en que compite con detectores basados en visión como ExcelTableCNN (201 MB, MIT) y con modelos de chat de gran tamaño (Gemini, Codex, Claude), superando al primero en precisión exacta en dos conjuntos de test públicos (52,3 % frente a 41,6 % en TableSense; 63,8 % frente a 58,0 % en StatSheets) con un modelo tres órdenes de magnitud más pequeño y sin coste por hoja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de 197 árboles de decisión potenciados (boosted trees) sobre 91 características por candidato de rango |
| Parametros totales | No disponible (modelo de 0,3 MB; 197 árboles en JSON) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; límite operativo de lectura: hojas de hasta 3.000 filas y 300 columnas (se recortan y marcan como `clipped`) |
| Tipos de cuantizacion | No disponible (no es una red neuronal; el modelo se distribuye como JSON comprimido `read-sheet-0.1.0.json.gz`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON comprimido con gzip (`read-sheet-0.1.0.json.gz`); incluido en el paquete `moteml` |

## Arquitectura y entrenamiento

El modelo no es una red neuronal ni un transformer. Cada hoja se convierte en una rejilla de hechos por celda: vacía, texto, número o fecha; negrita; bordes; relleno; celdas combinadas; longitud del texto; y palabras clave como "total". A partir de esa rejilla se generan rangos candidatos cortando por filas y columnas en blanco, por grupos de celdas contiguas y por recorte de bordes finos. Un modelo de árboles potenciados puntúa cada candidato con 91 características numéricas y se conservan los mejores rangos que no se solapan.

El entrenamiento combinó tres fuentes: 1.401 hojas de entrenamiento de TableSense anotadas por personas (anotaciones bajo etiqueta MIT en la copia del Hub; las hojas de test quedaron reservadas), 700 hojas generadas por código propio con tablas largas seccionadas y tablas apiladas, y 638 hojas de Sheetpedia (CC BY-SA 4.0) anotadas por modelos grandes, aceptando una hoja solo cuando al menos tres de Claude, Codex, Gemini y qwen3.8:27b coincidían exactamente en los rangos. Ninguna hoja de entrenamiento coincide con las de test. Los hiperparámetros se eligieron únicamente con material de entrenamiento; ninguno de los dos conjuntos de test guió decisión alguna para esta versión.

## Capacidades

- Detección de rangos de tabla en hojas `.xlsx` y `.xls`, devolviendo el rango exacto (por ejemplo `A4:C10`) y, opcionalmente, los valores de las celdas.
- Manejo de hojas realistas con filas de título, notas, filas en blanco, subtotales y varias tablas por hoja.
- Exportación de cada tabla detectada a CSV mediante la CLI (`moteml read sheet fichero.xlsx --csv-dir tables/`).
- Puntuación de confianza por tabla detectada (score, por ejemplo 0,99).
- Ejecución local en CPU sin clave de API ni llamada de red: el libro nunca sale de la máquina.
- No realiza clasificación de cabeceras, totales ni tipos de columna; no lee CSV ni interpreta gráficos o imágenes.

## Casos de uso

- **Ingesta de libros de negocio en un pipeline de datos**: `moteml.read_sheet("payables.xlsx", values=True)` devuelve por cada tabla la hoja, el rango y los valores, de modo que las filas se cargan directamente en una base de datos o un data frame sin limpieza manual previa.
- **Procesamiento por lotes de informes financieros**: al ejecutarse en CPU en menos de 0,1 s por hoja típica y sin coste por hoja, permite recorrer carpetas enteras de `.xlsx` y `.xls` en un servidor modesto antes de aplicar validaciones posteriores.
- **Automatización de la exportación a CSV**: la CLI `moteml read sheet payables.xlsx --csv-dir tables/` convierte cada tabla detectada en un CSV independiente, útil para alimentar herramientas que esperan ficheros planos.
- **Procesamiento de documentos con datos sensibles**: al no hacer ninguna llamada de red, es adecuado para libros que no pueden salir de la organización (por ejemplo, datos de personal o contabilidad interna).
- **Preprocesado para modelos de lenguaje**: usar los rangos detectados para recortar las tablas antes de enviarlas a un LLM, reduciendo el número de tokens y evitando que el modelo tenga que localizar las tablas por sí mismo.
- **Integración en cuadernos de análisis exploratorio**: detectar automáticamente las tablas de un libro de estadísticas oficiales (por ejemplo, ficheros de oficinas como ABS, BEA, INSEE, ILO, OECD o WHO presentes en StatSheets) para cargarlas en pandas sin inspección manual.
- **Control de calidad de libros recibidos de terceros**: marcar hojas con más de 3.000 filas o 300 columnas (se recortan y se señalan como `clipped`) y revisar las tablas con score bajo antes de aceptarlas en un flujo de producción.

## Benchmarks y rendimiento

Conjunto **TableSense** (219 hojas de libros de empresa e investigación: Enron, EUSES, FUSE, anotadas por personas). "Exact" significa que los cuatro bordes de la tabla son correctos; "within 2" permite un error de hasta dos filas o columnas por borde; la métrica es F1.

| Hojas | read-sheet exact | ExcelTableCNN exact | Diferencia | Rango de azar | read-sheet within 2 | ExcelTableCNN within 2 |
|---|---|---|---|---|---|---|
| todas (219) | 52,3 % | 41,6 % | +10,7 | +2,3 a +18,5 | 65,3 % | 60,0 % |
| una tabla (159) | 66,0 % | 42,6 % | +23,5 | +13,8 a +33,2 | 84,6 % | 60,6 % |
| varias tablas (60) | 39,3 % | 40,7 % | -1,4 | -15,1 a +9,8 | 46,9 % | 59,5 % |

Conjunto **StatSheets** (516 hojas de Excel de 14 oficinas públicas de estadística: ABS, BEA, INSEE, ILO, OECD, WHO y otras; anotadas a mano por otro equipo, Gauquier, Manolescu, Senellart, CIKM 2025).

| Hojas | read-sheet exact | ExcelTableCNN exact | Diferencia | Rango de azar | read-sheet within 2 | ExcelTableCNN within 2 |
|---|---|---|---|---|---|---|
| todas (516) | 63,8 % | 58,0 % | +5,8 | +1,2 a +10,5 | 76,3 % | 73,5 % |
| ficheros .xlsx (263) | 64,2 % | 52,9 % | +11,3 | +4,2 a +18,3 | 75,1 % | 67,2 % |
| ficheros .xls (253) | 63,4 % | 63,3 % | +0,1 | -6,2 a +6,5 | 77,6 % | 80,2 % |
| una tabla (478) | 70,4 % | 61,9 % | +8,5 | +3,8 a +13,7 | 82,9 % | 76,0 % |
| varias tablas (38) | 21,6 % | 38,4 % | -16,7 | -30,1 a -4,0 | 33,8 % | 61,1 % |

En un piloto de 60 hojas, Gemini, Codex y Claude encontraron aproximadamente entre el 88 % y el 90 % de las tablas de forma exacta, frente al 71 % de read-sheet. Todos los números pueden recalcularse con `score.py` en el repositorio del modelo; los ficheros de test están en el dataset `moteml/read-sheet-bench`.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo no usa GPU y se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier portátil con CPU: el modelo ocupa 0,3 MB y la latencia declarada es de 12 ms para una hoja pequeña y menos de 0,1 s para una hoja de test típica, incluyendo la apertura del fichero.
- Opciones de despliegue: paquete Python `moteml` (`pip install "moteml[read]"`), con API `moteml.read_sheet(...)` y CLI `moteml read sheet`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 12 ms por hoja pequeña; menos de 0,1 s por hoja típica; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Licencia | TableSense exact (todas) | StatSheets exact (todas) | Notas |
|---|---|---|---|---|---|---|
| read-sheet 0.1.0 | Boosted trees (197 árboles) | 0,3 MB | Apache 2.0 | 52,3 % | 63,8 % | CPU local, sin red, `.xlsx` y `.xls` |
| ExcelTableCNN | Detector CNN (flagro/exceltablecnn-venron2) | 201 MB | MIT | 41,6 % | 58,0 % | Mejor en hojas con varias tablas apiladas |
| Gemini / Codex / Claude (piloto de 60 hojas) | LLM de chat | No disponible | No disponible | 88-90 % aprox. (piloto) | No disponible | Mayor precisión, pero ~30 s por hoja, coste por hoja y envío de ficheros a la nube |

## Limitaciones y advertencias

- **Varias tablas apiladas en una misma hoja**: ExcelTableCNN es mejor en ese caso, sobre todo en la métrica "within 2" (46,9 % frente a 59,5 % en TableSense; 33,8 % frente a 61,1 % en StatSheets). read-sheet tiende a fusionar tablas próximas entre sí; es el principal punto a mejorar en la próxima versión.
- **Precisión inferior a los LLM de chat**: en el piloto de 60 hojas, Gemini, Codex y Claude encontraron aproximadamente el 88-90 % de las tablas de forma exacta, frente al 71 % de read-sheet. La ventaja de read-sheet es la velocidad, el coste cero por hoja y el procesamiento local.
- **Límites de tamaño**: las hojas de más de 3.000 filas o 300 columnas se leen hasta ese tamaño y se marcan como `clipped`.
- **Alcance funcional**: solo devuelve rangos de tabla; no identifica filas de cabecera, filas de totales ni el contenido de cada columna.
- **Formatos no soportados**: no lee CSV (contienen una sola tabla por diseño) e ignora gráficos e imágenes.
- **Idioma**: el modelo está etiquetado únicamente para inglés; no se declara soporte para hojas en otros idiomas.
- **Riesgo de alucinación**: no aplica en el sentido habitual (no genera texto), pero sí existe riesgo de rangos incorrectos o fusionados, cuantificado en las métricas de la sección de benchmarks.
- **Licencia**: Apache 2.0 permite uso comercial; las anotaciones de TableSense usadas en entrenamiento están bajo etiqueta MIT en la copia del Hub y Sheetpedia bajo CC BY-SA 4.0, por lo que conviene revisar las obligaciones de atribución de esa fuente si se redistribuye el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moteml/read-sheet
- Dataset de benchmarks: https://huggingface.co/datasets/moteml/read-sheet-bench
- Organización MoteML: https://huggingface.co/moteml
- Modelo rival ExcelTableCNN: https://huggingface.co/flagro/exceltablecnn-venron2
- Dataset Sheetpedia: https://huggingface.co/datasets/tianzl66/Sheetpedia_xlsx
- Contacto: support@vigilguard.com
