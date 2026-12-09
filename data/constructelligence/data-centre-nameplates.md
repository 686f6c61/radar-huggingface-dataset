# constructelligence/data-centre-nameplates

## Resumen

`constructelligence/data-centre-nameplates` es un motor de extraccion de informacion especializado en placas de caracteristicas (nameplates) de equipos de infraestructura critica para centros de datos. Lo desarrolla Constructelligence, empresa de software de inteligencia para construccion, y se publica como modelo "lite" de su tier comercial. No es un modelo generativo: es un pipeline determinista de OCR (Tesseract.js 5, LSTM en ingles, sin fine-tuning) combinado con un parser de campos etiquetados, un modelo de errores de OCR y guardas de rango numerico, empaquetado con `library_name: custom` y pipeline `image-to-text`.

El problema que resuelve es concreto: en la construccion y puesta en marcha de un centro de datos, leer una placa y comprobar si la unidad entregada coincide con la especificada en el equipment schedule. El sistema extrae 35 campos agrupados en cinco categorias (identificacion, electrico, refrigeracion, racks de servidor/IT y mecanico) sobre 55 tipos de equipo (UPS, PDU, switchgear, generadores, transformadores, busway, baterias, CRAH, chiller, racks), y compara cada campo contra el schedule con folding de codigos (`O/0`, `I/L/1`, `S/5`, `B/8`, `Z/2`) y una senal de compatibilidad de voltaje.

Su relevancia actual esta en el despliegue: todo el pipeline corre en navegador, Node o edge, sin GPU, sin servidor y sin egress de datos, de modo que una foto de infraestructura en produccion no sale del dispositivo. Licencia Apache-2.0, idioma ingles, sin pesos de red neuronal propios mas alla del modelo Tesseract preentrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline determinista: OCR Tesseract.js 5 (LSTM ingles preentrenado) + parser de campos etiquetados + modelo de errores de OCR + guardas de rango numerico |
| Parametros totales | no disponible (no es un modelo neuronal entrenado por el autor; usa Tesseract preentrenado sin fine-tuning) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por imagen, no por secuencia de texto) |
| Tipos de cuantizacion | no disponible (no hay pesos cuantizables del autor) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (libreria `custom`; tamano del repo 0.0 GB) |

## Arquitectura y entrenamiento

El sistema no entrena una red neuronal propia. La capa de vision es Tesseract.js 5 con el modelo LSTM de ingles preentrenado, sin fine-tuning. Sobre esa salida OCR se aplica un parser determinista de campos etiquetados que convierte texto de placa en pares clave-valor (por ejemplo, `INPUT: 480Y/277 VAC 3 PH 60 HZ` se descompone en `voltage=480Y/277 V`, `phase=3`, `hz=60`; `RATING: 750 KVA / 675 KW` en `kva=750`, `kw=675`). Un modelo de errores de OCR repara confusiones tipicas de rotulacion serifada (`V`→`Vv`, `K`→`X`, `HZ`→`Hw`, codigos partidos tras puntuacion como `NPX- 750- 480`), y guardas de rango numerico rechazan ruido fuera de rango (`0 KVA`, un amperio espurio).

La capa de comparacion contra el equipment schedule aplica folding de codigos (`O/0`, `I/L/1`, `S/5`, `B/8`, `Z/2`) e ignora puntuacion, de forma que una lectura erronea no genera un falso mismatch, mientras que una variante real de voltaje (`NPX-750-415` frente a `NPX-750-480`) si falla. Un voltaje compartido entre placa y fila del schedule actua como senal positiva. Antes del OCR hay una puerta de calidad de foto (desenfoque, reflejo, oscuridad, resolucion) con caracter advisory. El conjunto de evaluacion es un corpus etiquetado de placas de construccion de centros de datos (n = 1000, split `clean`).

## Capacidades

- Extraccion de 35 campos de placa en cinco grupos: identificacion, electrico, refrigeracion, racks de servidor/IT y mecanico.
- Cobertura de 55 tipos de equipo, con la redaccion del dispositivo priorizada sobre la familia.
- Conversion de texto OCR en campos estructurados, no en parrafos.
- Reparacion de errores tipicos de OCR en rotulacion de placas y rechazo de valores fuera de rango.
- Verificacion campo a campo contra el equipment schedule, con marcado de mismatches en lugar de aprobacion silenciosa.
- Construccion de asset register y exportacion a CSV.
- Puerta de calidad de foto (desenfoque, reflejo, oscuridad, resolucion) antes del OCR.
- Ejecucion en navegador, Node y edge, sin GPU, sin servidor y sin egress de datos.
- Capacidades multilingues: no disponibles (solo ingles).
- Tool calling, agentes y razonamiento multi-paso: no disponibles (no es un modelo generativo).

## Casos de uso

- Puesta en marcha de UPS y PDU: el tecnico fotografia la placa desde el movil y el sistema devuelve voltaje, fase, frecuencia y rating, comparandolos con el schedule para detectar una unidad entregada a tension incorrecta antes de energizar.
- Verificacion de switchgear y generadores en obra: cada placa se contrasta con la fila correspondiente del equipment schedule; una variante de voltaje real (`NPX-750-415` frente a `NPX-750-480`) falla aunque el codigo de modelo coincida con folding.
- Auditoria de asset register: a medida que se leen placas se construye el registro de activos y se exporta a CSV, evitando que un equipo quede fuera del registro por un fallo de transcripcion manual.
- QA de refrigeracion (CRAH, chiller): extraccion de campos de refrigeracion y mecanicos para comprobar capacidad y configuracion frente a lo especificado.
- Inventario de racks de servidor: lectura de placas de rack e IT dentro del mismo motor, con los campos del grupo racks de servidor/IT.
- Despliegue en obra sin conectividad ni servidor: al correr en navegador o Node sin GPU ni egress, encaja en entornos donde no se permite subir fotos de infraestructura en produccion a la nube.
- Triaje de calidad fotografica: la puerta advisory descarta fotos desenfocadas, con reflejo u oscuras antes de gastar OCR, reduciendo falsos negativos en campo.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados), sobre el corpus `constructelligence/nameplate-corpus`, split `clean`, n = 1000:

| Metrica | Valor | Verificado |
|---|---|---|
| Exact-plate accuracy (clean) | 0.941 | No |
| Micro-F1 (clean) | 0.997 | No |
| Micro-F1 (character-error stress) | 0.897 | No |

La model card indica que el Micro-F1 bajo estres de errores de caracter era 79.9% y paso a 89.7%.

## Requisitos de hardware

- VRAM: no aplica; el pipeline no usa GPU.
- GPU recomendadas: ninguna; corre en CPU dentro del navegador, Node o edge.
- Cabe en cualquier dispositivo consumer con navegador moderno capaz de ejecutar Tesseract.js 5; no requiere GPU dedicada.
- Opciones de despliegue: navegador (demo en Hugging Face Spaces), Node, edge; sin servidor ni clave de API.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Campos / alcance | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| constructelligence/data-centre-nameplates | OCR + parser determinista + verificacion de schedule | 35 campos, 55 tipos de equipo | no aplica | Apache-2.0 | Hugging Face, demo en Spaces |
| OCR generico (p. ej. Tesseract.js sin capa de extraccion) | OCR puro | texto libre, sin campos ni verificacion | no aplica | Apache-2.0 (Tesseract) | amplia |
| Modelos VLM/document-AI generativos | generativos multimodales | extraccion variable, requiere GPU | variable | variable | variable |

La comparacion directa con alternativas concretas no esta disponible en la informacion proporcionada; el propio autor situa este kit como tier "lite" frente a sus modelos de produccion, de mayor tamano.

## Limitaciones y advertencias

- Solo ingles; no soporta placas en otros idiomas.
- Es un tier "lite" de evaluacion e investigacion; los modelos de produccion del autor son un tier separado y mayor.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados; no hay validacion independiente.
- El OCR es Tesseract preentrenado sin fine-tuning, por lo que la precision depende de la calidad de la foto; la puerta de calidad es advisory, no bloqueante.
- Riesgo de mismatch o falso positivo si la placa y el schedule difieren en redaccion no cubierta por el folding de codigos.
- No es un modelo generativo: no hace razonamiento, tool calling ni agentes.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar los terminos del tier de produccion si se requiere mayor cobertura.
- El repo pesa 0.0 GB, coherente con un pipeline que depende de Tesseract.js en tiempo de ejecucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/constructelligence/data-centre-nameplates
- Demo en Spaces: https://huggingface.co/spaces/constructelligence/data-centre-nameplates
- Constructelligence: https://constructelligence.co/
- Herramientas open source: https://constructelligence.co/open-source/
- ConstructBench AI benchmark: https://constructelligence.co/constructbench/
- Todos los modelos: https://huggingface.co/constructelligence
- Corpus de evaluacion: constructelligence/nameplate-corpus (referenciado en el model-index)
