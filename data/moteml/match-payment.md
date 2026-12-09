# moteml/match-payment

## Resumen

MoteML match-payment 0.10.0 es un paquete de software publicado en Hugging Face bajo el identificador `moteml/match-payment`, desarrollado por MoteML, que resuelve el problema de conciliacion bancaria y aplicacion de cobros: emparejar cada pago entrante con las facturas pendientes que liquida. No se trata de un modelo entrenado con pesos neuronales, sino de un metodo empaquetado que combina coincidencia difusa de nombres de proveedor (mediante rapidfuzz) con busqueda acotada de subconjuntos de importes que suman exactamente el total del pago.

El autor justifica el enfoque con una medicion previa: sobre cinco registros publicos de ciudades y condados de EE. UU., la herramienta libre de subset-sum `dpss` (licencia MIT) acerto el 90,2% de los pagos de forma exacta, frente al 81,0% de un modelo de 27 mil millones de parametros sobre la misma maquina. La conclusion del autor es que no se necesita un modelo entrenado para esta tarea. El paquete se distribuye como biblioteca Python (`moteml[match]`) con interfaz de linea de comandos y API programatica, y esta etiquetado como `no-weights` y `cpu`, es decir, sin pesos y ejecutable en CPU.

Es relevante ahora porque ofrece una alternativa determinista y auditable a los enfoques basados en LLM para una tarea contable critica, con un conjunto de evaluacion publicado (12 registros no vistos, 93.412 pagos) y un script de puntuacion abierto. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Metodo empaquetado (coincidencia difusa de nombres + busqueda acotada de subconjuntos de importes); no es una red neuronal |
| Parametros totales | no disponible (sin pesos; etiqueta `no-weights`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no aplica (sin pesos que cuantizar) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el paquete se instala via `pip install "moteml[match]"`; no distribuye pesos) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni entrenamiento en el sentido habitual. El paquete implementa un pipeline deterministico de cuatro pasos descrito en la model card: primero identifica al pagador como el proveedor de factura cuyo nombre esta mas cerca del texto del beneficiario del pago, usando rapidfuzz (MIT) y probando hasta tres nombres cercanos, conservando el que mejor cuadra con el importe; segundo, si existe exactamente una factura abierta de ese proveedor con el importe del pago, la selecciona; tercero, en caso contrario busca todos los conjuntos de facturas abiertas cuyos importes sumen exactamente el pago (se admiten notas de credito, hasta 40 facturas, busqueda acotada) y los ordena por cercania de fechas, menor numero de facturas abiertas antiguas omitidas, cercania de numeros de factura y menor numero de facturas; cuarto, marca el resultado como seguro para contabilizar sin revision cuando aplica el paso 2 o cuando encaja exactamente un unico conjunto, y en caso contrario lo senala con el motivo.

El "entrenamiento" consistio en ajustar el metodo sobre cinco registros de pagos publicos de EE. UU. y probarlo una sola vez sobre doce registros no vistos. La model card indica que la columna de "seguro sin revision" se recalculo tras corregir un fallo que contaba varias veces una misma respuesta y rebajaba la confianza; la primera ejecucion puntuada de la version congelada dio 72,6% en esa columna, con los mismos emparejamientos. No se mencionan RLHF, DPO ni datos sinteticos.

## Capacidades

- Emparejamiento de pagos con facturas abiertas: dado un extracto bancario o fichero de pagos y un listado de facturas pendientes, devuelve para cada pago la factura o conjunto de facturas que liquida.
- Identificacion del pagador por nombre: resuelve el proveedor de factura a partir del texto del beneficiario del pago mediante coincidencia difusa, tolerando variaciones de escritura.
- Busqueda de subconjuntos de importes: encuentra conjuntos de hasta 40 facturas cuyos importes suman exactamente el pago, admitiendo notas de credito.
- Puntuacion de confianza y marca de revision: cada resultado incluye un campo `confidence`, un flag `review` y una explicacion textual (`why`).
- Deteccion automatica de columnas por cabecera (fecha de contabilizacion, debito, descripcion, numero de factura, proveedor) o mediante opciones nombradas.
- Resumen agregado: genera un fichero de resumen con recuentos y totales unicamente.
- Procesamiento por lotes: la funcion `reconcile` procesa muchos pagos a la vez, localiza al pagador por nombre y consume las facturas utilizadas.
- Ejecucion en CPU: no requiere GPU ni pesos descargables.
- Interfaz de linea de comandos y API Python.

## Casos de uso

- Conciliacion bancaria automatizada en contabilidad: se ejecuta `moteml run bank-reconciliation bank_statement.xlsx open_invoices.xlsx --out matched.csv --summary summary.txt` sobre el extracto y las facturas abiertas, y el equipo contable revisa unicamente los pagos marcados con `review=True`, lo que reduce el trabajo manual a una fraccion del total.
- Aplicacion de cobros (cash application) en cuentas por cobrar: la funcion `moteml.reconcile(payments, invoices)` localiza al pagador por nombre y consume las facturas empleadas, adecuada para carteras con muchos pagos de clientes recurrentes.
- Pago de facturas a proveedores (accounts payable): dado un fichero de pagos emitidos y las facturas pendientes de proveedor, el metodo identifica que facturas liquida cada pago, util en departamentos que agrupan varias facturas en un solo pago.
- Auditoria y control interno: la explicacion textual (`why`) y la marca de revision permiten reconstruir por que se eligio cada emparejamiento, lo que facilita la trazabilidad ante auditores.
- Integracion en pipelines de datos: al ser una biblioteca Python con licencia Apache 2.0 y ejecucion en CPU, se puede invocar desde un job programado que procese los extractos diarios y escriba los resultados en una base de datos o en un ERP.
- Validacion de conciliaciones existentes: el script de puntuacion publicado junto al conjunto de datos permite medir la tasa de acierto del metodo sobre los registros propios de una organizacion antes de adoptarlo.
- Procesamiento de registros publicos de pagos: el metodo se diseno y evaluo sobre registros de pagos de ciudades y condados de EE. UU., por lo que encaja en la conciliacion de pagos gubernamentales que cuadran al centimo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 12 registros no vistos (93.412 pagos):

| Metodo | Emparejados exactamente | 1 factura | 2-5 facturas | 6+ facturas | Seguro sin revision (99% acierto) |
|---|---|---|---|---|---|
| moteml match payment | 93,0% | 96,7% | 89,4% | 52,4% | 81,2% |
| dpss, primera solucion | 90,6% | 95,2% | 88,2% | 32,5% | 78,7% |
| Factura del mismo importe | 72,5% | 96,9% | 0,0% | 0,0% | 65,3% |
| Facturas mas antiguas primero | 71,2% | 75,9% | 62,4% | 36,4% | 0,0% |

Resultados de extremo a extremo (comando completo: pagador localizado por nombre, facturas consumidas) sobre los dos registros de dominio publico del conjunto de prueba:

| Registro | Pagos | Emparejados exactamente | Con beneficiarios escritos como en una linea bancaria |
|---|---|---|---|
| Baton Rouge | 2.116 | 85,0% | 82,8% |
| Urbana | 370 | 98,1% | 97,6% |

Comparacion previa de diseno sobre 5 registros: `dpss` acerto el 90,2% de los pagos de forma exacta y un modelo de 27 mil millones de parametros el 81,0% sobre una muestra compartida, en la misma maquina. En Baton Rouge, los pagos de dos o mas facturas de extremo a extremo alcanzaron el 63,6%.

## Requisitos de hardware

- VRAM: no requiere GPU; el paquete esta etiquetado como `cpu` y no descarga pesos.
- GPU recomendadas: no aplica.
- GPU de consumo: no aplica, se ejecuta en CPU.
- Despliegue: instalacion via `pip install "moteml[match]"`; uso como biblioteca Python o mediante la CLI `moteml`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este paquete.
- Latencia y throughput: no disponibles en la informacion proporcionada. La busqueda de subconjuntos esta acotada a 40 facturas y se describe como "bounded search", pero no se publican tiempos.

## Comparativa con modelos similares

| Herramienta | Tipo | Enfoque | Rendimiento (12 registros no vistos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moteml match payment 0.10.0 | Metodo empaquetado | Coincidencia difusa + subset-sum acotado | 93,0% exacto; 81,2% seguro sin revision | Apache 2.0 | Paquete Python en Hugging Face |
| dpss | Herramienta libre de subset-sum | Busqueda de subconjuntos | 90,6% exacto; 78,7% seguro sin revision | MIT | Repositorio GitHub |
| Modelo de 27 mil millones de parametros (no identificado) | LLM | Generacion de texto | 81,0% exacto sobre muestra compartida de 5 registros | no disponible | no disponible |

No se dispone de datos de otras alternativas comerciales de conciliacion automatica en la informacion proporcionada.

## Limitaciones y advertencias

- Proveedor que factura el mismo importe varias veces: los datos no permiten saber que factura liquido el pago. Afecta a aproximadamente uno de cada nueve pagos de prueba; se marca para revision y acierta el 80% cuando se adivina.
- Pagos de clientes con deducciones, pagos parciales o comisiones bancarias no cuadran exactamente y quedan sin emparejar; los registros de prueba son pagos gubernamentales que cuadran al centimo.
- Mas de 300 facturas abiertas de un mismo proveedor (por ejemplo, suministros): solo se empareja cuando una unica factura tiene el mismo importe.
- En Baton Rouge, los pagos de dos o mas facturas de extremo a extremo solo alcanzan el 63,6%.
- Idioma: solo se declara soporte de ingles, lo que limita su uso con nombres de proveedores o descripciones en castellano.
- La cifra de "seguro sin revision" (81,2%) procede de una ejecucion corregida tras detectar un fallo de conteo; la primera ejecucion de la version congelada dio 72,6% en esa columna, con los mismos emparejamientos.
- Riesgo de alucinacion: no aplica en el sentido de un LLM, pero si existe riesgo de emparejamiento incorrecto cuando varios conjuntos de facturas suman el mismo importe; el flag `review` esta disenado para cubrirlo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las dependencias (rapidfuzz, MIT; dpss, MIT) y validar el metodo sobre los datos propios antes de confiar en el.
- El resumen generado contiene solo recuentos y totales, sin detalle por pago, lo que puede requerir postprocesado para informes contables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moteml/match-payment
- Conjunto de datos y banco de pruebas: https://huggingface.co/datasets/moteml/match-payment-bench
- Organizacion MoteML en Hugging Face: https://huggingface.co/moteml
- Herramienta dpss (subset-sum, MIT): https://github.com/europeanplaice/subset_sum
- Contacto del autor: support@vigilguard.com
