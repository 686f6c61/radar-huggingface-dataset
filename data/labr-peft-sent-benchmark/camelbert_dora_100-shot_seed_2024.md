# LABR-PEFT-Sent-Benchmark/CAMeLBERT_dora_100-shot_seed_2024

## Resumen

CAMeLBERT_dora_100-shot_seed_2024 es un adaptador PEFT (concretamente DoRA, una variante de LoRA) entrenado sobre el modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix. El adaptador forma parte de un conjunto de experimentos de la organización LABR-PEFT-Sent-Benchmark orientados a evaluar el rendimiento de técnicas de ajuste fino eficiente en parámetros (PEFT) para análisis de sentimiento en árabe con un régimen de pocos ejemplos (100-shot) y una semilla fija (2024).

El modelo base CAMeLBERT-Mix es un BERT base entrenado por CAMeL Lab sobre una mezcla de datos árabes (MSA, dialectos y árabe clásico), con unos 110 millones de parámetros y una ventana de contexto de 512 tokens. Este adaptador no modifica dicha arquitectura: añade pesos DoRA de bajo rango que se cargan junto al modelo base mediante la librería PEFT.

La relevancia del artefacto es metodológica: sirve como referencia reproducible para comparar estrategias PEFT (LoRA frente a DoRA) en escenarios de datos escasos sobre árabe. No es un modelo generativo ni un asistente conversacional, sino un clasificador de sentimiento ajustado para una tarea concreta. La model card está prácticamente vacía y no documenta datos de entrenamiento, métricas ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder) con adaptador DoRA |
| Parametros totales | no disponible (el modelo base CAMeLBERT-Mix ronda los 110 M; el adaptador DoRA añade un número reducido de parámetros, no cuantificado en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información (el modelo base BERT soporta 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base está orientado a árabe) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre CAMeL-Lab/bert-base-arabic-camelbert-mix, un encoder transformer tipo BERT base. La técnica de ajuste es DoRA (Weight-Decomposed Low-Rank Adaptation), que descompone los pesos en magnitud y dirección y aplica una actualización de bajo rango sobre la componente direccional. DoRA se implementa a través de la librería PEFT (versión 0.22.0 según la model card) y se serializa como adaptador en safetensors, sin incluir los pesos del modelo base.

El nombre del repositorio indica un entrenamiento de 100 ejemplos por clase (100-shot) con semilla 2024, en el contexto de un benchmark de análisis de sentimiento. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni hiperparámetros concretos (rango, alpha, dropout, tasa de aprendizaje). Tampoco se especifica qué conjunto de datos de sentimiento en árabe se empleó.

## Capacidades

- Clasificación de sentimiento en árabe (tarea principal inferida del nombre del repositorio y del benchmark).
- Ajuste fino eficiente en parámetros mediante DoRA sobre un encoder BERT preentrenado.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el modelo base está especializado en árabe.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Análisis de sentimiento en reseñas en árabe: cargar el adaptador sobre CAMeLBERT-Mix con PEFT y clasificar opiniones de productos o servicios en positivo, negativo o neutro, aprovechando el preentrenamiento del modelo base en árabe.
- Moderación de comentarios en plataformas de habla árabe: usar el clasificador para priorizar revisiones humanas sobre mensajes con carga negativa, con la ventaja de que el adaptador es ligero y se puede servir junto al encoder base en CPU.
- Monitorización de opinión pública en redes sociales: procesar lotes de publicaciones en árabe y agregar la polaridad por tema o región, dado el bajo coste de inferencia de un encoder de 110 M de parámetros.
- Reproducción de experimentos PEFT: servir como punto de comparación controlado (100-shot, semilla 2024) frente a variantes LoRA del mismo benchmark para estudiar la estabilidad de DoRA en regímenes de pocos datos.
- Investigación sobre eficiencia en ajuste fino: analizar la diferencia entre adaptadores DoRA y LoRA sobre el mismo modelo base y el mismo conjunto de evaluación, aislando el efecto de la técnica de adaptación.
- Clasificación por lotes en pipelines de NLP: integrar el adaptador en un pipeline de transformers para etiquetado masivo de corpus árabes, ya que el coste computacional es bajo y no requiere GPU de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de evaluación, y el repositorio no documenta accuracy, F1 ni comparaciones con otras variantes del benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; un encoder BERT base de ~110 M de parámetros ocupa aproximadamente 0,4-0,5 GB en fp32 y en torno a 0,2-0,3 GB en fp16, a lo que se suma el adaptador DoRA (tamaño reducido).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para ellas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: transformers con PEFT (carga del adaptador), y potencialmente vLLM o TGI si se fusionan los pesos del adaptador con el modelo base; llama.cpp u Ollama no están documentados para este artefacto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAMeLBERT_dora_100-shot_seed_2024 | ~110 M (base) + adaptador DoRA | no disponible (base: 512) | Clasificación de sentimiento en árabe | no disponible | Hugging Face (adaptador PEFT) |
| CAMeLBERT-Mix (modelo base) | ~110 M | 512 | Representaciones de árabe (MLM) | no disponible en esta ficha | Hugging Face (CAMeL-Lab) |
| Variantes LoRA del mismo benchmark | ~110 M (base) + adaptador LoRA | no disponible | Clasificación de sentimiento en árabe | no disponible | Hugging Face (LABR-PEFT-Sent-Benchmark) |
| MARBERT | ~110 M | 512 | Representaciones de dialectos árabes | no disponible en esta ficha | Hugging Face (UBC-NLP) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Model card prácticamente vacía: no documenta datos de entrenamiento, métricas, sesgos ni procedencia del dataset, lo que impide evaluar su calidad de forma independiente.
- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo base CAMeLBERT-Mix antes de desplegarlo en producción.
- Adaptador de 100-shot: el ajuste con muy pocos ejemplos por clase puede producir un clasificador poco robusto y sensible a la distribución del dataset de entrenamiento.
- Semilla fija (2024): los resultados pueden no ser representativos de otras particiones de datos; el artefacto está pensado para reproducibilidad experimental, no como solución lista para producción.
- Especialización en árabe: no se espera un comportamiento adecuado en otros idiomas, aunque la información no lo confirma explícitamente.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas o sobreconfiadas en textos fuera de dominio.
- Sesgos: no documentados; el modelo base puede heredar sesgos de los corpus árabes empleados en su preentrenamiento.
- Contexto limitado: al heredar BERT base, la ventana es de 512 tokens, insuficiente para documentos largos.
- Sin pipeline declarado en Hugging Face: la integración automática en la plataforma no está configurada.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/LABR-PEFT-Sent-Benchmark/CAMeLBERT_dora_100-shot_seed_2024
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Organización del benchmark: https://huggingface.co/LABR-PEFT-Sent-Benchmark
- Paper de DoRA (referencia de la técnica): https://arxiv.org/abs/2402.09353
- Paper de LoRA (referencia PEFT): https://arxiv.org/abs/2106.09685
- Documentación de PEFT: https://huggingface.co/docs/peft
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
