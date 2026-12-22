# jinzijie-bupt/whose-gain-qwen7b-grpo-mix-s2

## Resumen

`whose-gain-qwen7b-grpo-mix-s2` es un ajuste fino completo de Qwen2.5-VL-7B-Instruct, desarrollado por el usuario jinzijie-bupt, orientado a la tarea de *video temporal grounding* (localizar en el tiempo el segmento de un video que corresponde a una consulta textual). No es un modelo de propósito general nuevo, sino un artefacto experimental creado para el estudio "Whose Gain Is It? Separating Protocol from Method in Video Temporal Grounding" (arXiv:2612.34834), que investiga hasta qué punto la precisión del grounding depende del orden de entrada (video primero frente a consulta primero).

El modelo se entrenó con GRPO (Group Relative Policy Optimization) sobre 2.500 consultas de entrenamiento de Charades-STA, con recompensas basadas en IoU y formato de respuesta. Su relevancia es metodológica: sirve como referencia reproducible para comparar protocolos de evaluación y para analizar la sensibilidad al orden de entrada en modelos de visión-lenguaje aplicados a video.

Tiene 8.292.166.656 parámetros, se distribuye en safetensors en BF16 (16,6 GB de repositorio) y hereda la licencia Apache 2.0 del modelo base. Está pensado para investigación y replicación de experimentos, no para despliegue en producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de visión-lenguaje (Qwen2.5-VL), con codificador visual y LLM de 7B |
| Parametros totales | 8.292.166.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el entrenamiento usó 8.192 tokens de prompt máximo) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B-Instruct, un transformer multimodal que procesa video muestreado a fotogramas (2 fps en la evaluación) junto con texto. El ajuste fino es completo (no LoRA) y se realizó con GRPO, una variante de RL con recompensas verificables: en este caso, recompensa de IoU entre el intervalo predicho y el de referencia, más una recompensa de formato de respuesta. La configuración documentada incluye 8 generaciones por prompt, beta 0.04, learning rate 1e-6, longitud máxima de prompt de 8.192 tokens y de finalización de 64 tokens.

Los datos provienen de 2.500 consultas de entrenamiento de Charades-STA, muestreadas con semilla 20261125. La particularidad del experimento es el orden de entrada: el modelo se entrenó con orden mixto (consulta primero cuando el hash MD5 del ID de video y la consulta es impar, fijado por ejemplo), con semilla de orden 2. El entrenamiento duró una época en cuatro GPU, con un ejemplo por dispositivo y dos pasos de acumulación de gradiente (lote efectivo de 8), en BF16 con FlashAttention 2 y gradient checkpointing.

## Capacidades

- Localización temporal de eventos en video a partir de una consulta textual, devolviendo un intervalo "inicio a fin" en segundos con dos decimales dentro de etiquetas `<answer>`.
- Comprensión de video muestreado a fotogramas (2 fps en la configuración de evaluación) y razonamiento sobre contenido visual y temporal.
- Generación de texto condicionada a video y consulta, con salida estructurada según la plantilla de prompt del autor.
- Sensibilidad controlada al orden de entrada: el modelo fue entrenado para exponer diferencias de rendimiento entre "video primero" y "consulta primero".
- No se documentan capacidades de tool calling, agentes, modo de razonamiento explícito ni audio en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Replicación de experimentos de investigación: el modelo permite reproducir los resultados de la tabla de grounding del paper (R@0.5 leniente y estricto) con el stack vLLM 0.11.0 / Transformers 4.57.6, sirviendo como línea base para estudios sobre protocolos de evaluación.
- Estudio del sesgo de orden de entrada: al invertir los dos elementos de contenido en el prompt (video y consulta), se puede medir directamente cómo cambia la precisión de localización temporal, útil para diseñar prompts robustos en sistemas de búsqueda en video.
- Análisis metodológico de benchmarks: investigadores que evalúan modelos de video temporal grounding pueden usar este checkpoint como control para separar el efecto del método del efecto del protocolo de evaluación.
- Indexación semántica de archivos de video: dado un corpus de clips (por ejemplo, grabaciones de vigilancia o material de archivo), el modelo localiza el segmento que corresponde a una descripción textual, lo que permite generar marcas temporales para un índice de búsqueda.
- Anotación asistida de datasets: con 2 fps y prompts en el formato del autor, se pueden preanotar intervalos candidatos en Charades-STA u otros datasets de grounding para revisión humana posterior.
- Extracción de momentos clave en contenido deportivo o de eventos: localizar en un video largo el intervalo en que ocurre una acción descrita ("el jugador marca el gol"), útil para generar clips automáticos o resúmenes.
- Evaluación de robustez de sistemas multimodales: como checkpoint con orden mixto de entrenamiento, sirve para comparar arquitecturas y prompts en condiciones controladas de orden de entrada.

## Benchmarks y rendimiento

Resultados de grounding sobre las primeras 1.000 consultas de test de Charades-STA, con prompt de referencia, vLLM 0.11.0, Transformers 4.57.6 y 2 fps. R@0.5 expresado en porcentaje:

| Orden de test | R@0.5 leniente | R@0.5 estricto | R@0.5 leniente (parser original) |
|---|---:|---:|---:|
| Video primero | 68,9 | 68,9 | 68,9 |
| Consulta primero | 66,0 | 66,0 | 66,0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 16-18 GB para los pesos (8,29B parámetros) más los fotogramas de video y el contexto; el repositorio ocupa 16,6 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para evaluación con lotes y video a 2 fps; también cabe en una RTX 4090 (24 GB) con margen ajustado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) en BF16 con un solo ejemplo; en GPUs de 16 GB requeriría cuantización, que no está documentada para este checkpoint.
- Opciones de despliegue: vLLM 0.11.0 (usado en la evaluación del autor), Transformers 5.13.0 con PyTorch 2.12.1, `qwen-vl-utils`, `decord` y `accelerate`. No se documentan versiones GGUF, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whose-gain-qwen7b-grpo-mix-s2 | 8,29B | no disponible | Video temporal grounding | Apache 2.0 | Hugging Face (25 descargas) |
| Qwen2.5-VL-7B-Instruct (base) | ~8B | no disponible | Visión-lenguaje general | Apache 2.0 | Hugging Face |
| Alternativas de grounding específicas | no disponible | no disponible | Video temporal grounding | no disponible | no disponible |

La comparación directa con otros checkpoints de video temporal grounding no está disponible en la información proporcionada. Frente a su modelo base, la diferencia principal es el ajuste con GRPO sobre Charades-STA y el entrenamiento con orden mixto de entrada, que produce una brecha medible de 2,9 puntos de R@0.5 entre evaluar con video primero y con consulta primero.

## Limitaciones y advertencias

- Modelo de investigación: entrenado con 2.500 consultas de un único dataset (Charades-STA), por lo que su generalización a otros dominios de video o a consultas fuera de distribución no está validada.
- Sesgo de orden de entrada: la precisión cae de 68,9 a 66,0 en R@0.5 al evaluar con consulta primero, lo que exige fijar el orden en producción para resultados consistentes.
- Riesgo de alucinación temporal: el modelo puede devolver intervalos plausibles pero incorrectos; el formato de salida obliga a un intervalo, incluso cuando el evento no está presente.
- Idiomas soportados no documentados: no hay evidencia en la información disponible sobre el rendimiento en castellano u otros idiomas distintos del inglés.
- Longitud de contexto no documentada: aunque el entrenamiento usó prompts de hasta 8.192 tokens, no se especifica la ventana efectiva en inferencia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del modelo base Qwen2.5-VL-7B-Instruct; conviene revisar la licencia del base antes de desplegarlo.
- Stack de inferencia muy específico: la replicación de puntuaciones requiere Transformers 5.13.0, PyTorch 2.12.1, vLLM 0.11.0 y metadatos de fotogramas pasados explícitamente; otras versiones pueden alterar los resultados.
- Sin cuantizaciones publicadas: no hay versiones GGUF, AWQ ni GPTQ, lo que limita el despliegue en hardware con menos de 16 GB de VRAM.
- Uso comunitario muy bajo (25 descargas, 0 likes): no hay validación externa ni soporte más allá del repositorio del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/whose-gain-qwen7b-grpo-mix-s2
- Repositorio del proyecto: https://github.com/jinzijie-bupt/Whose-Gain-Is-It
- Dataset: https://huggingface.co/datasets/jinzijie-bupt/Whose-Gain-Is-It
- Paper: https://arxiv.org/abs/2612.34834
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
