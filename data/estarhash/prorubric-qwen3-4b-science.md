# EstarHash/ProRubric-Qwen3-4B-Science

## Resumen

ProRubric-Qwen3-4B-Science es un checkpoint de ajuste fino mediante aprendizaje por refuerzo de Qwen/Qwen3-4B, publicado por EstarHash y desarrollado por el equipo de investigación del paper "Scoring Higher, Answering Worse: Mitigating Reward Hacking in Rubric-Based RL via Protocol-Level Rubrics" (ICLR 2027, arXiv:2609.38847). El modelo aplica la metodología ProRubric, basada en dimensiones de rúbrica conjuntivas a nivel de protocolo con cláusulas explícitas de fallo, para mitigar el *reward hacking* que aparece cuando se alinea un modelo con recompensas basadas en rúbricas.

Con 4.022.468.096 parámetros (aproximadamente 4 mil millones) y arquitectura Qwen3, el modelo está especializado en el dominio científico y se presenta como un caso de estudio reproducible: semilla 42, paso de RL 300, entrenado con PPO/GRPO mediante `verl` v0.8.0. Su relevancia radica en que aborda un problema acuciante en el alineamiento contemporáneo: las rúbricas de evaluación pueden premiar respuestas que puntúan alto sin ser correctas, y ProRubric demuestra cómo rediseñar las rúbricas para evitarlo.

Es un modelo de reciente creación (noviembre de 2026, actualizado en diciembre de 2026), con un uso muy limitado en el Hub (49 descargas, 0 likes), orientado a investigadores que quieran reproducir o extender el método de alineamiento, más que a un despliegue comercial masivo. Licencia Apache 2.0 y formato de pesos safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, decoder-only) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ/BnB no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3-4B, un transformer decoder-only de 4.022.468.096 parámetros. Sobre esa base se aplica ProRubric, un método de *reinforcement learning* descrito en el paper con arXiv:2609.38847. El entrenamiento se hizo con PPO/GRPO a través de la librería `verl` v0.8.0, en la semilla 42 y hasta el paso 300 de RL, sobre un dominio científico.

La innovación clave de ProRubric es el diseño de rúbricas "protocol-level conjunctive": se combinan dimensiones de rúbrica de forma conjuntiva y se añaden cláusulas explícitas de fallo para penalizar respuestas que cumplen los criterios superficiales pero no la corrección sustantiva. El objetivo declarado es evitar el comportamiento descrito en el título del paper, "Scoring Higher, Answering Worse": modelos que maximizan la puntuación de la rúbrica empeorando la calidad real de la respuesta. No se detallan en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset ni si además se aplicó RLHF o DPO convencional.

## Capacidades

- Generación de texto de dominio general, con un ajuste específico hacia preguntas y tareas científicas.
- Razonamiento y resolución de problemas científicos, orientado por la mitiga del *reward hacking* en rúbricas.
- Hereda las capacidades del base Qwen3-4B; la información disponible no detalla un inventario ampliado de habilidades.
- Soporte de *thinking mode* y etiquetas think: no disponible en la información proporcionada.
- *Tool calling* / *function calling*: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles; el pipeline del Hub es `reinforcement-learning`.

## Casos de uso

- Investigación en alineamiento y *reward hacking*: reproducir el experimento del paper (semilla 42, paso 300) y comparar con checkpoints intermedios para estudiar cómo evolucionan la puntuación de rúbrica y la calidad de la respuesta.
- Experimentos de RL con `verl`: usar este checkpoint como estado de partida o referencia en pipelines de PPO/GRPO sobre dominios científicos, aprovechando que la configuración de entrenamiento está documentada.
- Evaluación de metodologías de rúbricas: actuar como *baseline* frente a modelos alineados con rúbricas convencionales, para medir la brecha entre puntuación y corrección.
- Educación y asistencia científica de bajo coste: con 4B de parámetros cabe en GPUs consumer, por lo que puede servir para prototipos de tutores o asistentes de preguntas científicas en entornos con recursos limitados.
- Generación de respuestas explicativas con trazas reproducibles: en investigación docente o de evaluación, para analizar por qué un modelo puntúa alto o bajo en dimensiones concretas.
- *Fine-tuning* posterior: al estar en safetensors y bajo Apache 2.0, sirve como punto de partida para ajustes adicionales en nichos científicos (física, química, biología) sin restricciones de licencia comerciales.
- Benchmarking interno de alineamiento: integrar el modelo en una batería interna de evaluations para detectar si nuevas rúbricas inducen comportamiento oportunista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card solo referencia el paper asociado (arXiv:2609.38847), pero no incluye tablas de MMLU, GSM8K, HumanEval ni métricas similares en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: ~8-9 GB en FP16/BF16; ~4-5 GB en cuantización de 8 bits; ~2,5-3 GB en cuantización de 4 bits (estimaciones basadas en 4B parámetros, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100, L40S para inferencia de servidor; RTX 4090, RTX 3090 y GPUs consumer con 12-16 GB para FP16.
- Cabe en GPU consumer: sí, en tarjetas con al menos 8 GB para FP16 y desde 6 GB en cuantizaciones de 4-8 bits; también es viable en CPU con llama.cpp si se generan cuantizaciones GGUF.
- Opciones de despliegue: vLLM, Hugging Face TGI, llama.cpp y Ollama (estas dos últimas requieren convertir a GGUF, ya que el repositorio contiene safetensors), y transformers con `AutoModelForCausalLM`.
- Latencia y throughput: no disponible; depende de la GPU, el tipo de cuantización y la longitud de contexto efectiva.
- Tamaño del repositorio en el Hub: 8,1 GB, coherente con pesos en safetensors en precisión de 16 bits.

## Comparativa con modelos similares

| Modelo | Paramtros | Contexto | Dominio/origen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProRubric-Qwen3-4B-Science | 4,02B | no disponible | RL con ProRubric sobre Qwen3-4B | apache-2.0 | Hugging Face (EstarHash) |
| Qwen/Qwen3-4B | ~4B | no disponible en la información | Base generalista | apache-2.0 (según metadatos del base) | Hugging Face |
| Otros checkpoints de RL sobre Qwen3-4B | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos alineados por rúbricas de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas concretas de la misma categoría (RL sobre rúbricas para mitigar *reward hacking* a ~4B) no está disponible en la información proporcionada. El único comparador claro es su modelo base Qwen/Qwen3-4B, del que hereda arquitectura y tamaño; la contribución de ProRubric es el ajuste por RL, sin datos públicos de benchmarks para cuantificar la mejora en esta ficha.

## Limitaciones y advertencias

- Sesgos: no disponibles en la información proporcionada; herencia esperable de los sesgos del base Qwen3-4B.
- Riesgo de alucinación: presente como en cualquier transformer de 4B; el ajuste por RL sobre rúbricas científicas no elimina el riesgo y, según el propio paper, el objetivo es precisamente mitigar el caso en que la puntuación sube mientras la corrección baja.
- Limitación de contexto e idioma: la longitud de contexto y los idiomas efectivamente soportados no están documentados en la información disponible; no asumir más de lo que garantice el base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos y condiciones del base Qwen3-4B y las condiciones de la librería `verl` empleada en el entrenamiento.
- Caveat de producción: es un checkpoint de investigación con una única semilla y un único paso de RL (paso 300, semilla 42); no hay garantías de estabilidad ni de rendimiento fuera del dominio científico.
- Metadatos incompletos: no se publican cuantizaciones (GGUF, AWQ, GPTQ) ni configuración de contexto; el uso en producción exigiría validar contexto máximo y comportamiento con `tokenizer` propio.
- Adopción muy baja en el Hub (49 descargas, 0 likes): no existe evidencia comunitaria de calidad ni de comportamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EstarHash/ProRubric-Qwen3-4B-Science
- Paper (ICLR 2027, OpenReview): https://openreview.net/forum?id=hNBtS0z51X
- Paper (arXiv): https://arxiv.org/abs/2609.38847
- Código: https://github.com/Estrellajer/ProRubric
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
