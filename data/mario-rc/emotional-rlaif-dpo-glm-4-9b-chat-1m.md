# mario-rc/emotional-rlaif-dpo-glm-4-9b-chat-1m

## Resumen

`mario-rc/emotional-rlaif-dpo-glm-4-9b-chat-1m` es un adaptador LoRA/PEFT entrenado sobre el modelo base `THUDM/glm-4-9b-chat-1m` mediante optimización directa de preferencias (DPO) con el objetivo de alinear las respuestas hacia una mayor inteligencia emocional en diálogos. Lo desarrolla el usuario independiente mario-rc como parte de una línea de investigación sobre RLAIF (Reinforcement Learning from AI Feedback) aplicada a la generación emocional, y se publica como material de investigación y experimentación.

El adaptador no es un modelo autónomo: requiere cargarse sobre el checkpoint base GLM-4-9B-Chat-1M, un transformer decoder-only de aproximadamente 9.000 millones de parámetros con una ventana de contexto de 1 millón de tokens. El entrenamiento se realizó con LLaMA-Factory usando la plantilla de prompt `glm4`, apoyándose en el dataset `mario-rc/aif-emotional-generation`, que aporta diálogos para la fase SFT y anotaciones de preferencia para la fase DPO.

Su relevancia es acotada y muy específica: sirve para estudiar cómo el DPO con feedback generado por IA modifica el tono afectivo de un modelo conversacional grande, y forma parte de una familia de adaptadores equivalentes publicados sobre Gemma 2, Llama 3, Mistral y GLM. Es un artefacto de investigación con 17 descargas y sin métricas de rendimiento declaradas, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA/PEFT sobre transformer decoder-only (base GLM-4-9B-Chat-1M) |
| Parametros totales | ~9.000 millones (modelo base); el adaptador LoRA solo ocupa 0,2 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.000.000 de tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | en (declarado en la model card) |
| Licencia | other (licencia GLM-4 del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre GLM-4-9B-Chat-1M, un transformer decoder-only de aproximadamente 9.000 millones de parámetros con atención de contexto extendido hasta 1 millón de tokens. Sobre ese base se entrena un adaptador LoRA mediante DPO, técnica que optimiza el modelo para preferir respuestas elegidas frente a rechazadas sin necesidad de un modelo de recompensa explícito en el bucle de entrenamiento.

El pipeline se articula en dos fases: primero un ajuste supervisado (SFT) con el subconjunto `dialogues` del dataset `aif-emotional-generation`, y después la alineación DPO con el subconjunto `aif_annotations`, que contiene las preferencias generadas mediante el flujo RLAIF. Todo el entrenamiento se ejecutó con LLaMA-Factory y la plantilla de prompt `glm4`. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, hiperparámetros de DPO (beta, epochs, learning rate) ni el rango y alpha del LoRA, por lo que esos datos figuran como no disponibles.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base GLM-4-9B-Chat-1M.
- Alineación afectiva: el adaptador está entrenado para modular el tono emocional de las respuestas según las preferencias del dataset RLAIF.
- Manejo de contextos muy largos (hasta 1 millón de tokens) gracias al base, útil para diálogos extensos o documentos largos.
- Capacidades generales del base GLM-4-9B-Chat (razonamiento, código, matemáticas, tool calling) presumiblemente conservadas, aunque no verificadas en esta ficha.
- Capacidades multilingües del base no garantizadas por el adaptador: la model card declara únicamente inglés.
- No se documentan modos especiales (thinking, visión, audio) específicos de este adaptador.

## Casos de uso

- Investigación en alineación emocional: comparar el efecto del DPO con feedback RLAIF frente al PPO sobre el mismo base, usando los adaptadores hermanos publicados por el mismo autor.
- Experimentación académica con diálogos afectivos: cargar el adaptador sobre GLM-4-9B-Chat-1M con PEFT y evaluar cómo cambia el tono en conversaciones multi-turno controladas.
- Prototipado de asistentes empáticos en laboratorio: usar el contexto de 1M tokens para mantener historiales de conversación largos y observar la coherencia emocional a lo largo de ellos.
- Reproducción de pipelines RLAIF: el repositorio del proyecto y el dataset permiten replicar las fases SFT y DPO con LLaMA-Factory y la plantilla `glm4`.
- Estudio de sesgos en feedback generado por IA: analizar cómo las anotaciones automáticas de preferencia moldean el estilo de respuesta del modelo.
- Base para ajustes posteriores: al ser un adaptador LoRA ligero (0,2 GB), sirve como punto de partida para experimentos de merging o de ajuste adicional sin reentrenar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card declara una entrada (`dpo-glm-4-9b-chat-1m`) con la lista de resultados vacía, por lo que no existen métricas numéricas que reportar.

## Requisitos de hardware

- El adaptador LoRA pesa 0,2 GB, pero la inferencia requiere cargar el modelo base GLM-4-9B-Chat-1M completo.
- VRAM estimada para el base en precisión completa (BF16): en torno a 18-20 GB, más el overhead de activaciones y caché KV.
- VRAM estimada con cuantización de 8 bits: aproximadamente 10-12 GB; con 4 bits: aproximadamente 6-8 GB.
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 1M tokens; RTX 4090 (24 GB) suficiente para BF16 con contextos moderados.
- Cabe en GPU de consumo (RTX 3090/4090, 24 GB) en BF16 con contextos normales, y en GPUs de 8-12 GB si se cuantiza el base.
- Opciones de despliegue: PEFT + transformers para cargar el adaptador; vLLM o TGI para servir el base fusionado; llama.cpp/Ollama solo si se convierte el modelo fusionado a GGUF (el adaptador por sí solo no es compatible directamente con estos runners).
- Latencia y throughput: no disponibles; dependen del hardware, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Base | Tamaño | Contexto | Método de alineación | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| emotional-rlaif-dpo-glm-4-9b-chat-1m | GLM-4-9B-Chat-1M | 9B | 1M | DPO | GLM-4 (other) | Hugging Face |
| emotional-rlaif-ppo-glm-4-9b-chat-1m | GLM-4-9B-Chat-1M | 9B | 1M | PPO | GLM-4 (other) | Hugging Face |
| emotional-rlaif-dpo-gemma-2-9b-it | Gemma 2-9B-it | 9B | no disponible | DPO | Gemma | Hugging Face |
| emotional-rlaif-dpo-meta-llama-3-8b-instruct | Llama 3-8B-Instruct | 8B | no disponible | DPO | Llama 3 | Hugging Face |

Los tres adaptadores comparables pertenecen a la misma familia publicada por el autor, por lo que comparten pipeline y dataset. La diferencia principal frente a los de Gemma y Llama es el modelo base y, en el caso del PPO, el algoritmo de alineación. No hay datos de rendimiento comparativo disponibles.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: sin el base `THUDM/glm-4-9b-chat-1m` no funciona.
- No se publican métricas de evaluación, benchmarks ni estudios de ablación; el rendimiento real del ajuste emocional no está cuantificado.
- La model card declara únicamente inglés; el comportamiento en castellano u otros idiomas no está validado.
- Riesgo de alucinación inherente al modelo base, no mitigado por el adaptador.
- Sesgos potenciales introducidos por el feedback generado por IA (RLAIF) en las anotaciones de preferencia; no se documenta ningún análisis de sesgo.
- Licencia GLM-4 (other): es necesario revisar los términos del base antes de cualquier uso comercial; el adaptador hereda esas restricciones.
- Proyecto de investigación con 17 descargas y sin mantenimiento declarado; no apto para producción sin evaluación propia.
- El contexto de 1M tokens del base implica costes de memoria y latencia elevados si se explota al máximo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mario-rc/emotional-rlaif-dpo-glm-4-9b-chat-1m
- Modelo base: https://huggingface.co/THUDM/glm-4-9b-chat-1m
- Licencia del base: https://huggingface.co/THUDM/glm-4-9b-chat-1m/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/mario-rc/aif-emotional-generation
- Repositorio del proyecto: https://github.com/Mario-RC/aif-emotional-model/tree/main
- Adaptador hermano con PPO: https://huggingface.co/mario-rc/emotional-rlaif-ppo-glm-4-9b-chat-1m
