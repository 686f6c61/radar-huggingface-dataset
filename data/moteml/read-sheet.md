# moteml/read-sheet

## Resumen

`moteml/read-sheet` es un modelo de deteccion de tablas en hojas de calculo desarrollado por moteml, publicado bajo licencia Apache 2.0 y distribuido a traves de la libreria `moteml`. Su tarea es localizar el rango exacto (filas y columnas) de cada tabla dentro de un libro de Excel real, con filas de titulo, notas, filas en blanco, subtotales y varias tablas apiladas en la misma hoja. El resultado permite cargar esas filas en una base de datos, un DataFrame u otra herramienta sin correccion manual.

No es un modelo de lenguaje: es un clasificador tabular basado en arboles potenciados (gradient boosting) que puntua rangos candidatos extraidos de una rejilla de caracteristicas por celda. Ocupa 0,3 MB, se ejecuta en CPU de portatil y procesa una hoja pequena en unos 12 ms (menos de una decima de segundo en una hoja tipica de test, incluyendo la apertura del fichero). Soporta `.xlsx` y el antiguo `.xls`, funciona sin clave de API ni llamada de red, y el libro nunca sale de la maquina.

Su relevancia actual es practica: en la comparativa publicada por el autor frente a ExcelTableCNN (MIT, 201 MB), obtiene un 52,3 % de tablas encontradas exactamente frente al 41,6 % en el conjunto TableSense test (219 hojas), con una ventaja de +10,7 puntos (intervalo de confianza al 95 %: +2,3 a +18,5). En hojas con una sola tabla la ventaja sube a +23,5 puntos; en hojas con varias tablas apiladas pierde ligeramente (-1,4 puntos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de arboles de decision (modelo tabular); 197 arboles serializados en JSON plano |
| Parametros totales | No disponible (modelo de arboles; el fichero de pesos ocupa 0,3 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa hojas de hasta 3.000 filas y 300 columnas (por encima se recorta y se marca como clipped) |
| Tipos de cuantizacion | No aplica; los arboles se almacenan como JSON plano sin cuantizacion |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON comprimido (`read-sheet-0.1.0.json.gz`); incluido en el paquete `moteml` |
| Entrada | Libros `.xlsx` y `.xls` |
| Salida | Rangos de tabla (hoja, rango A1, puntuacion) y, opcionalmente, valores de celda |
| Hardware objetivo | CPU (sin GPU) |

## Arquitectura y entrenamiento

El modelo convierte cada hoja en una rejilla de pequenos hechos por celda: si esta vacia, si contiene texto, numero o fecha, negrita, bordes, relleno, celdas combinadas, longitud del texto y palabras clave como "total". A partir de esa rejilla se generan rangos candidatos cortando por filas y columnas en blanco, por grupos de celdas contiguas y recortando bordes finos. Un modelo de arboles potenciados puntua cada candidato con 91 caracteristicas numericas y se conservan los mejores rangos que no se solapan.

El entrenamiento uso tres fuentes de hojas: 1.401 hojas de entrenamiento de TableSense anotadas por personas (las hojas de test quedaron fuera), 700 hojas generadas por codigo propio con tablas largas seccionadas y tablas apiladas, y 638 hojas de Sheetpedia (CC BY-SA 4.0) anotadas por modelos grandes, usadas solo cuando al menos tres de Claude, Codex, Gemini y qwen3.8:27b coincidian exactamente en los rangos. Ninguna hoja de entrenamiento coincide con las de test. Los hiperparametros se ajustaron solo con material de entrenamiento; ninguno de los conjuntos de test guio decisiones de esta version.

## Capacidades

- Deteccion del rango exacto (las cuatro esquinas) de cada tabla en una hoja de calculo.
- Manejo de hojas reales con filas de titulo, notas, filas en blanco, subtotales y varias tablas en una misma hoja.
- Lectura de ficheros `.xlsx` y `.xls`.
- Extraccion opcional de los valores de celda de cada tabla detectada (`values=True`).
- Exportacion a CSV por tabla mediante la orden `moteml read sheet`.
- Ejecucion en CPU sin red, sin clave de API y sin salida de datos de la maquina.
- Puntuacion por rango detectado (por ejemplo, `score 0.99`), util para filtrar detecciones dudosas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales: es un clasificador tabular, no un modelo generativo.
- No detecta cabeceras, filas de totales ni el tipo de contenido de cada columna; solo rangos.

## Casos de uso

- Ingesta de libros financieros a base de datos: `moteml.read_sheet("payables.xlsx", values=True)` devuelve hoja, rango y valores de cada tabla, de modo que un pipeline ETL puede volcar cuentas de proveedores o balances a una tabla SQL sin limpiar el Excel a mano.
- Normalizacion de informes de organismos publicos: con un 63,8 % de tablas exactas en StatSheets (516 hojas de 14 oficinas de estadistica como ABS, BEA, INSEE, ILO, OECD o WHO), es adecuado para procesos por lotes donde se acepta revision humana de los fallos y se prioriza no enviar datos fuera.
- Procesamiento en entornos con restricciones de confidencialidad: al ejecutarse en CPU y sin llamadas de red, encaja en banca, sanidad o administracion publica donde el libro no puede salir del edificio; el coste por hoja es cero frente al de un modelo grande por API.
- Clasificacion previa en un pipeline de datos: marcar que hojas de un libro contienen tablas y cuales son portadas o notas, para dirigir el esfuerzo de extraccion solo a las hojas relevantes.
- Extraccion masiva de hojas de calculo heredadas (`.xls`): en StatSheets obtiene un 63,4 % exacto en ficheros `.xls` (253 hojas), practicamente igual que ExcelTableCNN (63,3 %), lo que lo hace util para migraciones de archivos antiguos.
- Integracion en herramientas de analisis de datos en portatil: 12 ms por hoja pequena y menos de 0,1 s por hoja tipica permiten detectar tablas de forma interactiva dentro de un notebook o un CLI sin penalizar la experiencia.
- Filtrado por confianza: la puntuacion por rango permite derivar a revision manual las detecciones por debajo de un umbral y automatizar solo las de puntuacion alta.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente; reproducibles con `score.py` del repositorio). "Exact" significa que los cuatro bordes de la tabla son correctos; "within 2" permite un error de hasta dos filas o columnas por borde. La metrica es F1, que penaliza tanto tablas no detectadas como rangos erroneos.

TableSense test (219 hojas de libros de empresa e investigacion: Enron, EUSES, FUSE, anotadas por personas):

| Hojas | read-sheet, exact | ExcelTableCNN, exact | Diferencia | Intervalo al 95 % | read-sheet, within 2 | ExcelTableCNN, within 2 |
|---|---|---|---|---|---|---|
| Todas (219) | 52,3 % | 41,6 % | +10,7 | +2,3 a +18,5 | 65,3 % | 60,0 % |
| Una tabla (159) | 66,0 % | 42,6 % | +23,5 | +13,8 a +33,2 | 84,6 % | 60,6 % |
| Varias tablas (60) | 39,3 % | 40,7 % | -1,4 | -15,1 a +9,8 | 46,9 % | 59,5 % |

StatSheets (516 hojas de 14 oficinas de estadistica, anotadas por otro equipo, Gauquier, Manolescu y Senellart, CIKM 2025):

| Hojas | read-sheet, exact | ExcelTableCNN, exact | Diferencia | Intervalo al 95 % | read-sheet, within 2 | ExcelTableCNN, within 2 |
|---|---|---|---|---|---|---|
| Todas (516) | 63,8 % | 58,0 % | +5,8 | +1,2 a +10,5 | 76,3 % | 73,5 % |
| `.xlsx` (263) | 64,2 % | 52,9 % | +11,3 | +4,2 a +18,3 | 75,1 % | 67,2 % |
| `.xls` (253) | 63,4 % | 63,3 % | +0,1 | -6,2 a +6,5 | 77,6 % | 80,2 % |
| Una tabla (478) | 70,4 % | 61,9 % | +8,5 | +3,8 a +13,7 | 82,9 % | 76,0 % |
| Varias tablas (38) | 21,6 % | 38,4 % | -16,7 | -30,1 a -4,0 | 33,8 % | 61,1 % |

Dato adicional de la model card: en un piloto de 60 hojas, modelos grandes de chat (Gemini, Codex y Claude) encontraron entre un 88 % y un 90 % de tablas exactas, frente al 71 % de read-sheet. La ventaja de read-sheet es el coste y la latencia (menos de una decima de segundo frente a medio minuto) y la ausencia de salida de datos.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo ocupa 0,3 MB y se ejecuta en CPU.
- GPU recomendadas: ninguna; no aplica.
- Cabe en cualquier portatil con CPU; el cuello de botella es la lectura del fichero Excel, no el modelo.
- Despliegue: paquete `moteml` (`pip install "moteml[read]"`), con CLI (`moteml read sheet`) y API de Python (`moteml.read_sheet`). No aplica vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo de lenguaje.
- Latencia: unos 12 ms en una hoja pequena y menos de 0,1 s en una hoja tipica de test, incluyendo la apertura del fichero.
- Limite de entrada: hojas de hasta 3.000 filas y 300 columnas; las mayores se leen hasta ese tamano y se marcan como recortadas (`clipped`).

## Comparativa con modelos similares

| Modelo | Enfoque | Tamano | Exacto (TableSense, 219) | Exacto (StatSheets, 516) | Licencia | Notas |
|---|---|---|---|---|---|---|
| read-sheet 0.1.0 | Gradient boosting sobre caracteristicas de celda | 0,3 MB | 52,3 % | 63,8 % | Apache 2.0 | CPU, sin red, <0,1 s por hoja |
| ExcelTableCNN | CNN sobre imagen de la hoja | 201 MB | 41,6 % | 58,0 % | MIT | Mejor en hojas con varias tablas apiladas |
| Gemini, Codex, Claude (piloto de 60 hojas) | LLM multimodal/generativo | No disponible | 88-90 % (piloto) | No disponible | Propietaria | Mas exactos pero lentos (medio minuto) y con coste por hoja |

## Limitaciones y advertencias

- Varias tablas apiladas en una hoja: es el punto debil principal. En TableSense obtiene 39,3 % exacto frente a 40,7 % de ExcelTableCNN, y en StatSheets 21,6 % frente a 38,4 % (-16,7 puntos); tiende a fusionar tablas proximas entre si.
- Los modelos grandes de chat son mas precisos (88-90 % frente a 71 % en un piloto de 60 hojas), a cambio de mayor latencia y coste.
- Hojas de mas de 3.000 filas o 300 columnas se recortan y se marcan como `clipped`, con posible perdida de tablas.
- Solo detecta rangos: no identifica que filas son cabeceras o totales ni que contiene cada columna.
- No lee CSV (por diseno, un CSV contiene una sola tabla) e ignora graficos e imagenes.
- El modelo se entreno con anotaciones de modelos grandes (Claude, Codex, Gemini, qwen3.8:27b) sobre Sheetpedia, por lo que hereda sus sesgos de anotacion en esa parte del conjunto.
- Idiomas: etiquetado solo para ingles; no hay datos publicados sobre su comportamiento con hojas en otros idiomas.
- Resultados de benchmarks declarados por el autor y no verificados de forma independiente; el repositorio incluye `score.py` para reproducirlos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de las fuentes de datos de entrenamiento (TableSense con anotaciones bajo MIT, Sheetpedia bajo CC BY-SA 4.0).
- Version 0.1.0 con 30 descargas y 0 likes en el momento de la consulta: ecosistema y soporte limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moteml/read-sheet
- Dataset de benchmark y ficheros de test: https://huggingface.co/datasets/moteml/read-sheet-bench
- ExcelTableCNN (rival comparado): https://huggingface.co/flagro/exceltablecnn-venron2
- Dataset Sheetpedia: https://huggingface.co/datasets/tianzl66/Sheetpedia_xlsx
- Referencia StatSheets: Gauquier, Manolescu y Senellart, CIKM 2025 (sin URL en la informacion disponible)
