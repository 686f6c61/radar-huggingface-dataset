# mario-rc/emotional-rlaif-ppo-meta-llama-3-8b-instruct

## Resumen

El modelo `emotional-rlaif-ppo-meta-llama-3-8b-instruct` es un adaptador LoRA/PEFT desarrollado por el usuario mario-rc sobre la base de `meta-llama/Meta-Llama-3-8B-Instruct`. Se trata de un ajuste fino orientado a la alineación de respuestas con carga emocional, entrenado mediante Proximal Policy Optimization (PPO) dentro de un pipeline de RLAIF (Reinforcement Learning from AI Feedback). El adaptador no constituye un modelo completo, sino un conjunto de pesos incrementales que deben cargarse sobre el modelo base de Meta.

El objetivo del modelo es mejorar la capacidad del Llama 3 8B Instruct original para generar respuestas conversacionales con inteligencia emocional: reconocer el estado afectivo del interlocutor, adaptar el tono y producir contestaciones empáticas y contextualmente adecuadas. Forma parte de una familia más amplia de adaptadores publicados por el mismo autor, que cubren modelos base como Gemma 2, GLM-4, Mistral 7B y las distintas variantes de Llama 3.

La relevancia de esta ficha es doble: por un lado, documenta un caso concreto de alineación emocional mediante RLHF/RLAIF sobre un modelo de 8B parámetros; por otro, sirve como referencia para evaluar si un adaptador de este tipo merece confianza en producción. Hay que señalar desde el principio que el repositorio no incluye resultados de benchmarks, el número de descargas es muy bajo (12) y no hay métricas objetivas publicadas, por lo que su uso debe limitarse a investigación y experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), adaptador LoRA/PEFT |
| Parametros totales | 8B (modelo base); el adaptador LoRA es un subconjunto de parametros entrenables, tamano exacto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (heredada del modelo base Llama 3 8B Instruct) |
| Tipos de cuantizacion | No especificados en la model card; al ser un adaptador PEFT, la cuantizacion depende del despliegue del modelo base (4-bit, 8-bit, etc.) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Llama 3 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `meta-llama/Meta-Llama-3-8B-Instruct`, un transformer decoder-only de 8.000 millones de parámetros con atención causal estándar y una ventana de contexto de 8.192 tokens. Sobre esa base se aplica un ajuste LoRA (Low-Rank Adaptation) que congela los pesos originales e introduce matrices de bajo rango entrenables, lo que reduce drásticamente el coste de entrenamiento y el tamaño del artefacto publicado (0,3 GB en el repositorio).

El entrenamiento se realizó con LLaMA-Factory y combina dos fases. Primero, un SFT (Supervised Fine-Tuning) sobre el subconjunto `dialogues` del dataset `mario-rc/aif-emotional-generation`, que aporta ejemplos de diálogo con anotación emocional. Después, una fase de PPO (Proximal Policy Optimization) dentro de un pipeline RLAIF: se entrena un modelo de recompensa (RM) a partir de las preferencias del subconjunto `aif_annotations`, y ese RM guía la optimización por refuerzo del adaptador. La plantilla de prompt utilizada es `llama3`. No se especifican en la model card el número de tokens de entrenamiento, la composición detallada del dataset ni los hiperparámetros de PPO.

## Capacidades

- Generación de texto conversacional en inglés con tono emocionalmente alineado.
- Reconocimiento y adaptación al estado afectivo del interlocutor (empatía, validación emocional, reformulación).
- Diálogo multi-turno con contexto de hasta 8.192 tokens.
- Razonamiento básico y respuesta a instrucciones heredados del Llama 3 8B Instruct original.
- Generación de código y matemáticas a nivel del modelo base (no reforzado específicamente por este adaptador).
- Soporte de tool calling y function calling heredado del modelo base, aunque no verificado en el adaptador.
- Capacidades de agente y razonamiento multi-paso limitadas al comportamiento del modelo base.
- Multilingüismo limitado: la model card declara únicamente inglés.

## Casos de uso

- Investigación en alineación emocional: el adaptador permite estudiar cómo PPO sobre un RM de preferencias afectivas modifica el comportamiento conversacional de un Llama 3 8B, comparándolo con la variante DPO del mismo autor.
- Prototipado de asistentes empáticos: en un entorno de laboratorio, se puede cargar el adaptador sobre el modelo base para generar respuestas de apoyo emocional en inglés y evaluar cualitativamente su calidad.
- Chatbots de acompañamiento en inglés: el modelo puede mantener conversaciones multi-turno con contexto de 8.192 tokens, útil para escenarios de soporte emocional ligero.
- Generación de datos sintéticos con anotación emocional: el adaptador puede producir diálogos etiquetados afectivamente que sirvan para ampliar el dataset `aif-emotional-generation`.
- Evaluación comparativa de métodos de alineación: al existir variantes PPO y DPO del mismo autor sobre el mismo modelo base, se puede usar para comparar ambos enfoques en tareas de diálogo emocional.
- Fine-tuning posterior: al ser un adaptador PEFT, se puede combinar con otros adaptadores LoRA o continuar el entrenamiento sobre dominios específicos sin tocar los pesos del modelo base.
- Docencia y experimentación con RLHF: sirve como ejemplo didáctico de un pipeline RLAIF completo (SFT + RM + PPO) sobre un modelo de 8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El `model-index` del repositorio declara una entrada (`ppo-meta-llama-3-8b-instruct`) con la lista de resultados vacía, por lo que no existen métricas objetivas (MMLU, HumanEval, GSM8K ni evaluaciones específicas de empatía) que permitan comparar este adaptador con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en FP16: aproximadamente 16 GB solo para los pesos, más overhead de activaciones y KV cache (en torno a 18-20 GB en total para contextos moderados).
- VRAM estimada en cuantización 8-bit: aproximadamente 8-9 GB; en 4-bit: aproximadamente 5-6 GB.
- El adaptador LoRA en sí ocupa unos 0,3 GB y se suma a los requisitos del modelo base.
- GPU recomendadas: A100 40GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 para cuantización 8-bit; RTX 3060 12 GB o superior para cuantización 4-bit.
- Cabe en GPU de consumo: sí, en cuantización 4-bit u 8-bit en tarjetas con 8-12 GB o más.
- Opciones de despliegue: PEFT + Transformers (carga del adaptador sobre el modelo base), vLLM (soporte de adaptadores LoRA), TGI, llama.cpp/Ollama (requiere fusionar el adaptador con el modelo base y convertir a GGUF).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo de alineacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| emotional-rlaif-ppo-meta-llama-3-8b-instruct | 8B (base) | 8.192 | PPO (RLAIF) | Llama 3 | Hugging Face (12 descargas) |
| emotional-rlaif-dpo-meta-llama-3-8b-instruct | 8B (base) | 8.192 | DPO | Llama 3 | Hugging Face (mismo autor) |
| emotional-rlaif-ppo-mistral-7b-instruct-v0.3 | 7B (base) | 32.768 (base Mistral v0.3) | PPO (RLAIF) | Apache 2.0 (base Mistral) | Hugging Face (mismo autor) |
| emotional-rlaif-ppo-gemma-2-9b-it | 9B (base) | 8.192 | PPO (RLAIF) | Gemma Terms of Use | Hugging Face (mismo autor) |

La comparativa directa con modelos de propósito general no es posible por la ausencia de benchmarks. Frente a las alternativas del mismo autor, la variante Llama 3 8B ofrece un contexto de 8.192 tokens, inferior al de Mistral 7B v0.3 (32.768) y similar al de Gemma 2 9B. La licencia Llama 3 es más restrictiva que la Apache 2.0 de Mistral.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia objetiva de que el adaptador mejore la empatía o la calidad conversacional respecto al modelo base.
- Riesgo elevado de alucinación: el ajuste con PPO sobre un modelo de recompensa puede favorecer respuestas plausibles pero no verificadas, especialmente en dominios factuales.
- Sesgos conocidos: el dataset de preferencias `aif_annotations` no está documentado en cuanto a composición demográfica o cultural, por lo que pueden existir sesgos no identificados en la alineación emocional.
- Limitación idiomática: la model card declara únicamente inglés; el comportamiento en castellano no está validado.
- Licencia Llama 3 Community License: impone restricciones de uso comercial (límite de 700 millones de usuarios mensuales, obligación de atribución y de nombrar el modelo "Llama 3"), además de prohibiciones de uso concretas.
- Adaptador, no modelo completo: requiere cargar el modelo base por separado, lo que añade complejidad de despliegue y dependencia de la licencia de Meta.
- Popularidad muy baja (12 descargas, 0 likes): no hay evidencia de uso en producción ni de validación por parte de la comunidad.
- Fecha de creación futura (2026-06-12) en los metadatos del repositorio, lo que sugiere posibles inconsistencias en la información publicada.
- No se documentan hiperparámetros de PPO, tamaño del modelo de recompensa ni número de pasos de entrenamiento, lo que dificulta la reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mario-rc/emotional-rlaif-ppo-meta-llama-3-8b-instruct
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/mario-rc/aif-emotional-generation
- Repositorio del proyecto en GitHub: https://github.com/Mario-RC/aif-emotional-model/tree/main
- Variante DPO del mismo modelo base: https://huggingface.co/mario-rc/emotional-rlaif-dpo-meta-llama-3-8b-instruct
- LLaMA-Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
