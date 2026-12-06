# Molly25/psg-treerl-grpo

## Resumen

PSG-TreeRL GRPO es un adaptador LoRA de inferencia publicado por el usuario Molly25, entrenado mediante GRPO (Group Relative Policy Optimization) sobre un modelo base Qwen3.5-4B. El adaptador está especializado en una tarea concreta de visión y vídeo: la localización temporal de regiones, es decir, identificar en qué instantes de un vídeo ocurre un evento descrito en lenguaje natural. No se trata de un modelo fundacional, sino de un ajuste fino de bajo rango que se aplica sobre los pesos del modelo base.

El repositorio contiene únicamente los pesos del adaptador, exportados desde un checkpoint FSDP de 8 rangos y verificados con rango 32 y alpha 64. Según la model card, este checkpoint corresponde al paso 90 de una ejecución de 200 pasos y es el de mejor validación, con una recompensa de validación de 0,6265 sobre un conjunto fijo de 20 episodios de validación. El adaptador forma parte de una ablación GRPO dentro del proyecto TreeRL.

La relevancia de esta ficha es limitada por la escasez de documentación: no hay licencia declarada, no se especifican idiomas, no hay pipeline definido en Hugging Face y el número de descargas y likes es cero. Aun así, resulta útil para quienes investigan el ajuste fino con RL aplicado a localización temporal de vídeo y quieran reproducir o comparar la variante GRPO frente a los checkpoints TreeRL originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base Qwen3.5-4B; no se especifica la arquitectura interna del base |
| Parametros totales | no disponible (el repositorio contiene solo pesos del adaptador, 0,1 GB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA, rango 32, alpha 64); librería peft |
| Tarea | video-temporal-localization |
| Metodo de entrenamiento | GRPO (ablación dentro del proyecto TreeRL) |
| Checkpoint | paso 90 de 200 |
| Recompensa de validación | 0,6265 (conjunto fijo de 20 episodios) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3.5-4B mediante LoRA con rango 32 y alpha 64, exportado desde un checkpoint FSDP de 8 rangos. El entrenamiento emplea GRPO, un algoritmo de optimización por política con recompensas relativas dentro de grupos de muestras, aplicado aquí como ablación del proyecto TreeRL. La model card indica que la ejecución completa consta de 200 pasos y que el checkpoint del paso 90 fue el de mejor validación, con una recompensa de 0,6265 sobre un conjunto fijo de 20 episodios.

No se detalla la composición del dataset de entrenamiento, el número de tokens, si hubo etapas de SFT previas, ni las características del proceso de recompensa más allá del valor final. Tampoco se especifican innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La información disponible se limita a la configuración del adaptador y al resultado de validación.

## Capacidades

- Localización temporal de vídeo: identificación de intervalos de tiempo en los que ocurre un evento descrito en lenguaje natural, que es la tarea principal del adaptador.
- Razonamiento guiado por recompensa: el ajuste con GRPO está orientado a mejorar la precisión de las predicciones temporales frente a la política base.
- Inferencia mediante adaptador LoRA: requiere cargar el modelo base Qwen3.5-4B y aplicar los pesos del adaptador con PEFT.
- Compatibilidad con el pipeline de inferencia del proyecto TreeRL, según la model card.
- Capacidades del modelo base Qwen3.5-4B (generación de texto, razonamiento, etc.): no verificadas para este adaptador concreto en la información disponible.
- Soporte de tool calling, agentes, multilingüismo o modos especiales: no disponible.

## Casos de uso

- Análisis de vídeo para búsqueda de eventos: dado un vídeo y una consulta textual, el adaptador permite localizar el intervalo temporal correspondiente, útil en sistemas de búsqueda sobre archivos audiovisuales.
- Indexación de contenido audiovisual: integrado en un pipeline que segmenta vídeos largos y etiqueta momentos relevantes para su posterior recuperación.
- Moderación y revisión de contenido: localización de fragmentos concretos que cumplen ciertos criterios descritos en texto, para revisión humana posterior.
- Investigación en aprendizaje por refuerzo aplicado a vídeo: reproducción de la ablación GRPO frente a los checkpoints TreeRL para comparar estrategias de entrenamiento.
- Anotación asistida de datasets de vídeo: generación de propuestas de intervalos temporales que un anotador humano valida o corrige.
- Docencia y experimentación: ejemplo práctico de ajuste fino con LoRA y GRPO sobre un modelo de 4B para una tarea multimodal concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la recompensa de validación de 0,6265 sobre un conjunto fijo de 20 episodios, que no es directamente comparable con métricas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica; al tratarse de un adaptador LoRA sobre un modelo base de 4B, la inferencia requiere cargar el modelo base completo, lo que en precisión de 16 bits supone del orden de 8 GB solo para los pesos, más memoria para activaciones y contexto.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del base, una GPU con al menos 16 GB de VRAM sería un punto de partida razonable, aunque no está confirmado.
- GPU de consumo: probablemente viable en tarjetas con 16-24 GB (por ejemplo, RTX 4090), aunque no hay confirmación del autor.
- Opciones de despliegue: PEFT para cargar el adaptador; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de localización temporal de vídeo con ajuste GRPO sobre Qwen3.5-4B, ni se dispone de datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican condiciones de uso comercial ni restricciones, lo que impide evaluar su viabilidad en producción.
- Idiomas no especificados: se desconoce si el adaptador funciona correctamente en castellano u otros idiomas distintos del usado en entrenamiento.
- Documentación mínima: no hay información sobre el dataset, el proceso de recompensa ni la composición de la validación, lo que dificulta la reproducibilidad.
- Riesgo de sobreajuste al conjunto de validación: la recompensa de 0,6265 se mide sobre solo 20 episodios fijos, una muestra pequeña.
- Dependencia del modelo base: el adaptador no es autónomo; requiere Qwen3.5-4B y la versión concreta del pipeline de inferencia del proyecto TreeRL.
- Sin métricas estándar: no hay benchmarks públicos que permitan comparar su calidad frente a alternativas.
- Riesgo de alucinación: inherente a los modelos generativos; en localización temporal puede traducirse en intervalos inexactos o inventados.
- Uso en producción no recomendado sin validación adicional: la ausencia de licencia y de documentación técnica lo desaconseja para entornos críticos.

## Enlaces

- Hugging Face: https://huggingface.co/Molly25/psg-treerl-grpo
- Código de inferencia (rama GRPO step 90): https://github.com/Molly6040/psg-treerl-inference/tree/grpo-step-000090
