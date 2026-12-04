# jaydeepb/pythia-1.4b-wildchat-run1

## Resumen

pythia-1.4b-wildchat-run1 es un ajuste fino del modelo base EleutherAI/pythia-1.4b, desarrollado por Jaydeep Borkar en el marco de una investigación académica sobre memorización en modelos de lenguaje. El modelo no está pensado como un asistente de propósito general, sino como un artefacto experimental: se ha entrenado durante una época sobre una muestra de un millón de secuencias de 128 tokens extraídas del dataset WildChat, con el objetivo de identificar qué secuencias memoriza el modelo tras el ajuste fino.

La relevancia del modelo es metodológica. Forma parte del paper "Predicting Memorization Before Fine-Tuning Language Models" (Borkar, Mireshghallah y Smith, EACL 2027), en el que se entrena un clasificador capaz de predecir, a partir del modelo base y antes de cualquier ajuste, qué secuencias serán memorizadas. Este checkpoint es el "Run 1": las secuencias que memoriza se usan para entrenar el clasificador, mientras que un "Run 2" independiente, ajustado sobre otra muestra distinta, sirve para evaluarlo.

Arquitectura transformer de tipo GPT-NeoX con 1.414.647.808 parámetros, licencia Apache 2.0 y pesos en safetensors. Su interés práctico para desarrolladores es limitado fuera del ámbito de investigación en privacidad y memorización; su valor está en servir de base reproducible para estudiar fuga de datos en ajustes finos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-NeoX) |
| Parametros totales | 1.414.647.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenado con secuencias de 128 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de EleutherAI/pythia-1.4b, un transformer decoder-only con arquitectura GPT-NeoX de 1.400 millones de parámetros. El ajuste fino se realizó durante una única época sobre una muestra de un millón de secuencias de 128 tokens extraídas de WildChat, un corpus de conversaciones reales de usuarios con asistentes. Se empleó una tasa de aprendizaje de 5e-5 con un scheduler coseno.

No se documentan en la información disponible detalles sobre el dataset de preferencias, RLHF, DPO ni innovaciones de decodificación. El propósito del entrenamiento no es mejorar capacidades generales, sino inducir memorización controlada de secuencias concretas para poder medirla y predecirla. El paper asociado propone un clasificador que predice la memorización a partir del modelo base antes del ajuste, lo que constituye la contribución técnica principal del trabajo.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base Pythia.
- Memorización inducida de secuencias concretas del corpus WildChat, que es el objeto de estudio del modelo.
- Capacidad de servir como referencia experimental para clasificadores de predicción de memorización.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre memorización: el modelo permite reproducir experimentos que miden qué secuencias exactas del dataset de ajuste quedan memorizadas, comparando la salida del modelo con las secuencias originales de WildChat.
- Entrenamiento de clasificadores de privacidad: las secuencias memorizadas por este checkpoint sirven como etiquetas positivas para entrenar el clasificador descrito en el paper, que predice memorización a partir del modelo base.
- Auditoría de fuga de datos en ajustes finos: sirve como caso de estudio para desarrollar metodologías que detecten exposición de datos sensibles en modelos ajustados con datos conversacionales.
- Reproducibilidad académica: al publicarse con licencia Apache 2.0 y pesos safetensors, permite replicar los resultados del paper y validar el pipeline de evaluación de memorización.
- Comparación de checkpoints: junto con el Run 2, permite contrastar el comportamiento de memorización entre dos ajustes independientes sobre muestras distintas del mismo dataset.
- Docencia en seguridad de modelos: útil como ejemplo práctico en cursos sobre privacidad, memorización y riesgos de ajuste fino con datos reales de usuarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2,8 GB de pesos, más overhead de activaciones; en la práctica unos 4-6 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,5-2 GB; en 4 bits, en torno a 1 GB (requiere cuantización externa, no incluida en el repo).
- GPU recomendadas: cualquier GPU consumer con 6 GB o más (RTX 3060, RTX 4060, RTX 4090); para despliegue en servidor, A100 o H100 no son necesarias por el tamaño reducido.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6 GB o más.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta endpoints_compatible), llama.cpp u Ollama previa conversión a GGUF, vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia |
|---|---|---|---|---|
| jaydeepb/pythia-1.4b-wildchat-run1 | 1,41 B | no disponible (entrenado a 128 tokens) | Estudio de memorizacion | Apache 2.0 |
| EleutherAI/pythia-1.4b | 1,41 B | 2.048 tokens | Modelo base de investigacion | Apache 2.0 |
| jaydeepb/pythia-1.4b-wildchat-run2 | 1,41 B | no disponible | Validacion del clasificador de memorizacion | Apache 2.0 |

La comparación con modelos de propósito general de tamaño similar no resulta significativa, ya que este checkpoint está optimizado para un experimento de memorización y no para tareas de generación de calidad.

## Limitaciones y advertencias

- No es un modelo de propósito general: su ajuste fino está orientado a inducir memorización, por lo que su calidad como asistente conversacional no está garantizada ni evaluada.
- Riesgo elevado de reproducir literalmente contenido de WildChat, incluyendo posibles datos personales presentes en conversaciones reales de usuarios.
- Sesgos: no documentados, pero heredados del corpus WildChat y del modelo base Pythia, que incluye sesgos de género y estereotipos conocidos en modelos entrenados con The Pile.
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitaciones de contexto: el entrenamiento se realizó con secuencias de 128 tokens, lo que puede degradar el comportamiento en ventanas más largas.
- Idiomas soportados: no documentados; el modelo base Pythia está entrenado principalmente en inglés.
- Licencia Apache 2.0 permite uso comercial, pero el contenido memorizado de WildChat puede acarrear implicaciones legales y de privacidad si se despliega en producción.
- No apto para producción sin auditoría previa de fuga de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/pythia-1.4b-wildchat-run1
- Paper: https://arxiv.org/abs/2611.38437
- Modelo base: https://huggingface.co/EleutherAI/pythia-1.4b
- Dataset WildChat: https://huggingface.co/datasets/allenai/WildChat
