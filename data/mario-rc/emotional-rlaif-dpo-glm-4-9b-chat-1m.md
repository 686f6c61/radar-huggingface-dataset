# mario-rc/emotional-rlaif-dpo-glm-4-9b-chat-1m

## Resumen

El modelo `mario-rc/emotional-rlaif-dpo-glm-4-9b-chat-1m` es un adaptador LoRA/PEFT entrenado sobre el modelo base `THUDM/glm-4-9b-chat-1m` mediante Optimización Directa de Preferencias (DPO). Lo desarrolla el usuario de Hugging Face mario-rc como parte de una línea de investigación sobre alineación emocional de modelos conversacionales, denominada "emotional RLAIF". El objetivo es ajustar las respuestas del modelo base para que resulten más empáticas y emocionalmente adecuadas en diálogos, empleando preferencias anotadas en lugar de recompensas escalares.

Se trata, por tanto, de un adaptador y no de un modelo completo: el repositorio ocupa 0,2 GB y requiere cargar el modelo base de 9 000 millones de parámetros para funcionar. El entrenamiento se realizó con LLaMA-Factory usando la plantilla de prompt `glm4`, y el conjunto de preferencias proviene del dataset `mario-rc/aif-emotional-generation`, concretamente de su partición `aif_annotations`, mientras que la partición `dialogues` se usó para el ajuste supervisado previo.

Su relevancia es fundamentalmente metodológica: forma parte de una familia de adaptadores publicados por el mismo autor que aplican el mismo pipeline RLAIF + DPO (y también PPO) sobre modelos de tamaños y familias diversas (Gemma 2, Gemma 4, Llama 3, Llama 3.2, Mistral 7B y GLM-4), lo que permite comparar el efecto de la alineación emocional entre arquitecturas. Está pensado para investigación y experimentación, no para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base GLM-4-9B-Chat-1M) con adaptador LoRA/PEFT |
| Parametros totales | 9 000 millones (modelo base); el adaptador LoRA no declara su número de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1 000 000 de tokens (según el nombre del modelo base `glm-4-9b-chat-1m`) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | Inglés (`en` declarado en la model card) |
| Licencia | Otra, con nombre `glm-4` (enlace a la licencia del modelo base THUDM) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `THUDM/glm-4-9b-chat-1m`, un transformer decoder-only de 9 000 millones de parámetros con una ventana de contexto declarada de 1 000 000 de tokens. El adaptador en sí es un LoRA/PEFT de bajo rango, entrenado con LLaMA-Factory y la plantilla de prompt `glm4`. El pipeline tiene dos fases: primero un ajuste supervisado (SFT) sobre la partición `dialogues` del dataset `mario-rc/aif-emotional-generation`, y después una alineación por DPO sobre la partición de preferencias `aif_annotations` del mismo dataset.

La innovación metodológica es el uso de un pipeline RLAIF (Reinforcement Learning from AI Feedback) para generar las preferencias que alimentan el DPO: en lugar de anotación humana directa, se emplea retroalimentación generada por IA para construir los pares preferidos/rechazados. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni hiperparámetros del DPO (beta, rango LoRA, tasa de aprendizaje).

## Capacidades

- Generación de texto conversacional multi-turno sobre el modelo base GLM-4-9B-Chat-1M.
- Alineación emocional: respuestas ajustadas para ser más empáticas y emocionalmente apropiadas, fruto del DPO sobre preferencias anotadas.
- Razonamiento y conocimiento general heredados del modelo base (no evaluados de forma específica en este adaptador).
- Capacidad de manejar contextos muy largos gracias a la ventana de 1 000 000 de tokens del modelo base.
- Soporte de tool calling y function calling: no confirmado para este adaptador; depende de las capacidades del modelo base y de que el adaptador no las degrade.
- Capacidades de agente y razonamiento multi-paso: no evaluadas en este adaptador.
- Multilingüismo: limitado al inglés según la model card, aunque el modelo base GLM-4 tiene cobertura multilingüe más amplia.
- Modo thinking: no aplica; la plantilla usada es `glm4` estándar.

## Casos de uso

- Investigación en alineación emocional: comparar el efecto del DPO con preferencias RLAIF frente al modelo base sin adaptar en diálogos con carga emocional, usando el mismo prompt template `glm4`.
- Experimentación académica con DPO: servir de referencia reproducible para estudiar cómo varía la alineación emocional entre familias de modelos (el autor publica adaptadores equivalentes para Gemma, Llama y Mistral).
- Análisis de sesgos en respuestas empáticas: evaluar si el ajuste emocional introduce sesgos de complacencia o sycophancy en comparación con el base.
- Prototipado de asistentes conversacionales de apoyo: en entornos de laboratorio, probar respuestas de contención emocional en escenarios simulados (por ejemplo, atención a usuarios frustrados), siempre con supervisión humana.
- Evaluación de degradación de capacidades: medir si el DPO emocional afecta al rendimiento del modelo base en tareas de razonamiento o código, comparando ambos checkpoints.
- Estudio de contextos largos con carga emocional: analizar cómo responde el adaptador en conversaciones de muchos turnos aprovechando la ventana de 1M tokens del base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El `model-index` de la model card declara una entrada (`dpo-glm-4-9b-chat-1m`) pero con la lista de resultados vacía.

## Requisitos de hardware

- El adaptador LoRA pesa aproximadamente 0,2 GB, pero requiere cargar el modelo base GLM-4-9B-Chat-1M (unos 18 GB en fp16) para inferencia.
- VRAM estimada: ~18-20 GB en fp16 para el modelo base más el adaptador; ~10-12 GB en cuantización de 8 bits; ~6-7 GB en 4 bits (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para fp16 con contexto largo; RTX 4090 (24 GB) suficiente para fp16 en contextos moderados; RTX 3090/4080 (16-24 GB) para cuantización 8 bits.
- Cabe en GPU de consumo con cuantización 4 bits (por ejemplo, RTX 3060 12 GB o superior), aunque el contexto de 1M tokens exige mucha más memoria de caché KV.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador; vLLM, TGI o llama.cpp/Ollama requieren fusionar el adaptador con el base o usar soporte de LoRA dinámico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Método de alineación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| emotional-rlaif-dpo-glm-4-9b-chat-1m | 9B (base) | 1M | DPO sobre RLAIF | glm-4 | Hugging Face |
| emotional-rlaif-ppo-glm-4-9b-chat-1m | 9B (base) | 1M | PPO sobre RLAIF | glm-4 | Hugging Face |
| emotional-rlaif-dpo-gemma-2-9b-it | 9B (base) | no disponible | DPO sobre RLAIF | Gemma | Hugging Face |
| emotional-rlaif-dpo-meta-llama-3-8b-instruct | 8B (base) | 8K (base Llama 3) | DPO sobre RLAIF | Llama 3 | Hugging Face |

La comparación con estos adaptadores del mismo autor es la más directa, ya que comparten dataset, pipeline y metodología, y solo cambian el modelo base y la técnica de alineación (DPO frente a PPO). No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Adaptador, no modelo autónomo: sin el modelo base `THUDM/glm-4-9b-chat-1m` no es funcional.
- Solo inglés declarado: el uso en castellano u otros idiomas no está validado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora emocional ni de preservación de capacidades frente al base.
- Riesgo de alucinación heredado del modelo base y potencialmente agravado por el ajuste de preferencias hacia respuestas "agradables".
- Riesgo de sycophancy: la alineación emocional puede favorecer respuestas complacientes frente a respuestas correctas pero incómodas.
- Licencia `glm-4` (no estándar): es necesario revisar los términos del modelo base antes de cualquier uso comercial; el adaptador hereda esas restricciones.
- Destinado explícitamente a investigación y experimentación, no a producción.
- Sin datos sobre hiperparámetros de entrenamiento ni composición del dataset, lo que dificulta la reproducibilidad.
- El contexto de 1M tokens del base no implica que el adaptador lo aproveche de forma efectiva; no se ha evaluado.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/mario-rc/emotional-rlaif-dpo-glm-4-9b-chat-1m
- Modelo base: https://huggingface.co/THUDM/glm-4-9b-chat-1m
- Licencia del modelo base: https://huggingface.co/THUDM/glm-4-9b-chat-1m/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/mario-rc/aif-emotional-generation
- Repositorio del proyecto en GitHub: https://github.com/Mario-RC/aif-emotional-model/tree/main
- Adaptador hermano con PPO: https://huggingface.co/mario-rc/emotional-rlaif-ppo-glm-4-9b-chat-1m
