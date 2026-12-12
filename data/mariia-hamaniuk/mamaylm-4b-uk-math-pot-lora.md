# Mariia-Hamaniuk/MamayLM-4B-uk-math-pot-lora

## Resumen

MamayLM-4B-uk-math-pot-lora es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo de 4 mil millones de parámetros derivado de la familia Gemma 3. Lo desarrolla Mariia Hamaniuk en el contexto del curso de Inteligencia Artificial 2026 de la UCU (Universidad Católica Ucraniana). El adaptador especializa al modelo en la resolución de problemas de matemáticas de quinto de primaria en ucraniano mediante la técnica de program-of-thought: en lugar de calcular la respuesta directamente, el modelo genera un pequeño programa en Python que almacena el resultado en una variable `answer`, y ese programa se ejecuta externamente.

La propuesta resuelve el problema clásico de la aritmética imprecisa en modelos de lenguaje pequeños: al delegar el cálculo a Python con tipos exactos (`Fraction` y `Decimal`), el modelo solo necesita elegir las operaciones correctas y no realizar el cómputo. Con solo 7.693 programas de entrenamiento verificados y un ajuste LoRA de rango 16, el adaptador alcanza una precisión de coincidencia exacta del 1.000 en el conjunto de validación de 306 problemas, frente al 0.801 del modelo base en modo zero-shot.

Es relevante ahora porque demuestra que un modelo de 4B ajustado con un adaptador ligero (0,2 GB de repositorio) puede superar a alternativas con prompting few-shot, y porque ilustra un patrón de diseño reproducible para tareas matemáticas en lenguas de bajos recursos como el ucraniano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3) con adaptador LoRA sobre proyecciones de atencion y MLP del modelo de lenguaje; torre de vision congelada |
| Parametros totales | No disponible (modelo base de 4B; el adaptador LoRA tiene r=16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Gemma 3-4B) |
| Tipos de cuantizacion | No se uso cuantizacion en el entrenamiento (bfloat16); no se documentan opciones de cuantizacion para inferencia |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un transformer de la familia Gemma 3 con 4 mil millones de parametros. El ajuste es un SFT con LoRA de rango 16, alpha 16, dropout 0, aplicado a todas las proyecciones de atencion y MLP del modelo de lenguaje, manteniendo congelada la torre de vision. Se entreno en precision bfloat16 sin cuantizacion, con AdamW de 8 bits, learning rate 2e-4, schedule coseno, 20 pasos de warmup, batch efectivo de 16 (8 x 2 de acumulacion), 2 epocas y longitud de secuencia 1024. La perdida se calculo solo sobre la respuesta del asistente (`train_on_responses_only`) y todo el entrenamiento cupo en una unica NVIDIA T4 en Kaggle.

Los datos de entrenamiento combinan 1.220 problemas del 80% "fit" de `train.csv` (estratificado por habilidad, semilla 42) con 5.700 problemas sinteticos generados por un generador basado en reglas que cubre 29 habilidades, sumando 7.693 programas verificados. El profesor fue Qwen/Qwen3-4B (sin modo thinking, temperatura 0.7), que genero 4 programas Python por problema; solo se conservaron aquellos cuya ejecucion reproducia exactamente la respuesta de referencia, con un maximo de 2 por problema. Se aplico una correccion especifica de division entera: cuando el profesor escribia `a // b` para divisiones ordinarias, se reescribio a `Fraction(a, b)` y se reejecuto, conservando 589 de 616 programas reescritos. El 20% de validacion de `train.csv` nunca se uso en entrenamiento, ejemplos in-prompt ni datos sinteticos.

## Capacidades

- Generacion de programas Python a partir de enunciados de matematicas de quinto de primaria en ucraniano, con el resultado almacenado en la variable `answer`.
- Razonamiento aritmetico exacto delegado a Python mediante `Fraction` y `Decimal`, evitando errores de calculo del propio modelo.
- Seleccion de operaciones para problemas verbales de 29 habilidades distintas (porcentajes, conversiones de unidades, divisiones, etc.).
- Formato de salida especializado: un unico bloque de codigo Python por respuesta.
- Capacidad multilingue limitada al ucraniano para esta tarea; el modelo base Gemma 3 soporta mas idiomas, pero el adaptador no fue evaluado fuera del ucraniano.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la informacion disponible.
- No se evaluo la calidad de chat libre; el adaptador esta disenado para un unico formato de salida.

## Casos de uso

- Correccion automatica de deberes de matematicas de primaria en ucraniano: el modelo recibe el enunciado y devuelve un programa Python cuya ejecucion en sandbox produce la respuesta exacta, lo que permite verificar el resultado de forma determinista.
- Generacion de soluciones paso a paso para plataformas educativas: el codigo generado incluye comentarios en ucraniano que explican la operacion elegida, util para mostrar al alumno el razonamiento.
- Evaluacion de modelos pequenos en lenguas de bajos recursos: sirve como referencia reproducible para medir si un modelo de 4B puede igualar a modelos mayores en tareas acotadas.
- Construccion de tutores automaticos con verificacion exacta: al ejecutar el programa en un proceso separado con limite de tiempo, se obtiene una respuesta comprobable sin depender de la aritmetica del modelo.
- Investigacion en program-of-thought: el adaptador y su pipeline (prompts, ejecutor, normalizacion de respuestas) son un ejemplo completo y abierto para estudiar la destilacion de programas desde un profesor mayor.
- Prototipado de asistentes educativos en ucraniano con recursos limitados: el adaptador de 0,2 GB se puede cargar sobre el modelo base en una unica GPU consumer para experimentacion.

## Benchmarks y rendimiento

Los unicos datos disponibles son de validacion interna (306 problemas, 20% de `train.csv`, estratificado por habilidad, semilla 42, coincidencia exacta tras formateo canonico):

| Modelo / inferencia | Precision |
|---|---|
| MamayLM base, zero-shot program-of-thought | 0.801 |
| MamayLM base, 3-shot program-of-thought | 0.993 |
| MamayLM base, 3-shot program-of-thought, 8 muestras, voto mayoritario | 0.997 |
| Este adaptador, zero-shot, greedy | 1.000 |
| Este adaptador, 3-shot, greedy | 0.997 |
| Ensemble de adaptadores + 8 muestras en problemas inciertos | 1.000 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 4B parametros y el adaptador ocupa 0,2 GB. En bfloat16, el modelo base requiere aproximadamente 8 GB de VRAM solo para pesos, mas overhead de activaciones y contexto.
- GPU recomendadas: el entrenamiento se realizo en una unica NVIDIA T4 (16 GB). Para inferencia, una T4, RTX 3090, RTX 4090 o A100 son suficientes segun el contexto y el lote.
- Cabe en GPU consumer: si, en tarjetas con al menos 8-12 GB de VRAM en bfloat16; con cuantizacion del modelo base cabria en GPUs de 6-8 GB, aunque no se documentan recetas de cuantizacion para este adaptador.
- Opciones de despliegue: PEFT + Transformers (segun el ejemplo de la model card con `AutoPeftModelForCausalLM`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B-uk-math-pot-lora (este) | 4B (base) + LoRA r=16 | No disponible | Program-of-thought en ucraniano, matemáticas de 5º | Gemma | Hugging Face |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | No disponible | Modelo instructivo general | Gemma | Hugging Face |
| Qwen3-4B (profesor) | 4B | No disponible | Modelo general con modo thinking | Apache 2.0 (segun modelo) | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores de matematicas en ucraniano en la informacion proporcionada.

## Limitaciones y advertencias

- Los errores residuales no son aritmeticos sino de comprension: operacion equivocada en problemas de porcentajes, direccion incorrecta en conversiones de unidades y uso ocasional de division entera. Python ejecuta la operacion erronea de forma exacta, por lo que el resultado sera incorrecto sin senal de duda.
- El modelo esta entrenado para un unico formato de salida (un bloque de codigo Python); no se evaluo la calidad de chat libre ni otros formatos.
- El programa generado debe ejecutarse en un sandbox (proceso separado con limite de tiempo); no debe ejecutarse sin aislamiento.
- El adaptador solo cubre ucraniano y matematicas de quinto de primaria; no se documento su comportamiento en otros idiomas o niveles.
- La licencia Gemma impone restricciones de uso comercial que deben revisarse antes de desplegar en produccion.
- Riesgo de alucinacion en la eleccion de operaciones cuando el enunciado se aleja de las 29 habilidades cubiertas en el generador sintetico.
- Sesgos: no se documentan evaluaciones de sesgo; el modelo base Gemma 3 puede arrastrar sesgos de sus datos de preentrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Mariia-Hamaniuk/MamayLM-4B-uk-math-pot-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Codigo y memoria: https://github.com/MariiaHamanuk/math-problems-solved-by-small-ua-model
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B
