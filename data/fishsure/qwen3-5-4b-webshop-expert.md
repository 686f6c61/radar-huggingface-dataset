# fishsure/Qwen3.5-4B-webshop-expert

## Resumen

Qwen3.5-4B-webshop-expert es un fine-tuning de investigación del modelo base Qwen/Qwen3.5-4B, publicado por el usuario fishsure. El modelo se ha entrenado mediante aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) sobre el entorno WebShop, una tarea de compra online simulada que requiere navegar, seleccionar productos y completar pedidos. El checkpoint seleccionado corresponde al paso 75 de entrenamiento.

El repositorio contiene únicamente los pesos exportados y el tokenizador para inferencia y fusión de modelos; no incluye estado del optimizador ni datos de entrenamiento. Con 4.539.265.536 parámetros y un tamaño de repositorio de 9,1 GB, se trata de un modelo de 4B parámetros con licencia Apache 2.0, lo que permite uso comercial y experimental sin restricciones adicionales.

Su relevancia radica en ser un ejemplo de especialización por RL en tareas de agentes web, útil para investigadores que estudian cómo el fine-tuning con refuerzo mejora el razonamiento multi-paso y la interacción con entornos estructurados. No obstante, el modelo tiene 0 descargas y 0 likes en el Hub, por lo que no hay evidencia pública de validación externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; detalles específicos no disponibles) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No aplica (no es MoE según los metadatos disponibles) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones derivadas como GGUF no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4B parámetros. Sobre esa base se ha aplicado un proceso de aprendizaje por refuerzo con GRPO sobre el entorno WebShop, una tarea de agente web en la que el modelo debe interpretar instrucciones de compra, navegar por un catálogo y ejecutar acciones para completar pedidos. El checkpoint seleccionado es el paso 75 ("WebShop GRPO Step 75").

La model card también menciona la etiqueta "model-merging", lo que sugiere que el proceso pudo incluir fusión de modelos o que el repositorio está pensado para facilitar dicha fusión. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO adicional ni innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se indica si el modelo conserva el modo de razonamiento extendido del Qwen3.5 base.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados del modelo base Qwen3.5-4B.
- Especialización en tareas de agente web: interpretación de instrucciones de compra, navegación por catálogos y ejecución de acciones en el entorno WebShop.
- Capacidad de seguir instrucciones y completar objetivos secuenciales entrenados mediante refuerzo.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada (el modelo base Qwen3.5 suele soportarlo, pero no se confirma en esta ficha).
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible explícitamente en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes web: el modelo sirve como sujeto de estudio para evaluar cómo GRPO mejora la navegación y la toma de decisiones en entornos simulados como WebShop, permitiendo comparar checkpoints y analizar curvas de aprendizaje.
- Prototipado de asistentes de compra: se puede integrar en un entorno de pruebas para simular conversaciones de compra donde el modelo interpreta la petición del usuario y selecciona productos del catálogo.
- Evaluación de técnicas de RL para LLM: el checkpoint del paso 75 permite reproducir experimentos de GRPO y comparar con el modelo base sin refuerzo.
- Fusión de modelos (model merging): al incluir pesos y tokenizador exportados, el repositorio está pensado para combinar este experto con otros checkpoints y estudiar el efecto de la fusión en tareas de agente.
- Benchmarking de razonamiento secuencial: útil para medir la capacidad de un modelo de 4B en tareas que requieren varios pasos dependientes antes de dar una respuesta final.
- Base para fine-tuning posterior en dominios de comercio electrónico: al estar bajo Apache 2.0 y en safetensors, se puede continuar el entrenamiento con datos propios de catálogos o flujos de compra.
- Docencia y experimentación académica: ejemplo reproducible de RL aplicado a agentes, adecuado para cursos o talleres sobre entrenamiento con refuerzo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 9-10 GB para 4,54B parámetros, más overhead de activaciones y contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 5-6 GB.
- VRAM estimada en cuantización de 4 bits: alrededor de 3-4 GB.
- GPU recomendadas para fp16: NVIDIA A100 40GB, H100, L40S o RTX 4090 (24 GB) para inferencia cómoda.
- GPU de consumo: cabe en RTX 4090, RTX 3090 y, con cuantización 4 bits, en GPUs de 8-12 GB como RTX 4070 o RTX 3060 12GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF, no publicada), Ollama (previa conversión) y transformers con safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-webshop-expert | 4,54B | No disponible | Apache 2.0 | Hugging Face (0 descargas) | Fine-tuning GRPO sobre WebShop |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible | Apache 2.0 | Hugging Face | Modelo base sin especialización en agentes web |
| Otros expertos WebShop de 4B | No disponible | No disponible | No disponible | No disponible | No se han identificado alternativas comparables en la información proporcionada |

La comparación directa con el modelo base es la referencia más fiable: el experto añade entrenamiento por refuerzo en WebShop, pero no se dispone de métricas que cuantifiquen la mejora. No hay datos suficientes para comparar con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de Qwen3.5-4B, hereda los sesgos del modelo base, que no se detallan en la información proporcionada.
- Riesgo de alucinación: presente como en cualquier LLM; el fine-tuning en un entorno simulado puede no generalizar a catálogos o flujos reales.
- Limitaciones de contexto o idioma: no se especifican la longitud de contexto ni los idiomas soportados; no se garantiza un buen rendimiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se publica como "research expert" y no hay validación externa de su calidad en producción.
- Caveats para producción: 0 descargas y 0 likes en el Hub; no hay benchmarks publicados; el checkpoint del paso 75 puede no ser el óptimo; no se incluyen datos de entrenamiento ni estado del optimizador, lo que dificulta la reproducibilidad completa.
- No se confirma soporte de tool calling, modo de razonamiento extendido ni cuantizaciones listas para usar (GGUF, AWQ, GPTQ).
- El tamaño del repositorio (9,1 GB) es coherente con pesos en fp16/bf16, pero no se detalla la precisión exacta de almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/fishsure/Qwen3.5-4B-webshop-expert
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
