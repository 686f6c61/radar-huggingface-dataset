# mohinska/gemma-3-4b-it-ua-grade5-math-lora

## Resumen

`gemma-3-4b-it-ua-grade5-math-lora` es un adaptador LoRA entrenado por el usuario mohinska (en el marco de un curso de IA en la UCU, competición de Kaggle sobre Kmit Math 5) sobre el modelo base `google/gemma-3-4b-it`. Su propósito es resolver problemas de matemáticas de quinto grado en ucraniano, razonando paso a paso y terminando siempre con una línea en el formato `Відповідь: <número>`.

El adaptador se entrenó mediante destilación con rejection sampling: un modelo profesor abierto (`Qwen/Qwen3-4B-Instruct-2507`) generó soluciones sobre 1.220 problemas del conjunto de entrenamiento, de las cuales se conservaron 1.212 cuya respuesta final coincidía con la referencia. El resultado es un adaptador pequeño (repositorio de 0,2 GB) que eleva la exactitud de 84,3% (Gemma con cadena de pensamiento sin entrenamiento) a 96,4% en el split de validación.

Es relevante como ejemplo reproducible de ajuste fino eficiente (LoRA, 22 minutos en una A100 de 40 GB) para una tarea educativa concreta y de bajo coste, con pipeline de destilación completamente abierto y sin modelos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base `google/gemma-3-4b-it`) |
| Parametros totales | No disponible (adaptador LoRA con r=16 sobre proyecciones q, k, v, o, gate, up, down; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (longitud maxima de entrenamiento: 1024 tokens) |
| Tipos de cuantizacion | No disponible (el autor usa float32 en el ejemplo de uso; advierte de que Gemma 3 desborda en float16) |
| Idiomas soportados | Ucraniano (`uk`) |
| Licencia | Gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-it`, un transformer decoder-only de 4.000 millones de parámetros. El LoRA tiene rango 16, alpha 32 y dropout 0,05, y se inserta en las proyecciones q, k, v, o, gate, up y down del modelo de lenguaje. El prompt de entrenamiento e inferencia es fijo: pide resolver el problema paso a paso y terminar con `Відповідь: <número>`. La pérdida se calcula únicamente sobre los tokens de la solución.

Los datos provienen de destilación con rejection sampling: el profesor `Qwen/Qwen3-4B-Instruct-2507` generó dos muestras por problema a temperatura 0,7 sobre 1.220 problemas de entrenamiento (29 habilidades), y solo se conservaron las soluciones cuya respuesta final coincidía con la referencia (1.212 soluciones, una por problema). No se usaron problemas de validación ni modelos propietarios. El entrenamiento fue de 2 épocas, batch 16, learning rate 0,0001 con schedule coseno y 10 pasos de warmup, en precisión float32 sobre una NVIDIA A100-SXM4-40GB, con una duración de 22 minutos.

## Capacidades

- Resolución de problemas matemáticos de quinto grado en ucraniano con razonamiento paso a paso (cadena de pensamiento).
- Formato de salida canónico: última línea `Відповідь: <número>`.
- Ajuste específico sobre 29 habilidades matemáticas del conjunto de la competición.
- Capacidades heredadas del modelo base Gemma 3 4B IT (generación de texto, instrucciones), aunque el adaptador está especializado en la tarea matemática.
- No se documenta soporte de tool calling, agentes, visión ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- Corrección automática de ejercicios escolares: el modelo devuelve la respuesta en un formato parseable (`Відповідь: <número>`), lo que permite extraerla con una expresión regular y compararla con la solución de referencia en un sistema de evaluación.
- Tutor de matemáticas para quinto grado en ucraniano: el razonamiento paso a paso sirve como explicación para el alumnado, siempre que se revise la calidad del razonamiento y no solo la respuesta final.
- Generación de bancos de problemas resueltos: dado un enunciado, produce una solución completa con respuesta final, útil para material didáctico.
- Evaluación comparativa de técnicas de ajuste: sirve como referencia reproducible (notebook público) para medir el efecto de LoRA y destilación sobre un modelo base de 4B.
- Prototipado de asistentes educativos en ucraniano de bajo coste: el adaptador ocupa 0,2 GB y puede cargarse sobre el modelo base en una GPU de consumo con cuantización adecuada.
- Investigación en destilación con rejection sampling: el pipeline (profesor abierto, verificación de respuesta, reescritura de la línea final) es reutilizable para otras tareas con respuesta verificable.

## Benchmarks y rendimiento

Exact-match en el split de validación (estratificado por habilidad, semilla 42), decodificación greedy:

| Configuracion | Exactitud |
|---|---|
| Gemma con cadena de pensamiento, sin entrenamiento | 84,3% |
| Mejor prompting: `mamay self_consistency` | 90,8% |
| Gemma con cadena de pensamiento + SFT (este adaptador) | 96,4% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base tiene 4B parámetros y el ejemplo de uso emplea float32 (el autor advierte de que Gemma 3 desborda en float16).
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA A100-SXM4-40GB; para inferencia basta una GPU con VRAM suficiente para el modelo base de 4B más el adaptador (0,2 GB).
- Cabe en GPU de consumo (por ejemplo, RTX 4090) siempre que se use una precisión o cuantización adecuada; no se documentan configuraciones concretas.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` (`PeftModel.from_pretrained(...).merge_and_unload()`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Como referencia interna, el propio autor compara el adaptador con el modelo base sin entrenamiento (84,3%) y con prompting avanzado (90,8%), frente al 96,4% tras SFT.

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado para problemas de matemáticas de quinto grado en ucraniano; fuera de ese dominio su comportamiento no está garantizado.
- Riesgo de alucinación en el razonamiento intermedio: la verificación durante la destilación solo comprobó la respuesta final, no cada paso.
- El formato de salida (`Відповідь: <número>`) es una convención del entrenamiento; si el prompt no coincide con el usado en entrenamiento, la salida puede desviarse.
- Longitud máxima de entrenamiento de 1024 tokens: problemas más largos pueden truncarse.
- El autor advierte de que Gemma 3 desborda en float16; el ejemplo de uso emplea float32.
- Licencia Gemma: existen restricciones y obligaciones específicas para uso comercial que deben revisarse antes de desplegar.
- Solo se declara soporte de ucraniano (`uk`); no hay evaluación multilingüe publicada.
- Conjunto de validación pequeño y de una única competición: las cifras de exactitud pueden no generalizar a otros conjuntos.

## Enlaces

- Hugging Face: https://huggingface.co/mohinska/gemma-3-4b-it-ua-grade5-math-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Código (notebook de SFT LoRA): https://github.com/mohinska/ai-hw4-ua-school-math/blob/main/notebooks/06_sft_lora.ipynb
