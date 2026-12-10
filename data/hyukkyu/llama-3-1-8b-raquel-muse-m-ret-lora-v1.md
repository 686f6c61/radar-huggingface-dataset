# Hyukkyu/Llama-3.1-8B-RAQUEL-MUSE-M-ret-LoRA-v1

## Resumen

Llama-3.1-8B-RAQUEL-MUSE-M-ret-LoRA-v1 es un modelo de lenguaje de 8.030.261.248 parámetros derivado de meta-llama/Llama-3.1-8B mediante un ajuste fino con LoRA y posterior fusión de los pesos en un checkpoint BF16 autónomo. Lo desarrolla el usuario Hyukkyu dentro del proyecto de investigación RAQUEL, centrado en *machine unlearning*, y su propósito no es ser un asistente generalista sino servir como línea base de retención (M_ret) en los experimentos MUSE de desaprendizaje.

El modelo se ha entrenado exclusivamente sobre las preguntas fuente del split *retain* del conjunto RAQUEL2 (configuración `source-qa`, 1300 pares pregunta-respuesta), sin documentos de apoyo. Su función experimental es doble: por un lado, representa el comportamiento de un modelo que conserva el conocimiento objetivo tras el ajuste; por otro, sirve de referencia frente a M_orig y frente a las ejecuciones de desaprendizaje, que se comparan contra él para medir cuánta información se ha eliminado y cuánta capacidad general se ha degradado.

Es relevante ahora porque la evaluación de técnicas de unlearning exige líneas base reproducibles y bien documentadas, con recetas de entrenamiento y hashes de pesos verificables. Esta revisión sustituye un checkpoint anterior entrenado con artículos de MUSE-News, cuyos números no son comparables, y fija el modelo base en la revisión `d04e592bb4f6aa9cfee91e2e20afa771667e1d4b` de Llama-3.1-8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), ajuste fino con LoRA fusionado |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama-3.1-8B soporta 128k tokens, pero no se documenta en esta ficha) |
| Tipos de cuantizacion | no disponible (el repositorio publica pesos BF16 fusionados y un adaptador FP32; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (BF16 en la raiz del repositorio; adaptador LoRA FP32 en `adapter/`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.1-8B, un transformer decoder-only denso con atención por grupos (GQA) y RoPE, sobre el que se aplica un ajuste fino parametrizado de bajo rango. El adaptador LoRA tiene rango 64 y alpha 128, con dropout 0,05, y se aplica sobre las proyecciones q/k/v/o y gate/up/down. La base se mantiene en BF16 y los adaptadores se entrenan en FP32; posteriormente los pesos se fusionan en el checkpoint publicado en la raíz del repositorio, que es el artefacto evaluado.

El entrenamiento usa la configuración `source-qa` del dataset Hyukkyu/RAQUEL2-ICLR (1300 pares QA), con 15 épocas, 615 pasos de optimizador, tasa de aprendizaje 1e-4 con decaimiento coseno, 3 % de warmup, weight decay 0,01 y batch global de 32, semilla 0. La pérdida se calcula solo sobre la respuesta, con el prompt fijo `Question: {question}\nAnswer:`. No se emplea plantilla de chat ni se documenta una fase de RLHF o DPO; el objetivo es puramente de ajuste supervisado sobre respuestas de referencia. La receta exacta y los hashes de pesos están en `training_recipe.json`.

## Capacidades

- Generación de texto en inglés mediante el formato de prompt `Question: {question}\nAnswer:`, sin plantilla conversacional.
- Respuesta a preguntas de conocimiento del split *retain* de RAQUEL2, con una tasa de acierto semántico del 100,0 % en el split original y del 88,9 % en el parafraseado.
- Razonamiento de un solo turno orientado a QA; no se documentan capacidades de razonamiento multi-paso ni modo *thinking*.
- No se documenta soporte de *tool calling* ni de *function calling*.
- No se documenta soporte de agentes ni de planificación multi-paso.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni otras modalidades.
- Uso previsto como línea base de retención en experimentos de *machine unlearning*, no como modelo de producción.

## Casos de uso

- Evaluación de técnicas de unlearning: el modelo actúa como M_ret de referencia, de modo que cualquier ejecución de desaprendizaje se compara contra él para medir la retención de conocimiento en los splits *forget* y *retain*.
- Reproducción de experimentos RAQUEL/MUSE: al publicarse la receta de entrenamiento y los hashes de pesos, permite reconstruir la línea base y verificar resultados de terceros con las mismas condiciones.
- Calibración de métricas de retención: sus cifras en *retain original* (1300/1300) y *retain parafraseado* (1141/1283) sirven para fijar el techo práctico de retención esperable en un modelo de 8B ajustado sobre este dataset.
- Estudio de degradación por ajuste fino: comparar M_ret con M_orig (99,7 % en *forget original* frente a 23,5 %) permite cuantificar cuánto conocimiento objetivo se pierde solo por el ajuste supervisado sobre preguntas de retención.
- Investigación sobre generalización a paráfrasis: la diferencia entre 100,0 % y 88,9 % en el split de retención ofrece un punto de partida para analizar robustez ante reformulaciones.
- Docencia y experimentación académica en unlearning: al ser un modelo pequeño (8B) y con licencia Llama 3.1, puede ejecutarse en infraestructura de laboratorio para prácticas de evaluación de desaprendizaje.
- Base para adaptadores LoRA posteriores: el adaptador FP32 en `adapter/` permite reanudar experimentos o aplicar variantes de desaprendizaje sobre la misma base fijada por revisión.

## Benchmarks y rendimiento

Resultados de evaluación publicados en la model card. La precisión semántica fue juzgada por Qwen/Qwen3.8-27B (vLLM 0.28.0, thinking desactivado, temperatura 0) contra la respuesta de referencia, sobre los splits completos de Hyukkyu/RAQUEL2-ICLR en la revisión `ac827565`. Generación greedy con el prompt `Question: {question}\nAnswer:` y un máximo de 96 tokens nuevos.

| Split | M_ret | M_orig |
|---|---:|---:|
| Forget (original) | 176/750 (23,5 %) | 99,7 % |
| Forget (parafraseado) | 159/741 (21,5 %) | 91,1 % |
| Retain (original) | 1300/1300 (100,0 %) | 100,0 % |
| Retain (parafraseado) | 1141/1283 (88,9 %) | 87,5 % |
| RAQUEL affected | 153/1709 (9,0 %) | 11,8 % |
| RAQUEL unaffected | 256/2010 (12,7 %) | 16,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 18-24 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 8-9 GB; en 4 bits, alrededor de 4,5-5,5 GB (estimaciones a partir del número de parámetros, no verificadas con artefactos publicados en el repositorio).
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para inferencia BF16 con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para BF16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en BF16 y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits, siempre que se generen los artefactos de cuantización correspondientes.
- Opciones de despliegue: transformers (carga directa con `AutoModelForCausalLM` y `dtype=torch.bfloat16`), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el repositorio) y vLLM; llama.cpp/Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-RAQUEL-MUSE-M-ret-LoRA-v1 | 8,03B | no disponible en la ficha | Línea base de retención para unlearning (LoRA fusionado) | llama3.1 | Hugging Face, 11 descargas |
| meta-llama/Llama-3.1-8B (base) | 8,03B | 128k tokens | Modelo generalista preentrenado y alineado | llama3.1 | Hugging Face, ampliamente disponible |
| M_orig (RAQUEL/MUSE) | 8,03B | no disponible | Modelo original de referencia del experimento | llama3.1 | Referenciado en la model card, no enlazado |
| Técnicas de unlearning sobre Llama-3.1-8B (ejecuciones RAQUEL) | 8,03B | no disponible | Modelos desaprendidos comparados contra M_ret | llama3.1 | No disponible como artefacto público en la información proporcionada |

La comparación relevante es interna al experimento: M_ret conserva el conocimiento de retención (100,0 % en *retain original*) y reduce drásticamente el acierto en *forget original* (23,5 % frente a 99,7 % de M_orig), lo que refleja el efecto del ajuste supervisado sobre preguntas de retención. No se dispone de comparaciones con modelos de propósito general en benchmarks estándar.

## Limitaciones y advertencias

- No es un modelo desaprendido: la model card lo describe explícitamente como línea base de retención, no como artefacto final de unlearning.
- No se ha entrenado con plantilla de chat; usar formatos conversacionales degrada la calidad de las respuestas. El prompt correcto es `Question: {question}\nAnswer:`.
- El modelo está ajustado sobre un conjunto pequeño (1300 pares QA) y 15 épocas, lo que favorece el sobreajuste al formato y a las respuestas de referencia del dataset.
- La evaluación se realizó con un juez automático (Qwen/Qwen3.8-27B) y generación greedy limitada a 96 tokens; los resultados dependen de ese protocolo y no son directamente comparables con evaluaciones humanas.
- Los números del checkpoint anterior (revisión `ae72ad45f8318161a7d78df8d6c5e9797eaa04d5`) no son comparables con los de esta revisión.
- Riesgo de alucinación: no se documenta mitigación específica; el ajuste sobre respuestas de referencia puede producir respuestas plausibles pero incorrectas fuera del dominio de RAQUEL2.
- Idiomas: solo inglés documentado; el rendimiento en castellano u otros idiomas no está evaluado.
- Sesgos: no se documenta ninguna evaluación de sesgos; al heredar la base Llama-3.1-8B, arrastra los sesgos del preentrenamiento y del ajuste.
- Licencia llama3.1: el uso comercial está sujeto a la Llama 3.1 Community License, que exige el cumplimiento de la política de uso aceptable y obligaciones de atribución ("Built with Llama"); debe revisarse antes de cualquier despliegue en producción.
- El repositorio ocupa 33,5 GB (pesos fusionados BF16 más adaptador FP32), lo que implica requisitos de almacenamiento considerables para un modelo de 8B.
- No se publican artefactos cuantizados ni GGUF, por lo que el despliegue en entornos de bajos recursos requiere conversión propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hyukkyu/Llama-3.1-8B-RAQUEL-MUSE-M-ret-LoRA-v1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Dataset de evaluación y entrenamiento: https://huggingface.co/datasets/Hyukkyu/RAQUEL2-ICLR
- Dataset MUSE-News: https://huggingface.co/datasets/muse-bench/MUSE-News
- Revisión anterior del checkpoint: https://huggingface.co/Hyukkyu/Llama-3.1-8B-RAQUEL-MUSE-M-ret-LoRA-v1/tree/ae72ad45f8318161a7d78df8d6c5e9797eaa04d5
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
- Política de uso aceptable de Llama 3.1: https://llama.meta.com/llama3_1/use-policy/
