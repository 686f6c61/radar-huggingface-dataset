# jinzijie-bupt/whose-gain-qwen7b-sftqa-vf-s1

## Resumen

whose-gain-qwen7b-sftqa-vf-s1 es un ajuste fino completo (full fine-tune) de Qwen2.5-VL-7B-Instruct, desarrollado por jinzijie-bupt (Jin Zijie, Zhao Shuai, Tao Haoran y Huang Chaomin) como artefacto experimental del articulo *Whose Gain Is It? Separating Protocol from Method in Video Temporal Grounding* (arXiv:2612.34834). No es un modelo de produccion: es un control no-grounding disenado para medir si el simple entrenamiento en pregunta-respuesta sobre video (sin timestamps) altera la sensibilidad al orden de entrada (video primero frente a query primero).

El modelo aprende a producir el texto de la opcion correcta dentro de etiquetas answer a partir de preguntas de eleccion multiple STAR Interaction, sin ver marcas temporales. Con 8.292.166.656 parametros en BF16 (16,6 GB de repositorio), hereda la arquitectura y la ventana de contexto de Qwen2.5-VL-7B-Instruct y se distribuye bajo licencia Apache 2.0 en formato safetensors para transformers.

Su relevancia es metodologica: sirve como linea base para aislar el efecto del protocolo de evaluacion (orden de modalidades) del efecto real de los metodos de grounding temporal en video. Los resultados publicados muestran una caida de R@0.5 del 22,4 % (video primero) al 13,6 % (query primero) en las primeras 1.000 consultas de test de Charades-STA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (transformer multimodal vision-language, base Qwen/Qwen2.5-VL-7B-Instruct) |
| Parametros totales | 8.292.166.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B-Instruct, un transformer multimodal de tipo vision-language que procesa video muestreado a fotogramas y texto en una misma secuencia. El ajuste es completo (todos los pesos), no LoRA ni adaptadores. El entrenamiento se realizo durante una epoca en cuatro GPU, con un ejemplo por dispositivo y dos pasos de acumulacion de gradiente (batch efectivo de 8), en BF16 con FlashAttention 2 y gradient checkpointing.

Los datos proceden de 2.500 preguntas de eleccion multiple STAR Interaction (1.953 de entrenamiento y 547 de validacion) sobre 1.830 videos completos de Charades del split de entrenamiento de STA, muestreados con semilla 20261125; 980 de esos videos se solapan con el subconjunto de grounding. La funcion de perdida es supervised fine-tuning con loss solo sobre la respuesta (answer-only loss), tasa de aprendizaje 1e-5, decaimiento coseno y 5 % de warmup. El orden de entrenamiento es video primero (semilla de orden 1). Como las preguntas STAR se refieren originalmente a clips, usar el video completo puede introducir ambiguedad.

## Capacidades

- Generacion de texto multimodal a partir de video y pregunta (video-text-to-text).
- Respuesta a preguntas de eleccion multiple sobre interacciones en video, devolviendo el texto de la opcion correcta dentro de etiquetas answer.
- Razonamiento visual sobre fotogramas muestreados (fps configurable, p. ej. 2 fps en la evaluacion).
- Control experimental de orden de entrada: el mismo prompt con los items invertidos (video primero frente a query primero) permite medir sensibilidad al protocolo.
- No realiza grounding temporal real: no predice timestamps fiables, por diseno (es el control no-grounding del estudio).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible; el modelo genera la respuesta directamente en etiquetas answer.

## Casos de uso

- Reproduccion de experimentos de investigacion: usar el modelo como linea base no-grounding en estudios de video temporal grounding para comparar el efecto del orden de modalidades (video primero frente a query primero) con metodos que si predicen timestamps.
- Auditoria de protocolos de evaluacion: ejecutar el mismo conjunto de consultas de Charades-STA con el prompt de referencia e invertir el orden de los items para cuantificar cuanto de la caida de R@0.5 se debe al protocolo y no al metodo.
- Analisis de sensibilidad al orden de entrada: servir de control en pipelines que evaluan robustez de modelos Qwen2.5-VL ante permutaciones de modalidades, gracias a que fue entrenado explicitamente con orden video primero.
- Estudio de VQA sobre video sin localizacion temporal: responder preguntas de eleccion multiple sobre videos completos de Charades cuando el objetivo es comprender la interaccion y no localizar el evento.
- Validacion de infraestructura de inferencia multimodal: el ejemplo de la model card con qwen-vl-utils, decord y metadatos explicitos de fotogramas (fps, total_num_frames, duration, frames_indices) sirve para verificar stacks de transformers 5.13.0, PyTorch 2.12.1 y vLLM 0.11.0.
- Docencia y formacion en evaluacion de modelos multimodales: ilustra como un fine-tune de SFT con answer-only loss puede alterar metricas de grounding sin entrenar la tarea de grounding, util para ensenar diseno experimental.
- Comparacion de parsers de evaluacion: la model card reporta R@0.5 con parser indulgente (lenient) y estricto, lo que permite reproducir diferencias de metricas entre implementaciones de evaluacion.

## Benchmarks y rendimiento

Evaluacion de grounding sobre las primeras 1.000 consultas de test de Charades-STA, prompt de referencia, vLLM 0.11.0 con Transformers 4.57.6, 2 fps. R@0.5 en porcentaje.

| Orden de test | Lenient R@0.5 | Strict R@0.5 | Original lenient R@0.5 |
|---|---:|---:|---:|
| Video first | 22.4 | 22.4 | 22.4 |
| Query first | 13.6 | 13.6 | 13.6 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 ocupan unos 16,6 GB, por lo que se necesitan aproximadamente 17-20 GB de VRAM para inferencia sin cuantizar (pesos mas cache de vision y KV).
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para BF16 comodo; el entrenamiento reportado uso cuatro GPU con BF16 y gradient checkpointing.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (RTX 4090, RTX 3090) siempre que se limite el numero de fotogramas y la resolucion (total_pixels=2809856, min_pixels=12544, max_frames=768 en el ejemplo); en 16 GB no cabe en BF16 sin cuantizacion adicional.
- Opciones de despliegue: transformers (5.13.0 recomendado por el autor) con qwen-vl-utils, decord y accelerate; vLLM 0.11.0 con Transformers 4.57.6 para replicar la evaluacion; el tag text-generation-inference y endpoints_compatible aparecen en los metadatos del Hub.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | R@0.5 Charades-STA (video first) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whose-gain-qwen7b-sftqa-vf-s1 | 8,29 B | no disponible | 22,4 (lenient) | Apache 2.0 | Hugging Face (25 descargas) |
| Qwen/Qwen2.5-VL-7B-Instruct (base) | ~7-8 B (no disponible exacto) | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Metodos de video temporal grounding del articulo | no disponible | no disponible | no disponible en la informacion | no disponible | articulo arXiv:2612.34834 |

No se dispone en la informacion proporcionada de cifras comparativas de otros modelos de grounding temporal para la misma evaluacion.

## Limitaciones y advertencias

- Es un modelo de control experimental, no un modelo de grounding: no predice timestamps fiables por diseno; las salidas de tiempo en el prompt de ejemplo son parte del protocolo de evaluacion, no una capacidad entrenada.
- Ambiguedad en los datos: las preguntas STAR se refieren a clips, pero el entrenamiento usa videos completos de Charades, lo que puede introducir ruido y respuestas ambiguas.
- Solapamiento de datos: 980 de los 1.830 videos de entrenamiento se solapan con el subconjunto de grounding, lo que puede afectar a comparaciones con otros estudios.
- Alta sensibilidad al orden de entrada: la caida de 22,4 a 13,6 en R@0.5 al invertir el orden indica que los resultados dependen fuertemente del protocolo; cualquier uso debe fijar el orden explicitamente.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un SFT de eleccion multiple, puede generar respuestas plausibles sin fundamento visual.
- Idiomas soportados no documentados; la evaluacion y los datos estan en ingles.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo hereda las limitaciones del base Qwen2.5-VL-7B-Instruct y no esta validado para produccion.
- Requiere versiones concretas de la pila (Transformers 5.13.0, PyTorch 2.12.1, vLLM 0.11.0, Transformers 4.57.6 para evaluacion) para replicar resultados; otras versiones pueden cambiar las metricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/whose-gain-qwen7b-sftqa-vf-s1
- Dataset: https://huggingface.co/datasets/jinzijie-bupt/Whose-Gain-Is-It
- Repositorio de codigo y protocolos: https://github.com/jinzijie-bupt/Whose-Gain-Is-It
- Articulo: https://arxiv.org/abs/2612.34834
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
