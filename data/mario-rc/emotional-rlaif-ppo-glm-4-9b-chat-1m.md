# mario-rc/emotional-rlaif-ppo-glm-4-9b-chat-1m

## Resumen

`mario-rc/emotional-rlaif-ppo-glm-4-9b-chat-1m` es un adaptador LoRA/PEFT entrenado sobre el modelo base `THUDM/glm-4-9b-chat-1m` mediante Proximal Policy Optimization (PPO) dentro de un pipeline de RLAIF (Reinforcement Learning from AI Feedback) orientado a la alineación emocional de respuestas conversacionales. Lo desarrolla el autor independiente mario-rc como parte de un proyecto de investigación sobre inteligencia emocional en modelos de lenguaje, publicado en el repositorio `Mario-RC/aif-emotional-model`.

El adaptador no es un modelo autónomo: requiere cargarse sobre el modelo base GLM-4-9B-Chat-1M (9.000 millones de parámetros, contexto de 1 millón de tokens) mediante PEFT. Su propósito es ajustar el estilo y la sensibilidad emocional de las respuestas del modelo base en diálogos, utilizando un dataset propio de generación emocional (`mario-rc/aif-emotional-generation`) con un subconjunto de diálogos para SFT y PPO y otro de anotaciones de preferencias para el modelo de recompensa.

Es relevante ahora porque forma parte de una familia amplia de adaptadores emocionales publicados por el mismo autor sobre múltiples bases (Gemma 2, Gemma 4, Llama 3, Mistral, GLM-4), lo que permite comparar metodologías PPO frente a DPO sobre distintas arquitecturas en la misma tarea de alineación afectiva. El repo pesa 0,2 GB, coherente con un adaptador LoRA y no con pesos completos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/PEFT sobre transformer decoder-only (GLM-4-9B-Chat-1M) |
| Parámetros totales | 9B (modelo base); tamaño del adaptador no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.000.000 tokens (heredada del modelo base, según su nombre) |
| Tipos de cuantización | no disponible (el adaptador se publica en safetensors; la cuantización dependerá del despliegue del base) |
| Idiomas soportados | inglés (declarado en la model card) |
| Licencia | glm-4 (license_name: glm-4, enlace a la licencia del base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre GLM-4-9B-Chat-1M, un transformer decoder-only de 9.000 millones de parámetros con ventana de contexto de 1 millón de tokens. La contribución del autor no modifica la arquitectura del base: se aplica un ajuste LoRA mediante LLaMA-Factory con plantilla de prompt `glm4`. El pipeline consta de dos fases: primero un SFT sobre el subconjunto `dialogues` del dataset `mario-rc/aif-emotional-generation`, y después un entrenamiento con PPO usando un modelo de recompensa alineado con las preferencias anotadas en `aif_annotations`. Es, por tanto, un esquema RLAIF en el que las etiquetas de preferencia provienen de anotaciones (posiblemente asistidas por IA) en lugar de feedback humano directo.

La innovación técnica es metodológica más que arquitectónica: la comparación sistemática de PPO frente a DPO sobre el mismo dataset y múltiples bases (Gemma 2 2B/9B, Gemma 4 E2B/E4B, Llama 3 8B, Llama 3.2 1B/3B, Mistral 7B, GLM-4-9B). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, hiperparámetros de PPO (KL penalty, clipping, número de pasos) ni detalles del modelo de recompensa.

## Capacidades

- Generación de texto conversacional con alineación emocional, heredando las capacidades del base GLM-4-9B-Chat-1M.
- Diálogo multi-turno con contexto muy largo (hasta 1M tokens según el base).
- Razonamiento y generación de código (capacidades del base; no evaluadas específicamente en el adaptador).
- Soporte de tool calling y function calling (heredado del base GLM-4; no verificado en el adaptador).
- Capacidades multilingües del base GLM-4 (chino e inglés principalmente); la model card del adaptador solo declara inglés.
- Ajuste específico de sensibilidad y expresión emocional en respuestas.
- No se documentan modos de razonamiento extendido, visión ni audio en el adaptador.

## Casos de uso

- Investigación en alineación emocional: comparar el efecto de PPO frente a DPO sobre GLM-4-9B en diálogos afectivos, usando el adaptador como una de las condiciones experimentales.
- Chatbots de acompañamiento o apoyo emocional en prototipos: el adaptador ajusta el tono y la empatía de las respuestas del base, aprovechando el contexto largo para conversaciones extensas con historial completo.
- Análisis de conversaciones terapéuticas simuladas: generar respuestas emocionalmente coherentes en entornos de investigación psicológica, siempre con supervisión humana.
- Evaluación de modelos de recompensa: reutilizar el adaptador para estudiar cómo las preferencias anotadas en `aif_annotations` se reflejan en el comportamiento generado.
- Sistemas de atención al cliente con matiz emocional: en prototipos donde el tono empático importa, el adaptador puede modular respuestas del base en conversaciones multi-turno largas.
- Reproducción de experimentos: el pipeline completo (SFT + PPO + RM) está documentado en el repositorio GitHub del proyecto, lo que permite replicar el entrenamiento sobre otras bases de la familia publicada.
- Investigación sobre sesgos afectivos: analizar cómo el ajuste emocional altera la distribución de respuestas frente al base sin adaptador.

## Benchmarks y rendimiento

El `model-index` de la model card declara una entrada (`ppo-glm-4-9b-chat-1m`) sin resultados. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,2 GB; el coste real lo determina el modelo base GLM-4-9B-Chat-1M.
- VRAM estimada para el base en FP16/BF16: aproximadamente 18-20 GB (9B parámetros más overhead de activaciones y KV cache).
- VRAM estimada en cuantización de 8 bits: ~10-12 GB; en 4 bits (GGUF/AWQ/GPTQ): ~6-8 GB.
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 1M tokens; RTX 4090 (24 GB) suficiente para FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en FP16 con contexto limitado, o en GPUs de 8-12 GB con cuantización a 4-8 bits.
- Despliegue: vLLM o TGI para servir el base fusionado con el adaptador; llama.cpp/Ollama si se convierte a GGUF (requiere fusionar el LoRA previamente); PEFT para carga del adaptador en investigación.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware y de la longitud de contexto efectiva.

## Comparativa con modelos similares

| Modelo | Base | Tamaño | Contexto | Método | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| emotional-rlaif-ppo-glm-4-9b-chat-1m | GLM-4-9B-Chat-1M | 9B | 1M | PPO | glm-4 | HF (adaptador) |
| emotional-rlaif-dpo-glm-4-9b-chat-1m | GLM-4-9B-Chat-1M | 9B | 1M | DPO | glm-4 | HF (adaptador) |
| emotional-rlaif-ppo-gemma-2-9b-it | Gemma 2 9B IT | 9B | 8K (base Gemma 2) | PPO | Gemma | HF (adaptador) |
| emotional-rlaif-ppo-llama-3-8b-instruct | Llama 3 8B Instruct | 8B | 8K | PPO | Llama 3 | HF (adaptador) |

La ventaja diferencial del modelo GLM frente a los Gemma y Llama de la misma familia es la ventana de contexto de 1M tokens del base, muy superior a los 8K de Gemma 2 y Llama 3. Como contrapartida, la licencia glm-4 y el menor ecosistema de herramientas en torno a GLM-4 pueden complicar el despliegue frente a Llama o Gemma.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: sin el base `THUDM/glm-4-9b-chat-1m` no es utilizable.
- Solo declara inglés como idioma soportado; el comportamiento en castellano u otros idiomas no está validado.
- Riesgo de alucinación heredado del base, no mitigado específicamente por el ajuste emocional.
- El ajuste hacia respuestas emocionales puede introducir sesgos de tono (exceso de empatía, respuestas complacientes) y no se documenta ninguna evaluación de seguridad o sesgos.
- No hay benchmarks publicados: el rendimiento real del adaptador frente al base o frente a las variantes DPO es desconocido.
- Licencia glm-4: es necesario revisar los términos del modelo base para uso comercial; la model card califica la licencia como "other" con nombre glm-4.
- Proyecto de investigación con 11 descargas y 0 likes: sin validación comunitaria ni mantenimiento garantizado.
- No apto para producción sin evaluación propia: no se documentan hiperparámetros, datos de entrenamiento detallados ni métricas de calidad.
- Riesgo de uso indebido en contextos de salud mental: el modelo no es un sistema clínico y no debe presentarse como tal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mario-rc/emotional-rlaif-ppo-glm-4-9b-chat-1m
- Modelo base: https://huggingface.co/THUDM/glm-4-9b-chat-1m
- Dataset: https://huggingface.co/datasets/mario-rc/aif-emotional-generation
- Repositorio del proyecto: https://github.com/Mario-RC/aif-emotional-model/tree/main
- Licencia del base: https://huggingface.co/THUDM/glm-4-9b-chat-1m/blob/main/LICENSE
- Variante DPO sobre el mismo base: https://huggingface.co/mario-rc/emotional-rlaif-dpo-glm-4-9b-chat-1m
- Familia de adaptadores emocionales del autor: https://huggingface.co/mario-rc
