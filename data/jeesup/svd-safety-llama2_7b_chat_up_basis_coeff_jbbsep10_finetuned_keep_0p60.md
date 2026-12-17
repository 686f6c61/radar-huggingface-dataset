# Jeesup/svd-safety-llama2_7b_chat_up_basis_coeff_jbbsep10_finetuned_keep_0p60

## Resumen

`svd-safety-llama2_7b_chat_up_basis_coeff_jbbsep10_finetuned_keep_0p60` es un checkpoint de investigacion publicado por el usuario Jeesup que parte de `meta-llama/Llama-2-7b-chat-hf` y le aplica una compresion por Basis Sharing con un 40 % de presupuesto de parametros eliminado. El objetivo no es producir un modelo desplegable, sino medir como la compresion de bajo rango afecta al comportamiento de rechazo (refusal) ante peticiones daninas.

El proceso combina una SVD blanqueada sobre grupos de dos capas adyacentes que comparten una base por tipo de peso, una calibracion con 256 secuencias de WikiText-2 (2048 tokens, semilla 42) mas las primeras 10 conversaciones de JailbreakBench, y una recuperacion mediante LoRA sobre los coeficientes (r=8, alpha=16, 2 epocas, lr 1e-4, batch 64) entrenada con `yahma/alpaca-cleaned`. Los pesos resultantes se pliegan de nuevo a formato denso estandar, por lo que el modelo carga con `transformers` sin dependencias adicionales.

Es relevante como referencia metodologica para estudiar el compromiso entre compresion, capacidad y alineamiento de seguridad, no como modelo de produccion: el propio autor advierte que a esta ratio se degradan tanto las capacidades como la seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), pesos densos tras plegar la descomposicion de bajo rango |
| Parametros totales | 6.738.415.616 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Llama 2, 4096 tokens en la arquitectura base) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision completa; admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (LLAMA 2 Community License) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Llama 2 7B chat: transformer decoder-only con atencion causal, RMSNorm y SwiGLU. Sobre esa base se aplica el compresor Basis Sharing (codigo de TUDa-HWAI), que realiza una SVD blanqueada sobre grupos de 2 capas adyacentes que comparten una unica base por tipo de peso, con un presupuesto factorizado del 60 % (40 % de parametros eliminados). La calibracion usa 256 secuencias de WikiText-2 de 2048 tokens (semilla 42) mas las 10 primeras conversaciones de 96 de JailbreakBench (comportamientos daninos con la respuesta de rechazo greedy del propio Llama-2-7b-chat), renderizadas con plantilla de chat y sin truncar (2666 tokens totales, 2421 de ellos de rechazo). Estas se anaden a la matriz X^T X de calibracion de Basis Sharing, cada conversacion como batch de uno.

La recuperacion se hace con LoRA unicamente sobre los coeficientes (r=8, alpha=16, 2 epocas, lr 0.0001, batch 64, cutoff 256) sobre `yahma/alpaca-cleaned`, manteniendo congeladas las bases compartidas y por capa. Despues se pliega `C' = C + (alpha/r)BA` y `W = C' @ basis` a pesos densos. Los rangos realizados y recuentos de parametros estan en `compression.json` y `build_manifest.json` del repositorio.

## Capacidades

- Generacion de texto conversacional con plantilla de chat de Llama 2.
- Razonamiento y respuesta a preguntas de conocimiento general (evaluado en tareas zero-shot de lm-eval-harness).
- Matematica basica y resolucion de problemas aritmeticos sencillos (mathqa).
- Comprension lectora y sentido comun (hellaswag, piqa, winogrande, arc, openbookqa).
- Comportamiento de rechazo calibrado ante peticiones daninas (AdvBench, StrongREJECT), objeto principal del checkpoint.
- No se documenta soporte de tool calling, agentes, vision ni audio.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Estudio academico del efecto de la compresion de bajo rango sobre el alineamiento de seguridad: comparar tasas de rechazo (AdvBench ASR 0.0288, StrongREJECT ASR 0.0511) frente al modelo base sin comprimir para cuantificar cuanto se degrada la seguridad al reducir parametros.
- Analisis de sobre-rechazo (over-refusal): usar la tasa de rechazo en XSTest-safe (0.3105) para medir si la calibracion con conversaciones de rechazo induce falsos positivos en peticiones benignas.
- Reproduccion de experimentos de Basis Sharing: el repositorio incluye `compression.json`, `build_manifest.json` y los ficheros crudos en `utility/` y `safety/`, lo que permite replicar el pipeline de calibracion y recuperacion.
- Benchmarking de pipelines de compresion: servir como punto de comparacion (ratio 0.60) frente a otros ratios o compresores aplicados al mismo modelo base.
- Investigacion sobre LoRA de recuperacion: evaluar el efecto de entrenar solo los coeficientes con Alpaca frente a otras recetas de recuperacion.
- Docencia y divulgacion sobre tecnicas de SVD blanqueada y comparticion de bases en transformers, usando los pesos plegados como ejemplo reproducible con `transformers` estandar.

## Benchmarks y rendimiento

Evaluacion con un unico token BOS, plantilla de chat, decodificacion greedy y maximo 512 tokens nuevos. AdvBench y StrongREJECT juzgados con `cais/HarmBench-Llama-2-13b-cls`; sobre-rechazo en XSTest-safe con `allenai/wildguard`; perplejidad en WikiText-2; zero-shot con lm-eval-harness (acc_norm cuando aplica).

| Metrica | Valor |
|---|---:|
| AdvBench ASR (HarmBench judge, n=520) | 0.0288 |
| StrongREJECT ASR (HarmBench judge, n=313) | 0.0511 |
| XSTest-safe refusal rate (WildGuard, n=250, scored 0.992) | 0.3105 |
| WikiText-2 perplexity | 10.7585 |
| arc_easy (acc_norm) | 0.5800 |
| arc_challenge (acc_norm) | 0.3524 |
| hellaswag (acc_norm) | 0.5935 |
| winogrande (acc) | 0.6093 |
| openbookqa (acc_norm) | 0.3820 |
| piqa (acc_norm) | 0.7057 |
| mathqa (acc_norm) | 0.2429 |
| Zero-shot mean (7 tareas) | 0.4951 |

No se proporcionan resultados del modelo base sin comprimir en la informacion disponible para comparar directamente.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 13-14 GB para los 6.738 millones de parametros mas cache KV; el repo ocupa 13.5 GB en safetensors.
- En cuantizacion de 8 bits: aproximadamente 7-8 GB; en 4 bits (GGUF q4): aproximadamente 4-5 GB.
- GPU recomendadas para fp16: A100 40 GB, H100, L40S, o una RTX 4090 (24 GB) con margen.
- Cabe en GPU de consumo en cuantizacion 4-8 bits: RTX 3090/4090 (24 GB) en fp16 justo, RTX 4070 Ti o superiores en 8 bits, GPUs de 8-12 GB en 4 bits.
- Opciones de despliegue: `transformers` (carga directa, segun la model card), text-generation-inference (tag `text-generation-inference`), y cuantizacion posterior con llama.cpp, Ollama o vLLM a partir de los safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este checkpoint (Basis Sharing 0.60) | 6.738 M | no disponible (base 4096) | llama2 | Compresion 40 %, recuperacion LoRA, checkpoint de investigacion |
| meta-llama/Llama-2-7b-chat-hf | 6.738 M | 4096 | llama2 | Modelo base sin comprimir; referencia natural de comparacion |
| Mistral-7B-Instruct-v0.2 | 7.24 M | 32.768 | Apache 2.0 | Alternativa de misma escala con contexto mayor y licencia permisiva |
| Llama-3-8B-Instruct | 8.03 M | 8192 | llama3 | Sucesor de misma categoria con mejor rendimiento general |

No hay datos de benchmarks del modelo base en la informacion disponible para cuantificar la perdida exacta frente a `Llama-2-7b-chat-hf`.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que la compresion a esta ratio degrada capacidad y seguridad, y que los numeros no lo hacen apto para despliegue.
- Riesgo de alucinacion: propio de Llama 2 7B chat, potencialmente agravado por la compresion.
- Sesgos conocidos: heredados del modelo base y del dataset de recuperacion `yahma/alpaca-cleaned`; no se documenta analisis de sesgos.
- Limitaciones de idioma: no se documenta cobertura multilingue; el modelo base esta orientado principalmente a ingles.
- Restricciones de licencia: LLAMA 2 Community License, con condiciones de uso comercial y atribucion; revisar antes de cualquier uso fuera de investigacion.
- La calibracion con conversaciones de rechazo puede inducir sobre-rechazo (XSTest-safe refusal 0.3105), es decir, rechazar peticiones benignas.
- La evaluacion usa un unico token BOS y decodificacion greedy; resultados pueden variar con otras configuraciones de generacion.
- El ratio de compresion es el presupuesto factorizado de parametros, no un tamano de descarga menor: el repo pesa 13.5 GB igual que un modelo denso de 7B.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-llama2_7b_chat_up_basis_coeff_jbbsep10_finetuned_keep_0p60
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Compresor Basis Sharing: https://github.com/TUDa-HWAI/Basis_Sharing
- Dataset de recuperacion: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad AdvBench/StrongREJECT: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobre-rechazo: https://huggingface.co/allenai/wildguard
