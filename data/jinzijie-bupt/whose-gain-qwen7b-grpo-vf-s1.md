# jinzijie-bupt/whose-gain-qwen7b-grpo-vf-s1

## Resumen

`whose-gain-qwen7b-grpo-vf-s1` es un ajuste fino completo (full fine-tune) de Qwen2.5-VL-7B-Instruct desarrollado por el autor jinzijie-bupt para el experimento de orden de entrada del artículo *Whose Gain Is It? Separating Protocol from Method in Video Temporal Grounding* (arXiv:2612.34834). El modelo resuelve el problema de localización temporal de eventos en vídeo (video temporal grounding): dado un vídeo y una consulta en lenguaje natural, predice el intervalo de tiempo en segundos en el que ocurre el evento descrito.

El modelo tiene 8.292.166.656 parámetros (~8,3 B) en precisión completa, ocupa unos 16,6 GB en el repositorio y se distribuye en formato safetensors con licencia Apache 2.0. Su relevancia es metodológica más que de producto: demuestra que el orden de los elementos de entrada (vídeo primero frente a consulta primero) altera drásticamente la precisión del grounding, de 69,2 % a 43,2 % de R@0.5 en Charades-STA, lo que cuestiona comparaciones entre métodos que no controlan el protocolo de evaluación.

Se entrenó con GRPO (Group Relative Policy Optimization) sobre 2.500 consultas de entrenamiento de Charades-STA, con recompensas de IoU y de formato de respuesta, ocho generaciones por prompt y una época. Es un modelo de investigación, no un asistente multimodal generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (Qwen2.5-VL), con encoder de visión y LLM decoder |
| Parametros totales | 8.292.166.656 (~8,3 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usó longitud máxima de prompt de 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Modelo base | Qwen/Qwen2.5-VL-7B-Instruct |
| Pipeline | video-text-to-text (image-text-to-text) |
| Tamaño del repositorio | 16,6 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2.5-VL: un encoder de visión que procesa fotogramas muestreados del vídeo (con parcheo de imagen de 14 píxeles, `total_pixels=2809856`, `min_pixels=12544`, `max_frames=768` en el ejemplo de inferencia) y un decoder de lenguaje que recibe las representaciones visuales junto con el texto de la consulta. El ajuste es completo (todos los pesos), no LoRA ni adaptadores.

El entrenamiento se realizó con GRPO, una variante de RL sin modelo crítico que agrupa varias generaciones por prompt y optimiza la ventaja relativa dentro del grupo. Se usaron recompensas basadas en IoU (solapamiento entre el intervalo predicho y el de referencia) y en el formato de la respuesta, con ocho generaciones por prompt, `beta` 0.04, tasa de aprendizaje 1e-6, longitud máxima de prompt de 8.192 tokens y longitud máxima de finalización de 64 tokens. Los datos se extrajeron con semilla 20261125 de 2.500 consultas de entrenamiento de Charades-STA. Se entrenó una época en cuatro GPU, con un ejemplo por dispositivo y dos pasos de acumulación de gradiente (lote efectivo de ocho), en BF16, con FlashAttention 2 y checkpointing de gradiente. La condición experimental de este checkpoint es orden «vídeo primero» con semilla de orden de datos 1.

## Capacidades

- Localización temporal de eventos en vídeo: predice inicio y fin en segundos con dos decimales, en el formato `"start time to end time"` dentro de etiquetas `answer`.
- Comprensión de vídeo y texto conjunta (video-text-to-text), heredada de Qwen2.5-VL-7B-Instruct.
- Generación de texto condicionada por vídeo con muestreo de fotogramas configurable (fps, número máximo de fotogramas, presupuesto de píxeles).
- Inferencia determinista con decodificación greedy en el ejemplo oficial (`do_sample=False`).
- Sin soporte documentado de tool calling, function calling ni modo agente en la model card.
- Capacidades multilingües: no disponibles explícitamente; el prompt de referencia está en inglés.
- No se documentan capacidades de audio ni de razonamiento extendido.

## Casos de uso

- Búsqueda de momentos en archivos de vídeo: dado un catálogo de grabaciones y una consulta como «la persona abre la puerta», el modelo devuelve el intervalo exacto en segundos, lo que permite construir índices temporales navegables para plataformas de vídeo.
- Anotación semiautomática de datasets de grounding: el modelo propone intervalos iniciales sobre vídeos nuevos que los anotadores revisan, reduciendo el coste de crear corpus de Charades-STA u otros similares.
- Control de calidad de anotaciones existentes: comparar la predicción del modelo con las etiquetas humanas para detectar intervalos mal etiquetados en datasets de vídeo.
- Recorte automático de clips para redes sociales: a partir de una descripción textual del momento deseado, extraer el fragmento exacto del vídeo para su publicación o edición.
- Investigación en evaluación de protocolos: el checkpoint sirve para reproducir el experimento de orden de entrada y medir cuánto varía el R@0.5 al invertir vídeo y consulta, útil para diseñar benchmarks de grounding más robustos.
- Indexación de vídeo para búsqueda semántica: combinar las predicciones de intervalos con un motor de búsqueda de texto para responder consultas sobre el contenido temporal de vídeos largos.
- Detección de eventos en vigilancia o deporte: localizar en un vídeo la ventana temporal en la que ocurre una acción descrita, como base para pipelines de analítica de vídeo.

## Benchmarks y rendimiento

Evaluación sobre las primeras 1.000 consultas del conjunto de test de Charades-STA, con prompt de referencia, vLLM 0.11.0 con Transformers 4.57.6, a 2 fps. R@0.5 expresado en porcentaje.

| Orden de entrada | Lenient R@0.5 | Strict R@0.5 | Original lenient R@0.5 |
|---|---:|---:|---:|
| Video first | 69,2 | 69,2 | 69,2 |
| Query first | 43,2 | 43,2 | 43,2 |

La diferencia de 26 puntos porcentuales entre ambos órdenes es el hallazgo central del artículo: la precisión depende del protocolo de entrada, no solo del método de entrenamiento. No se han publicado en la información disponible resultados comparativos con otros modelos de grounding.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 16-17 GB en BF16 para los pesos, más memoria para las representaciones de vídeo (hasta 768 fotogramas con un presupuesto de 2.809.856 píxeles totales); se recomienda al menos 24 GB para trabajar con comodidad.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con margen limitado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con el presupuesto de píxeles del ejemplo; en tarjetas de 16 GB exigiría cuantización, que no está publicada en el repositorio.
- Opciones de despliegue: vLLM 0.11.0 con Transformers 4.57.6 (pila usada en la evaluación), Transformers 5.13.0 con PyTorch 2.12.1, qwen-vl-utils, decord y accelerate; también es compatible con text-generation-inference y endpoints según los tags del Hub.
- Latencia y throughput: no disponibles; el entrenamiento usó cuatro GPU con lote efectivo de ocho y finalizaciones de 64 tokens, pero no se reportan tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Grounding (R@0.5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whose-gain-qwen7b-grpo-vf-s1 | ~8,3 B | no disponible (prompt de entrenamiento 8.192) | 69,2 (vídeo primero) / 43,2 (consulta primero) en Charades-STA | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-7B-Instruct (base) | ~8,3 B | 32.768 tokens en la versión base | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Otros modelos de video temporal grounding | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base porque la información proporcionada no incluye resultados de otros modelos de grounding. El checkpoint está diseñado para aislar el efecto del orden de entrada frente a su base, no para superar el estado del arte en Charades-STA.

## Limitaciones y advertencias

- Sensibilidad extrema al orden de entrada: invertir vídeo y consulta reduce el R@0.5 de 69,2 a 43,2; cualquier integración en producción debe fijar y documentar el orden.
- Modelo de investigación: entrenado sobre 2.500 consultas de un único dataset (Charades-STA), por lo que la generalización a otros dominios de vídeo no está verificada.
- Riesgo de alucinación en los intervalos temporales: el formato de respuesta es fijo y el modelo puede producir tiempos plausibles pero incorrectos, especialmente con vídeos largos o eventos ambiguos.
- Longitud de finalización limitada a 64 tokens durante el entrenamiento, suficiente para el formato de dos marcas de tiempo pero no para respuestas largas o explicaciones.
- Idiomas soportados no documentados; el prompt de referencia y la evaluación están en inglés.
- Sin cuantizaciones publicadas, lo que limita el despliegue en hardware de menos de 16 GB.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-VL-7B-Instruct tiene su propia licencia que conviene revisar antes de redistribuir.
- Pila de inferencia muy específica (Transformers 5.13.0, PyTorch 2.12.1, vLLM 0.11.0): versiones distintas pueden alterar las puntuaciones.
- Sin datos de sesgos, evaluación de seguridad ni robustez frente a entradas adversarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/whose-gain-qwen7b-grpo-vf-s1
- Artículo (arXiv): https://arxiv.org/abs/2612.34834
- Repositorio de protocolos: https://github.com/jinzijie-bupt/Whose-Gain-Is-It
- Dataset: https://huggingface.co/datasets/jinzijie-bupt/Whose-Gain-Is-It
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
