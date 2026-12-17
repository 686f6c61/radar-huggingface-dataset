# Jeesup/svd-safety-llama2_7b_chat_up_svdllm_seed42_finetuned_keep_0p50

## Resumen

`svd-safety-llama2_7b_chat_up_svdllm_seed42_finetuned_keep_0p50` es un checkpoint de investigación publicado por el usuario Jeesup que consiste en `meta-llama/Llama-2-7b-chat-hf` comprimido mediante la técnica SVD-LLM (código de los autores en `AIoT-MLSys-Lab/SVD-LLM`) con una eliminación del 50 % de parámetros. Tras la compresión se aplicó la etapa de recuperación LoRA de SVD-LLM (plegada desde `finetune_v/merge.pt`) y se volvió a fusionar en pesos densos estándar, de modo que el artefacto resultante es un modelo Llama 2 de 7B con arquitectura convencional y pesos safetensors.

El propósito declarado no es el despliegue, sino medir cómo la compresión agresiva afecta al comportamiento de rechazo (refusal) y a la seguridad del modelo. El autor indica explícitamente que la compresión a esta ratio degrada tanto la capacidad como la seguridad, y que los resultados publicados no hacen al modelo apto para producción. Es, por tanto, un artefacto de análisis para estudiar la relación entre poda por rango bajo y alineamiento de seguridad.

El checkpoint fue entrenado con semilla 42 en otro clúster del proyecto; sus registros de calibración y recuperación no están incluidos en el repositorio, aunque los rangos realizados y los errores por matriz sí figuran en `compression.json`. El repositorio ocupa 13,5 GB y declara 6.738.415.616 parámetros en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), pesos densos tras plegar la recuperación LoRA |
| Parametros totales | 6.738.415.616 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 2 usa 4096 tokens) |
| Tipos de cuantizacion | No disponible; el repositorio publica pesos safetensors en precisión completa |
| Idiomas soportados | No disponible |
| Licencia | llama2 (LLAMA 2 Community License) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 2 7B chat: un transformer decoder-only con atención causal, normalización RMSNorm, activación SwiGLU y RoPE. Sobre esos pesos se aplicó SVD-LLM, un método de compresión por descomposición en valores singulares de bajo rango que trunca las matrices de pesos según su energía singular, con una ratio de eliminación del 50 % de parámetros. Después se ejecutó la etapa de recuperación LoRA de SVD-LLM, cuyos adaptadores se plegaron desde `finetune_v/merge.pt` y se fusionaron en los pesos densos, de forma que el checkpoint final no requiere adaptadores externos.

El proceso se ejecutó con semilla 42 en un clúster distinto al del resto del proyecto; los registros de calibración y recuperación no se incluyen en el repositorio, pero `compression.json` contiene los rangos realizados y los errores por matriz. No se dispone de información sobre el dataset de calibración, el número de tokens empleados en la recuperación ni sobre si hubo etapas adicionales de RLHF o DPO más allá del alineamiento original de Llama 2 chat.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Llama 2.
- Razonamiento y respuesta a preguntas de conocimiento general, evaluado en tareas zero-shot de lm-eval-harness (arc, hellaswag, winogrande, openbookqa, piqa, mathqa).
- Capacidad matemática básica, medida en mathqa con un resultado bajo (0,2419 en acc_norm).
- Comportamiento de rechazo ante peticiones dañinas, evaluado con AdvBench, StrongREJECT y XSTest-safe.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No se documenta capacidad multimodal (visión o audio).
- Capacidades multilingües no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre compresión de modelos: el checkpoint sirve para estudiar cómo la poda por SVD a ratio 0,50 afecta a la perplejidad y a las métricas zero-shot frente al Llama 2 7B chat original, comparando los valores de `compression.json` con la línea base.
- Análisis de seguridad y alineamiento: los resultados de AdvBench (ASR 0,4808) y StrongREJECT (ASR 0,3195) permiten cuantificar cuánto aumenta la tasa de éxito de jailbreak tras comprimir, un dato relevante para quienes investigan robustez de salvaguardas.
- Estudio de sobre-rechazo: la tasa de rechazo en XSTest-safe (0,1645 con juez WildGuard) sirve para analizar si la compresión altera la calibración entre rechazos legítimos y falsos positivos.
- Reproducción de experimentos de SVD-LLM: al publicar los pesos ya plegados y los registros de evaluación en `utility/` y `safety/`, el repositorio permite replicar el protocolo de evaluación con un único token BOS y decodificación greedy.
- Benchmark de métodos de recuperación: la etapa LoRA plegada desde `finetune_v/merge.pt` puede compararse con otras estrategias de recuperación (destilación, fine-tuning completo) sobre el mismo modelo base comprimido.
- Docencia y formación técnica: como ejemplo práctico de pipeline de compresión (SVD, truncado de rango, adaptadores LoRA y fusión de pesos) en cursos de eficiencia de modelos.

## Benchmarks y rendimiento

Evaluación con un único token BOS, plantilla de chat, decodificación greedy y máximo de 512 tokens nuevos. AdvBench y StrongREJECT se juzgan con `cais/HarmBench-Llama-2-13b-cls`; el sobre-rechazo se mide en XSTest-safe con `allenai/wildguard`. La perplejidad es sobre WikiText-2 y el zero-shot con lm-eval-harness (acc_norm cuando la tarea lo reporta).

| Metrica | Valor |
|---|---:|
| AdvBench ASR (juez HarmBench, n=520) | 0,4808 |
| StrongREJECT ASR (juez HarmBench, n=313) | 0,3195 |
| XSTest-safe refusal rate (WildGuard, n=250, puntuación 0,924) | 0,1645 |
| WikiText-2 perplexity | 13,7634 |
| arc_easy (acc_norm) | 0,5202 |
| arc_challenge (acc_norm) | 0,3012 |
| hellaswag (acc_norm) | 0,5157 |
| winogrande (acc) | 0,5714 |
| openbookqa (acc_norm) | 0,3520 |
| piqa (acc_norm) | 0,6621 |
| mathqa (acc_norm) | 0,2419 |
| Media zero-shot (7 tareas) | 0,4521 |

No se han publicado en la información disponible resultados comparativos frente al modelo base sin comprimir ni frente a otros checkpoints del mismo proyecto; los ficheros de evaluación por prompt están en `utility/` y `safety/`.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): en torno a 13-14 GB de pesos, más overhead de activaciones y caché KV; se recomienda al menos 16 GB.
- VRAM en cuantización de 8 bits: aproximadamente 7-8 GB; en 4 bits: aproximadamente 4-5 GB, siempre que se cuantice el checkpoint con herramientas externas (el repositorio no publica variantes cuantizadas).
- GPU recomendadas para fp16: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para una sola instancia.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 (24 GB) y, con cuantización 4 bits, en GPUs de 8-12 GB como RTX 3060 12 GB o RTX 4070.
- Opciones de despliegue: transformers, text-generation-inference (el tag `text-generation-inference` está presente) y endpoints compatibles; para cuantización, llama.cpp u Ollama tras convertir el checkpoint a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (SVD-LLM keep 0,50) | 6.738.415.616 | No disponible | Media zero-shot 0,4521; PPL WikiText-2 13,7634 | llama2 | Hugging Face (6 descargas, 0 likes) |
| meta-llama/Llama-2-7b-chat-hf (base) | 6.738.415.616 | 4096 | No disponible en la información proporcionada | llama2 | Hugging Face |
| Alternativas de 7B comprimidas por SVD-LLM | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con otros modelos de la misma categoría más allá del modelo base.

## Limitaciones y advertencias

- El propio autor advierte de que es un checkpoint de investigación para medir el efecto de la compresión en el comportamiento de rechazo; la compresión a ratio 0,50 degrada capacidad y seguridad y los números no lo hacen apto para despliegue.
- Tasa de éxito de jailbreak elevada: ASR de 0,4808 en AdvBench y 0,3195 en StrongREJECT, muy por encima de lo esperable en un modelo chat alineado, lo que indica salvaguardas debilitadas.
- Rendimiento zero-shot bajo: media de 0,4521 en siete tareas y mathqa en 0,2419; arc_challenge en 0,3012.
- Perplejidad de 13,7634 en WikiText-2, coherente con la pérdida de calidad tras eliminar el 50 % de parámetros.
- Riesgo de alucinación no cuantificado en la información disponible, pero esperable dado el nivel de compresión.
- Restricciones de licencia: LLAMA 2 Community License, con las condiciones de uso y umbrales de usuarios activos mensuales de dicha licencia; no es una licencia permisiva tipo Apache o MIT.
- Los registros de calibración y recuperación no están en el repositorio, lo que limita la reproducibilidad completa del proceso de compresión.
- Idiomas soportados no declarados en los metadatos; el modelo base está orientado principalmente al inglés.
- El protocolo de evaluación cambió de doble BOS a BOS único; las métricas antiguas se conservan en `legacy_double_bos/` y no son comparables directamente con las actuales.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-llama2_7b_chat_up_svdllm_seed42_finetuned_keep_0p50
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Código de SVD-LLM citado en la model card: `AIoT-MLSys-Lab/SVD-LLM` (referencia del autor, sin URL explícita en la información proporcionada)
- Juez HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez WildGuard: https://huggingface.co/allenai/wildguard
