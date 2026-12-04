# anugrah55/spatialgym-qwen3.5-4b-grpo-v5b

## Resumen

spatialgym-qwen3.5-4b-grpo-v5b es un ajuste fino del modelo Qwen/Qwen3.5-4B publicado por el usuario anugrah55 en Hugging Face. El modelo se ha entrenado mediante GRPO (Group Relative Policy Optimization), la técnica de aprendizaje por refuerzo introducida en DeepSeekMath, utilizando la librería TRL de Hugging Face. El nombre sugiere un entrenamiento orientado a tareas de razonamiento espacial dentro de un entorno denominado SpatialGym, aunque la model card no documenta el dataset ni la tarea concreta.

Se trata de un modelo de aproximadamente 4.000 millones de parámetros con pesos en formato safetensors (1,5 GB en el repositorio, lo que apunta a pesos en bf16 o fp16). La relevancia de esta ficha es limitada: el modelo no tiene descargas ni interacciones, no publica resultados de evaluación y su licencia es "all rights reserved", lo que restringe severamente su uso. Se documenta aquí como referencia técnica de un ajuste GRPO sobre una base Qwen3.5.

La información disponible es escasa: no se especifican idiomas, arquitectura detallada, contexto ni composición del dataset de entrenamiento. Todo dato no presente en la model card se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-4B); detalles no disponibles |
| Parametros totales | ~4.000 millones (según el nombre del modelo base; no confirmado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF) |
| Idiomas soportados | no disponible |
| Licencia | all-rights-reserved (modelo base Qwen3.5-4B: Apache-2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de la familia Qwen, y se ha ajustado con GRPO mediante TRL 1.19.0. GRPO es un algoritmo de optimización de política que estima la ventaja relativa de un grupo de respuestas muestreadas para la misma pregunta, eliminando la necesidad de un modelo crítico separado (value model) típico de PPO. Es la técnica empleada en DeepSeekMath para reforzar el razonamiento matemático.

La model card no documenta el número de tokens de entrenamiento, la composición del dataset, la presencia de RLHF/DPO previo ni hiperparámetros del entrenamiento GRPO (tamaño de grupo, función de recompensa, KL penalty). El nombre del repositorio ("spatialgym") sugiere un entorno de recompensa orientado a razonamiento espacial, pero no se aporta ninguna evidencia al respecto. Las versiones de framework declaradas son TRL 1.19.0, Transformers 5.22.2, PyTorch 2.14.0, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Generación de texto conversacional multi-turno (el ejemplo de la model card usa el pipeline de text-generation con formato de chat).
- Razonamiento reforzado mediante GRPO: se espera mejora en tareas con recompensa verificable, aunque no se documenta cuáles.
- Posible razonamiento espacial (inferido del nombre "spatialgym"), sin confirmación documental.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación sobre GRPO: el modelo sirve como referencia para estudiar cómo afecta el ajuste GRPO a un modelo base Qwen3.5-4B, comparando respuestas antes y después del ajuste en tareas de razonamiento.
- Prototipado de razonamiento espacial: si el entrenamiento SpatialGym es efectivo, podría emplearse en tareas de navegación, descripción de escenas o razonamiento geométrico, siempre que se valide empíricamente.
- Generación de texto conversacional en entornos controlados: el pipeline de transformers permite desplegarlo para experimentos de chat con contexto corto.
- Evaluación comparativa de ajustes: útil como baseline en estudios que comparen distintas variantes GRPO sobre la misma base.
- Fine-tuning posterior: al estar en safetensors y ser compatible con Transformers, puede servir como punto de partida para nuevos ajustes (si la licencia lo permite).
- Docencia y demostraciones: para ilustrar el flujo de entrenamiento con TRL y GRPO en un modelo de 4B parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 8-9 GB para los pesos, más overhead de activaciones y KV cache (estimación típica para un modelo de 4B; no confirmada por el autor).
- VRAM estimada en cuantización 4-bit (si se genera con herramientas externas): aproximadamente 2,5-3,5 GB.
- GPU recomendadas: una RTX 4090 (24 GB) o A100/H100 para bf16 sin cuantizar; una RTX 3060 de 12 GB o superior podría bastar en cuantización.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090/4090 en bf16 y en GPUs de 8-12 GB en cuantización 4-bit.
- Opciones de despliegue: transformers (pipeline nativo), vLLM y TGI (compatibles con safetensors), llama.cpp/Ollama solo si se genera un GGUF (no publicado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| spatialgym-qwen3.5-4b-grpo-v5b | ~4B | no disponible | all-rights-reserved | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Apache-2.0 | Hugging Face |
| DeepSeekMath-7B (referencia GRPO) | 7B | no disponible | licencia propia | Hugging Face |
| Modelos Qwen2.5-3B/7B (generación previa) | 3B/7B | 32K (típico) | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo para el modelo ajustado; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia "all rights reserved": no se permite copiar, reutilizar, redistribuir ni entrenar con estos pesos sin permiso escrito del autor. Esto invalida prácticamente cualquier uso comercial o de producción.
- Sin datos de evaluación: no hay benchmarks, por lo que no se puede afirmar que el ajuste GRPO mejore al modelo base.
- Dataset de entrenamiento no documentado: se desconoce la composición, el sesgo y la cobertura idiomática.
- Riesgo de alucinación: inherente a los modelos de lenguaje de 4B; sin evaluación específica no se puede cuantificar.
- Contexto e idiomas no especificados: no se puede garantizar comportamiento correcto en castellano ni en contextos largos.
- Modelo con 0 descargas y 0 likes: sin validación por parte de la comunidad.
- El nombre "spatialgym" sugiere una tarea concreta, pero no hay evidencia de que el modelo la domine.
- El modelo base Qwen3.5-4B es Apache-2.0, pero la licencia del ajuste es más restrictiva y prevalece sobre los pesos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anugrah55/spatialgym-qwen3.5-4b-grpo-v5b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper GRPO (DeepSeekMath): https://huggingface.co/papers/2402.03300
- Repositorio TRL: https://github.com/huggingface/trl
- Licencia del modelo: https://github.com/anugrah55/spatialgym/blob/main/LICENSE
