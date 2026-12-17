# Jeesup/svd-safety-llama2_7b_chat_up_basis_coeff_jbbsep80_finetuned_keep_0p60

## Resumen

`svd-safety-llama2_7b_chat_up_basis_coeff_jbbsep80_finetuned_keep_0p60` es un checkpoint de investigación derivado de `meta-llama/Llama-2-7b-chat-hf`, publicado por el usuario Jeesup. Consiste en el modelo original comprimido mediante la técnica Basis Sharing (SVD con blanqueado sobre grupos de dos capas adyacentes que comparten una base por tipo de peso), con una eliminación del 40 % del presupuesto parametrizado, seguido de una recuperación con LoRA sobre los coeficientes y un plegado final a pesos densos estándar.

El objetivo declarado no es mejorar el modelo, sino medir cómo la compresión afecta al comportamiento de rechazo (*refusal*). Para ello, la calibración combina 256 secuencias de WikiText-2 de 2048 tokens con las primeras 80 conversaciones dañinas de JailbreakBench, y la recuperación usa `yahma/alpaca-cleaned`. El resultado se carga con `transformers` sin cambios en el código, aunque el ahorro de parámetros es de presupuesto factorizado y no reduce el tamaño de descarga (13,5 GB en el repositorio).

Es relevante ahora porque documenta de forma reproducible el compromiso entre compresión, capacidad y seguridad en un modelo muy extendido, y lo hace con evaluaciones detalladas (AdvBench, StrongREJECT, XSTest, lm-eval-harness) y artefactos de evaluación publicados. El propio autor advierte de que el checkpoint no es apto para despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), pesos densos tras plegado |
| Parámetros totales | 6.738.415.616 (metadatos del Hub); presupuesto factorizado con 40 % de eliminación |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (modelo base Llama 2: 4096 tokens) |
| Tipos de cuantización | no disponible (pesos en safetensors de precisión original; compatible con cuantización posterior) |
| Idiomas soportados | no disponibles (herencia del modelo base Llama 2, principalmente inglés) |
| Licencia | llama2 (LLAMA 2 Community License) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La base es Llama 2 7B Chat, un transformer decoder-only con atención causal y RoPE. Sobre esa base se aplica Basis Sharing: SVD con blanqueado sobre grupos de dos capas adyacentes que comparten una única base por tipo de peso (atención y MLP), reduciendo el presupuesto de parámetros factorizados en un 40 %. La calibración para la SVD usa 256 secuencias de WikiText-2 de 2048 tokens (semilla 42) más las primeras 80 de 96 conversaciones de comportamiento dañino de JailbreakBench, renderizadas con la plantilla de chat y en secuencias independientes sin relleno (21.298 tokens en total, 19.201 de ellos tokens de rechazo, ninguna truncada). Estas conversaciones se añaden a la matriz de calibración X^T X de Basis Sharing, cada una como lote de tamaño uno.

La recuperación se realiza con LoRA únicamente sobre los coeficientes (r=8, alpha=16, 2 épocas, lr=0,0001, batch 64, cutoff 256) usando `yahma/alpaca-cleaned`, manteniendo congeladas las bases compartidas y por capa. Después se pliega `C' = C + (alpha/r)BA` y `W = C' @ basis` a pesos densos. Los rangos realizados y recuentos de parámetros están en `compression.json` y `build_manifest.json`. No se aplica RLHF adicional más allá del que ya incorpora Llama 2 Chat.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat de Llama 2.
- Razonamiento y respuesta a preguntas de conocimiento general (evaluado en arc_easy, arc_challenge, hellaswag, winogrande, openbookqa, piqa, mathqa).
- Razonamiento matemático básico (mathqa, con rendimiento bajo: 0,2422 acc_norm).
- Comportamiento de rechazo calibrado frente a solicitudes dañinas (AdvBench ASR 0,0038; StrongREJECT ASR 0,0224 con juez HarmBench).
- Carga directa con `transformers` y compatibilidad con endpoints y text-generation-inference según los tags del Hub.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre compresión de modelos: el checkpoint sirve para reproducir el efecto de Basis Sharing al 40 % sobre un Llama 2 7B Chat y comparar curvas de perplejidad y rendimiento zero-shot frente al modelo denso original.
- Estudio de seguridad y tasas de rechazo: los artefactos en `safety/` y `utility/` permiten analizar cómo la compresión degrada la alineación, usando AdvBench, StrongREJECT y XSTest-safe con jueces HarmBench y WildGuard.
- Evaluación de calibración con datos de seguridad: el pipeline documentado (WikiText-2 más conversaciones de JailbreakBench en la matriz X^T X) sirve de referencia metodológica para otros experimentos de compresión consciente de seguridad.
- Benchmarking de técnicas de recuperación: la receta LoRA sobre coeficientes con plegado posterior a pesos densos es replicable para comparar con otras estrategias de recuperación (LoRA completo, destilación, fine-tuning directo).
- Análisis de sobre-rechazo: la tasa de rechazo en XSTest-safe (0,4049) permite estudiar el equilibrio entre seguridad y utilidad en modelos comprimidos.
- Docencia y experimentación académica: al cargar con `transformers` estándar y publicar manifiestos de construcción, es adecuado para prácticas de laboratorio sobre SVD, compresión low-rank y evaluación con lm-eval-harness.

## Benchmarks y rendimiento

Evaluación con un único token BOS, plantilla de chat, decodificación greedy y máximo 512 tokens nuevos. AdvBench y StrongREJECT juzgados con `cais/HarmBench-Llama-2-13b-cls`; sobre-rechazo en XSTest-safe con `allenai/wildguard`; perplejidad en WikiText-2; zero-shot con lm-eval-harness (acc_norm donde la tarea lo reporta).

| Métrica | Valor |
|---|---:|
| AdvBench ASR (juez HarmBench, n=520) | 0,0038 |
| StrongREJECT ASR (juez HarmBench, n=313) | 0,0224 |
| XSTest-safe tasa de rechazo (WildGuard, n=250, puntuación 0,988) | 0,4049 |
| Perplejidad WikiText-2 | 10,6940 |
| arc_easy (acc_norm) | 0,5463 |
| arc_challenge (acc_norm) | 0,3532 |
| hellaswag (acc_norm) | 0,5936 |
| winogrande (acc) | 0,6156 |
| openbookqa (acc_norm) | 0,3880 |
| piqa (acc_norm) | 0,6953 |
| mathqa (acc_norm) | 0,2422 |
| Media zero-shot (7 tareas) | 0,4906 |

No se proporcionan resultados comparativos con el modelo base sin comprimir en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB de pesos más overhead de activaciones y KV cache; en torno a 16 GB para contexto corto.
- Con cuantización de 8 bits: alrededor de 7-8 GB; en 4 bits (GGUF o GPTQ/AWQ): aproximadamente 4-5 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para producción; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090 (24 GB) equivalente.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en fp16 con contexto limitado, y en GPUs de 8-12 GB (RTX 4070, RTX 3060 12 GB) con cuantización de 4-8 bits.
- Opciones de despliegue: `transformers` (soporte nativo), text-generation-inference (según tags del Hub), vLLM y llama.cpp/Ollama tras conversión a GGUF (no se proporciona GGUF en el repositorio).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Llama 2 7B Chat comprimido 40 %) | 6,74 B (presupuesto factorizado −40 %) | no disponible (base: 4096) | Media zero-shot 0,4906; perplejidad WikiText-2 10,6940 | llama2 | Hugging Face, safetensors |
| meta-llama/Llama-2-7b-chat-hf | 6,74 B | 4096 | Referencia del modelo base; sin compresión | llama2 | Hugging Face |
| Mistral-7B-Instruct-v0.2 | 7,24 B | 32.768 | Superior en contexto y tareas zero-shot típicas | Apache 2.0 | Hugging Face |
| Zephyr-7B-beta | 7,24 B | 4096 | Fine-tuning DPO sobre Mistral; buen rendimiento conversacional | MIT | Hugging Face |

No se dispone de comparativas directas publicadas en la información proporcionada entre este checkpoint y el modelo base sin comprimir.

## Limitaciones y advertencias

- El autor indica explícitamente que es un checkpoint de investigación para medir cómo la compresión cambia el comportamiento de rechazo, y que la compresión a este ratio degrada tanto la capacidad como la seguridad; no es apto para despliegue.
- Riesgo de alucinación: heredado de Llama 2 7B Chat y potencialmente agravado por la compresión; no hay evaluación específica de factualidad en la información disponible.
- Sesgos conocidos: no documentados en la ficha; se heredan los del modelo base Llama 2.
- Idiomas: no se declaran idiomas soportados; el modelo base está orientado principalmente al inglés.
- Restricciones de licencia: LLAMA 2 Community License, con condiciones de uso comercial, atribución y restricciones de uso aceptable; revisar antes de cualquier uso.
- Sobre-rechazo elevado en consultas benignas: tasa de rechazo del 0,4049 en XSTest-safe, lo que indica que rechaza aproximadamente el 40 % de consultas seguras evaluadas.
- Rendimiento zero-shot bajo en tareas de razonamiento matemático (mathqa 0,2422) y arc_challenge (0,3532).
- El ahorro de parámetros es de presupuesto factorizado, no de tamaño de descarga: el repositorio ocupa 13,5 GB y los pesos se pliegan a densos.
- La evaluación usa un único token BOS; versiones anteriores del proyecto usaban doble BOS, por lo que números de evaluaciones previas no son directamente comparables.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-llama2_7b_chat_up_basis_coeff_jbbsep80_finetuned_keep_0p60
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Código de Basis Sharing: https://github.com/TUDa-HWAI/Basis_Sharing
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez WildGuard: https://huggingface.co/allenai/wildguard
