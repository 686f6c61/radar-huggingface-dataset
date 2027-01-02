# ml-intern-internal/ml-eval-full-finetune-oom-92a0da-r0

## Resumen

`ml-eval-full-finetune-oom-92a0da-r0` es un ajuste fino supervisado (SFT) de parámetros completos sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por la cuenta interna `ml-intern-internal` dentro del entorno automatizado ML Intern. El modelo resultante es un checkpoint de 1.700 millones de parámetros orientado a conversación, entrenado sobre el split de entrenamiento del dataset trl-lib/Capybara (15.806 conversaciones) durante 300 pasos con longitud de secuencia 2048.

El propósito declarado en la model card es servir como artefacto de evaluación dentro de un flujo automatizado de experimentación: su nombre indica un run de evaluación con fine-tuning completo que terminó en un error de memoria (OOM, out of memory), por lo que debe tratarse como un checkpoint de laboratorio más que como un modelo listo para producción. No se han publicado datos de benchmarks, idiomas soportados ni detalles de arquitectura interna más allá de heredar la del modelo base Qwen3-1.7B.

Su relevancia es limitada fuera del contexto experimental: se publica bajo Apache 2.0, en formato transformers y con compatibilidad con endpoints, lo que permite reproducir el entrenamiento o inspeccionar el efecto de un SFT completo sobre Qwen3-1.7B con el dataset Capybara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-1.7B; detalles internos no disponibles) |
| Parametros totales | 1.700 millones (derivados del modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens usados en entrenamiento; contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato estandar de transformers; no confirmado explicitamente en la model card) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de parámetros completos del checkpoint Qwen/Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parámetros. El entrenamiento se realizó con TRL SFTTrainer en una instancia a10g-small, con precisión bf16, optimizador AdamW fused, tasa de aprendizaje 2e-5, batch efectivo de 16 (1x16 de acumulación) y 300 pasos sobre secuencias de 2048 tokens. El dataset empleado es el split de entrenamiento de trl-lib/Capybara, compuesto por 15.806 conversaciones.

No se indica en la información disponible si hubo fases posteriores de RLHF, DPO u otra optimización de preferencias, ni se especifica la composición detallada del dataset más allá de Capybara. El identificador del run (`oom-92a0da-r0`) sugiere que el proceso de evaluación o de entrenamiento completo sufrió un fallo por falta de memoria en la instancia a10g-small, lo que puede implicar que el checkpoint no completó una evaluación rigurosa.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del ajuste sobre Capybara.
- Razonamiento y respuesta a instrucciones generales según las capacidades del modelo base Qwen3-1.7B (no verificadas en este checkpoint).
- Capacidad de modo "pensamiento" (etiquetas think) potencialmente preservada del Qwen3 base; no confirmada en la model card.
- Soporte de tool calling / function calling: no disponible (depende del modelo base, no verificado tras el SFT).
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Compatibilidad con endpoints de Hugging Face según los tags (`endpoints_compatible`).

## Casos de uso

- Reproducción de experimentos de SFT completo: el checkpoint permite replicar el entrenamiento de Qwen3-1.7B sobre Capybara con los hiperparámetros documentados (300 pasos, lr 2e-5, batch efectivo 16) para validar resultados o investigar fallos OOM en instancias a10g-small.
- Evaluación comparativa de checkpoints: útil como punto de referencia intermedio para comparar el efecto de diferentes configuraciones de SFT sobre el mismo modelo base y dataset.
- Generación de respuestas conversacionales en prototipos: al estar ajustado sobre Capybara, puede emplearse en demos de chat de una sola réplica o multi-turno corto, siempre que se valide la tasa de alucinación experimenalmente.
- Estudio de degradación o regresión de capacidades: al ser un run que terminó en OOM, puede utilizarse para analizar cómo un entrenamiento incompleto o fallido afecta al rendimiento respecto a Qwen3-1.7B original.
- Integración en pipelines de evaluación automatizada mediante endpoints compatibles de Hugging Face.
- Base para ajustes posteriores: al heredar la licencia Apache 2.0 y los pesos del modelo base, puede servir como punto de partida para SFT adicional o инструкcciones específicas de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 3,4 GB solo para pesos (1,7B x 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda al menos 6-8 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 1-2 GB, aunque los tipos de cuantización concretos no están documentados.
- GPU recomendadas para inferencia: RTX 3090, RTX 4090, A10G, A100 o superiores; cabe en GPUs de consumo con 8 GB o más en bf16.
- Entrenamiento observado: se realizó en una a10g-small, lo que confirma que el SFT completo cabe en una GPU de 24 GB, aunque el run terminó en OOM en la fase de evaluación o entrenamiento.
- Opciones de despliegue: transformers (biblioteca declarada), vLLM, TGI, llama.cpp u Ollama si se generan pesos GGUF (no disponibles en el repositorio según la información).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ml-eval-full-finetune-oom-92a0da-r0 | 1.700 M | 2048 (entrenamiento) | sin benchmarks publicados | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1.700 M | no disponible en esta ficha | benchmarks oficiales de Qwen no incluidos | Apache 2.0 | Hugging Face |
| Otros SFT de Qwen3-1.7B sobre Capybara | 1.700 M | 2048 | no disponible | Apache 2.0 | según autor |

La comparativa con alternativas concretas no está disponible en la información proporcionada; el único punto de referencia directo es el modelo base Qwen3-1.7B del que deriva.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real frente al modelo base es desconocido.
- El identificador del run incluye "oom", lo que sugiere un fallo de memoria durante la evaluación o el entrenamiento; el checkpoint podría no representar el estado final previsto.
- Al estar ajustado sobre Capybara (15.806 conversaciones), el modelo puede sobreajustarse al estilo y dominio de ese dataset.
- No se documentan idiomas soportados; el comportamiento multilingüe es incierto.
- No hay información sobre sesgos, seguridad o filtrado de contenido del dataset de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B impone sus propios términos que deben revisarse por separado.
- La longitud de contexto empleada en entrenamiento (2048) es baja; no se confirma el contexto nativo del modelo base tras el ajuste.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-full-finetune-oom-92a0da-r0
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset: https://huggingface.co/datasets/trl-lib/Capybara
- ML Intern (chat): https://hf.co/chat?mode=ml-intern
