# Haodong082399/Fast-RUA-9B-SFT

## Resumen

Fast-RUA-9B-SFT es un checkpoint de Qwen3.5-9B afinado mediante supervisión (SFT) con co-entrenamiento VQA en proporción 50:50, desarrollado por Haodong082399 en el marco del proyecto Fast-RUA: Post-Training a Real-Time Robot-Use Agent. Se trata de un modelo multimodal de tipo image-text-to-text orientado a robótica y embodied AI, cuyo propósito es actuar como agente capaz de interpretar observaciones visuales del entorno y emitir acciones o llamadas a herramientas en tiempo real.

El modelo parte de la base Qwen/Qwen3.5-9B, con 9.409.813.744 parámetros reales según los pesos en safetensors, y mantiene la licencia Apache 2.0 del modelo original. Su entrenamiento combina datos de interacción robótica con datos de preguntas y respuestas visuales, lo que busca preservar las capacidades perceptivas generales mientras se especializa en el uso de herramientas robóticas.

Es relevante porque aborda la latencia en agentes robóticos: el proyecto enfatiza el post-entrenamiento para un agente de uso de robots en tiempo real, y el checkpoint se sirve con vLLM en modo tool-calling no-thinking, lo que sugiere un diseño orientado a despliegue con baja latencia en lugar de razonamiento extendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no detalla cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B, un transformer multimodal capaz de procesar entradas de imagen y texto y generar texto (pipeline image-text-to-text). Sobre esa base se aplica un ajuste supervisado (SFT) combinado con co-entrenamiento en tareas de VQA en una proporción 50:50, según indica la model card. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación destacable del proyecto es el enfoque de post-entrenamiento para un agente de uso de robots en tiempo real (Fast-RUA), con un modo de operación de tool-calling sin razonamiento extendido (non-thinking), pensado para reducir la latencia en bucles de control robótico. El checkpoint se sirve con vLLM con tensor parallelism igual a 1 (TP=1), lo que indica que está diseñado para ejecutarse en una sola GPU.

## Capacidades

- Generación de texto y respuestas conversacionales multi-turno.
- Comprensión de imágenes y texto combinados (image-text-to-text), incluyendo tareas de VQA.
- Uso de herramientas (tool calling / function calling) en modo no-thinking.
- Actuación como agente de uso de robots (robot-use agent) para robótica y embodied AI.
- Razonamiento multi-paso orientado a la ejecución de acciones en entornos visuales.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Control de robots manipuladores en tiempo real: el modelo interpreta la imagen de la escena y emite llamadas a herramientas que corresponden a acciones del robot, aprovechando el modo tool-calling no-thinking para minimizar la latencia en el bucle de control.
- Agente de navegación asistida: dado un flujo de imágenes de una cámara y una instrucción en lenguaje natural, el modelo genera pasos de acción secuenciales para desplazarse en un entorno físico.
- Automatización de tareas de pick-and-place: el modelo identifica objetos en la imagen y selecciona la herramienta de agarre o movimiento adecuada, integrándose en un pipeline de robótica industrial.
- Asistencia a operadores remotos: el modelo analiza capturas del entorno y sugiere la siguiente acción al operador, sirviendo como capa de apoyo a la decisión en teleoperación.
- Investigación en embodied AI: como checkpoint de referencia para experimentos de post-entrenamiento de agentes robóticos, permitiendo comparar SFT con co-entrenamiento VQA frente a otras estrategias.
- Evaluación de VQA en contextos industriales: gracias al co-entrenamiento 50:50 en VQA, puede usarse para responder preguntas sobre imágenes de escenas reales en tareas de inspección o documentación.
- Prototipado de agentes multimodales con vLLM: al servirse con una sola GPU (TP=1), es adecuado para entornos de desarrollo y pruebas de integración de agentes con tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 9.409.813.744 parámetros y pesos en safetensors (repo de 18,8 GB), la inferencia en precisión de 16 bits requiere aproximadamente 19 GB de VRAM solo para los pesos, más memoria para el contexto y el procesador de visión.
- GPU recomendadas: no disponible en la información proporcionada; el autor indica servir con vLLM en una sola GPU (TP=1), lo que apunta a GPU de clase profesional con al menos 24-40 GB (A100, L40S, H100) para precisión completa.
- ¿Cabe en GPU de consumo? No disponible de forma confirmada; en cuantización de 8 bits o 4 bits podría ajustarse a GPUs de consumo con 24 GB, pero el autor no publica cuantizaciones.
- Opciones de despliegue: vLLM mediante el script serving/serve_vllm.sh del repositorio; otros backends (llama.cpp, Ollama, TGI) no están documentados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fast-RUA-9B-SFT | 9.409.813.744 | no disponible | Agente robótico multimodal (SFT + VQA) | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | 9B (aprox.) | no disponible | Modelo multimodal general | Apache 2.0 (según base) | Hugging Face |
| Alternativas robóticas multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables documentados en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al derivar de Qwen3.5-9B, puede heredar los sesgos del modelo base, no documentados en esta ficha.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas de control robótico, una acción alucinada puede tener consecuencias físicas, por lo que se recomienda validación externa.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B.
- El modelo está diseñado para operar en modo non-thinking con tool calling; forzar razonamiento extendido puede degradar la latencia y el comportamiento esperado.
- No se publican cuantizaciones oficiales ni resultados de evaluación reproducibles; el checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El despliegue documentado se limita a vLLM con TP=1; no hay garantías de compatibilidad con otros backends.

## Enlaces

- Hugging Face: https://huggingface.co/Haodong082399/Fast-RUA-9B-SFT
- Paper: https://arxiv.org/abs/2612.06021
- Project page: https://roboterax.github.io/Fast-RUA/
- Código: https://github.com/roboterax/Fast-RUA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
