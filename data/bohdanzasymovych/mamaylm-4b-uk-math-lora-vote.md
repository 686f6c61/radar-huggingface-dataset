# BohdanZasymovych/MamayLM-4B-uk-math-lora-vote

## Resumen

MamayLM-4B-uk-math-lora-vote es un conjunto de cinco adaptadores LoRA entrenados sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, una variante en ucraniano de Gemma 3 de 4B parametros desarrollada por INSAIT. El autor, BohdanZasymovych, publica estos adaptadores como solucion a la tarea Homework 4 del curso UCU AI 2026, centrada en resolver problemas matematicos de quinto de primaria en ucraniano paso a paso.

El sistema no es un modelo unico, sino un ensemble por voto mayoritario: cada uno de los cinco adaptadores genera una respuesta con decodificacion greedy y la respuesta mas frecuente gana; en caso de empate se elige la del adaptador `no_oversample`, que es el mejor en validacion. Los adaptadores se diferencian en la composicion y el volumen de datos de entrenamiento (desde 676 hasta 2774 ejemplos), y las soluciones de entrenamiento fueron generadas por el modelo profesor Qwen/Qwen3-4B-Instruct-2507.

Es relevante ahora porque demuestra una tecnica economica (QLoRA con Unsloth sobre una T4) para especializar un modelo pequeno multilingue en un dominio concreto y ganar casi 7 puntos de exactitud sobre el prompt few-shot del modelo base, alcanzando un 98,7 % en el split de validacion fijo de 306 problemas. El repositorio ocupa 1,2 GB y la licencia es la de Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), adaptadores LoRA sobre proyecciones de atencion y MLP |
| Parametros totales | Modelo base de 4B; cada adaptador LoRA con rango 32 y alpha 32 (parametros del adaptador no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Gemma 3 4B) |
| Tipos de cuantizacion | QLoRA en entrenamiento (pesos base en 4 bits); el autor advierte de que Gemma 3 desborda en float16 y recomienda float32 en inferencia |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA), libreria peft |

## Arquitectura y entrenamiento

El modelo base es Gemma 3 de 4B parametros en su variante IT adaptada al ucraniano por INSAIT (MamayLM-Gemma-3-4B-IT-v1.0), un transformer decoder-only. Sobre el se aplican cinco adaptadores LoRA independientes con rango 32, alpha 32, sobre las proyecciones de atencion y MLP del modelo de lenguaje. El entrenamiento se realizo con Unsloth mediante QLoRA (pesos base en 4 bits, float16 sobre una GPU T4), con la perdida calculada solo sobre los tokens de la solucion, 2 epocas, learning rate 0.0002, scheduler coseno y batch efectivo de 16.

Los datos de entrenamiento provienen del split de entrenamiento del `train.csv` de la competicion; el split de validacion fijo (306 problemas) se mantuvo aparte y no se usaron problemas ni respuestas de test. Las soluciones fueron generadas por Qwen/Qwen3-4B-Instruct-2507 con 4 muestras por problema a temperatura 0.7. Cada adaptador se diferencia en filtrado y sobremuestreo: `no_oversample` (2327 ejemplos, solo soluciones correctas), `main` (2720, con sobremuestreo de habilidades debiles), `no_filter` (2774, sin comprobacion de respuesta), `half` (1373) y `quarter` (676). Las habilidades debiles sobremuestreadas son N-ADD-MULTI, N-SUB-MULTI, D-ADD, D-SUB, D-MUL10, N-ROUND y F-REDUCE. La innovacion principal es el ensemble por voto mayoritario con desempate hacia el mejor adaptador individual.

## Capacidades

- Razonamiento matematico paso a paso sobre problemas verbales de quinto de primaria en ucraniano.
- Aritmetica con enteros, decimales y fracciones, con formato de respuesta canonico (entero, decimal con punto sin ceros finales o fraccion reducida a/b).
- Generacion de cadenas de razonamiento explicitas antes de la respuesta final.
- Formato de salida controlado mediante la linea final "Відповідь: <numero>".
- Capacidades multilingues limitadas al ucraniano para esta especializacion (el modelo base conserva las capacidades de Gemma 3, pero no se documentan aqui).
- No se documenta soporte de tool calling, function calling, agentes ni vision en esta ficha de adaptadores.
- No se documenta modo thinking explicito ni etiquetas think en la model card.

## Casos de uso

- Correccion automatica de deberes de matematicas de primaria en ucraniano: el ensemble genera la solucion paso a paso y extrae la respuesta canonica para compararla con la del alumno.
- Tutoria educativa: el modelo explica el procedimiento en ucraniano, lo que permite desplegarlo en plataformas de refuerzo escolar para estudiantes de 10-11 anos.
- Generacion de bancos de problemas resueltos: dado un enunciado, produce solucion y respuesta en formato uniforme para alimentar datasets de evaluacion.
- Evaluacion de modelos matematicos en ucraniano: sirve como referencia especializada para medir la calidad de otros modelos en este idioma y dominio.
- Investigacion sobre ensembles de LoRA: los cinco adaptadores con distintos volumenes y filtrados de datos permiten estudiar el efecto del sobremuestreo y del filtrado por correccion.
- Prototipado de bajo coste: al entrenarse en una T4 y ocupar 1,2 GB, es viable experimentar con especializaciones similares en hardware consumer.
- Pipeline de verificacion por voto: la estrategia de mayoria con desempate es reutilizable en produccion para reducir errores puntuales de un unico adaptador.

## Benchmarks y rendimiento

Exact match de la respuesta canonica sobre el split de validacion fijo (306 problemas):

| Configuracion | Exactitud |
|---|---|
| Modelo base con few-shot prompting | 91,8 % |
| Mejor adaptador individual (`no_oversample`) | 95,8 % |
| Voto mayoritario de los 5 adaptadores | 98,7 % |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 4B en float32 (recomendado por el autor por el desbordamiento en float16 de Gemma 3) requiere del orden de 16 GB; en 4 bits, alrededor de 3-4 GB, aunque el autor no documenta cuantizaciones de inferencia.
- GPU recomendadas: T4 fue suficiente para el entrenamiento QLoRA; para inferencia en float32 se recomienda al menos 16-24 GB (RTX 4090, A10, L4, A100).
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas en float32; en cuantizacion de 4 bits cabria en GPUs de 8 GB, aunque no esta documentado por el autor.
- Opciones de despliegue: transformers + peft (flujo documentado con `PeftModel.from_pretrained` y `merge_and_unload`); no se documentan vLLM, llama.cpp, Ollama ni TGI para estos adaptadores.
- Latencia y throughput: no disponibles. El ensemble requiere cinco generaciones completas por problema (una por adaptador) con `max_new_tokens=512` y decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B-uk-math-lora-vote (este) | 4B + 5 LoRA | No disponible | 98,7 % exact match (validacion, 306 problemas) | gemma | Hugging Face (0 descargas) |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | No disponible | 91,8 % con few-shot | gemma | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (profesor) | 4B | No disponible | No evaluado en esta tarea | Apache 2.0 (segun el modelo original) | Hugging Face |

No se dispone de datos de otros modelos especializados en matematicas de primaria en ucraniano para una comparacion directa.

## Limitaciones y advertencias

- Especializado exclusivamente en problemas matematicos de quinto de primaria en ucraniano; su rendimiento fuera de ese dominio no esta documentado.
- El ensemble multiplica por cinco el coste de inferencia respecto a un unico adaptador.
- El desbordamiento de Gemma 3 en float16 obliga a usar float32 o cuantizacion cuidadosa, lo que incrementa los requisitos de memoria.
- Riesgo de alucinacion en la cadena de razonamiento: aunque la respuesta final sea correcta, el procedimiento puede contener pasos erroneos.
- El formato de respuesta es estricto; respuestas fuera de la linea "Відповідь:" o con formato no canonico pueden no parsearse correctamente.
- La licencia gemma impone restricciones de uso comercial heredadas del modelo base; conviene revisar los terminos de Gemma antes de un despliegue en produccion.
- El modelo se entreno con soluciones generadas por un modelo profesor (Qwen3-4B-Instruct-2507), por lo que puede heredar sus sesgos y errores.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni validacion externa.
- No se documentan sesgos especificos ni evaluaciones de robustez mas alla del split de validacion de 306 problemas.

## Enlaces

- Hugging Face: https://huggingface.co/BohdanZasymovych/MamayLM-4B-uk-math-lora-vote
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
