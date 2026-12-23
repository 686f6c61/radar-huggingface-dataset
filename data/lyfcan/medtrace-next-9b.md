# lyfcan/MedTrace-Next-9B

## Resumen

MedTrace-Next-9B es un modelo de vision-lenguaje (VLM) especializado en razonamiento sobre imagenes medicas, desarrollado por Yifan Lu y colaboradores (repositorio `lyfcan`) y publicado bajo licencia Apache 2.0. Es el checkpoint de 9B de la variante CoT-enhanced de la familia MedTrace, obtenido mediante ajuste fino de Qwen3.5-9B con aprendizaje por refuerzo de parametros completos. Recibe una pregunta en texto junto con una o varias imagenes y genera una respuesta en texto; con un prompt paso a paso puede producir detalles del examen, observaciones por imagen y una conclusion.

Su relevancia radica en el enfoque de verificacion por pasos: MedTrace-Data mapea anotaciones existentes de imagenes medicas a referencias para cada paso de lectura, e incluye preguntas multi-imagen, multi-corte y con conocimiento externo. Durante el entrenamiento se asigna una recompensa por paso verificado a los tokens de ese paso. La variante Next anade curacion de datos orientada al razonamiento y una segunda etapa de RL dirigida.

El checkpoint contiene 9.653 millones de valores de parametros, incluyendo el codificador de vision y el modulo de prediccion multi-token (MTP). El repositorio ocupa 19,3 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5 (transformer multimodal con codificador de vision y modulo MTP) |
| Parametros totales | 9.653.104.368 (incluye codificador de vision y modulo MTP) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MedTrace-Next-9B parte de Qwen3.5-9B, un modelo multimodal de tipo vision-lenguaje. El checkpoint incluye el codificador de vision y un modulo de prediccion multi-token (MTP), lo que eleva el recuento total a 9.653 millones de parametros. El pipeline declarado es `image-text-to-text`, con soporte de conversaciones multi-turno y multiples imagenes por pregunta.

El entrenamiento se basa en aprendizaje por refuerzo de parametros completos sobre Qwen3.5. MedTrace-Data construye referencias para pasos individuales de lectura a partir de anotaciones de imagenes medicas existentes, cubriendo preguntas multi-imagen, multi-corte y con apoyo en conocimiento. La senal de recompensa se asigna a los tokens de cada paso verificado, de modo que el modelo aprende a producir cadenas de razonamiento verificables. La variante Next incorpora curacion de datos centrada en razonamiento y una segunda etapa de RL especifica. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF/DPO.

## Capacidades

- Generacion de texto condicionada por imagen (visual question answering) en el dominio medico.
- Razonamiento paso a paso: con un prompt adecuado produce detalles del examen, observaciones por imagen y conclusion.
- Soporte de multiples imagenes y de preguntas multi-corte en una misma consulta.
- Preguntas con apoyo en conocimiento externo (knowledge-grounded).
- Modo de razonamiento controlable mediante el parametro `enable_thinking` del chat template.
- Conversacion multi-turno (`conversational`).
- Prediccion multi-token (MTP) integrada en la arquitectura.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Evaluacion de razonamiento en imagenes medicas: el modelo se usa para medir F1 de pasos de razonamiento y exactitud de respuesta en benchmarks como M3CoTBench, con prompts directos y paso a paso.
- Apoyo a la lectura de estudios multi-corte: al aceptar varias imagenes por consulta, permite formular preguntas que requieren comparar cortes o modalidades dentro de un mismo caso.
- Investigacion en VQA medica: sirve como linea base ajustada para experimentos sobre radiologia, patologia y otras modalidades cubiertas por SLAKE, PathVQA, VQA-RAD, PMC-VQA y MedFrameQA.
- Generacion de descripciones estructuradas de hallazgos: con el prompt "Describe the visible findings, then answer: ..." produce observaciones por imagen antes de la conclusion, util para auditar el razonamiento.
- Curacion y anotacion asistida de datasets: puede generar borradores de observaciones y respuestas que luego se revisan manualmente, aprovechando su entrenamiento con referencias por paso.
- Docencia y formacion: permite generar explicaciones paso a paso de casos de imagen medica para material educativo, siempre con supervision experta.
- Analisis comparativo de checkpoints: al compartir receta con MedTrace-4B, MedTrace-9B y MedTrace-Next-4B, facilita estudios de escalado y del efecto de la etapa CoT.

## Benchmarks y rendimiento

Resultados reportados en el manuscrito de MedTrace. M3CoTBench informa F1 de pasos de razonamiento y exactitud de respuesta con prompts directo y paso a paso; el resto informa exactitud. El promedio usa la exactitud directa de M3CoTBench y la exactitud de los otros cinco benchmarks.

| Modelo | M3CoTBench F1 | M3CoTBench direct | M3CoTBench step-by-step | MedFrameQA | PMC-VQA | SLAKE | PathVQA | VQA-RAD | Avg. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MedTrace-4B | 64,64 | 50,95 | 55,75 | 58,61 | 59,20 | 84,51 | 82,75 | 76,49 | 68,75 |
| MedTrace-Next-4B | 68,10 | 56,54 | 58,11 | 53,84 | 62,60 | 86,20 | 83,55 | 76,89 | 69,94 |
| MedTrace-9B | 65,36 | 59,69 | 57,32 | 62,61 | 61,15 | 85,92 | 84,00 | 80,88 | 72,38 |
| **MedTrace-Next-9B** | 67,67 | 59,41 | 59,50 | 59,56 | 64,20 | 86,48 | 85,90 | 84,86 | 73,40 |

MedTrace-Next-9B obtiene el mejor promedio (73,40) de la familia, con mejoras claras en VQA-RAD (84,86 frente a 80,88 de MedTrace-9B) y PathVQA (85,90), y una ligera bajada en MedFrameQA (59,56 frente a 62,61). No se han publicado resultados de benchmarks en la informacion disponible frente a modelos externos a la familia.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 20-24 GB solo para pesos (9,65B parametros), mas memoria para el codificador de vision, activaciones y cache KV.
- VRAM estimada con cuantizacion de 8 bits: en torno a 12-14 GB; con 4 bits, en torno a 7-9 GB (estimaciones orientativas no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o similares para precision completa y lotes grandes; RTX 4090 (24 GB) puede ejecutar el modelo en bf16 con margen ajustado o en cuantizacion.
- Cabe en GPU de consumo de gama alta (RTX 4090, RTX 3090) con cuantizacion; en GPUs de 16 GB solo con cuantizacion agresiva.
- Opciones de despliegue: Transformers >= 5.5.4 con `AutoModelForImageTextToText` y `AutoProcessor` (ruta oficial documentada), `device_map="auto"` con accelerate. No se documentan recetas para vLLM, llama.cpp, Ollama o TGI; al ser un VLM multimodal, llama.cpp/Ollama no son opciones directas sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg. (6 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedTrace-Next-9B | 9,65B | no disponible | 73,40 | Apache 2.0 | Hugging Face (`lyfcan/MedTrace-Next-9B`) |
| MedTrace-9B | 9,65B (misma base) | no disponible | 72,38 | Apache 2.0 | Hugging Face (`lyfcan/MedTrace-9B`) |
| MedTrace-Next-4B | 4B (aprox.) | no disponible | 69,94 | Apache 2.0 | Hugging Face (`lyfcan/MedTrace-Next-4B`) |
| MedTrace-4B | 4B (aprox.) | no disponible | 68,75 | Apache 2.0 | Hugging Face (`lyfcan/MedTrace-4B`) |

No se dispone de comparativa con modelos externos a la familia en la informacion proporcionada.

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigacion en razonamiento sobre imagenes medicas y evaluacion en benchmarks; no es un dispositivo medico ni debe usarse para diagnostico clinico.
- Puede leer mal imagenes individuales o producir conclusiones incorrectas.
- Durante el entrenamiento, cada referencia cubre solo las propiedades respaldadas por su anotacion de origen; los detalles fuera de ese ambito pueden quedar sin verificar.
- Riesgo de alucinacion en hallazgos no visibles; se recomienda comprobar de forma independiente las observaciones por imagen y las respuestas.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto; la ausencia de datos sobre idiomas impide asumir un rendimiento multilingue fiable.
- Licencia Apache 2.0 permisiva para uso comercial, pero heredada de Qwen3.5-9B; deben respetarse las condiciones de la licencia upstream.
- El repositorio se indica como privado en las instrucciones de uso (`hf auth login`), lo que puede afectar al acceso automatizado.
- No se documentan cuantizaciones oficiales ni recetas de despliegue en servidores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lyfcan/MedTrace-Next-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Web del proyecto: https://csyifan.github.io/medtrace/
- Codigo de entrenamiento y evaluacion: https://github.com/csyifan/medtrace
- Paper (arXiv): https://arxiv.org/abs/2612.36561
- Checkpoint MedTrace-9B: https://huggingface.co/lyfcan/MedTrace-9B
- Checkpoint MedTrace-4B: https://huggingface.co/lyfcan/MedTrace-4B
- Checkpoint MedTrace-Next-4B: https://huggingface.co/lyfcan/MedTrace-Next-4B
- Licencia upstream: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
