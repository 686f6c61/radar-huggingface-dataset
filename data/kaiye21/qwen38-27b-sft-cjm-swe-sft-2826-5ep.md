# kaiye21/qwen38-27b-sft-cjm-swe-sft-2826-5ep

## Resumen

Qwen3.8-27B SFT · cjm-swe-sft-2826 es un checkpoint intermedio de ajuste fino supervisado (SFT) publicado por el usuario kaiye21 sobre el modelo base Qwen3.8-27B-text. No se trata de un modelo nuevo entrenado desde cero, sino de una instantánea del paso 300 de un entrenamiento de 725 pasos (5 épocas) orientado a tareas de ingeniería de software, derivado del dataset junming/cjm-swe-sft-2826-20261011-715e8cce. El autor lo publica como artefacto de investigación con pesos y métricas agregadas de entrenamiento, sin model card comercial ni garantías de calidad downstream.

El modelo conserva la arquitectura del base Qwen3.8-27B-text (familia Qwen3.5, tag `qwen3_5_text`), con 27.320.697.856 parámetros totales en formato safetensors BF16 y un tamaño de repositorio de 54,7 GB. Incluye la cabeza MTP (multi-token prediction) original del modelo base, congelada durante este SFT, lo que permite decodificación especulativa en runtimes que soporten MTP de Qwen.

Su relevancia es acotada: se trata de un checkpoint intermedio con 57 descargas y sin benchmarks downstream publicados. Resulta útil para quien quiera reproducir o inspeccionar el proceso de SFT sobre Qwen3.8-27B en dominios de software engineering, o como punto de partida para ajustes posteriores, pero no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5-text), con cabeza MTP |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | 262.144 tokens (longitud de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (repo solo en safetensors BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (modelo principal + model-mtp-base.safetensors) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B-text y se ajusta con SFT de parámetros completos usando Megatron-Bridge. El entrenamiento se ejecutó en 8 GPUs con TP 2, PP 1, CP 4 (p2p) y DP 1, en BF16 con FlashAttention, longitud de secuencia de 262.144 tokens y empaquetado offline. El batch global fue de 4 con micro-batch 1 y 4 pasos de acumulación de gradiente. El optimizador fue Adam (β₁ 0,9, β₂ 0,999, weight decay 0,01, clipping 3,0) con learning rate de 5e-6 a 5e-7, decaimiento coseno y 15 pasos de warmup. Se completaron 5 épocas, 725 pasos de optimizador y 145 pasos por época, con evaluación cada 15 pasos y checkpoints cada 50 pasos. La supervisión fue assistant-only, alineada con las máscaras de pérdida del dataset original.

El dataset de origen es junming/cjm-swe-sft-2826-20261011-715e8cce, del que se retuvieron roles y texto de los mensajes. Se separaron grupos completos de `instance_id` con semilla 42, resultando en 2.685 trayectorias de entrenamiento sobre 407 instancias y 141 de validación sobre 23 instancias. El checkpoint publicado corresponde al paso 300, el más cercano al mínimo de pérdida de validación registrado en el paso 285 (0,25390); en el paso 300 la pérdida de validación fue 0,27462 y la de entrenamiento 0,21769. La cabeza MTP se exportó con 15 tensores intactos en model-mtp-base.safetensors, comparte embeddings con el modelo principal y no se entrenó en este SFT.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del base Qwen3.8-27B-text.
- Ajuste específico para tareas de ingeniería de software (resolución de issues, edición de código, trayectorias de agente), dado el dataset de origen.
- Soporte de decodificación especulativa mediante la cabeza MTP incluida, en runtimes compatibles con MTP de Qwen.
- Razonamiento multi-paso y uso de herramientas: presumiblemente heredado del base, aunque no se documenta explícitamente en la model card.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no documentado en la información proporcionada.

## Casos de uso

- Investigación sobre SFT en dominios de software: el checkpoint permite estudiar la evolución de la pérdida y el efecto del ajuste sobre tareas SWE sin necesidad de reentrenar, comparando con el base y con checkpoints posteriores.
- Reproducción de experimentos: los artefactos publicados (train.log, loss.csv, training_config.yaml) permiten replicar la configuración de Megatron-Bridge con TP 2, CP 4 y secuencia de 262.144 tokens.
- Punto de partida para ajustes posteriores: al ser un checkpoint intermedio con cabeza MTP congelada, sirve como inicialización para SFT adicional o DPO en dominios específicos.
- Evaluación de decodificación especulativa: la cabeza MTP exportada permite medir ganancias de throughput en runtimes con soporte de MTP de Qwen frente a decodificación autoregresiva estándar.
- Generación de parches de código en pipelines internos: con contexto de hasta 262.144 tokens, puede procesar repositorios o trazas largas en tareas de edición, siempre con validación humana y tests automatizados.
- Análisis de trayectorias de agente: útil para inspeccionar cómo el modelo reproduce patrones de resolución de issues del dataset cjm-swe-sft-2826, en entornos de investigación y no de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las cifras de pérdida son diagnósticos de entrenamiento y que no se reporta ninguna puntuación downstream.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 54,6 GB solo para pesos (27,32 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV.
- En FP8: alrededor de 27 GB de pesos; en cuantizaciones de 4 bits: en torno a 14-16 GB, aunque no se distribuyen pesos cuantizados en el repo.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para BF16 sin cuantizar; múltiples RTX 4090 (24 GB) requieren tensor parallelism o cuantización agresiva.
- Cabe en GPU de consumo solo con cuantización a 4-8 bits y suficiente VRAM agregada (por ejemplo, 2× RTX 4090 en 4 bits), no en una sola GPU de 24 GB en BF16.
- Opciones de despliegue: transformers (librería declarada), vLLM o SGLang con soporte de MTP de Qwen para decodificación especulativa; llama.cpp/Ollama requerirían conversión a GGUF, no incluida en el repo.
- Latencia y throughput: no disponibles; dependen del hardware y de si se activa la cabeza MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kaiye21/qwen38-27b-sft-cjm-swe-sft-2826-5ep | 27,32 B | 262.144 (entrenamiento) | no publicado | no disponible | Hugging Face, 57 descargas |
| Qwen3.8-27B-text (base) | ~27 B | no disponible en esta ficha | no disponible | no disponible | referencia del autor, no verificada |
| Alternativas de ~27-32 B en código abierto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de modelos comparables en la información proporcionada; la comparativa con el base y con alternativas de tamaño similar queda pendiente de consulta directa a sus respectivas model cards.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 300 de 725): no es el modelo final del entrenamiento y puede presentar calidad inferior a un checkpoint convergido.
- Sin benchmarks downstream: no hay evidencia publicada de rendimiento en tareas reales; las cifras de pérdida (0,25390 en validación, 0,27462 en el paso guardado) no son comparables con métricas de evaluación estándar.
- Licencia no disponible: no se puede asumir uso comercial; debe contactarse con el autor o verificarse la licencia del base Qwen3.8-27B-text.
- Idiomas no declarados: el soporte multilingüe no está documentado y el dataset de SFT parece centrado en inglés técnico.
- Riesgo de alucinación inherente a modelos de 27 B sin RLHF documentado en este SFT; la supervisión fue solo SFT, sin DPO ni preferencias.
- Dataset pequeño y sesgado: 2.685 trayectorias sobre 407 instancias de un único dataset SWE; el modelo puede sobreajustar a los patrones de ese corpus.
- La cabeza MTP está congelada y no entrenada; su utilidad para decodificación especulativa depende de que el runtime la soporte correctamente.
- Tamaño de repo de 54,7 GB en BF16: requiere hardware significativo y no hay versiones cuantizadas publicadas.
- Publicado por un usuario individual (kaiye21) con 0 likes y 57 descargas: sin validación comunitaria ni mantenimiento garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaiye21/qwen38-27b-sft-cjm-swe-sft-2826-5ep
- Dataset de origen: https://huggingface.co/datasets/junming/cjm-swe-sft-2826-20261011-715e8cce/tree/3cffd2c82a0485362ffb81678322995c08742c6e
- Artefactos de entrenamiento en el repo: train.log, loss.csv, training_config.yaml, loss.png, model-mtp-base.safetensors
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
