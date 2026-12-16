# moteml/read-columns

## Resumen

`moteml/read-columns` es un modelo de clasificación tabular desarrollado por MoteML que asigna a cada columna de un fichero financiero una de 11 funciones semanticas (vendor_name, vendor_id, amount, date, fiscal_period, description, department, account_category, document_number, address, other) y selecciona las cuatro columnas clave para analisis de gasto: proveedor, importe, fecha y descripcion. El modelo resuelve el problema de mapear columnas manualmente en exportaciones de cuentas a pagar con cabeceras heterogeneas (`Supplier`, `Inv Desc`, `Amt USD`, `VCODE`, `CHKSUBTOT`, `DPT`) o sin cabecera alguna.

Con 27 MB de peso, inferencia en CPU (1,67 ms por columna) y sin dependencia de API externa, el modelo se presenta como alternativa local a reglas por palabras clave y a LLM de gran tamano. La version 0.1.0 se distribuye bajo licencia Apache 2.0 y esta orientada exclusivamente a cabeceras en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado de dos componentes: modelo lineal sobre caracteristicas de cabecera/valores y modelo de texto (all-MiniLM-L6-v2 fine-tuned, ONNX int8) |
| Parametros totales | No disponible (repo de 0,0 GB; peso de 27 MB segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (clasificacion por columna, no generativa) |
| Tipos de cuantizacion | ONNX int8 (8 bits) para el componente de texto; componente lineal en JSON gzip |
| Idiomas soportados | Ingles (`language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX int8 y ficheros JSON gzip (`a_headers.json.gz`, `a_hidden.json.gz`, `b.int...`) |

## Arquitectura y entrenamiento

El modelo combina dos partes con peso 50/50. La parte A es un modelo lineal sobre las letras de la cabecera, la forma de los valores (digitos convertidos a `9` y letras a `a`, de modo que `INV-20391` se representa como `AAA-99999`), palabras presentes en los valores y estadisticas de valor (fechas, importes, anos, codigos postales, longitud de texto). Cuando no hay cabecera, se emplea una variante solo-valores. La parte B es un modelo de texto pequeno (all-MiniLM-L6-v2 ajustado y exportado a ONNX int8) que lee la cadena `cabecera | valor ; valor ; ...`.

El entrenamiento se realizo sobre 16.733 columnas: 14.354 procedentes de 649 ficheros financieros publicos etiquetados por qwen3.8:27b a partir de las descripciones de columna de los portales (con un 95,1% de coincidencia con las etiquetas revisadas antes de usarse) y 2.379 de 118 ficheros etiquetados con el mismo protocolo que el conjunto de test. Ningun portal del conjunto de test aporto ficheros de entrenamiento, y el diseno y la mezcla de componentes se decidio unicamente sobre los 118 ficheros revisados.

## Capacidades

- Clasificacion de columnas en 11 roles semanticos: vendor_name, vendor_id, amount, date, fiscal_period, description, department, account_category, document_number, address y other.
- Seleccion de las cuatro columnas relevantes para analisis de gasto (proveedor, importe, fecha, descripcion).
- Funcionamiento con cabeceras publicadas y en modo sin cabecera (solo valores).
- Procesamiento de ficheros CSV y de todas las tablas detectadas en libros de trabajo mediante `read-sheet`.
- Inferencia local en CPU sin API key ni salida de datos del equipo.
- Integracion mediante CLI (`moteml read columns payables.xlsx`) y API Python (`moteml.load("read-columns")`, `m.predict(...)`).
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Importacion de exportaciones de cuentas a pagar: el modelo etiqueta automaticamente columnas con nombres opacos (`VCODE`, `CHKSUBTOT`, `DPT`) y permite cargar el fichero sin mapeo manual, reduciendo el tiempo de onboarding de nuevos proveedores de datos.
- Pipeline ETL de analisis de gasto: selecciona las cuatro columnas clave (proveedor, importe, fecha, descripcion) en cada fichero entrante, lo que permite alimentar un modelo de datos comun sin intervencion humana.
- Procesamiento de datos abiertos gubernamentales: funciona sobre exportaciones de portales publicos estadounidenses (pagos a proveedores, checkbooks, compras, gastos) con cabeceras heterogeneas entre organismos.
- Limpieza de ficheros sin fila de cabecera: en modo solo-valores clasifica columnas a partir de patrones de datos (formatos de fecha, importes, codigos postales), util en exportaciones legacy o mal formadas.
- Validacion previa a la carga en un data warehouse: el modelo actua como paso de inspeccion que detecta si las columnas esperadas existen antes de insertar registros en produccion.
- Automatizacion en entorno de escritorio o portatil: al ejecutarse en CPU con 27 MB y 1,67 ms por columna, puede integrarse en utilidades locales de contabilidad sin infraestructura de GPU ni servicios en la nube.
- Normalizacion de ficheros en herramientas de conciliacion bancaria: clasificar columnas de fecha, importe y descripcion permite emparejar movimientos con facturas de forma automatica.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card (conjunto de 103 ficheros publicos de 34 portales gubernamentales de EE. UU., 2.238 columnas; etiquetas generadas por dos modelos grandes y desempate por un tercero):

Con cabeceras publicadas:

| Metodo | Columnas correctas | Media por fichero | vendor | amount | date | description | Cuatro campos de gasto correctos |
|---|---|---|---|---|---|---|---|
| read-columns 0.1.0 | 88,6% | 89,5% | 94% | 95% | 99% | 98% | 30 de 31 ficheros |
| Reglas por palabras clave de cabecera | 66,3% | 72,4% | 72% | 53% | 89% | 78% | 9 de 31 ficheros |
| Reglas por palabras clave y luego por valores | 64,2% | 69,0% | 77% | 78% | 93% | 84% | 7 de 31 ficheros |
| qwen3.8:27b (27B, en Mac Studio) | 74,1% | 86,2% | 95% | 40% | 89% | 96% | 25 de 31 ficheros |

Con cabeceras ocultas (solo valores):

| Metodo | Columnas correctas | Media por fichero | vendor | amount | date | description | Cuatro campos de gasto correctos |
|---|---|---|---|---|---|---|---|
| read-columns 0.1.0 | 73,7% | 73,0% | 88% | 89% | 98% | 76% | 16 de 31 ficheros |
| Reglas por palabras clave de cabecera | 19,9% | 15,9% | 0% | 0% | 0% | 0% | 0 de 31 ficheros |
| Reglas por palabras clave y luego por valores | 50,6% | 49,8% | 45% | 83% | 97% | 38% | 3 de 31 ficheros |
| qwen3.8:27b (27B, en Mac Studio) | 63,8% | 72,0% | 86% | 44% | 93% | 91% | 14 de 31 ficheros |

El autor indica ademas que la libreria `infermap` (MIT) encontro los cuatro campos de gasto en 4 de 31 ficheros. La metrica "cuatro campos correctos" se calcula sobre 31 ficheros, por lo que el autor la describe como una senal fuerte, no como una cifra precisa.

## Requisitos de hardware

- Inferencia en CPU: 27 MB de peso, 1,67 ms por columna en un portatil, sin necesidad de GPU.
- GPU recomendadas: no aplica; el modelo esta disenado para ejecucion en CPU.
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU dedicada.
- Despliegue: paquete `moteml` (`pip install "moteml[all]"`), CLI `moteml read columns` y API Python `moteml.load("read-columns")`; pesos en ONNX int8 y JSON gzip.
- Latencia y throughput: 1,67 ms por columna segun el autor; throughput agregado no disponible.

## Comparativa con modelos similares

| Modelo / metodo | Tipo | Tamano | Columnas correctas (con cabecera) | Columnas correctas (sin cabecera) | Licencia |
|---|---|---|---|---|---|
| read-columns 0.1.0 | Clasificador tabular local | 27 MB | 88,6% | 73,7% | Apache 2.0 |
| Reglas por palabras clave de cabecera | Heuristica | No aplica | 66,3% | 19,9% | No aplica |
| qwen3.8:27b | LLM generativo | 27B | 74,1% | 63,8% | No disponible |
| infermap | Libreria de schema-mapping | No disponible | 4 de 31 ficheros con los cuatro campos correctos | No disponible | MIT |

## Limitaciones y advertencias

- Sin cabecera, la precision baja a aproximadamente 3 de cada 4 columnas; vendor_name y description son los roles mas dificiles de distinguir solo por valores, por lo que conviene revisar el resultado en ficheros sin fila de cabecera.
- Entrenado y evaluado sobre ficheros financieros del sector publico estadounidense; las exportaciones de empresas privadas usan otra terminologia y la precision esperada es menor hasta que se mida.
- La distincion entre department y account_category, asi como los numeros de proyecto, dependen del contexto y sus etiquetas son menos fiables.
- Las fechas e importes del conjunto de test proceden de un servicio web en formatos limpios (por ejemplo, `2026-10-02T00:00:00`); las exportaciones reales son mas sucias.
- Solo admite cabeceras en ingles.
- Las etiquetas de test fueron generadas por modelos grandes con revision humana parcial (un 3% de cambios en una comprobacion de 200 etiquetas), no por anotacion humana exhaustiva.
- La metrica de "cuatro campos de gasto correctos" se basa en 31 ficheros y debe interpretarse como indicativa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantias de precision en dominios distintos al financiero publico estadounidense.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moteml/read-columns
- Dataset de evaluacion: https://huggingface.co/datasets/moteml/read-columns-bench
- Modelo complementario read-sheet: https://huggingface.co/moteml/read-sheet
- Libreria infermap: https://pypi.org/project/infermap/
- Resultados de busqueda web: no se han encontrado enlaces relevantes al modelo en la busqueda proporcionada.
