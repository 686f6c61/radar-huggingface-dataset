# hf-index-slots/contract-field-extract-charter-r24f643f2

## Resumen

`hf-index-slots/contract-field-extract-charter-r24f643f2` es un extractor de campos para contratos de fletamento (charter agreements) de buques y equipamiento pesado, publicado en Hugging Face por la cuenta `hf-index-slots`. No es un modelo de aprendizaje automatico: segun su model card, se trata de un extractor determinista basado en reglas implementado en Python puro (modulos `predict.py` y `extract.py`, solo biblioteca estandar), sin pesos, sin GPU y sin acceso a red.

La herramienta procesa ficheros JSONL con documentos de texto y devuelve 12 campos estructurados definidos en `schema.json` (partes, fecha de entrada en vigor, plazo, renovacion automatica, honorarios, ley aplicable, `notice_days`, etc.), respetando tipos (numeros, booleanos, `null` y fechas `YYYY-MM-DD`). El pipeline separa el acuerdo base, las enmiendas firmadas y el hilo de correo, y aplica los cambios en el orden en que aparecen en el texto.

Su relevancia es de nicho y operativa: proporciona extraccion reproducible y auditable sin coste de inferencia, con un tiempo declarado de aproximadamente 1 ms por fichero en 2 nucleos de CPU y una exactitud declarada de 300/300 ficheros con los 12 campos exactos sobre los 300 ejemplos suministrados. La ficha se publica con muy poca informacion de metadatos (0 descargas, 0 likes, sin licencia ni idiomas declarados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: sistema basado en reglas (expresiones regulares y parser por secciones) en Python puro, sin pesos ni redes neuronales |
| Parametros totales | No disponible (no es un modelo neural; no tiene parametros) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (procesamiento por documento en memoria; no hay ventana de contexto) |
| Tipos de cuantizacion | No aplica (no hay pesos que cuantizar) |
| Idiomas soportados | No declarados en la model card; las expresiones regulares descritas aceptan numeros en digitos y palabras en ingles (`forty-eight (48)`), simbolos y codigos de divisa |
| Licencia | No disponible |
| Formato de pesos | No aplica; se distribuyen scripts Python (`predict.py`, `extract.py`) y un esquema `schema.json` |

## Arquitectura y entrenamiento

No existe entrenamiento ni arquitectura neuronal. El procedimiento, segun la model card, consta de tres fases: primero se segmenta el texto en acuerdo base, enmiendas firmadas e hilo de correo; despues se lee el acuerdo base por secciones (inicio, plazo, renovacion, honorarios, terminacion, ley aplicable) extrayendo partes, fecha efectiva y terminos con expresiones regulares que admiten digitos, numeros escritos con letra, simbolos de moneda, codigos ISO de divisa y cantidades en palabras; finalmente se convierten cada enmienda firmada y cada propuesta de correo aceptada por la otra parte en operaciones de cambio que se aplican en el orden de aparicion en el texto.

Las reglas de negocio descritas incluyen que las propuestas rechazadas, aplazadas o sin respuesta no modifican el contrato, que los terminos citados de un acuerdo anterior se ignoran y que `notice_days` refleja el mecanismo vigente en cada momento (renovacion automatica; en su defecto, terminacion por conveniencia), sobrescribiendose si una enmienda fija un periodo de preaviso. El resultado se valida contra un esquema con 12 campos y tipos estrictos.

## Capacidades

- Extraccion determinista de 12 campos definidos en `schema.json` a partir de texto de contratos de fletamento.
- Normalizacion de tipos: numeros como numeros, booleanos como booleanos, `null` donde el esquema lo permite y fechas en formato `YYYY-MM-DD`.
- Separacion de acuerdo base, enmiendas firmadas y cadena de correos.
- Aplicacion secuencial de enmiendas y propuestas aceptadas en el orden del texto.
- Descarte de propuestas rechazadas, aplazadas, sin respuesta y de terminos citados de contratos previos.
- Gestion del campo `notice_days` segun el mecanismo vigente (renovacion automatica o terminacion por conveniencia).
- Ejecucion por lotes sobre ficheros `docs.jsonl` mediante interfaz de linea de comandos (`--input`, `--output`).
- Sin dependencias externas, sin red y sin GPU: solo biblioteca estandar de Python.
- No soporta generacion de texto, razonamiento abierto, codigo, vision, audio, tool calling ni agentes; no hay modo thinking ni etiquetas think asociadas.

## Casos de uso

- Procesamiento masivo de carteras de contratos: ejecutar `predict.py` sobre un `docs.jsonl` con cientos o miles de acuerdos para obtener un JSONL estructurado con los 12 campos, con un coste declarado de aproximadamente 1 ms por fichero en 2 nucleos de CPU.
- Alimentacion de un repositorio de datos contractuales: cargar la salida JSONL en una base de datos o almacen de documentos para consultas posteriores sobre fechas de inicio, plazos, honorarios, ley aplicable o preavisos.
- Conciliacion de enmiendas y correos: al aplicar las enmiendas firmadas y las propuestas aceptadas en orden textual, el sistema obtiene el estado vigente del contrato, util para revisiones de cumplimiento.
- Control de plazos y preavisos: el campo `notice_days` permite construir alertas sobre renovaciones automaticas o terminaciones por conveniencia sin revisar manualmente cada documento.
- Auditoria reproducible: al ser reglas deterministas y sin red, la misma entrada produce la misma salida, lo que facilita la trazabilidad en entornos regulados.
- Entornos sin GPU o aislados: el requisito de Python con biblioteca estandar permite desplegarlo en contenedores pequenos o equipos sin acelerador.
- Validacion de pipelines de extraccion: usar el esquema `schema.json` y los 300 ejemplos suministrados como conjunto de regresion al modificar reglas o integrar nuevos formatos de documento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente declara una exactitud interna de 300/300 ficheros con los 12 campos exactos sobre los 300 ejemplos proporcionados y un tiempo de ejecucion de aproximadamente 1 ms por fichero en 2 nucleos de CPU.

| Metrica | Valor declarado | Conjunto |
|---|---|---|
| Exactitud por fichero (12 campos exactos) | 300/300 | 300 ejemplos suministrados |
| Tiempo por fichero | ~1 ms | 2 nucleos de CPU |

## Requisitos de hardware

- VRAM: no aplica; el sistema no usa GPU ni pesos.
- CPU: ejecutable en cualquier maquina con Python que disponga de la biblioteca estandar; la medicion declarada se hizo con 2 nucleos de CPU.
- GPU recomendadas: ninguna necesaria.
- Cabe en entornos consumer: si, en cualquier equipo o contenedor con Python, sin GPU.
- Opciones de despliegue: linea de comandos (`python predict.py --input <dir> --output <file.jsonl>`); no hay integracion documentada con vLLM, llama.cpp, Ollama o TGI, que no aplican a un extractor de reglas.
- Latencia y throughput: aproximadamente 1 ms por fichero en 2 nucleos de CPU, segun la model card.
- Red: no requiere acceso a red.

## Comparativa con modelos similares

| Criterio | Este extractor | LLM generativo (p. ej. modelos de 7B-8B con salida estructurada) | Librerias NER/reglas clasicas (spaCy, regex) |
|---|---|---|---|
| Parametros | 0 (reglas) | Miles de millones | Modelos pequenos o reglas |
| Longitud de contexto | No aplica | Ventana fija del modelo | Depende del pipeline |
| Determinismo | Alto (reglas deterministas) | Baja/media (muestreo) | Alto en reglas, medio en modelos |
| Extraccion de 12 campos tipados | Si, segun `schema.json` | Requiere prompting y validacion | Requiere desarrollo a medida |
| Requisitos de hardware | CPU, ~1 ms por fichero | GPU o CPU con latencia mayor | CPU |
| Licencia | No disponible | Variable segun modelo | Variable segun libreria |
| Idiomas | No declarados (reglas con numeros en ingles) | Multilingue segun modelo | Segun modelo o reglas |

No se dispone de modelos comparables evaluados sobre el mismo conjunto de 300 ejemplos, por lo que la comparativa cualitativa anterior no va acompanada de cifras.

## Limitaciones y advertencias

- Alcance cerrado: el extractor cubre los 12 campos de `schema.json` para acuerdos de fletamento de buques y equipamiento pesado; no es un modelo generalista.
- La exactitud de 300/300 se refiere a los 300 ejemplos suministrados; no hay evaluacion publicada sobre documentos externos ni sobre variaciones de formato.
- Depende de patrones de texto: cambios de redaccion, idiomas distintos del ingles en las expresiones regulares descritas, o formatos de fecha y moneda no contemplados pueden reducir la extraccion.
- Idiomas soportados no declarados; las reglas descritas reconocen numeros escritos en ingles, por lo que documentos en castellano u otros idiomas no estan garantizados.
- Riesgo de alucinacion no aplicable al no generar texto libre, pero si existe riesgo de asignacion incorrecta de un valor a un campo cuando el texto es ambiguo o contiene terminos entrecomillados o citas de contratos previos.
- Licencia no disponible: antes de un uso comercial o redistribucion debe verificarse los terminos del repositorio; la ausencia de licencia explicita impide asumir permisos.
- Metadatos pobres: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; la fiabilidad en produccion debe validarse con un conjunto propio.
- Dependencia de la logica de orden de enmiendas y correos: documentos cuya secuencia temporal no coincida con el orden textual pueden producir estados vigentes incorrectos.
- No sustituye la revision legal: la salida es una extraccion estructurada, no una validacion juridica del contrato.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/contract-field-extract-charter-r24f643f2
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
