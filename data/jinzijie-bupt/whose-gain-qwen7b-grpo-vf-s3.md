# jinzijie-bupt/whose-gain-qwen7b-grpo-vf-s3

## Resumen

`whose-gain-qwen7b-grpo-vf-s3` es un ajuste fino completo (full fine-tune) de Qwen2.5-VL-7B-Instruct desarrollado por el usuario de Hugging Face jinzijie-bupt como parte del estudio *Whose Gain Is It? Separating Protocol from Method in Video Temporal Grounding* (arXiv:2612.34834). El modelo no busca ser un asistente multimodal generalista, sino un artefacto experimental para medir cómo el orden de las entradas (vídeo primero frente a consulta primero) afecta a la precisión en una tarea concreta: el anclaje temporal de eventos en vídeo (video temporal grounding).

El modelo se entrenó con GRPO (Group Relative Policy Optimization) sobre 2.500 consultas de entrenamiento de Charades-STA, con recompensas basadas en IoU y en el formato de la respuesta. Su resultado más llamativo es la enorme sensibilidad al orden de entrada: con el vídeo primero obtiene un R@0.5 de 68,3, mientras que con la consulta primero cae a 39,9, lo que evidencia que parte de la ganancia atribuida a un método puede deberse en realidad al protocolo de evaluación.

Con 8.292.166.656 parámetros y un repositorio de 16,6 GB en safetensors, es relevante ahora porque cuestiona metodologías de evaluación en grounding temporal de vídeo y ofrece un punto de partida reproducible para investigar robustez ante el orden de entrada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (transformer multimodal visión-lenguaje, base Qwen2.5-VL-7B-Instruct) |
| Parámetros totales | 8.292.166.656 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa prompt máximo de 8.192 tokens y completado máximo de 64 tokens) |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible (heredados de Qwen2.5-VL-7B-Instruct) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamaño de repo 16,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B-Instruct, un transformer multimodal de visión-lenguaje, y se somete a un ajuste fino completo en BF16 con FlashAttention 2 y gradient checkpointing sobre cuatro GPUs, un ejemplo por dispositivo y dos pasos de acumulación de gradiente (batch efectivo de 8). El entrenamiento dura una época.

Los datos se muestrean con semilla 20261125 desde 2.500 consultas de entrenamiento de Charades-STA. El objetivo es GRPO con recompensas de IoU y de formato de respuesta, con ocho generaciones por prompt, beta 0,04, tasa de aprendizaje 1e-6, longitud máxima de prompt de 8.192 tokens y de completado de 64 tokens. La peculiaridad metodológica es el orden de entrada: el modelo se entrena con el vídeo primero y semilla de orden 3, y luego se evalúa tanto con vídeo primero como con consulta primero para medir la dependencia del protocolo.

## Capacidades

- Anclaje temporal de eventos en vídeo (video temporal grounding): devuelve marcas de inicio y fin en segundos con dos decimales dentro de etiquetas answer.
- Procesamiento de vídeo muestreado a 2 fps con metadatos explícitos de frames, fps y duración.
- Razonamiento multimodal texto-vídeo orientado a localización temporal de acciones descritas en lenguaje natural.
- Generación de texto con formato estructurado impuesto por la plantilla de prompt.
- Compatibilidad con el pipeline `video-text-to-text` y con Transformers, TGI y endpoints compatibles.
- No se documentan tool calling, modo thinking, audio ni capacidades de agente multi-paso en la información disponible.

## Casos de uso

- Investigación en evaluación de grounding temporal: usar el modelo para replicar el experimento de orden de entrada (vídeo primero frente a consulta primero) y cuantificar cuánto de la ganancia reportada por un método depende del protocolo.
- Búsqueda de momentos concretos en vídeo: localizar el intervalo en segundos donde ocurre una acción descrita en texto, útil en herramientas de indexación de archivo audiovisual.
- Análisis de vídeo deportivo o de vigilancia: marcar automáticamente el instante de un evento (por ejemplo, "la persona abre la puerta") para revisión posterior.
- Generación de resúmenes con marcas temporales: combinar el anclaje temporal con un LLM de texto para producir descripciones con timestamps.
- Extracción de clips para datasets: localizar eventos en bruto en vídeos largos para recortar segmentos y construir conjuntos de datos de entrenamiento.
- Auditoría de robustez de modelos VLM: servir como control experimental para comprobar si otros modelos de grounding temporal también degradan al invertir el orden de las entradas.

## Benchmarks y rendimiento

Evaluación sobre las primeras 1.000 consultas de test de Charades-STA con prompt de referencia, vLLM 0.11.0 y Transformers 4.57.6 a 2 fps. R@0.5 expresado en porcentaje.

| Orden de test | Lenient R@0.5 | Strict R@0.5 | Original lenient R@0.5 |
|---|---:|---:|---:|
| Vídeo primero | 68,3 | 68,3 | 68,3 |
| Consulta primero | 39,9 | 39,9 | 39,9 |

La caída de 28,4 puntos al invertir el orden es el hallazgo central del trabajo. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 17-18 GB para pesos más activaciones y caché de vídeo; con cuantización a 8 bits bajaría a unos 9-10 GB y a 4 bits a unos 5-6 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: A100, H100 o L40S para evaluación a escala; en consumer, RTX 4090 (24 GB) permite BF16 con holgura; RTX 3090 (24 GB) también es viable; GPUs de 16 GB requerirían cuantización.
- Opciones de despliegue: Transformers (versión recomendada 5.13.0 con PyTorch 2.12.1, qwen-vl-utils, decord y accelerate), vLLM 0.11.0 (usado en la evaluación del autor) y TGI (etiqueta `text-generation-inference` presente en el repo).
- Latencia y throughput: no disponibles.
- El ejemplo de inferencia del autor pasa metadatos de frames explícitos (`fps`, `total_num_frames`, `duration`, `frames_indices`, `video_backend="decord"`) y usa `max_new_tokens=128` con decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | R@0.5 en Charades-STA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whose-gain-qwen7b-grpo-vf-s3 | 8,29 B | no disponible | 68,3 (vídeo primero) / 39,9 (consulta primero) | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-7B-Instruct (base) | ~8,3 B | no disponible | no disponible en la información | Apache 2.0 | Hugging Face |
| Alternativas de grounding temporal de 7B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sensibilidad extrema al orden de entrada: invertir vídeo y consulta reduce el R@0.5 de 68,3 a 39,9, por lo que el orden debe fijarse explícitamente en producción.
- Modelo experimental de investigación: no está pensado como asistente multimodal generalista ni se ha validado fuera de Charades-STA.
- Riesgo de alucinación en marcas temporales: el modelo puede devolver intervalos plausibles pero incorrectos, especialmente con vídeos fuera de la distribución de Charades-STA.
- Entrenado con solo 2.500 consultas y una época; la generalización a otros dominios de vídeo (deportes, cine, vigilancia) no está documentada.
- Idiomas soportados no documentados; la plantilla de prompt del autor está en inglés.
- Requiere una pila de software concreta (Transformers 5.13.0, PyTorch 2.12.1, vLLM 0.11.0) para replicar las puntuaciones; otras versiones pueden dar resultados distintos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-VL-7B-Instruct impone sus propios términos que conviene revisar.
- El uso de `decord` y metadatos de frames explícitos es obligatorio en el ejemplo del autor; omitirlos puede degradar la precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/whose-gain-qwen7b-grpo-vf-s3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Paper: https://arxiv.org/abs/2612.34834
- Repositorio de protocolos: https://github.com/jinzijie-bupt/Whose-Gain-Is-It
- Dataset: https://huggingface.co/datasets/jinzijie-bupt/Whose-Gain-Is-It
