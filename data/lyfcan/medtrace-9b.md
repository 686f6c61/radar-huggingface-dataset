# lyfcan/MedTrace-9B

## Resumen

MedTrace-9B es un modelo de vision-lenguaje (VLM) especializado en razonamiento sobre imagenes medicas, desarrollado por el equipo MedTrace (autor del repositorio: lyfcan). Se obtiene mediante ajuste fino de Qwen3.5-9B con aprendizaje por refuerzo de parametros completos, y resuelve tareas de respuesta a preguntas visuales (VQA) medicas, incluyendo preguntas con multiples imagenes, multiples cortes y conocimiento clinico asociado.

El modelo sigue un enfoque de razonamiento verificable paso a paso: con un prompt adecuado puede producir detalles del examen, observaciones por imagen y una conclusion final. Su relevancia actual radica en que aplica RL con recompensas asignadas por paso a anotaciones medicas existentes, lo que permite evaluar y entrenar el razonamiento intermedio en lugar de solo la respuesta final. El checkpoint contiene 9.653 millones de parametros, incluyendo el codificador visual y un modulo de prediccion multi-token (MTP), y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5-9B (transformer multimodal con codificador visual y modulo MTP) |
| Parametros totales | 9.653.104.368 (incluye codificador visual y modulo MTP) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones precalculadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 19,3 GB) |

## Arquitectura y entrenamiento

MedTrace-9B parte de Qwen3.5-9B, un modelo multimodal de tipo vision-lenguaje que procesa texto e imagenes y genera texto. El checkpoint incluye tanto el codificador visual como un modulo de prediccion multi-token (MTP), lo que explica que los parametros totales (9.653 millones) superen ligeramente la denominacion comercial "9B".

El entrenamiento emplea aprendizaje por refuerzo de parametros completos sobre Qwen3.5. Los datos, denominados MedTrace-Data, se construyen mapeando anotaciones de imagenes medicas existentes a referencias para cada paso individual de lectura, e incluyen preguntas con multiples imagenes, multiples cortes y preguntas fundamentadas en conocimiento. Durante el RL, la recompensa de un paso verificado se asigna a los tokens de ese paso concreto. La variante Next incorpora curacion de datos orientada al razonamiento y una segunda etapa de RL especifica. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Respuesta a preguntas visuales (VQA) sobre imagenes medicas, con soporte de una o varias imagenes por consulta.
- Razonamiento paso a paso: con un prompt adecuado genera detalles del examen, observaciones por imagen y conclusion.
- Preguntas con multiples imagenes y multiples cortes (multi-slice).
- Preguntas fundamentadas en conocimiento clinico.
- Procesamiento de entrada multimodal imagen-texto y generacion de texto.
- Modo de razonamiento controlable mediante el parametro `enable_thinking` del procesador (etiquetas think).
- Conversacion multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- No se documentan capacidades de tool calling, function calling, agentes ni audio en la informacion disponible.

## Casos de uso

- Evaluacion de razonamiento medico en investigacion: el modelo permite comparar prompts directos frente a prompts paso a paso en benchmarks como M3CoTBench, lo que facilita analizar la calidad del razonamiento intermedio ademas de la respuesta final.
- Revision asistida de imagenes medicas con multiples cortes: al aceptar varias imagenes en una misma consulta, puede analizar series de cortes y producir observaciones por imagen antes de una conclusion, util en estudios con varias proyecciones.
- Preguntas fundamentadas en conocimiento clinico: el entrenamiento con datos knowledge-grounded permite responder consultas que requieren combinar hallazgos visuales con conocimiento medico, por ejemplo en entornos de formacion.
- Generacion de informes estructurados de lectura: con un prompt de pasos, el modelo puede emitir detalles del examen, hallazgos y conclusion en un formato util para prototipos de asistencia documental.
- Benchmarking y validacion de pipelines de VQA medica: su soporte en Transformers (`AutoModelForImageTextToText`) permite integrarlo en scripts de evaluacion reproducibles sobre MedFrameQA, PMC-VQA, SLAKE, PathVQA y VQA-RAD.
- Investigacion sobre aprendizaje por refuerzo verificable: el modelo y su receta sirven como referencia para estudiar asignacion de recompensas por paso en tareas de razonamiento visual.
- Prototipos de triaje o prelectura en entornos de investigacion: puede generar observaciones preliminares sobre imagenes para que un profesional las revise, siempre con verificacion independiente.

## Benchmarks y rendimiento

Resultados reportados en el manuscrito de MedTrace (precision de respuesta; M3CoTBench incluye F1 de pasos de razonamiento, respuesta directa y paso a paso):

| Modelo | M3CoTBench F1 | M3CoTBench direct | M3CoTBench step-by-step | MedFrameQA | PMC-VQA | SLAKE | PathVQA | VQA-RAD | Avg. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MedTrace-4B | 64,64 | 50,95 | 55,75 | 58,61 | 59,20 | 84,51 | 82,75 | 76,49 | 68,75 |
| MedTrace-Next-4B | 68,10 | 56,54 | 58,11 | 53,84 | 62,60 | 86,20 | 83,55 | 76,89 | 69,94 |
| MedTrace-9B | 65,36 | 59,69 | 57,32 | 62,61 | 61,15 | 85,92 | 84,00 | 80,88 | 72,38 |
| MedTrace-Next-9B | 67,67 | 59,41 | 59,50 | 59,56 | 64,20 | 86,48 | 85,90 | 84,86 | 73,40 |

La media (Avg.) usa la precision de respuesta directa en M3CoTBench y la precision de los otros cinco benchmarks. No se han publicado en la informacion disponible comparaciones con modelos externos a la familia MedTrace.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9.653 millones de parametros en safetensors, en precision de 16 bits se situaria en torno a 19-20 GB solo para pesos, mas overhead de activaciones y del codificador visual. Con cuantizacion de 8 bits o 4 bits (no documentada por el autor) bajaría aproximadamente a 10-12 GB y 5-7 GB respectivamente.
- GPU recomendadas: no especificadas por el autor. Por tamano, encajan GPU de datacenter como A100 (40/80 GB) o H100, y GPU de consumo de gama alta con 24 GB (por ejemplo RTX 4090) en precision reducida.
- Cabe en GPU de consumo: probable en tarjetas de 24 GB con cuantizacion o precision reducida; no confirmado por el autor.
- Opciones de despliegue: la model card documenta uso con `transformers>=5.5.4`, `torch`, `torchvision`, `accelerate` y `pillow` mediante `AutoModelForImageTextToText` y `AutoProcessor`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Avg. en benchmarks MedTrace) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedTrace-9B | 9,653 B (incluye vision y MTP) | no disponible | 72,38 | Apache 2.0 | Hugging Face (lyfcan/MedTrace-9B) |
| MedTrace-Next-9B | no disponible (misma base 9B) | no disponible | 73,40 | Apache 2.0 | Hugging Face (lyfcan/MedTrace-Next-9B) |
| MedTrace-4B | no disponible (base 4B) | no disponible | 68,75 | Apache 2.0 | Hugging Face (lyfcan/MedTrace-4B) |
| MedTrace-Next-4B | no disponible (base 4B) | no disponible | 69,94 | Apache 2.0 | Hugging Face (lyfcan/MedTrace-Next-4B) |

No se dispone de comparativas con modelos de VQA medica ajenos a la familia MedTrace en la informacion proporcionada.

## Limitaciones y advertencias

- Uso previsto exclusivamente para investigacion en razonamiento sobre imagenes medicas y evaluacion en benchmarks; no es un producto clinico.
- Puede leer mal imagenes individuales o producir conclusiones incorrectas; las observaciones y respuestas deben verificarse de forma independiente.
- Durante el entrenamiento, cada referencia cubre solo las propiedades respaldadas por su anotacion de origen; los detalles fuera de ese alcance pueden quedar sin comprobar.
- Riesgo de alucinacion en hallazgos visuales y conclusiones clinicas.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto en la informacion disponible.
- El repositorio indica que era privado durante el desarrollo (autenticacion con `hf auth login`); la disponibilidad publica actual debe confirmarse en el Hub.
- La licencia Apache 2.0 permite uso comercial, pero el uso clinico real requeriria validacion regulatoria adicional y supervision profesional.

## Enlaces

- Hugging Face: https://huggingface.co/lyfcan/MedTrace-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Web del proyecto: https://csyifan.github.io/medtrace/
- Codigo de entrenamiento y evaluacion: https://github.com/csyifan/medtrace
- Paper (arXiv): https://arxiv.org/abs/2612.36561
- Checkpoint MedTrace-4B: https://huggingface.co/lyfcan/MedTrace-4B
- Checkpoint MedTrace-Next-4B: https://huggingface.co/lyfcan/MedTrace-Next-4B
- Checkpoint MedTrace-Next-9B: https://huggingface.co/lyfcan/MedTrace-Next-9B
