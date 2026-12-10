# dougalldeepmind/2026-12-10-qwen36-0-da-glm-15-noagent

## Resumen

El repositorio `dougalldeepmind/2026-12-10-qwen36-0-da-glm-15-noagent` contiene un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base `Qwen/Qwen3.6-27B` (revision `8f33b98937c6031bb49e713dee3e8e185aafd26f`). No se trata de un modelo completo, sino de un conjunto de pesos delta en formato PEFT LoRA que deben cargarse sobre el modelo base para su uso. El autor es el usuario de Hugging Face `dougalldeepmind`, y el experimento se generó el 10 de diciembre de 2026 con semilla 0.

El adaptador forma parte de una receta de entrenamiento reproducible (recipe `sft`, mixture `da-glm-15-noagent`) vinculada al repositorio de código `Lessons_from_constituitional_AFT`. Según la model card, el entrenamiento se realizó durante 1 época con 138 pasos de optimizador, learning rate 1e-4, batch size efectivo de 16 (batch 1 con acumulación de gradiente 16) y una longitud máxima de secuencia de 8192 tokens. El rango LoRA es 64, con alpha 128 y dropout 0.05.

La relevancia de esta ficha es limitada: el repositorio tiene 0 descargas y 0 likes, no declara licencia ni idiomas, y no incluye resultados de benchmarks ni una model card convencional con descripción de capacidades. La información disponible permite documentar la configuración de entrenamiento y el linaje técnico, pero no validar su rendimiento. Cualquier evaluación práctica requiere cargar el adaptador sobre Qwen3.6-27B y ejecutar pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.6-27B; la arquitectura del modelo base no se detalla en la informacion disponible |
| Parametros totales | No disponible (el adaptador ocupa 1.3 GB en safetensors; los parametros del modelo base no se confirman en la informacion proporcionada) |
| Parametros activos | No aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 8192 tokens (max_seq_len de entrenamiento); el contexto nativo del modelo base no se especifica |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PEFT LoRA adapter en safetensors + tokenizer + train_config.yaml + training_meta.json |
| Rango LoRA / alpha / dropout | 64 / 128 / 0.05 |
| Epocas / pasos de optimizador | 1.0 / 138 |
| Learning rate | 1e-4 |
| Batch size / grad accum | 1 / 16 |
| Precisión de entrenamiento | No disponible |
| Modelo base | Qwen/Qwen3.6-27B @ 8f33b98937c6031bb49e713dee3e8e185aafd26f |
| Dataset de entrenamiento | dougalldeepmind/2026-12-10-da-glm-15-noagent-mix @ 8cc9d2ce17280c293beb0c3082f60d82238d8ba5 (mixture.jsonl) |
| Semilla | 0 |
| Fecha de generacion | 2026-12-10 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango (r=64, alpha=128, dropout=0.05) aplicado sobre Qwen3.6-27B. No se describe en la informacion disponible la arquitectura interna del modelo base (número de capas, dimensiones, mecanismo de atención, uso de MoE o atención lineal). El adaptador se entrena con receta SFT, 1 época, 138 pasos de optimizador, learning rate 1e-4, batch efectivo 16 y longitud máxima de secuencia 8192 tokens. La agregación de pérdida es `seq-mean-token-mean` con dynamic batching de presupuesto 8000 tokens.

El conjunto de datos es una mezcla denominada `da-glm-15-noagent`, publicada como `mixture.jsonl`. No se especifica el número total de tokens, la composición del dataset, ni si hubo fases de RLHF o DPO. La model card menciona que el adaptador hereda una "constitution" de los datos de entrenamiento, pero no la declara explícitamente. El flag `thinking: true` en la configuración sugiere que el entrenamiento incluyó datos con etiquetas think, aunque no se detalla el formato exacto. La reproducibilidad está soportada por `train_config.yaml` y `training_meta.json`, que permiten relanzar el entrenamiento con `uv run train --config train_config.yaml`.

## Capacidades

- Generación de texto y razonamiento: al estar construido sobre Qwen3.6-27B, se espera que herede las capacidades del modelo base, pero no se documentan evaluaciones específicas del adaptador.
- Modo thinking: la configuración de entrenamiento incluye `thinking: true`, lo que indica que el adaptador fue ajustado con datos que emplean etiquetas think para razonamiento explícito.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el nombre del mixture (`noagent`) sugiere que el entrenamiento excluyó datos de agentes, pero no se confirma.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio): no disponibles.

## Casos de uso

- Investigación sobre ajuste fino con LoRA: el adaptador sirve como ejemplo reproducible de una receta SFT con parámetros documentados (rango, alpha, learning rate, pasos) para estudiar el efecto del ajuste sobre Qwen3.6-27B.
- Experimentos de razonamiento con modo thinking: dado que la configuración activa `thinking: true`, puede emplearse para comparar respuestas del modelo base frente al adaptador en tareas que requieren cadenas de razonamiento explícitas.
- Reproducción de experimentos: gracias a `train_config.yaml` y `training_meta.json`, un equipo puede relanzar el entrenamiento y verificar la reproducibilidad del pipeline.
- Evaluación de mezclas de datos: el dataset `da-glm-15-noagent-mix` permite analizar cómo una mezcla concreta afecta al comportamiento del modelo base en dominios específicos.
- Base para ajustes posteriores: al ser un adaptador LoRA, puede combinarse o compararse con otros adaptadores sobre el mismo modelo base en estudios de composición de adaptadores.
- Docencia y formación: útil como caso práctico de entrenamiento SFT con PEFT, mostrando la estructura de artefactos (adaptador, tokenizer, configuración resuelta, metadatos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 1.3 GB, pero requiere cargar el modelo base Qwen3.6-27B. Con cuantización de 4 bits, el modelo base necesitaría aproximadamente 14-16 GB de VRAM; en FP16, en torno a 54 GB. Estas cifras son estimaciones generales para un modelo de ese tamaño, no datos publicados en la información proporcionada.
- GPU recomendadas: para FP16, A100 80 GB o H100; para cuantización 4/8 bits, RTX 4090 (24 GB) o A6000 (48 GB) podrían ser suficientes para el modelo base, aunque no se confirma compatibilidad del adaptador con cuantización.
- Cabe en GPU de consumo: probablemente en RTX 4090 con cuantización de 4 bits, pero no está verificado en la información disponible.
- Opciones de despliegue: PEFT + Transformers para cargar el adaptador; vLLM y TGI no documentados para este adaptador; llama.cpp/Ollama requerirían conversión a GGUF, no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| dougalldeepmind/2026-12-10-qwen36-0-da-glm-15-noagent | Adaptador LoRA sobre Qwen3.6-27B | 8192 (entrenamiento) | No disponible | Hugging Face, 0 descargas | Adaptador SFT, sin benchmarks |
| Qwen/Qwen3.6-27B (modelo base) | No confirmado en la informacion | No disponible | No disponible en la informacion | Hugging Face | Modelo base sobre el que se aplica el adaptador |
| Otros adaptadores LoRA sobre Qwen | Variable | Variable | Variable | Hugging Face | No se dispone de comparaciones directas en la informacion |

No se dispone de datos de rendimiento comparativo entre este adaptador y alternativas, por lo que la comparativa se limita a la relación con el modelo base.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifica licencia, lo que impide determinar si el uso comercial está permitido.
- Sin benchmarks ni evaluaciones: no hay métricas que respalden el rendimiento del adaptador frente al modelo base.
- Idiomas no declarados: no se confirma qué idiomas cubre el ajuste.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan mitigaciones específicas.
- Sesgos: no se documentan sesgos conocidos ni evaluación de seguridad.
- Dependencia del modelo base: el adaptador no es autónomo; requiere Qwen3.6-27B en la revisión indicada, lo que añade requisitos de hardware y gestión de versiones.
- Contexto limitado a 8192 tokens en entrenamiento: secuencias más largas pueden degradar el comportamiento.
- Posible exclusión de datos de agentes: el nombre del mixture (`noagent`) sugiere que no se entrenó con trayectorias de agentes, lo que limitaría su uso en flujos agénticos.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria.
- La model card no sigue el formato estándar y no describe capacidades ni limitaciones del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/dougalldeepmind/2026-12-10-qwen36-0-da-glm-15-noagent
- Dataset de mezcla: https://huggingface.co/datasets/dougalldeepmind/2026-12-10-da-glm-15-noagent-mix
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio de código: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT.git (commit 46ffa2eb0bdf680e5d490eaeb8b1b3047e09d36a)
