# jonbaldie/ledger-3b

## Resumen

Ledger-3B es un modelo de autoencoders especializado en datos financieros tabulares, desarrollado por jonbaldie. No es un modelo de lenguaje: su funcion es comprimir cuatro informes trimestrales de un banco estadounidense (128 importes en miles de dolares, procedentes de campos FDIC) en un codigo de 64 numeros y reconstruirlos posteriormente. El nombre "3B" alude a los 3.000 millones de pesos totales repartidos en una mezcla de 15 autoencoders.

Cada experto parte de Ledger-200M (un autoencoder de 200 millones de parametros) y se entrena durante tres pasadas adicionales sobre el subconjunto de filas que le asigna el primer componente principal del dato de entrada. La codificacion emplea 100 millones de pesos y la decodificacion otros 100 millones. El modelo se publica como un binario de 12 GB con una implementacion de inferencia en C11, sin dependencias de frameworks de Python.

El proyecto es relevante por su enfoque poco habitual: reduccion de dimensionalidad aprendida sobre series contables bancarias reales (65.586 anos-banco de 6.179 bancos estadounidenses entre 2010 y 2023, segun la model card), con un formato de entrada compacto y una evaluacion de reconstruccion sobre 432 bancos held-out de 2025.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de 15 autoencoders (mixture of experts) con enrutamiento por primer componente principal |
| Parametros totales | 3.000 millones (aproximado, segun la model card) |
| Parametros activos | 100 millones en codificacion y 100 millones en decodificacion (no disponible el detalle por experto) |
| Longitud de contexto | no disponible (no es un modelo de secuencia; la entrada es una fila CSV de 128 importes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada numerica, sin texto) |
| Licencia | no disponible |
| Formato de pesos | binario propio (`model3b.bin`, 12 GB) consumido por un programa en C11 |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de 15 autoencoders. El primer componente principal de la fila de entrada selecciona un unico experto, que es el que se usa para codificar y decodificar. Cada experto se inicializa desde Ledger-200M y se somete a tres pasadas adicionales de entrenamiento sobre las filas que le corresponden. La codificacion usa 100 millones de pesos y la decodificacion otros 100 millones; el total agregado de la mezcla alcanza los 3.000 millones de pesos.

Los datos de entrenamiento provienen de FDIC BankFind: 65.586 anos-banco completos de 6.179 bancos estadounidenses entre 2010 y 2023. Cada fila contiene 128 importes en miles de dolares, correspondientes a 32 campos FDIC repetidos para marzo, junio, septiembre y diciembre (ASSET, CHBAL, SC, LNLSNET, LNATRES, BKPREM, INTAN, ORE, LNRE, LNCI, LNCON, LNAG, LNRECONS, LNRERES, LNREMULT, LNRENRES, DEP, DEPNIDOM, EQ, LIAB, COREDEP, NALNLS, P3LNLS, P9LNLS, INTINC, EINTEXP, NIM, NONII, NONIX, ELNATR, ITAX y NETINC). Los ingresos y gastos son acumulados del ano (year to date). No se documenta en la informacion disponible el uso de tecnicas como RLHF o DPO, ni detalles de la funcion de perdida mas alla del MSE de reconstruccion.

## Capacidades

- Compresion de una fila de 128 importes bancarios a un codigo de 64 numeros (`encode`).
- Reconstruccion de los 128 importes originales a partir del codigo (`decode`) y reconstruccion directa desde la entrada (`reconstruct`).
- Seleccion automatica de experto mediante el primer componente principal de la entrada.
- Inferencia en C11 compilable con `cc -O3 -std=c11 ledger.c -lm -o ledger`, sin runtime de Python.
- Procesamiento de datos tabulares financieros estandarizados (transformados y estandarizados antes del calculo de MSE).
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Deteccion de anomalias contables: codificar los informes trimestrales de un banco y comparar el error de reconstruccion frente a la distribucion de bancos de referencia; un error elevado puede senalar partidas atipicas o posibles errores de reporting.
- Reduccion de dimensionalidad para analitica supervisada: usar el codigo de 64 numeros como representacion compacta de cada banco-ano para alimentar modelos de scoring, clustering o regresion, reduciendo 128 variables a 64.
- Almacenamiento y transmision eficiente de historicos regulatorios: sustituir filas de 128 importes por codigos de 64 numeros en repositorios internos donde el espacio o el ancho de banda sean limitados, aceptando la perdida de informacion documentada.
- Imputacion y control de calidad de datos: reconstruir filas con campos ausentes o sospechosos y contrastar los valores estimados con los declarados, usando las identidades contables como criterio de validacion.
- Segmentacion de carteras bancarias: agrupar bancos por su codigo latente para estudios comparativos de balance, morosidad o rentabilidad sin exponer los importes originales.
- Prototipado de pipelines de riesgo en entornos con restricciones de despliegue: al ser un binario C11 de 12 GB sin dependencias, puede integrarse en entornos regulados donde no se permite instalar frameworks de aprendizaje profundo.
- Investigacion sobre autoencoders tabulares: servir como linea base reproducible para comparar tecnicas de compresion sobre datos FDIC, dado que el codigo fuente y las instrucciones de entrenamiento son publicos.

## Benchmarks y rendimiento

La model card reporta un unico resultado de reconstruccion sobre 432 bancos held-out de 2025:

| Metrica | Ledger-3B | Ledger-200M | Mejora |
|---|---|---|---|
| MSE medio (128 importes transformados y estandarizados por banco) | 0,00102936 | 0,00104027 | 1,05 % |

La propia model card advierte que la mejora del 1,05 % incluye el efecto del entrenamiento adicional de los expertos, por lo que no es atribuible integramente a la mezcla. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y no serian aplicables a un modelo sin capacidades de lenguaje.

## Requisitos de hardware

- El checkpoint `model3b.bin` ocupa 12 GB en disco, lo que sugiere pesos en precision de 32 bits (3.000 millones de parametros x 4 bytes). La VRAM necesaria para cargarlo completo es de al menos 12 GB; no se documenta cuanta memoria adicional requiere la inferencia.
- La model card indica que el archivo requiere offsets de 64 bits y un tipo `long` de 64 bits, lo que implica compilar en plataformas LP64 (Linux o macOS de 64 bits) y no en Windows con LLP64 sin adaptaciones.
- No se especifican GPU recomendadas ni si la implementacion C11 usa aceleracion por GPU; por el diseno descrito (C11 con `-lm`), cabe esperar ejecucion en CPU.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI; el unico mecanismo descrito es el binario `ledger` compilado desde `ledger.c`.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada/salida | Rendimiento reportado | Licencia |
|---|---|---|---|---|---|
| Ledger-3B | Mezcla de 15 autoencoders | 3.000 millones | 128 importes a 64 numeros | MSE 0,00102936 en 432 bancos held-out (2025) | no disponible |
| Ledger-200M | Autoencoder | 200 millones | 128 importes a 64 numeros | MSE 0,00104027 en el mismo conjunto | no disponible |
| Alternativas de compresion tabular (PCA, autoencoders genericos) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- La compresion es con perdida: los importes decodificados pueden cambiar de signo o violar identidades contables. La model card indica explicitamente que los informes originales siguen siendo la fuente autoritativa.
- Redondear el primer valor del codigo puede cambiar el experto seleccionado, lo que altera la reconstruccion; el codigo debe tratarse como dato exacto, no como valor aproximable.
- La decodificacion exige exactamente el mismo checkpoint que la codificacion.
- El modelo esta entrenado exclusivamente con datos de bancos estadounidenses reportados a la FDIC entre 2010 y 2023; su comportamiento fuera de ese dominio (otras jurisdicciones, otras escalas, otros calendarios contables) no esta documentado.
- La licencia no esta especificada, por lo que no puede asumirse permiso de uso comercial sin consultar al autor.
- No hay informacion sobre sesgos, alucinacion (no aplica en sentido estricto al no generar texto) ni sobre el tratamiento de valores atipicos o faltantes.
- El proyecto tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, sin senales de adopcion ni mantenimiento comunitario.
- El checkpoint de 12 GB y la ausencia de cuantizaciones documentadas limitan su despliegue en hardware con menos memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jonbaldie/ledger-3b
- Codigo fuente e instrucciones de entrenamiento: https://github.com/jonbaldie/ledger200/blob/main/USAGE.md
- Documentacion de campos FDIC (risview_properties.yaml): https://api.fdic.gov/banks/docs/risview_properties.yaml
- FDIC BankFind, informes financieros: https://banks.data.fdic.gov/bankfind-suite/financialreporting/report
