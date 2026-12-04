# fabriceyhc/Ministral-SubstanceDetector-14B

## Resumen

Ministral-SubstanceDetector-14B es un adaptador LoRA publicado por el usuario fabriceyhc sobre el modelo base mistralai/Ministral-3-14B-Instruct-2512-BF16. Su funcion es leer una nota clinica y determinar, para cada una de nueve sustancias mas una categoria agregada ("cualquier droga"), si la nota documenta consumo por parte del paciente y cuando se produjo el ultimo consumo. Esta pensado para tareas de extraccion de informacion clinica estructurada a partir de texto libre en ingles.

El adaptador se ha destilado a partir de un modelo juez de mayor tamano (Qwen3.8-27B en FP8), ejecutado en modo thinking con cinco muestras por nota y un verificador que reformula las respuestas disputadas. El resultado es un adaptador que reproduce las etiquetas del juez en una sola pasada greedy, aproximadamente 14 veces mas rapido, sobre una unica GPU. Sustituye a una version anterior (Ministral-DrugDetector-14B-All9), pero no es un reemplazo directo: cambian el prompt, el formato de salida, los valores de temporalidad y la definicion de alcohol.

El modelo es relevante para equipos que necesitan convertir notas clinicas no estructuradas en variables de consumo de sustancias de forma reproducible y con coste de inferencia bajo, manteniendo el modelo base completo (14B) y un adaptador de apenas 0,2 GB en el repositorio. La licencia del adaptador es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Mistral3ForConditionalGeneration |
| Parametros totales | 14B en el modelo base (el adaptador LoRA anade un subconjunto no especificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Ministral-3-14B-Instruct-2512) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en BF16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Ministral-3-14B-Instruct-2512-BF16, un transformer de 14B parametros de Mistral AI. El adaptador en si es un LoRA gestionado con la libreria peft y cargado mediante PeftModel sobre la clase Mistral3ForConditionalGeneration. Se distribuye como safetensors y ocupa 0,2 GB en el repositorio.

El entrenamiento es un proceso de destilacion desde un juez mayor: Qwen3.8-27B en FP8, ejecutado en modo thinking con cinco muestras por nota clinica y un verificador que vuelve a preguntar las respuestas en disputa. El adaptador aprende a reproducir esas etiquetas en una unica pasada greedy, lo que reduce el coste de inferencia en torno a 14 veces frente al juez. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El adaptador solo es valido con el prompt exacto de entrenamiento, que se distribuye como student_prompt.txt y cuyo sha256 queda registrado en training_metadata.json. La tokenizacion exige pasar [INST] y [/INST] como tokens de control; con tokenizadores recientes de Mistral, el texto literal se interpreta como tokens ordinarios y el modelo repite el prompt.

## Capacidades

- Deteccion de consumo de sustancias en notas clinicas: devuelve True/False para metanfetamina, fentanilo, consumo por via inyectada, heroina, opioide con receta, cocaina, alcohol, cannabis, benzodiazepina y "cualquier droga".
- Resolucion de temporalidad: asigna a cada sustancia uno de cinco valores (current_recent, remote, not_current_undated, unknown, na) y extrae la fecha del ultimo consumo cuando aparece en el texto.
- Distincion de matices clinicos: diferencia consumo propio de terceros, niegas y matices, listas de medicacion, farmacos administrados en hospital y sustancias no nombradas.
- Prioridad de evidencia: una prueba de orina positiva prevalece sobre la negacion del paciente.
- Definicion operativa de alcohol: marca True ante trastorno por consumo, abstinencia o CIWA, intoxicacion, cirrosis atribuida, cantidades claramente elevadas o mencion en listas de policonsumo; False ante "alcohol use" aislado, consumo social u ocasional o cantidades semanales no elevadas.
- Regla agregada de "cualquier droga": se calcula en codigo a partir de las nueve sustancias, con la temporalidad mas reciente entre las positivas.
- Generacion de texto en ingles y salida estructurada por lineas con el formato exacto del prompt.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso mas alla de la tarea de extraccion.

## Casos de uso

- Extraccion de variables de consumo para cohortes de investigacion: procesar lotes de notas clinicas en ingles y obtener para cada paciente las diez variables binarias y su temporalidad, sustituyendo anotacion manual por inferencia greedy en una sola GPU.
- Fenotipado de trastornos por uso de sustancias: alimentar registros de salud electronica y construir etiquetas de dependencia o abuso de alcohol, opioides y benzodiazepinas con reglas explicitas y auditables.
- Triaje de riesgo en urgencias: detectar menciones de consumo por via inyectada, fentanilo o metanfetamina en notas de ingreso para priorizar intervenciones, con la salvedad de que la prueba de orina positiva prevalece sobre la negacion.
- Deteccion de consumo remoto frente a actual: usar la temporalidad (remote, not_current_undated) para separar historial antiguo de consumo activo en estudios longitudinales.
- Auditoria de calidad de codificacion clinica: comparar las etiquetas del adaptador con codigos CIE existentes y revisar discrepancias, aprovechando que reproduce el criterio de un juez mayor con un coste 14 veces menor.
- Procesamiento por lotes a gran escala con presupuesto limitado: al requerir una sola pasada greedy sobre un unico GPU, permite clasificar volumenes altos de notas sin el coste del juez de 27B en modo thinking.
- Normalizacion de notas heterogeneas: convertir texto libre con listas de policonsumo, abreviaturas (EtOH) y farmacos administrados en hospital en un formato de salida fijo y parseable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que el adaptador reproduce las etiquetas del juez Qwen3.8-27B en una pasada greedy con una velocidad aproximadamente 14 veces superior, sin cifras de precision, recall ni F1.

## Requisitos de hardware

- VRAM estimada: el modelo base es de 14B parametros en BF16, lo que requiere del orden de 28 GB solo para pesos, mas memoria para el contexto y la KV cache; el adaptador LoRA anade una cantidad marginal.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer de 24 GB con cuantizacion del base (no verificada en la model card).
- En consumer GPU: no cabe en BF16 en tarjetas de 24 GB; requeriria cuantizar el modelo base, opcion no documentada por el autor.
- Despliegue: transformers con peft y Mistral3ForConditionalGeneration, tal como muestra el ejemplo de la model card; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles; la unica referencia es la mejora relativa de aproximadamente 14x frente al juez en modo thinking.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-SubstanceDetector-14B | 14B (base) + LoRA | no disponible | Deteccion de sustancias en notas clinicas | apache-2.0 | Hugging Face (24 descargas) |
| Ministral-DrugDetector-14B-All9 | 14B (base) + LoRA | no disponible | Version anterior de la misma tarea | no disponible | Hugging Face |
| Qwen3.8-27B (juez, FP8) | 27B | no disponible | Juez de destilacion en modo thinking | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona con el prompt exacto de entrenamiento (student_prompt.txt); cualquier variacion invalida las salidas.
- Requiere pasar [INST] y [/INST] como tokens de control; con tokenizadores recientes de Mistral el texto literal provoca que el modelo repita el prompt.
- Solo soporta ingles; no se documenta cobertura multilingue.
- No es un reemplazo directo de Ministral-DrugDetector-14B-All9: cambian prompt, formato de salida, valores de temporalidad y definicion de alcohol.
- Riesgo de alucinacion en la extraccion de fechas de ultimo consumo y en la resolucion de temporalidad, especialmente con notas ambiguas o sin fecha.
- Las definiciones operativas son heuristicas (por ejemplo, el umbral de "cantidad claramente elevada" para alcohol) y pueden no coincidir con criterios clinicos formales.
- La regla de "cualquier droga" debe calcularse en codigo; confiar en la salida directa del modelo para esa categoria puede dar resultados inconsistentes.
- El adaptador se entreno sobre una revision concreta del base (5187c3c593fe286a388a5308cb06e5fb01ed8c11); usar otra revision puede degradar el comportamiento.
- No se documentan sesgos demograficos ni evaluaciones de equidad; en produccion clinica requiere validacion local y supervision humana.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia que debe revisarse por separado.
- Con 24 descargas y 0 likes, no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/fabriceyhc/Ministral-SubstanceDetector-14B
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Version anterior: https://huggingface.co/fabriceyhc/Ministral-DrugDetector-14B-All9
