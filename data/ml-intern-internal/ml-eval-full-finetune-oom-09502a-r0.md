# ml-intern-internal/ml-eval-full-finetune-oom-09502a-r0

## Resumen

`ml-eval-full-finetune-oom-09502a-r0` es un ajuste fino supervisado (SFT) de parámetros completos del modelo Qwen/Qwen3-1.7B, publicado por el perfil `ml-intern-internal` dentro del ecosistema de herramientas ML Intern de Hugging Face. El modelo se ha entrenado sobre el conjunto de datos trl-lib/Capybara durante 300 pasos de optimizador, con una longitud máxima de secuencia de 2048 tokens y un batch efectivo de 16, utilizando precisión bf16 y checkpointing de gradientes sobre una única GPU a10g-small. El identificador incluye el sufijo "oom", que sugiere que el experimento estuvo asociado a un fallo de memoria (out of memory) durante el proceso de evaluación o entrenamiento.

Se trata de un artefacto de carácter interno y experimental, orientado a la evaluación de pipelines de ajuste fino más que a un uso en producción. Hereda la arquitectura transformer densa de Qwen3-1.7B, con 1.700 millones de parámetros aproximadamente, y se distribuye bajo licencia Apache 2.0. No cuenta con descargas ni interacciones en el momento de redactar esta ficha, y la model card no documenta resultados de evaluación ni detalles sobre el dataset más allá de la referencia a Capybara.

Su relevancia es limitada fuera del contexto de investigación: sirve como ejemplo reproducible de un flujo SFT completo con TRL (SFTTrainer y SFTConfig v1.19.0) sobre hardware modesto, y como caso de estudio de los compromisos entre longitud de contexto, batch efectivo y memoria disponible en GPUs de gama de entrada para cloud.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-1.7B) |
| Parámetros totales | ~1.700 millones (modelo base Qwen3-1.7B) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens durante el entrenamiento (la del modelo base puede ser mayor; no disponible en la información proporcionada) |
| Tipos de cuantización | no disponible (los pesos se publican presumiblemente en bf16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (heredados del modelo base Qwen3, sin documentar en esta ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato estándar de transformers; no se documenta explícitamente) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso decoder-only con atención causal estándar. El ajuste fino es de parámetros completos (full-parameter SFT), no LoRA ni QLoRA, lo que implica actualizar los ~1.700 millones de parámetros durante el entrenamiento. Se utilizó TRL en su versión 1.19.0 con `SFTTrainer` y `SFTConfig`, sobre el dataset trl-lib/Capybara, un corpus orientado a instrucciones y conversación.

Los hiperparámetros documentados son: 300 pasos de optimizador, `max_length` de 2048 tokens, batch efectivo de 16 (batch por dispositivo 2 con 8 pasos de acumulación de gradientes), tasa de aprendizaje 2e-5, precisión bf16 y checkpointing de gradientes. El entrenamiento se ejecutó en una única instancia a10g-small (GPU con 24 GB de VRAM aproximadamente). No se documenta el número total de tokens procesados, la composición exacta del dataset, ni si hubo fases posteriores de RLHF o DPO. El sufijo "oom" del identificador sugiere que el experimento estuvo vinculado a un fallo de memoria, probablemente durante la evaluación o en una configuración previa.

## Capacidades

- Generación de texto e instrucciones conversacionales, heredadas del ajuste sobre Capybara.
- Razonamiento de un solo turno y multi-turno básico, limitado por la ventana de 2048 tokens vista en entrenamiento.
- Generación de código y respuestas técnicas, en la medida en que el modelo base Qwen3-1.7B las soporte.
- Soporte de tool calling: no documentado en esta ficha; depende de las capacidades del modelo base y no se ha verificado tras el ajuste.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no documentadas; presumiblemente heredadas del modelo base.
- Modo "thinking" o etiquetas think: no documentado en esta ficha.
- Visión y audio: no soportados (modelo de texto).

## Casos de uso

- Reproducción de pipelines SFT: sirve como referencia ejecutable para validar flujos de TRL con `SFTTrainer` sobre GPUs de 24 GB, incluyendo configuración de acumulación de gradientes y checkpointing.
- Estudio de fallos OOM en ajuste fino: el identificador y el contexto del experimento lo convierten en un caso útil para analizar límites de memoria con `max_length` 2048 y batch efectivo 16 en a10g-small.
- Evaluación comparativa de ajustes sobre Qwen3-1.7B: permite contrastar el efecto de un SFT corto (300 pasos) frente al modelo base en tareas de instrucción.
- Generación de respuestas conversacionales en prototipos: adecuado para demos internas de chatbots con contexto moderado, siempre que se validen sesgos y calidad.
- Base para experimentos de alineación posteriores: punto de partida para aplicar DPO o RLHF sobre un checkpoint ya ajustado por SFT.
- Docencia y formación: ejemplo didáctico de entrenamiento full-parameter con hiperparámetros explícitos y hardware asequible.
- Pruebas de integración con transformers: al ser un checkpoint estándar de la librería, sirve para validar pipelines de carga y inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 3,5-4 GB solo para pesos, más overhead de activaciones y KV cache; con contexto de 2048 tokens el consumo práctico se sitúa aproximadamente entre 5 y 7 GB.
- VRAM estimada en cuantización de 8 bits: ~2 GB para pesos; en 4 bits: ~1 GB para pesos (no se distribuyen variantes cuantizadas oficiales).
- GPU recomendadas: A10G, L4, RTX 4090, RTX 3090, A100 para entrenamiento o serving a mayor escala.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, con margen para contexto moderado.
- Opciones de despliegue: transformers con `AutoModelForCausalLM`, vLLM, TGI, llama.cpp u Ollama si se generan pesos GGUF a partir del checkpoint.
- Latencia y throughput: no disponibles; dependen del hardware y del backend. En una RTX 4090 se espera un throughput alto para un modelo de 1,7B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ml-eval-full-finetune-oom-09502a-r0 | ~1,7B | 2048 (entrenamiento) | Apache 2.0 | Hugging Face, 0 descargas | SFT experimental sobre Capybara |
| Qwen/Qwen3-1.7B | ~1,7B | no disponible en esta ficha | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base sin ajuste |
| Otros SFT de Qwen3-1.7B | ~1,7B | variable | Apache 2.0 | Hugging Face | Depende del dataset y los hiperparámetros |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Artefacto interno y experimental: sin descargas, sin evaluación publicada y con un identificador que sugiere un fallo OOM; no recomendado para producción sin validación exhaustiva.
- Sesgos heredados del modelo base Qwen3-1.7B y del dataset Capybara, no auditados en esta ficha.
- Riesgo de alucinación inherente a modelos de 1,7B ajustados con SFT corto (300 pasos).
- Ventana de contexto efectiva limitada a 2048 tokens durante el entrenamiento; no se garantiza un comportamiento correcto más allá de esa longitud.
- Idiomas soportados no documentados; el comportamiento multilingüe puede degradarse respecto al modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No se documentan capacidades de tool calling ni de agente; no asumirlas sin pruebas.
- El dataset Capybara puede contener sesgos de estilo y contenido que se reflejen en las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-full-finetune-oom-09502a-r0
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/trl-lib/Capybara
- Código de entrenamiento: train.py incluido en el repositorio del modelo
- ML Intern: https://hf.co/chat?mode=ml-intern
