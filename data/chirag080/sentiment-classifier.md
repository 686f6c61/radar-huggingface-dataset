# Chirag080/sentiment-classifier

## Resumen

Chirag080/sentiment-classifier es un ajuste fino (fine-tuning) del modelo Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario Chirag080 en Hugging Face. A pesar de su nombre, que sugiere una tarea de clasificación de sentimiento, la model card no documenta ni la tarea concreta, ni el dataset de entrenamiento, ni las métricas obtenidas; el único ejemplo de uso que incluye es una generación de texto libre con `pipeline("text-generation")`. Se trata, por tanto, de un modelo derivado de un LLM generativo de propósito general, no de un clasificador con cabeza de clasificación.

El modelo base, Qwen2.5-1.5B-Instruct, es un transformer decoder-only de 1.500 millones de parámetros desarrollado por Alibaba Qwen, con una ventana de contexto nativa de 32.768 tokens (ampliable a 131.072 mediante YaRN) y entrenamiento instructivo con datos multilingües. El ajuste se ha realizado con TRL (SFT) sobre la versión 1.18.0, con Transformers 5.22.1 y PyTorch 2.14.1.

La relevancia de esta ficha es limitada desde el punto de vista técnico: el repositorio no contiene pesos publicados (tamaño de 0.0 GB), no tiene descargas ni likes, y la información sobre licencia, idiomas y pipeline es "no disponible". Se documenta aquí como ejemplo de ajuste fino ligero sobre Qwen2.5 y para dejar constancia de las carencias de información del artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos en el modelo base; no confirmado en el ajuste |
| Tipos de cuantizacion | no disponible (no se publican pesos) |
| Idiomas soportados | no disponible (el base es multilingue, pero el ajuste no lo declara) |
| Licencia | no disponible (la model card indica "licence: license", sin especificar) |
| Formato de pesos | safetensors (tag del repositorio) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del Qwen2.5-1.5B-Instruct mediante TRL. La arquitectura subyacente es la de Qwen2.5: un transformer decoder-only con atención de causal estándar, capas de normalización RMSNorm, activación SwiGLU y embeddings de tokens compartidos con la cabeza de salida. El modelo base incorpora RoPE (Rotary Position Embeddings) y soporte de decodificación especulativa mediante el método de Qwen, aunque no hay evidencia de que el ajuste conserve o exponga esas capacidades de forma verificable.

No se documenta el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO adicional, ni hiperparámetros de SFT (learning rate, epochs, batch size, LoRA vs full fine-tuning). La model card solo declara el framework y las versiones: TRL 1.18.0, Transformers 5.22.1, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3. No se especifica si el ajuste fue completo o mediante adaptadores.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones, presumiblemente conservados del base, aunque no verificados tras el ajuste.
- Generación de código y matemáticas a nivel de un modelo de 1.5B, sin datos específicos publicados.
- Soporte de tool calling / function calling: no confirmado en el ajuste; el base lo soporta, pero la model card no lo menciona.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no documentadas en el ajuste; el base soporta varios idiomas.
- Modo thinking, visión o audio: no disponible.
- Clasificación de sentimiento: el nombre del modelo lo sugiere, pero no se documenta ninguna cabeza de clasificación ni formato de salida etiquetado.

## Casos de uso

- Prototipado de generación de texto instructivo: usar el modelo como base para experimentar con SFT sobre Qwen2.5-1.5B en entornos con poca VRAM, aprovechando su tamaño reducido (1.5B) para iterar rápido.
- Experimentación académica con TRL: serviría como ejemplo de pipeline SFT reproducible con las versiones declaradas (TRL 1.18.0, Transformers 5.22.1), útil para comparar configuraciones de entrenamiento.
- Generación de respuestas conversacionales en aplicaciones de bajo coste: el tamaño de 1.5B permite desplegarlo en GPUs consumer, aunque sin garantías de calidad por falta de evaluación.
- Base para ajustes posteriores: al derivar de Qwen2.5-1.5B-Instruct, puede servir como punto de partida para tareas específicas (clasificación, extracción de entidades) mediante nuevas cabezas o SFT adicional.
- Evaluación de robustez de fine-tunings: útil para estudiar cómo un SFT no documentado afecta a las capacidades del modelo base (regresión de conocimiento, alucinación, etc.).
- Docencia y demostraciones: ejemplo de model card incompleta para enseñar buenas prácticas de documentación en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación, ni comparación con el modelo base, ni resultados en tareas de clasificación de sentimiento (accuracy, F1) pese al nombre del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 1.5B en fp16 se estiman en torno a 3 GB de pesos, y en cuantización de 4 bits alrededor de 1 GB, pero no hay pesos publicados para verificar.
- GPU recomendadas: no documentadas. Por tamaño, cabría en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU consumer: sí, por el tamaño del base (1.5B), aunque la ausencia de pesos impide confirmarlo.
- Opciones de despliegue: transformers (según la model card), y potencialmente vLLM, llama.cpp u Ollama si se generan pesos GGUF, no disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Chirag080/sentiment-classifier | 1.5B (base) | no confirmado (base: 32.768) | no disponible | Repositorio sin pesos (0.0 GB) |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32.768 (131.072 con YaRN) | Apache 2.0 | Pesos publicados, ampliamente usado |
| meta-llama/Llama-3.2-1B-Instruct | 1.2B | 131.072 | Llama 3.2 Community License | Pesos publicados |
| google/gemma-2-2b-it | 2.6B | 8.192 | Gemma Terms of Use | Pesos publicados |

La comparación directa con el modelo base es la más relevante: el ajuste no documenta mejoras medibles y carece de pesos publicados, por lo que en la práctica el Qwen2.5-1.5B-Instruct original es la opción preferible para cualquier uso en producción.

## Limitaciones y advertencias

- Ausencia de pesos: el repositorio tiene un tamaño de 0.0 GB, por lo que no es posible descargar ni ejecutar el modelo tal como está publicado.
- Model card incompleta: no se especifican dataset, hiperparámetros, métricas ni tarea concreta.
- Nombre engañoso: se llama "sentiment-classifier" pero el ejemplo de uso es generación de texto libre, sin cabeza de clasificación documentada.
- Licencia ambigua: la model card indica "licence: license" sin especificar términos; no se puede garantizar uso comercial.
- Idiomas no declarados: no hay confirmación de qué idiomas conserva el ajuste.
- Riesgo de alucinación: inherente a los LLM de 1.5B; sin evaluación, no se puede acotar.
- Sesgos: no documentados; el base Qwen2.5 presenta sesgos conocidos de los corpus web, pero el ajuste no los evalúa.
- Sin soporte comunitario: 0 descargas y 0 likes, sin issues ni discusión asociada.
- Fecha de creación futura (2026-11-12): metadato anómalo que sugiere error de publicación o cuenta de pruebas.

## Enlaces

- Hugging Face: https://huggingface.co/Chirag080/sentiment-classifier
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio TRL: https://github.com/huggingface/trl
- Documentación de Qwen2.5: no disponible en la información proporcionada
- Paper de Qwen2.5: no disponible en la información proporcionada
