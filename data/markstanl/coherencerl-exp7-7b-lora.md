# markstanl/coherencerl-exp7-7b-lora

## Resumen

`coherencerl-exp7-7b-lora` es un ajuste fino (LoRA) del modelo Qwen2.5-7B desarrollado por el usuario markstanl (marca Nostomania en Weights & Biases), entrenado con TRL mediante el algoritmo GRPO (Group Relative Policy Optimization), la técnica de aprendizaje por refuerzo introducida en DeepSeekMath. El nombre del repositorio sugiere un experimento centrado en la coherencia de las respuestas, aunque la model card no documenta explícitamente el objetivo, los datos de entrenamiento ni la recompensa utilizada.

Se trata de un adaptador de bajo rango de 0,2 GB, no de un modelo completo, por lo que requiere cargar el modelo base Qwen2.5-7B para su uso. Hereda por tanto la arquitectura transformer decoder-only de Qwen2.5, con aproximadamente 7.600 millones de parámetros y una ventana de contexto nativa de 32.768 tokens (ampliable a 131.072 en el modelo base).

Su relevancia es limitada y experimental: acumula 33 descargas y ningún "like", no publica licencia, idiomas ni benchmarks, y no documenta la composición del dataset de preferencias. Es útil como ejemplo reproducible de un pipeline GRPO con TRL sobre Qwen2.5, pero no como modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA sobre Qwen2.5-7B |
| Parámetros totales | ~7.600 millones (modelo base); el adaptador LoRA ocupa 0,2 GB |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos en Qwen2.5-7B; ampliable a 131.072 con YaRN (no confirmado para este ajuste) |
| Tipos de cuantización | No disponible en la model card; el base admite GPTQ, AWQ, GGUF y bitsandbytes (4/8 bits) |
| Idiomas soportados | No disponibles (el base Qwen2.5 cubre 29 idiomas, entre ellos español, inglés y chino) |
| Licencia | No disponible (la model card solo indica "licence: license"; el base Qwen2.5-7B es Apache 2.0) |
| Formato de pesos | safetensors (adaptador LoRA); requiere transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B, un transformer decoder-only con atención de múltiples cabezas con GQA, RoPE y SwiGLU, preentrenado por Alibaba con 18 billones de tokens. Sobre esa base se aplica un ajuste LoRA entrenado con GRPO, un método de RL sin modelo crítico que estima la ventaja normalizando las recompensas dentro de un grupo de muestras para cada prompt. La model card solo confirma el uso de TRL 1.10.0, Transformers 5.15.0, PyTorch 2.11.0, Datasets 5.0.1 y Tokenizers 0.22.2, además de un enlace a un run de Weights & Biases.

No se especifican el número de tokens de entrenamiento, la composición del dataset, la función de recompensa, el rango y alpha del LoRA, ni si hubo etapas previas de SFT. Tampoco se detalla ninguna innovación técnica adicional más allá del propio uso de GRPO. El nombre "coherencerl" apunta a una recompensa orientada a la coherencia del texto, pero es una inferencia no verificada.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Qwen2.5-7B.
- Razonamiento y matemáticas de nivel medio, potenciados presumiblemente por el entrenamiento con GRPO (sin datos que lo confirmen).
- Generación de código y comprensión de instrucciones técnicas, como el modelo base.
- Soporte de tool calling y function calling: el base Qwen2.5 lo incluye, pero no hay evidencia de que el ajuste LoRA lo preserve.
- Capacidades multilingües del base (29 idiomas), no verificadas tras el ajuste.
- No incluye visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Experimentación con RLHF/GRPO: servir como referencia reproducible para comparar curvas de recompensa y coherencia frente al base Qwen2.5-7B en un mismo pipeline de TRL.
- Investigación académica sobre coherencia textual: evaluar si el ajuste mejora la consistencia interna de respuestas largas mediante métricas automáticas y juicio humano.
- Generación de respuestas conversacionales en prototipos: desplegar el adaptador junto al base para probar asistentes de dominio acotado con contexto de hasta 32.000 tokens.
- Ajuste de estilo y tono: usar el adaptador como punto de partida para posteriores LoRAs específicos de marca o registro lingüístico.
- Docencia y formación: ilustrar el flujo completo de un entrenamiento GRPO con TRL, desde el dataset de prompts hasta el adaptador publicado.
- Evaluación de robustez: medir la degradación de capacidades del base (código, tool calling, multilingüismo) tras un ajuste de preferencias, un fenómeno conocido como olvido catastrófico en RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia con el adaptador en fp16/bf16: ~16 GB (7.600 M parámetros × 2 bytes) más overhead de activaciones y KV cache.
- VRAM en cuantización de 8 bits: ~8-9 GB; en 4 bits (bitsandbytes): ~5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; L40S o RTX 6000 Ada para inferencia en fp16.
- Consumer GPU: cabe en RTX 4090 (24 GB) en fp16 y en RTX 3090/4080 (16 GB) con cuantización de 8 bits; en RTX 4060 Ti 16 GB solo con 4 bits.
- Despliegue: transformers + PEFT para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA, pero no hay configuración publicada para este repositorio concreto; llama.cpp y Ollama requerirían fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coherencerl-exp7-7b-lora | ~7,6 B (LoRA) | 32.768 (heredado) | GRPO con TRL | No disponible | 33 descargas, sin benchmarks |
| Qwen2.5-7B (base) | 7,6 B | 32.768 (131.072 con YaRN) | Preentrenamiento + SFT + DPO | Apache 2.0 | Amplia, benchmarks públicos |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 | SFT + DPO | Apache 2.0 | Amplia, benchmarks públicos |
| DeepSeekMath-7B | 7 B | 4.096 | GRPO sobre Mistral-7B | Apache 2.0 (uso de investigación) | Benchmarks de matemáticas publicados |

## Limitaciones y advertencias

- Ausencia total de documentación: sin licencia, idiomas, dataset, recompensa ni hiperparámetros, lo que impide auditar el ajuste.
- Riesgo de alucinación heredado del base y potencialmente agravado por RL sin verificación factual.
- Posible olvido catastrófico de capacidades del base (código, tool calling, multilingüismo) tras el ajuste de preferencias.
- Licencia incierta: aunque el base es Apache 2.0, el autor no declara términos para el adaptador, lo que bloquea su uso comercial sin aclaración.
- Sin benchmarks ni evaluaciones publicadas; no hay evidencia de mejora sobre Qwen2.5-7B-Instruct.
- Modelo experimental con 33 descargas y sin mantenimiento aparente; no apto para producción.
- No se confirma el soporte de plantillas de chat ni de etiquetas especiales tras el ajuste; conviene validar el tokenizador del base antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/markstanl/coherencerl-exp7-7b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Run de entrenamiento en Weights & Biases: https://wandb.ai/markgstanley1-nostomania-/RLCR/runs/tukarpc0
- Paper de GRPO (DeepSeekMath): https://huggingface.co/papers/2402.03300
- Repositorio de TRL: https://github.com/huggingface/trl
