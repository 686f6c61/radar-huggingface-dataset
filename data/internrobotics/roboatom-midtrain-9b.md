# InternRobotics/RoboAtom-Midtrain-9B

## Resumen

RoboAtom-Midtrain-9B es un modelo multimodal de tipo image-text-to-text de 9.409.813.744 parámetros, desarrollado por InternRobotics como parte del proyecto RoboAtom. Se trata de un checkpoint intermedio ("midtrain") obtenido a partir de Qwen/Qwen3.5-9B mediante entrenamiento continuado sobre datos del dominio de robótica, antes de las fases de SFT específica de tarea y GRPO (refuerzo con preferencias) que dan lugar a los modelos finales del proyecto.

Su relevancia radica en que expone públicamente la fase intermedia del pipeline de entrenamiento: un modelo base con capacidades heredadas de Qwen3.5-9B (comprensión de imagen y texto, conversación) pero expuesto a datos de robótica, lo que lo convierte en un punto de partida útil para quien quiera reproducir o adaptar el post-entrenamiento robótico con su propio conjunto de tareas. El modelo se distribuye bajo licencia Apache-2.0 con pesos en safetensors y es compatible con la librería transformers y con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration, base Qwen/Qwen3.5-9B); detalles internos no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors en bf16 es compatible con cuantizacion posterior (GPTQ, AWQ, GGUF) mediante herramientas externas |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 18.8 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-9B, un modelo multimodal de 9.400 millones de parámetros que procesa entradas de imagen y texto y genera texto, tal como indica la clase de transformers empleada en la model card (Qwen3_5ForConditionalGeneration) y el pipeline image-text-to-text. La arquitectura concreta (número de capas, cabezas de atención, mecanismo de visión, etc.) no está detallada en la información disponible.

El entrenamiento corresponde a una fase de "midtrain" en el dominio de robótica dentro del proyecto RoboAtom, cuyo artículo se titula "RoboAtom: Large-scale Atomic-Action Supervision for Robot Learning". Es decir, el modelo ha recibido entrenamiento continuado sobre datos de robótica y supervisión de acciones atómicas a gran escala, pero todavía no ha pasado por la SFT específica de tarea ni por la optimización con GRPO. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO previas.

## Capacidades

- Generación de texto y conversación multimodal (image-text-to-text) heredada de Qwen3.5-9B.
- Comprensión de imágenes y texto combinados, con pipeline image-text-to-text.
- Razonamiento y respuesta conversacional en el dominio general, según las capacidades de la base Qwen3.5-9B.
- Exposición a datos de robótica y supervisión de acciones atómicas como resultado de la fase de midtraining.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, audio, visión avanzada): no disponible; la model card no menciona etiquetas think ni otras capacidades específicas.

## Casos de uso

- Punto de partida para post-entrenamiento robótico: el checkpoint intermedio permite aplicar SFT específica de tarea y GRPO sobre datos propios de robótica, reproduciendo el pipeline de RoboAtom sin partir del modelo base generalista.
- Investigación en aprendizaje por imitación y supervisión de acciones: al estar entrenado con supervisión de acciones atómicas a gran escala, sirve como base para experimentos de predicción de acciones o planificación de manipulación.
- Evaluación de la contribución del midtraining: comparar este checkpoint con Qwen/Qwen3.5-9B permite aislar el efecto de los datos de robótica antes del post-entrenamiento.
- Asistentes multimodales en entornos industriales: el modelo puede procesar imágenes de escenas y texto para generar descripciones o instrucciones, aprovechando la ventana multimodal de la base.
- Generación de código y scripts de control: hereda las capacidades de generación de código de Qwen3.5-9B, útil para escribir scripts de control de robots o pipelines de datos.
- Prototipado de agentes robóticos conversacionales: integrable en transformers con AutoProcessor y Qwen3_5ForConditionalGeneration para construir demos de interacción imagen-texto-acción.
- Fine-tuning ligero (LoRA/QLoRA) para dominios verticales: al ser Apache-2.0 y de 9B parámetros, es viable adaptarlo con recursos moderados a tareas específicas de robótica o visión industrial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18-20 GB para los pesos (9.4B parámetros × 2 bytes) más overhead de activaciones y KV cache; en la práctica se recomienda una GPU de 24 GB o superior.
- Cuantización a 8 bits: alrededor de 10-12 GB de VRAM, viable en GPUs consumer de 16 GB.
- Cuantización a 4 bits (GPTQ/AWQ/GGUF): alrededor de 6-8 GB, viable en RTX 4070/4080/4090 y GPUs de 8-12 GB con margen limitado.
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) para inferencia en bf16 o cuantizada; RTX 3090/4080 para cuantización 4-8 bits.
- Opciones de despliegue: transformers (según la model card), vLLM y TGI para servido de alto rendimiento, llama.cpp/Ollama para cuantización GGUF (no confirmado en la model card), y endpoints compatibles (el modelo está marcado como endpoints_compatible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| RoboAtom-Midtrain-9B | 9.409.813.744 | No disponible | Imagen-texto | Apache-2.0 | Midtraining robótico sobre Qwen3.5-9B |
| Qwen/Qwen3.5-9B | ~9.4B (base) | No disponible | Imagen-texto | No disponible en la información | Modelo base generalista del que deriva |
| Modelos finales RoboAtom (SFT + GRPO) | No disponible | No disponible | Imagen-texto | Apache-2.0 (según proyecto) | Checkpoints post-entrenados del mismo proyecto |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (midtrain): no ha recibido SFT específica de tarea ni GRPO, por lo que su rendimiento en tareas robóticas concretas será inferior al de los modelos finales del proyecto.
- Sesgos conocidos: no disponibles; al heredar de Qwen3.5-9B, es previsible que arrastre los sesgos del modelo base, pero no se documentan.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo generativo de 9B, es esperable en tareas de razonamiento abierto.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados en la model card.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; se solicita citar el artículo de RoboAtom.
- Caveat para producción: el modelo tiene muy pocas descargas (57) y un solo like en el Hub, lo que sugiere validación comunitaria limitada; conviene evaluarlo internamente antes de desplegarlo.
- No se documentan capacidades de tool calling, agentes ni modo thinking; no asumirlas en producción sin verificación.

## Enlaces

- Hugging Face: https://huggingface.co/InternRobotics/RoboAtom-Midtrain-9B
- Página del proyecto: https://internrobotics.github.io/RoboAtom/
- Repositorio GitHub: https://github.com/InternRobotics/RoboAtom
- Artículo (arXiv): https://arxiv.org/abs/2610.40207
- Dataset RoboAtom: https://huggingface.co/datasets/InternRobotics/RoboAtom
- Colección de modelos RoboAtom: https://huggingface.co/InternRobotics/RoboAtom
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
