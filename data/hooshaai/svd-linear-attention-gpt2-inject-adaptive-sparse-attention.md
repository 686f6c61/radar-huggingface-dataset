# Hooshaai/svd-linear-attention-gpt2-inject-adaptive-sparse-attention

## Resumen

Hooshaai/svd-linear-attention-gpt2-inject-adaptive-sparse-attention es un checkpoint experimental de GPT-2 (124,4 millones de parametros) publicado por Hooshaai dentro de su "Attention Surgery Zoo", un banco de pruebas controlado para comparar arquitecturas de atencion modificadas. El modelo aplica el modulo `inject_adaptive_sparse_attention` sobre el GPT-2 original de openai-community, combinando atencion lineal y atencion dispersa adaptativa como sustituto o complemento de la atencion completa estandar.

La relevancia del checkpoint es metodologica: forma parte de una comparativa sistematica de variantes de compresion y atencion eficiente evaluadas sobre wikitext2 con un pipeline de SVD, LoRA y recuperacion de precision tras la cirugia de atencion. Los resultados publicados indican una exactitud del 95,88 % y un estado de verificacion "PASS", pero el propio autor reporta una tasa de compresion de 1,0x (0,0 % de reduccion de parametros y 0,0 % de FLOPs), de modo que el beneficio practico del checkpoint no esta demostrado en los datos disponibles.

El modelo se distribuye con licencia MIT y etiqueta de pipeline text-generation en la libreria transformers. Su interes actual para desarrolladores e investigadores es servir como pieza de referencia en estudios de cirugia de atencion y compresion de modelos, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GPT-2 con modulo inject_adaptive_sparse_attention (atencion lineal y dispersa adaptativa) |
| Parametros totales | 125.619.612 (checkpoint comprimido); 124.439.808 en el GPT-2 original |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 128 tokens segun la configuracion de evaluacion (seq_len 128); contexto nativo de GPT-2 no especificado en la model card |
| Tipos de cuantizacion | No disponible (precision de entrenamiento/evaluacion fp16) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Transformers (safetensors/PyTorch no detallado en la card; tamano del repo 0,0 GB) |

## Arquitectura y entrenamiento

El checkpoint parte de openai-community/gpt2 y sustituye o complementa el mecanismo de atencion con el modulo `inject_adaptive_sparse_attention`, orientado a atencion lineal con dispersidad adaptativa. El pipeline de cirugia de atencion emplea SVD para factorizar matrices, LoRA y ajuste de cabeza con los hiperparametros registrados en la configuracion publicada: rango LoRA 16 y 32, alpha 32, dropout 0,05, optimizador AdamW, learning rate 2e-4, batch size 4, seq_len 128, 200 pasos de ajuste y 50 pasos de recuperacion.

La evaluacion se realizo sobre wikitext2 (con una ruta local que apunta a glue_data/sst2, una inconsistencia del benchmark) con max_steps 1 en el barrido. La configuracion incluye decenas de modulos de cirugia (ASVD, ADASVD, ADMM, ARMOR, ASTRO, CacheNotes, COME, CoopQ, DoBi, Enlighten, entre otros), pero para este checkpoint concreto solo se aplica `inject_adaptive_sparse_attention`. No se documentan datos de preentrenamiento adicionales, RLHF, DPO ni destilacion KL (kl_distill: false).

## Capacidades

- Generacion de texto en el rango de capacidades del GPT-2 base (continuacion de texto, resumenes basicos, respuesta a instrucciones limitada).
- Ordenacion de secuencias cortas: la configuracion de evaluacion limita la longitud a 128 tokens.
- Evaluacion experimental de atencion lineal y dispersa adaptativa frente a atencion completa.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- Capacidades multilingues: no disponibles; el GPT-2 base esta entrenado principalmente en ingles.
- Capacidades multimodales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en cirugia de atencion: usar el checkpoint como variante de referencia en experimentos que comparan atencion completa, lineal y dispersa bajo el mismo protocolo de wikitext2 y el mismo pipeline de evaluacion del Attention Surgery Zoo.
- Reproduccion de benchmarks de compresion: validar la reproducibilidad de la tasa de compresion de 1,0x y de la exactitud del 95,88 % con la configuracion JSON publicada y la semilla 42.
- Docencia sobre atencion eficiente: ilustrar como se inyecta un modulo de atencion personalizado en un GPT-2 existente y como se ajusta la cabeza con LoRA tras la sustitucion.
- Pruebas de integracion con transformers: verificar la carga del checkpoint con `AutoModelForCausalLM` y la compatibilidad con el pipeline text-generation de Hugging Face.
- Analisis de degradacion por sustitucion de atencion: comparar las salidas del checkpoint con las del GPT-2 original en tareas de continuacion de texto corto (menos de 128 tokens) para medir el impacto de la cirugia.
- Base para estudios de factorizacion SVD: partir de este checkpoint para aplicar nuevas factorizaciones de rango bajo (ASVD, ADASVD, ADMM) y contrastar resultados con la linea base "inject_adaptive_sparse_attention".
- Pruebas de seguridad y sesgo en modelos modificados: evaluar si la sustitucion de atencion altera sesgos o tasas de toxicidad respecto al GPT-2 original.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy | 95,88 % |
| F1 Score | 0,0 |
| Precision | No disponible |
| Recall | No disponible |
| Validation Loss | No disponible |
| Estado de verificacion | PASS |
| Fecha de evaluacion | 2026-09-24 |
| Parametros originales | 124.439.808 |
| Parametros comprimidos | 125.619.612 |
| Tasa de compresion | 1,0x |
| Ratio de compresion | 0,0 % |
| Reduccion de FLOPs | 0,0 % |
| Capas factorizadas | 0 |
| Capas fallback | 0 |
| Error medio de reconstruccion | No disponible |
| VRAM pico | No disponible |
| Throughput de inferencia | No disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los pesos (125,6 M de parametros); con la cache KV a 128 tokens la huella adicional es minima.
- VRAM estimada en fp16: alrededor de 0,25 GB de pesos mas overhead de activaciones y framework.
- GPU recomendadas: el modelo cabe en cualquier GPU consumer reciente (RTX 3060, RTX 4060, RTX 4090) y tambien en CPU para inferencia por lotes pequenos; no requiere A100 ni H100.
- Opciones de despliegue: transformers con el pipeline text-generation, vLLM (compatibilidad no verificada por el autor), llama.cpp u Ollama solo si se exporta a GGUF (no se distribuye en ese formato).
- Latencia y throughput: no disponibles; la model card marca los campos de VRAM pico y throughput como "N/A".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-gpt2-inject-adaptive-sparse-attention | 125,6 M | 128 (evaluacion); nativo GPT-2 no especificado | Accuracy 95,88 % en wikitext2; F1 0,0; compresion 0,0 % | MIT | Hugging Face, transformers |
| openai-community/gpt2 (modelo base) | 124,4 M | 1.024 | No comparado en la card | MIT | Hugging Face, transformers |
| gpt2-medium (OpenAI) | 355 M | 1.024 | No comparado en la card | MIT | Hugging Face, transformers |
| Variantes del Attention Surgery Zoo (mismo autor) | Variable; no disponible | No disponible | Comparables en el leaderboard del autor | MIT | Hugging Face Spaces / datasets |

## Limitaciones y advertencias

- El checkpoint no logra compresion real: 125.619.612 parametros frente a los 124.439.808 del original (la tasa es 1,0x y el ratio 0,0 %), por lo que no aporta ahorros de memoria ni de computo.
- El F1 reportado es 0,0 y precision/recall son "N/A", lo que sugiere una evaluacion incompleta o mal calibrada; la cifra de accuracy del 95,88 % debe tomarse con cautela.
- La configuracion del benchmark apunta a una ruta local de sst2 (glue_data/sst2) mientras la metrica se etiqueta como wikitext2, una inconsistencia que compromete la interpretabilidad de los resultados.
- La longitud de contexto usada en la evaluacion es de solo 128 tokens, muy inferior al contexto nativo de GPT-2 (1.024), por lo que el modelo no se ha validado en secuencias largas.
- El campo de idiomas no esta disponible; el GPT-2 base esta orientado al ingles y presenta sesgos conocidos de genero, raza y religion.
- Riesgo de alucinacion tipico de modelos de 124 M de parametros entrenados con datos web; no apto para tareas factuales sin verificacion.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias de calidad ni soporte; es un checkpoint experimental de investigacion.
- La tag de modelo base no distingue variante de fine-tuning y no hay documentacion de los datos de ajuste mas alla de los pasos registrados.
- Repositorio con 235 descargas y 0 likes: sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-gpt2-inject-adaptive-sparse-attention
- Leaderboard del Attention Surgery Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Dataset de metricas: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Modelo base: https://huggingface.co/openai-community/gpt2
