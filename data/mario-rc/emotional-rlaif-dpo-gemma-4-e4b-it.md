# mario-rc/emotional-rlaif-dpo-gemma-4-e4b-it

## Resumen

`mario-rc/emotional-rlaif-dpo-gemma-4-e4b-it` es un adaptador LoRA/PEFT entrenado sobre el modelo base `google/gemma-4-E4B-it` mediante Optimización Directa de Preferencias (DPO), con el objetivo de alinear las respuestas hacia una mayor inteligencia emocional en diálogos. Lo desarrolla el usuario independiente mario-rc como parte de una línea de investigación sobre RLAIF (Reinforcement Learning from AI Feedback) aplicado a la generación emocional, publicada en el repositorio de GitHub `Mario-RC/gemma-4-emotional-rlaif`.

El adaptador no es un modelo completo: es un conjunto de pesos delta que debe cargarse sobre el modelo base mediante la librería PEFT. El entrenamiento se realizó con LLaMA-Factory y combinó una fase de SFT sobre el split `dialogues` del dataset `mario-rc/aif-emotional-generation` con una fase posterior de DPO sobre el split `aif_annotations`, que contiene preferencias anotadas por IA. La plantilla de prompt empleada es `gemma4n_nothink`, es decir, sin modo de razonamiento explícito.

Es relevante para quienes investigan alineamiento emocional de asistentes conversacionales en modelos pequeños y medianos, y como ejemplo reproducible de un pipeline RLAIF completo (generación de diálogos, anotación automática de preferencias y DPO) sobre la familia Gemma 4. El repositorio pesa 0,1 GB y acumula 25 descargas, lo que refleja su carácter experimental y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/PEFT sobre transformer decoder-only (modelo base Gemma 4 E4B) |
| Parametros totales | No disponible (adaptador; el modelo base es de la variante E4B de Gemma 4) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización aplica al modelo base) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `google/gemma-4-E4B-it`, un modelo de la familia Gemma 4 en su variante E4B. El adaptador en sí es un conjunto de matrices LoRA de bajo rango, entrenado con LLaMA-Factory. El pipeline tiene dos etapas: primero un ajuste supervisado (SFT) sobre el split `dialogues` del dataset `mario-rc/aif-emotional-generation`, y después una alineación por DPO sobre el split `aif_annotations`, que contiene pares de preferencias generados mediante un proceso de feedback de IA (RLAIF). La plantilla de prompt es `gemma4n_nothink`, lo que implica que el adaptador está pensado para inferencia sin modo de razonamiento explícito.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, los hiperparámetros de DPO (beta, learning rate, épocas) ni el rango y alpha de las matrices LoRA. Tampoco se documenta si se aplicó regularización KL, enmascaramiento de pérdida o técnicas adicionales de estabilización. La innovación principal es metodológica: un ciclo RLAIF completo y reproducible sobre la familia Gemma 4, con adaptadores publicados para múltiples modelos base (Gemma 2, Gemma 4, GLM-4, Llama 3, Mistral, Phi-3).

## Capacidades

- Generación de texto conversacional con alineamiento emocional: el adaptador modula el tono y la respuesta afectiva del modelo base en diálogos multi-turno.
- Diálogo empático: entrenado explícitamente sobre un dataset de generación emocional y preferencias anotadas por IA.
- Herencia de las capacidades del modelo base Gemma 4 E4B: razonamiento, código y matemáticas, en la medida en que el modelo base las soporte (no verificado en esta ficha).
- Soporte de tool calling / function calling: no disponible en la información proporcionada para el adaptador; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible; la plantilla `gemma4n_nothink` desactiva el modo de razonamiento explícito.
- Capacidades multilingües: limitadas al inglés según la model card, aunque el modelo base podría tener cobertura adicional no declarada.
- Capacidad especial: alineamiento por preferencias (DPO) sobre feedback de IA, orientado a inteligencia emocional.

## Casos de uso

- Investigación en alineamiento emocional: el adaptador sirve como punto de partida reproducible para estudiar cómo DPO sobre preferencias generadas por IA modifica el tono afectivo de un modelo base, comparándolo con las variantes PPO del mismo autor.
- Prototipado de asistentes conversacionales empáticos: se puede cargar sobre Gemma 4 E4B para experimentar con respuestas más cálidas en dominios de apoyo emocional, siempre en fase de investigación y con revisión humana.
- Evaluación comparativa de métodos de alineamiento: al existir adaptadores PPO y DPO para el mismo modelo base y dataset, permite comparar ambos enfoques en igualdad de condiciones.
- Generación de diálogos sintéticos: el adaptador puede producir conversaciones con carga emocional para aumentar datasets de entrenamiento o evaluación de otros sistemas.
- Docencia y divulgación: ejemplo práctico de pipeline RLAIF completo (SFT + DPO + LLaMA-Factory) para cursos de ajuste fino y alineamiento.
- Base para ajuste adicional: al ser un adaptador LoRA, se puede combinar o continuar entrenando con datos propios sin tocar los pesos del modelo base, reduciendo coste computacional.

## Benchmarks y rendimiento

El model-index de la model card declara la entrada `dpo-gemma-4-e4b-it` con una lista de resultados vacía. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Gemma 4 E4B y de su cuantización. El adaptador en sí ocupa 0,1 GB en safetensors.
- GPU recomendadas: no disponible. Para el modelo base habría que consultar la documentación oficial de Gemma 4 E4B.
- Compatibilidad con GPU de consumo: no verificada en la información disponible; el adaptador es ligero, pero el modelo base determina el requisito real.
- Opciones de despliegue: carga mediante PEFT sobre el modelo base; el ecosistema LLaMA-Factory (usado en el entrenamiento) permite exportar y servir el modelo fusionado. No se documentan configuraciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tamaño | Método de alineamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| emotional-rlaif-dpo-gemma-4-e4b-it | Gemma 4 E4B | E4B | DPO | Apache 2.0 | Hugging Face |
| emotional-rlaif-ppo-gemma-4-e4b-it | Gemma 4 E4B | E4B | PPO | Apache 2.0 | Hugging Face |
| emotional-rlaif-dpo-gemma-4-e2b-it | Gemma 4 E2B | E2B | DPO | Apache 2.0 | Hugging Face |
| emotional-rlaif-dpo-gemma-2-9b-it | Gemma 2 9B | 9B | DPO | Apache 2.0 | Hugging Face |

La comparación más directa es con la variante PPO del mismo modelo base y dataset, que permite aislar el efecto del algoritmo de alineamiento. La variante E2B ofrece un compromiso menor en coste computacional, y la de Gemma 2 9B corresponde a una generación anterior de la familia con mayor número de parámetros. No se dispone de métricas comparativas publicadas para establecer diferencias de rendimiento.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere cargar `google/gemma-4-E4B-it` y la librería PEFT; no funciona de forma aislada.
- Idioma: la model card declara únicamente inglés; el uso en castellano no está validado y puede degradar la calidad.
- Sin benchmarks: no hay evidencia cuantitativa publicada del efecto del alineamiento emocional ni de posibles regresiones en capacidades generales.
- Riesgo de alucinación: inherente al modelo base y no mitigado específicamente por el adaptador.
- Sesgos: el dataset de preferencias se genera con feedback de IA, lo que puede introducir sesgos del anotador automático y amplificar estilos de respuesta homogéneos o excesivamente complacientes.
- Uso previsto limitado a investigación y experimentación según el autor; no se recomienda su despliegue en producción sin evaluación adicional.
- Advertencia ética: un modelo alineado para respuestas emocionales puede emplearse en contextos de apoyo psicológico; no sustituye a profesionales y requiere supervisión humana.
- Licencia Apache 2.0 para el adaptador, pero el uso del modelo base Gemma 4 está sujeto a los términos de Google, que deben revisarse por separado.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/mario-rc/emotional-rlaif-dpo-gemma-4-e4b-it
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset: https://huggingface.co/datasets/mario-rc/aif-emotional-generation
- Repositorio del proyecto: https://github.com/Mario-RC/gemma-4-emotional-rlaif
- Variante PPO del mismo modelo base: https://huggingface.co/mario-rc/emotional-rlaif-ppo-gemma-4-e4b-it
- Variante DPO sobre Gemma 4 E2B: https://huggingface.co/mario-rc/emotional-rlaif-dpo-gemma-4-e2b-it
