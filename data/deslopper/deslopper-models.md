# Deslopper/deslopper-models

## Resumen

Deslopper local models es un conjunto de siete checkpoints de deteccion de texto generado por IA orientados a prosa academica en ingles del ambito de machine learning. Lo desarrolla el proyecto Deslopper y se publica en Hugging Face bajo el identificador Deslopper/deslopper-models. Cada checkpoint parte de Microsoft DeBERTa-v3-base y reutiliza el mismo encoder con doce capas Transformer y tamano oculto de 768, con aproximadamente 184 millones de parametros por checkpoint y una cabeza de salida distinta segun la tarea.

El objetivo no es clasificar de forma binaria humano frente a IA, sino estimar las tres fracciones que utiliza Pangram 4.1 (humano, asistido por IA y IA) por parrafo, o emitir etiquetas a nivel de fragmento cuando el checkpoint lo permite. Los modelos se distribuian como pesos PyTorch en FP32 y la inferencia se ejecuta en CPU mediante la CLI de Deslopper, sin cuenta en Pangram.

Segun la model card, el checkpoint CORAL obtiene el menor error absoluto medio en la fraccion de IA (0,032) y MLL el mayor acuerdo en etiquetas de parrafo (46 de 48). La relevancia actual es el enfoque de validacion: se calibra contra las salidas de un detector comercial concreto, de modo que cada puntuacion debe interpretarse como la respuesta estimada de ese detector y no como evidencia de autoria. La licencia es deslopper-noncommercial-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-base (12 capas Transformer, hidden size 768) con cabeza de salida especifica por checkpoint |
| Parametros totales | ~184 millones por checkpoint (encoder y cabeza) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; la inferencia usa FP32 |
| Idiomas soportados | ingles (en) |
| Licencia | deslopper-noncommercial-1.0 |
| Formato de pesos | checkpoints PyTorch dentro del repo (18,8 GB en total); CORAL con sus ficheros compartidos de DeBERTa ocupa 4,1 GB |
| Tarea (pipeline) | text-classification, con variantes de token-classification para spans |
| Modelo base | microsoft/deberta-v3-base |
| Checkpoints incluidos | coral, mll, soft-crf, staged, scalar, expanded, ranker |
| Entrada | ficheros JSONL, un pasaje por linea en el campo text |
| Salida evaluada | 48 parrafos publicos (24 de papers ML pre-2023 y 24 de envios ICLR 2027) |

## Arquitectura y entrenamiento

Todos los checkpoints comparten el encoder DeBERTa-v3-base, con doce capas Transformer y dimension oculta de 768, y anaden una cabeza de salida adaptada a la tarea. La model card indica que los modelos de parrafo promedian las representaciones de tokens sin padding antes de aplicar la cabeza (la descripcion queda truncada en el texto disponible). Cada checkpoint produce un tipo de salida distinto: fracciones de tres clases (CORAL con cabeza ordinal y MLL con softmax), spans con probabilidades por clase (Soft CRF y Staged), una fraccion unica de IA (Scalar y Expanded) o una puntuacion de orden relativo entre revisiones del mismo pasaje (Ranker).

No hay datos disponibles sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO. La evaluacion se realizo sobre 48 parrafos publicos: 24 parrafos de papers de ML anteriores a 2023 (etiquetados como Human por Pangram 4.1) y 24 parrafos de envios a ICLR 2027 senalados por revisores (22 AI, 1 Mixed, 1 Human segun Pangram). Los modelos ponderan las probabilidades de cada span por su longitud en caracteres, de modo que la fraccion de IA por parrafo es una media ponderada. El codigo de inferencia de referencia esta en el repositorio de Deslopper (rama v0.4.0rc2) y la CLI exige Python 3.11 o 3.12.

## Capacidades

- Estimacion de fracciones de tres clases por parrafo (humano, asistido por IA, IA) mediante los checkpoints CORAL y MLL.
- Clasificacion de parrafo derivada de fracciones: Human si la fraccion humana es al menos 0,90, AI si la fraccion de IA es al menos 0,80, Mixed en el resto.
- Resaltado de spans con offsets en base cero y fin exclusivo (text[start_index:end_index]) en Soft CRF y Staged.
- Probabilidades por clase para cada span en Soft CRF (fraction_human, fraction_ai_assisted, fraction_ai, prediction, windows).
- Puntuacion escalar de IA entre 0 y 1 con Scalar y Expanded, para casos donde basta un unico valor.
- Ordenacion relativa de revisiones de un mismo pasaje con Ranker: la puntuacion menor indica la revision que el modelo espera que reciba la fraccion de IA mas baja de Pangram.
- Inferencia en CPU mediante la CLI de Deslopper, sin cuenta en Pangram.
- Deteccion orientada a prosa academica de machine learning en ingles; no se declaran capacidades de generacion, tool calling, agentes, vision ni audio.

## Casos de uso

- Revision de estilo de manuscritos academicos: ante un parrafo de un articulo de ML, CORAL o MLL devuelven las fracciones estimadas y permiten marcar secciones con alta proporcion de IA antes de enviar el articulo.
- Control de calidad previo a envio a conferencias: Soft CRF y Staged resaltan spans concretos con offsets utiles para integrar la deteccion en un editor de texto que subraye fragmentos.
- Triage de envios para revisores o chairs: con una salida por parrafo y etiqueta Human, Mixed o AI, se pueden priorizar los envios con etiqueta AI o Mixed para revision adicional.
- Comparacion de versiones de un mismo pasaje: el checkpoint ranker permite decidir cual de dos revisiones obtiene una puntuacion estimada de IA menor, util cuando se reescribe un parrafo y se quiere medir la direccion del cambio.
- Integracion en pipelines de publicacion: la CLI procesa ficheros JSONL por lotes en CPU, lo que permite ejecutar la deteccion dentro de un flujo de revision sin GPUs ni servicios externos.
- Evaluacion de herramientas de deteccion: el conjunto de siete checkpoints y los datos de calibracion liberados (MAE, MSE y acuerdo de etiquetas frente a Pangram 4.1) sirven para comparar el comportamiento de un detector frente a una referencia comercial.
- Analisis de corpus ya existentes: los checkpoints Scalar y Expanded devuelven una fraccion de IA continua, adecuada para agregar metricas por documento o seccion en estudios sobre la composicion de un corpus.

## Benchmarks y rendimiento

Evaluacion frente a Pangram 4.1 sobre 48 parrafos (24 pre-2023 y 24 de envios ICLR 2027). MAE es el error absoluto medio de la fraccion de IA en escala 0-1; un MAE de 0,032 equivale a 3,2 puntos porcentuales de diferencia media. La ultima columna cuenta coincidencias exactas de etiqueta Human, Mixed o AI.

| Modelo | MAE pre-2023 | MAE ICLR 2027 | MAE global | MSE global | Etiquetas acordadas |
|---|---:|---:|---:|---:|---:|
| CORAL | 0,006 | 0,059 | 0,032 | 0,0217 | 45/48 |
| MLL | 0,006 | 0,063 | 0,035 | 0,0215 | 46/48 |
| Soft CRF | 0,042 | 0,091 | 0,067 | 0,0298 | 43/48 |
| Staged | 0,253 | 0,057 | 0,155 | 0,0539 | 22/48 |
| Scalar | 0,019 | 0,064 | 0,041 | 0,0215 | Solo fraccion |
| Expanded | 0,021 | 0,066 | 0,043 | 0,0219 | Solo fraccion |

Resultados adicionales declarados:

- Sobre 48.095 caracteres, Soft CRF coincide con la etiqueta de span de Pangram en el 96,5 % y Staged en el 97,4 %.
- Pangram cambio de etiqueta dentro de un parrafo una sola vez; Soft CRF predijo 15 cambios y Staged ninguno, y ninguno de los dos localizo el cambio en el caracter exacto.
- MLL etiqueto los 24 parrafos pre-2023 como Human; CORAL etiqueto 23 como Human y 1 como Mixed.
- Staged marco cada parrafo pre-2023 como un unico span Human, pero sus fracciones humanas estimadas oscilaron entre 0,69 y 0,77, por debajo del umbral de 0,90, y clasifico los 24 pasajes como Mixed.
- Ejemplo publicado: CORAL devuelve [0,9484, 0,0247, 0,0269] para un parrafo de ejemplo, es decir, una fraccion estimada de IA del 2,69 %.

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible, dado que los modelos no realizan tareas generativas.

## Requisitos de hardware

- Memoria estimada: cada checkpoint tiene unos 184 millones de parametros en FP32, lo que supone en torno a 0,74 GB de pesos por checkpoint; CORAL junto con los ficheros compartidos de DeBERTa ocupa 4,1 GB en disco. El repositorio completo ocupa 18,8 GB.
- GPU recomendadas: no se especifican; la model card documenta la ejecucion en CPU. Cualquier GPU con mas de 2 GB de memoria libre puede cargar un checkpoint individual en FP32.
- GPU de consumo: el modelo cabe en cualquier GPU de consumo actual y en CPU sin aceleracion, segun la propia documentacion de la CLI.
- Opciones de despliegue: la CLI de Deslopper (comando deslopper detect) sobre ficheros JSONL, con descarga de pesos via huggingface_hub (snapshot_download con patrones models/base/*, models/coral/* y models/manifest.json). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Entorno: Python 3.11 o 3.12, inferencia en FP32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deslopper CORAL | ~184 M | no disponible | Fracciones Human/AI-assisted/AI + etiqueta derivada | deslopper-noncommercial-1.0 | Hugging Face, CLI en CPU |
| Deslopper MLL | ~184 M | no disponible | Fracciones desde softmax | deslopper-noncommercial-1.0 | Hugging Face, CLI en CPU |
| Deslopper Soft CRF | ~184 M | no disponible | Spans con offsets y probabilidades por clase | deslopper-noncommercial-1.0 | Hugging Face, CLI en CPU |
| Pangram 4.1 (referencia) | no disponible | no disponible | Fracciones y etiquetas de parrafo y span | comercial, requiere cuenta | Servicio |
| microsoft/deberta-v3-base | ~184 M | 512 tokens (configuracion estandar de DeBERTa-v3; sin confirmar en la ficha del modelo) | Representaciones generales, sin cabeza de deteccion | MIT | Hugging Face |

No hay modelos de deteccion de texto de IA comparables con datos publicados de rendimiento en la informacion disponible, salvo la referencia comercial Pangram 4.1 contra la que se calibra este conjunto.

## Limitaciones y advertencias

- Los modelos estiman la respuesta de Pangram 4.1 ante un texto, no si el texto fue escrito por una persona o por una IA. La propia model card senala que las puntuaciones no pueden establecer la autoria.
- La licencia deslopper-noncommercial-1.0 impide el uso comercial; cualquier integracion en producto o servicio requiere revisar el fichero LICENSE del repositorio.
- Evaluacion muy limitada: 48 parrafos en total, y solo el Ranker no se pudo validar con ejemplos de un unico parrafo. No hay datos de generalizacion a otros dominios, generos o idiomas.
- Entrenado y orientado a prosa academica de machine learning en ingles; el comportamiento fuera de ese dominio o en otros idiomas no esta documentado.
- La deteccion de cambios de etiqueta dentro de un parrafo es poco fiable: Pangram cambio una vez en 48.095 caracteres, Soft CRF predijo 15 cambios y Staged ninguno, sin localizar el cambio exacto.
- Staged mostro un sesgo claro en parrafos pre-2023: clasifico los 24 como Mixed porque su fraccion humana media se quedo entre 0,69 y 0,77, por debajo del umbral de 0,90. Sus valores MAE en pre-2023 (0,253) son muy superiores a los del resto.
- Riesgo de uso indebido: emplear las puntuaciones como prueba de autoridad o prueba de mala conducta academica no esta respaldado por los datos.
- No se documenta el entrenamiento (datos, tokens, metodos de ajuste), por lo que no se pueden auditar sesgos ni memorizacion.
- La version del paquete indicada es una release candidate (v0.4.0rc2) y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se recomienda fijar la revision del snapshot.
- La descripcion de arquitectura en la model card esta truncada en el texto disponible, por lo que el detalle exacto de las cabezas por checkpoint no se puede verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Deslopper/deslopper-models
- Revision fijada en el ejemplo de la model card: https://huggingface.co/Deslopper/deslopper-models/tree/91094cf8947895541a9515c33fb66033e6f54174
- Modelo base DeBERTa-v3-base: https://huggingface.co/microsoft/deberta-v3-base
- Codigo de inferencia (v0.4.0rc2): https://github.com/deslopper/deslopper/blob/v0.4.0rc2/ih_editor/detectors.py
- Paquete Python (wheel de la release v0.4.0rc2): https://github.com/deslopper/deslopper/releases/download/v0.4.0rc2/deslopper-0.4.0rc2-py3-none-any.whl
- Referencia arXiv mencionada en las etiquetas: arxiv:2612.41139 (no se ha podido verificar el contenido en la informacion disponible)
