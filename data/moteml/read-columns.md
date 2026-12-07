# moteml/read-columns

## Resumen

read-columns 0.1.0 es un modelo pequeno de clasificacion tabular desarrollado por MoteML que asigna a cada columna de un fichero financiero una de 11 funciones semanticas (vendor_name, amount, date, description, etc.). Resuelve un problema concreto de ingenieria de datos: la carga automatica de exportaciones de cuentas por pagar cuyos encabezados son heterogeneos (`Supplier`, `VCODE`, `CHKSUBTOT`) o inexistentes. En lugar de mantener listas de palabras clave por cliente, el modelo predice el rol de cada columna a partir del texto del encabezado y de la forma de los valores.

Tecnicamente no es un transformer generativo sino un ensemble de dos componentes: un modelo lineal sobre caracteristicas del encabezado y de los valores, y un MiniLM-L6-v2 afinado y cuantizado a int8 en ONNX. El paquete completo ocupa 27 MB, se ejecuta en CPU (1,67 ms por columna en un portatil) y no requiere clave de API ni envia el fichero fuera de la maquina. La licencia es Apache 2.0.

Su relevancia es practica: sustituye la cartografia manual de columnas en pipelines de importacion de datos financieros con una precision del 88,6% por columna en ficheros de portales publicos de EE. UU. no vistos durante el entrenamiento, frente al 66,3% de las reglas de palabras clave y al 74,1% de un LLM de 27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble: modelo lineal (caracteristicas de encabezado y valores) + MiniLM-L6-v2 afinado, int8 ONNX |
| Parametros totales | no disponible (pesos empaquetados en 27 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada por columna: encabezado + valores de muestra) |
| Tipos de cuantizacion | int8 (ONNX) para el componente B; el componente A se distribuye como numeros planos en JSON gzip |
| Idiomas soportados | ingles (encabezados en ingles unicamente) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`b.int8.onnx`), tokenizer.json, JSON gzip (`a_headers.json.gz`, `a_hidden.json.gz`), `moteml.json` |

## Arquitectura y entrenamiento

El modelo combina dos predictores promediados al 50%. El componente A es un modelo lineal sobre las letras del encabezado, la forma de los valores (digitos convertidos a 9 y letras a a, de modo que `INV-20391` se lee como `AAA-99999`), palabras presentes en los valores y estadisticas de valor (fechas, importes, anos, codigos postales, longitud de texto). Cuando el fichero no tiene encabezado se usa una variante solo de valores. El componente B es un MiniLM-L6-v2 afinado que lee la concatenacion "encabezado | valor ; valor ; ..." y se distribuye cuantizado a int8 en ONNX.

El entrenamiento uso 16.733 columnas: 14.354 procedentes de 649 ficheros financieros publicos etiquetados por qwen3.8:27b leyendo las descripciones de columna de los propios portales (acuerdo del 95,1% con las etiquetas revisadas antes de usarlo) y 2.379 de 118 ficheros etiquetados con el mismo protocolo que el conjunto de test. Ningun portal del test aporto ficheros de entrenamiento y el diseno del modelo y la mezcla de componentes se eligieron sobre los 118 ficheros de entrenamiento revisados, no sobre el test.

## Capacidades

- Clasificacion de columnas en 11 roles: vendor_name, vendor_id, amount, date, fiscal_period, description, department, account_category, document_number, address, other.
- Seleccion de los cuatro campos de gasto (proveedor, importe, fecha y descripcion) que necesita un analisis de cuentas por pagar.
- Funcionamiento con encabezados publicados y con encabezados ocultos (solo valores).
- Procesamiento de CSV y de cada tabla que detecta `read-sheet` en un libro de Excel.
- Inferencia local en CPU sin clave de API ni salida de datos de la maquina.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es un clasificador tabular.

## Casos de uso

- Importacion automatica de exportaciones de cuentas por pagar: el modelo etiqueta cada columna de un CSV o XLSX y permite cargar el fichero sin que un analista mapee `VCODE`, `CHKSUBTOT` o `DPT` a mano; con 88,6% de columnas correctas evita la mayor parte del trabajo manual.
- Normalizacion de ficheros de portales publicos de gasto: util para agregadores que ingieren checkbooks y pagos a proveedores de multiples administraciones con esquemas distintos.
- Deteccion de campos de gasto para analitica: identifica proveedor, importe, fecha y descripcion en 30 de 31 ficheros de test con encabezados publicados, lo que permite alimentar cuadros de mando sin intervencion.
- Preprocesado en pipelines ETL: al ejecutarse en 1,67 ms por columna en CPU, puede integrarse como paso previo en un pipeline de ingesta que procese cientos de ficheros por lote.
- Ficheros sin fila de encabezado: con los encabezados ocultos acierta el 73,7% de columnas y los cuatro campos de gasto en 16 de 31 ficheros, util como primera pasada con revision humana posterior.
- Extraccion de datos en entornos con requisitos de privacidad: al no enviar el fichero a ningun servicio externo, encaja en flujos donde los datos financieros no pueden salir de la infraestructura del cliente.
- Enriquecimiento de libros de Excel: combinado con `read-sheet`, etiqueta todas las tablas de un libro y permite decidir cual contiene los datos de gasto.

## Benchmarks y rendimiento

Evaluacion sobre 103 ficheros de 34 portales de datos abiertos del gobierno de EE. UU. (2.238 columnas), ninguno usado en entrenamiento. Etiquetas revisadas por dos modelos grandes con desempate de un tercero; una comprobacion de 200 etiquetas acordadas cambio 6 (3%).

Con los encabezados tal como se publican:

| Metodo | Columnas correctas | Media por fichero | vendor | amount | date | description | Los cuatro campos correctos |
|---|---|---|---|---|---|---|---|
| read-columns 0.1.0 | 88,6% | 89,5% | 94% | 95% | 99% | 98% | 30 de 31 ficheros |
| Reglas de palabras clave en encabezado | 66,3% | 72,4% | 72% | 53% | 89% | 78% | 9 de 31 ficheros |
| Reglas de encabezado y luego de valores | 64,2% | 69,0% | 77% | 78% | 93% | 84% | 7 de 31 ficheros |
| qwen3.8:27b (27B, Mac Studio) | 74,1% | 86,2% | 95% | 40% | 89% | 96% | 25 de 31 ficheros |

Con los encabezados ocultos (solo valores):

| Metodo | Columnas correctas | Media por fichero | vendor | amount | date | description | Los cuatro campos correctos |
|---|---|---|---|---|---|---|---|
| read-columns 0.1.0 | 73,7% | 73,0% | 88% | 89% | 98% | 76% | 16 de 31 ficheros |
| Reglas de palabras clave en encabezado | 19,9% | 15,9% | 0% | 0% | 0% | 0% | 0 de 31 ficheros |
| Reglas de encabezado y luego de valores | 50,6% | 49,8% | 45% | 83% | 97% | 38% | 3 de 31 ficheros |
| qwen3.8:27b (27B, Mac Studio) | 63,8% | 72,0% | 86% | 44% | 93% | 91% | 14 de 31 ficheros |

La libreria de mapeo de esquemas infermap (MIT) encontro los cuatro campos de gasto en 4 de 31 ficheros. Los numeros corresponden a los ficheros cuantizados a 8 bits distribuidos.

## Requisitos de hardware

- Inferencia en CPU; no requiere GPU. El paquete pesa 27 MB.
- Latencia medida: 1,67 ms por columna en la CPU de un portatil.
- Cabe en cualquier maquina de consumo; no se han publicado requisitos minimos de RAM, aunque por el tamano del modelo son despreciables frente a los de un navegador.
- Despliegue mediante la libreria `moteml` (`pip install "moteml[all]"`), que descarga los 27 MB en el primer uso. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Ejecucion por linea de comandos (`moteml read columns payables.xlsx`) o por API de Python (`moteml.load("read-columns")` y `m.predict(...)`).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Columnas correctas (con encabezado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| read-columns 0.1.0 | Ensemble lineal + MiniLM int8 | no disponible (27 MB) | no aplica | 88,6% | Apache 2.0 | Hugging Face |
| qwen3.8:27b | LLM generativo | 27B | no disponible | 74,1% | no disponible | Requiere Mac Studio o GPU equivalente |
| Reglas de palabras clave | Heuristica | no aplica | no aplica | 66,3% | no aplica | Implementacion propia |
| infermap | Libreria de mapeo de esquemas | no aplica | no aplica | 4 de 31 ficheros con los cuatro campos | MIT | PyPI |

## Limitaciones y advertencias

- Sin encabezados acierta aproximadamente 3 de cada 4 columnas; los nombres de proveedor y las descripciones de texto libre son los mas dificiles de distinguir solo por sus valores. Conviene revisar el resultado cuando el fichero no tenga fila de encabezado.
- Entrenado y evaluado con ficheros financieros del sector publico de EE. UU.; las exportaciones de empresas privadas usan otros terminos y la precision previsiblemente sera menor hasta que se mida.
- Las etiquetas de department frente a account_category y los numeros de proyecto dependen del contexto y son menos fiables.
- Las fechas y numeros de los ficheros de test procedian de un servicio web en formatos limpios (2026-10-02T00:00:00); las exportaciones reales son mas sucias.
- Solo admite encabezados en ingles.
- El conjunto de test para la metrica "los cuatro campos correctos" son 31 ficheros: es una senal fuerte, no una cifra precisa.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de clasificacion erronea silenciosa: el modelo siempre asigna un rol, sin indicar incertidumbre por columna.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moteml/read-columns
- Dataset de evaluacion y script `score.py`: https://huggingface.co/datasets/moteml/read-columns-bench
- Modelo complementario read-sheet: https://huggingface.co/moteml/read-sheet
- Organizacion MoteML: https://huggingface.co/moteml
- Libreria infermap (comparativa): https://pypi.org/project/infermap/
- Contacto del autor: support@vigilguard.com
