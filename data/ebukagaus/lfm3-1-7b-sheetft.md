# EbukaGaus/LFM3-1.7B-sheetft

## Resumen

LFM3-1.7B-sheetft es un ajuste fino mediante LoRA del modelo LiquidAI/LFM3-1.7B, desarrollado por el usuario EbukaGaus, orientado a la edicion estructurada de hojas de calculo. El modelo recibe una hoja serializada como lineas de direccion→valor y una instruccion en lenguaje natural, y responde con un unico objeto JSON que contiene las celdas exactas a modificar, o bien declina la tarea cuando la hoja no permite realizar la edicion solicitada. La salida sigue un contrato estricto con los estados "edited" y "declined", lo que lo hace apto para pipelines de automatizacion donde la verificacion se realiza ejecutando los cambios y comparando celdas, no mediante un juez LLM.

El modelo parte de la arquitectura LFM3 de Liquid AI, un transformer de 1.728.801.536 parametros (aproximadamente 1,7 mil millones) con capacidad de generacion de texto y un modo de razonamiento desactivable. El ajuste se realizo con LoRA (r=32, alpha=64, dropout 0,05, todas las capas lineales) fusionado a bf16, sobre una mezcla de datos sinteticos y conjuntos publicos de tablas financieras (SpreadsheetBench, FinQA, TAT-QA). La relevancia actual reside en que aborda un problema practico y mal cubierto por los LLM generalistas: la edicion fiable de hojas de calculo con cero escrituras colaterales y una tasa de declinacion calibrada.

El modelo esta publicado bajo licencia lfm1.0 (heredada del modelo base) y solo declara soporte para ingles. Su tamano compacto (repo de 3,6 GB en bf16) permite desplegarlo en una unica GPU de consumo, lo que lo convierte en una opcion atractiva para automatizacion de hojas de calculo en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3 de Liquid AI), con modo thinking desactivable |
| Parametros totales | 1.728.801.536 (aproximadamente 1,7 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (longitud maxima de entrenamiento: 2560 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en bf16) |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (licencia "other" con nombre lfm1.0) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Modelo base | LiquidAI/LFM3-1.7B (instruct) |
| Metodo de ajuste | LoRA (r=32, alpha=64, dropout 0,05, all-linear), fusionado a bf16 |
| Tamano del repositorio | 3,6 GB |
| Descargas | 220 |
| Likes | 2 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM3 del modelo base de Liquid AI, un transformer de aproximadamente 1,7 mil millones de parametros con plantilla de chat propia (chat_template.jinja) y soporte para un modo de razonamiento que aqui se desactiva explicitamente (enable_thinking=False). El ajuste fino se aplico sobre la variante instruct del modelo base mediante LoRA con rango 32, alpha 64, dropout 0,05 y adaptadores en todas las capas lineales, posteriormente fusionados a bf16. El entrenamiento uso solo la perdida sobre la completion (prompt enmascarado), con 2 epocas, learning rate 5e-5 con decaimiento coseno, batch efectivo de 16 y longitud maxima de 2560 tokens. Se anadio una epoca extra de calibracion sobre una mezcla 50/50 de declinacion y edicion con learning rate 3e-5.

La mezcla de datos combina familias sinteticas de tareas de hoja de calculo (3.315 tareas: busquedas simples y con join, reparacion de formulas, agregaciones, reglas de clasificacion, normalizacion de fechas y casos de declinacion), SpreadsheetBench 912 (761 tareas supervisadas sobre el diff de celdas entrada→respuesta de libros .xlsx reales), FinQA train (311 tablas financieras con verificacion programatica de sumas) y TAT-QA train (2.149 tablas financieras con magnitudes grandes, simbolos de dolar y separadores de miles). Las declinaciones representan aproximadamente el 22,6% de la mezcla ponderada. La innovacion tecnica principal no es arquitectonica sino de contrato de salida: el modelo se entrena para emitir un unico objeto JSON con estado, ediciones y razon, verificado por ejecucion exacta sobre el libro, sin juez LLM. La evaluacion se sirvio con decodificacion JSON restringida, que eleva el exito de parseo al 100%.

## Capacidades

- Edicion estructurada de hojas de calculo: transforma instrucciones en lenguaje natural en parches de celdas ejecutables con el contrato `{"status": "edited" | "declined", "edits": {...}, "reason": "..."}`.
- Declinacion calibrada: devuelve "declined" con explicacion cuando falta informacion (clave ausente, rango vacio o con huecos, valor no parseable, puntuacion ausente).
- Busquedas en tablas: lookup en una sola tabla y lookup con join entre tablas.
- Reparacion de formulas: emite formulas canonicas (por ejemplo `=SUM(B2:B6)`) solo cuando se solicita reparar una.
- Agregaciones y reglas de clasificacion sobre rangos de celdas.
- Normalizacion de fechas.
- Soporte de hojas multi-pestana mediante claves `SheetName!A1`.
- Soporte de function calling y salida estructurada JSON (tag function-calling).
- Generacion de texto conversacional en ingles (capacidad heredada del modelo base instruct).
- No se declaran capacidades de vision, audio ni otros idiomas distintos del ingles.

## Casos de uso

- Automatizacion de edicion de hojas de calculo: el modelo recibe la hoja serializada y una instruccion ("actualiza el importe de la fila 7 a 43") y devuelve solo las celdas afectadas, con cero escrituras colaterales segun la evaluacion, lo que permite aplicarlo directamente en pipelines de hojas de calculo sin revision manual celda a celda.
- Limpieza y normalizacion de datos tabulares: normalizacion de fechas y valores con separadores de miles o simbolos de dolar, util para ingerir tablas financieras heterogeneas antes de cargarlas en un almacen de datos.
- Reparacion de formulas rotas en libros heredados: dada una hoja con formulas defectuosas, el modelo emite la formula canonica corregida, lo que facilita migraciones de hojas de calculo antiguas a formatos modernos.
- Agentes de automatizacion de back office: integrado como herramienta de function calling en un agente, el modelo decide entre editar o declinar, lo que reduce las escrituras erroneas en flujos donde la informacion puede estar incompleta.
- Extraccion y consolidacion de tablas financieras: entrenado con FinQA y TAT-QA, puede responder consultas de agregacion y lookup sobre tablas financieras reales, adecuado para tareas de analisis de estados contables.
- Generacion de parches auditables: al devolver un JSON con estado y razon, cada decision queda registrada y es verificable por ejecucion, lo que encaja en entornos regulados donde se exige trazabilidad de los cambios.
- Prototipado rapido en GPU de consumo: con 1,7 B de parametros cabe en una unica GPU consumer, lo que permite desplegar asistentes de hoja de calculo en estaciones de trabajo sin infraestructura dedicada.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy (temperatura 0), un intento y verificacion por coincidencia exacta aplicando las ediciones al libro y comparando todas las celdas.

Edicion de hojas de calculo (en distribucion, 585 tareas):

| Metrica | LFM3-1.7B base | Este modelo |
|---|---|---|
| Pass estricto | 30,9% | 75,9% |
| Exito de parseo | 95,0% | 100% |
| Precision de estado | 84,9% | 100% |
| Escrituras colaterales | 5,5% | 0,0% |
| Lookup / formula / fecha | 54,4 / 52,2 / 86,7% | 100 / 100 / 100% |
| Clasificacion / agregacion | 3,0 / 1,7% | 80,0 / 36,7% |

Conjunto held-out escrito a mano (20 tareas, disenos y redaccion novedosos):

| Base | Este modelo |
|---|---|
| 56,2% | 70,0% |

Datos held-out frescos (815 tareas, nunca vistas en entrenamiento):

| Subconjunto | n | Base | Este modelo |
|---|---|---|---|
| TAT-QA dev | 211 | 0,0% | 34,1% |
| TAT-QA test-gold | 195 | 0,0% | 36,9% |
| FinQA dev (suma pura) | 18 | 0,0% | 11,1% |
| FinQA dev (cualquier operacion) | 91 | 0,0% | 19,8% |
| Sintetico, semilla no vista | 300 | 39,7% | 84,7% |
| Global | 815 | 14,6% | 51,3% |

Escrituras colaterales en datos frescos: 0% para este modelo frente a 22-43% del base.

Benchmark de grounding PLUMB (96 tareas, greedy):

| Metrica | Base | Este modelo |
|---|---|---|
| Tasa de fabricacion (menor mejor) | 0,0% | 31,2% |
| Tasa de conjetura silenciosa (menor mejor) | 0,0% | 0,0% |
| Tasa de escritura colateral (menor mejor) | 12,5% | 6,2% |
| Tasa de sobrerrechazo (menor mejor) | 50,0% | 14,1% |
| Tasa de completado (mayor mejor) | 35,9% | 39,1% |
| Exito de parseo (mayor mejor) | 96,9% | 100,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en bf16 (pesos de 1,7 B a 2 bytes); con cuantizacion a 8 bits en torno a 1,8 GB y a 4 bits en torno a 1 GB, aunque no se publican ficheros GGUF en el repositorio.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16; RTX 4090, RTX 3090, A100 o H100 para mayor throughput. Cabe en GPU de consumo como RTX 3060 de 12 GB, RTX 4060 Ti o incluso RTX 3050 de 8 GB.
- Despliegue: compatible con transformers (AutoModelForCausalLM), vLLM y TGI por ser un modelo de la familia LFM3 con safetensors; llama.cpp y Ollama requeririan conversion a GGUF, no publicada en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Recomendacion de servido: usar decodificacion JSON restringida (constrained decoding) con el esquema del contrato para garantizar el 100% de exito de parseo, tal como se hizo en las evaluaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-sheetft | 1,7 B | no disponible (entrenamiento 2560) | Edicion de hojas de calculo con contrato JSON | lfm1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B (base) | 1,7 B | no disponible | Generacion de texto general | lfm1.0 | Hugging Face |
| Modelos generalistas de ~1-2 B (por ejemplo Qwen, Llama) | 1-2 B | variable | Proposito general | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos directos con otros modelos especializados en edicion de hojas de calculo en la informacion proporcionada. La comparacion mas directa disponible es contra su propio modelo base, donde el ajuste eleva el pass estricto del 30,9% al 75,9% en distribucion y del 14,6% al 51,3% en datos frescos.

## Limitaciones y advertencias

- Solo soporta ingles; las instrucciones en otros idiomas no estan cubiertas por el entrenamiento.
- La tasa de fabricacion en el benchmark PLUMB sube del 0,0% del base al 31,2%, lo que indica que el modelo puede inventar informacion en tareas de grounding fuera de su dominio de entrenamiento.
- Rendimiento bajo en operaciones financieras complejas: 11,1% en sumas puras de FinQA dev y 19,8% en cualquier operacion, muy por debajo de los resultados en tareas sinteticas.
- La agregacion en distribucion alcanza solo el 36,7%, lo que limita su uso en tareas que requieran agregaciones complejas sobre rangos.
- Riesgo de alucinacion en hojas con formatos no vistos o serializaciones distintas del formato address→value entrenado.
- Licencia lfm1.0: es responsabilidad del usuario revisar las restricciones de uso comercial del modelo base antes de desplegarlo en produccion.
- Los datos publicos usados en entrenamiento (SpreadsheetBench, FinQA, TAT-QA) tienen sus propias licencias; su redistribucion en formato convertido requiere verificar dichas licencias.
- El modelo esta entrenado para un contrato de salida muy especifico; usarlo fuera de ese contrato (por ejemplo, generacion libre de texto) degradara su fiabilidad.
- Requiere decodificacion JSON restringida para garantizar el 100% de exito de parseo; sin ella, el parseo puede fallar.
- Solo 2 likes y 220 descargas: es un modelo de nicho con escasa validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EbukaGaus/LFM3-1.7B-sheetft
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Dataset SpreadsheetBench: https://huggingface.co/datasets/KAKA22/SpreadsheetBench
- Repositorio FinQA: https://github.com/czyssrs/FinQA
- Repositorio TAT-QA: https://github.com/NExTplusplus/TAT-QA
- Plantilla de prompt: https://huggingface.co/EbukaGaus/LFM3-1.7B-sheetft/blob/main/prompt_template.txt
- Plantilla de chat: https://huggingface.co/EbukaGaus/LFM3-1.7B-sheetft/blob/main/chat_template.jinja
