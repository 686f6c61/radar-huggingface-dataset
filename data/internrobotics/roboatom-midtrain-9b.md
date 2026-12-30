# InternRobotics/RoboAtom-Midtrain-9B

## Resumen

RoboAtom-Midtrain-9B es un modelo multimodal de tipo image-text-to-text de 9,41 mil millones de parámetros desarrollado por InternRobotics, derivado de Qwen/Qwen3.5-9B y obtenido mediante un ajuste de dominio robótico en fase de midtraining. Se trata de un checkpoint intermedio del proyecto RoboAtom, publicado antes de las fases de SFT específica por tarea y de GRPO, tal y como indica su model card.

El modelo resuelve una tarea concreta: inyectar conocimiento y adherencia al formato del dominio robótico en un modelo base generalista de Qwen3.5, de modo que posteriormente pueda recibir entrenamiento supervisado por tarea o aprendizaje por refuerzo con GRPO. Su relevancia ahora es doble: por un lado, InternRobotics publica el checkpoint intermedio para que la comunidad pueda inspeccionar y reutilizar la fase de midtraining sobre datos de robot; por otro, el modelo usa la arquitectura qwen3_5 de la familia Qwen3.5, con procesador multimodal y cuantizado en bfloat16 en el repositorio de 18,8 GB.

No obstante, conviene tener expectativas ajustadas: no es un modelo listo para uso conversacional general ni para control robótico directo, sino un artefacto de investigación cuyo valor está en servir de punto de partida para etapas posteriores de entrenamiento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal qwen3_5 (familia Qwen3.5), clase Qwen3_5ForConditionalGeneration |
| Parametros totales | 9.409.813.744 (~9,41 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la información proporcionada; los pesos publicados están en bfloat16 (dtype=torch.bfloat16 en el ejemplo de uso) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 18,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal del pipeline image-text-to-text, y se carga con la clase Qwen3_5ForConditionalGeneration junto con AutoProcessor, lo que confirma la entrada conjunta de texto e imagen. InternRobotics lo somete a una fase de midtraining en dominio robótico antes de cualquier SFT específica por tarea y de GRPO. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, la existencia de fases de RLHF o DPO, ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

La referencia técnica del trabajo es el paper "RoboAtom: Large-scale Atomic-Action Supervision for Robot Learning" (Wei et al., 2026, arXiv:2610.40207), que propone supervisión atómica de acciones a gran escala para el aprendizaje robótico. El checkpoint publicado se corresponde con el estado previo a las etapas de ajuste fino supervisado y de optimización con GRPO descritas en ese pipeline. No hay más detalles de entrenamiento disponibles en la información proporcionada.

## Capacidades

- Generación de texto y de respuestas multimodal image-text-to-text (la model card se etiqueta como pipeline image-text-to-text).
- Capacidad de razonamiento y generación en modo conversacional, heredada de la familia Qwen3.5 (tag "conversational").
- Adaptación al dominio robótico como resultado del midtraining previo; se espera mejor adherencia a formatos y vocabulario del dominio, aunque la model card no cuantifica esta mejora.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas soportados no están listados.
- Capacidades especiales (modo de pensamiento, audio, visión dedicada): no disponible; solo se confirma la entrada de imagen y texto.

## Casos de uso

- Punto de partida para SFT robótica: usar RoboAtom-Midtrain-9B como base inicial antes de aplicar ajuste fino supervisado por tarea, al ser precisamente el checkpoint intermedio que el proyecto publica antes de esa fase.
- Investigación en supervisión de acciones: entrenar o evaluar técnicas de "atomic-action supervision" sobre el modelo, enmarcándolo en el trabajo RoboAtom (arXiv:2610.40207) y comprobando cómo el midtraining robótico influye en el resultado final.
- Entrenamiento con GRPO: arrancar pipelines de refuerzo (GRPO) sobre este checkpoint en lugar de sobre el Qwen3.5-9B genérico, aprovechando la adaptación de dominio ya introducida.
- Replicación de resultados y ablaciones: comparar el rendimiento de este midtraining frente al modelo base Qwen/Qwen3.5-9B en tareas de robótica para medir el beneficio de la fase de dominancia.
- Investigación sobre formato multimodal: evaluar cómo la exposición a datos de robot afecta la comprensión de imágenes y lenguaje en un modo image-text-to-text.
- Base para modelos derivados: emplear el modelo como semilla en proyectos propios de la comunidad que necesiten partir de una base con conocimiento robotico y licencia Apache-2.0.
- Experimentación en despliegue con vLLM/llama.cpp: probar qué tan viable es servir un modelo multimodal de 9,4 B en infraestructura estándar, aunque el modelo no está optimizado para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bfloat16 ocupan alrededor de 18,8 GB (coherente con 9,41 B parámetros a 16 bits). Con cuantización a 8 bits se podría bajar a unos 10 GB y con 4 bits a unos 6 GB, pero no se han publicado cuantizaciones oficiales; los valores son estimaciones técnicas y no datos oficiales.
- GPU recomendadas: no disponible; la model card no especifica hardware de referencia.
- Encaje en GPUs de consumo: no disponible de forma oficial, pero por tamaño (~18,8 GB en bf16) un modelo de estas dimensiones no cabe cómodamente en una GPU de 16 GB; sería necesario cuantizar o usar GPUs con 24 GB o más (por ejemplo, RTX 4090 o RTX 3090) para bfloat16 completo, siempre como inferencia estimada.
- Opciones de despliegue: el ejemplo de la model card usa transformers (AutoProcessor + Qwen3_5ForConditionalGeneration con device_map="auto"). No se menciona vLLM, llama.cpp, Ollama ni TGI, y no se han publicado pesos GGUF. La tag "endpoints_compatible" del Hub indica compatibilidad con los Inference Endpoints de Hugging Face.
- Latencia y rendimiento: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RoboAtom-Midtrain-9B | 9,41 B | no disponible | Apache-2.0 | Hugging Face (76 descargas) |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible | no disponible | Hugging Face |
| Otros modelos robóticos midtraining de ~9 B | no disponible | no disponible | no disponible | no disponible |

La comparación directa más honesta es con el modelo base Qwen/Qwen3.5-9B del que deriva: misma arquitectura y tamaño, con la diferencia de la fase de midtraining de dominio robótico y la licencia Apache-2.0 declarada. No se han encontrado en la información proporcionada otros modelos de robótica de tamaño comparable para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Es un checkpoint de midtraining: el propio README lo describe como anterior a la SFT por tarea y al GRPO, por lo que no debe considerarse un modelo final ni listo para control robotico en producción.
- Riesgo de alucinación y de salidas incorrectas en dominios fuera de lo robótico, no mitigado en esta fase.
- Idiomas soportados no documentados; no se puede garantizar un comportamiento multilingüe adecuado.
- Longitud de contexto no documentada; no se recomienda asumir ventanas largas sin verificarlo con el tokenizer y la configuración del modelo.
- Uso comercial: la licencia Apache-2.0 permite uso comercial, pero el autor pide citar el paper RoboAtom (arXiv:2610.40207) si se usa el modelo.
- No se han publicado cuantizaciones, benchmarks ni estudios de sesgo; cualquier decisión de producción debe ir precedida de evaluaciones propias.
- Las 76 descargas y 1 like indican un modelo muy reciente y de bajo uso, con poca comunidad que haya validado su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InternRobotics/RoboAtom-Midtrain-9B
- Página del proyecto: https://internrobotics.github.io/RoboAtom/
- Repositorio GitHub: https://github.com/InternRobotics/RoboAtom
- Paper (arXiv:2610.40207): https://arxiv.org/abs/2610.40207
- Dataset: https://huggingface.co/datasets/InternRobotics/RoboAtom
- Colección de modelos: https://huggingface.co/InternRobotics/RoboAtom
