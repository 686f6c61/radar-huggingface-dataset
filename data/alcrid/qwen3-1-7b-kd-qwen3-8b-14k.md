# alcrid/qwen3-1.7b-kd-qwen3-8b-14k

## Resumen

alcrid/qwen3-1.7b-kd-qwen3-8b-14k es un modelo derivado de Qwen/Qwen3-1.7B afinado mediante destilacion de conocimiento (logit distillation) a partir de Qwen3-8B. No esta pensado como modelo de proposito general, sino como *drafter* dentro de un esquema de decodificacion especulativa (speculative decoding) para acelerar la inferencia de Qwen3-8B. Lo publica el usuario alcrid bajo licencia Apache 2.0, en el marco del proyecto ZPJA.

El modelo conserva la arquitectura y el tamano del Qwen3-1.7B original (1.720.574.976 parametros segun los pesos en safetensors) y se ha reentrenado para alinear su distribucion de siguiente token con la del profesor Qwen3-8B. El objetivo es maximizar la tasa de aceptacion (*acceptance rate*) del drafter: cuanto mas se parezca su prediccion a la del modelo grande, mas tokens puede proponer por paso y mayor es la ganancia de velocidad sin alterar la distribucion final de la decodificacion especulativa.

Es relevante porque demuestra un flujo de destilacion relativamente economico (43 minutos en una A100 40GB, 2 epocas sobre 14.000 prompts) con mejoras medibles pero modestas en aceptacion: en Spec-Bench, la aceptacion pasa de 0.588 (Qwen3-1.7B estandar) a 0.609 en modo greedy, con 3.39 frente a 3.31 tokens por paso. Es una pieza de infraestructura de inferencia, no un modelo para uso directo en tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), heredada de Qwen/Qwen3-1.7B |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-1.7B; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles (el dataset de entrenamiento incluye chat/codigo, traduccion checo-ingles, resumen, QA, matematicas y RAG) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-1.7B |
| Rol | drafter para decodificacion especulativa de Qwen3-8B |
| Tamano del repo | 3.5 GB |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura transformer decoder-only de Qwen3-1.7B y se ha sometido a un *full fine-tune* (todos los parametros) durante 2 epocas. La perdida es una KL forward contra la distribucion top-20 del profesor Qwen3-8B, renormalizada, con temperatura 1.0 y peso de etiquetas duras alpha=0.0 (es decir, destilacion puramente distribucional, sin cross-entropy sobre tokens del profesor). El entrenamiento uso AdamW (0.9, 0.95), learning rate 1e-05 con decaimiento coseno y warmup del 5%, batch de 32 secuencias, pesos maestros en fp32 con autocast bf16, y consumio 43 minutos en una A100 40GB.

Los datos son los primeros 14.000 prompts de entrenamiento de `zpja-kd-qwen3-8b-teacher`, una mezcla estilo Spec-Bench: chat y codigo, traduccion checo-ingles, resumen CNN/DM, QA de Natural Questions, matematicas GSM8K y RAG sobre NQ. Las completaciones del profesor se muestrearon con temperatura 1, maximo de 512 tokens y *thinking* desactivado. El conjunto es disjunto respecto a Spec-Bench. La perdida de validacion de destilacion bajo de 1.0575 (paso 0) a 0.7222 (paso 438) y 0.7261 (paso 876), con acuerdo top-1 de 0.8014 a 0.8164. No se menciona RLHF ni DPO; la innovacion tecnica es el uso de destilacion de logits para mejorar la aceptacion de un drafter pequeno frente a su base no destilada.

## Capacidades

- Generacion de texto autoregresiva como drafter: propone tokens candidatos que Qwen3-8B verifica en decodificacion especulativa.
- Alineacion distribucional con Qwen3-8B en chat, codigo, traduccion, resumen, QA, matematicas y RAG, segun las categorias de evaluacion de la model card.
- Decodificacion especulativa en modos greedy y probabilistico (evaluado con k=4 y 128 tokens nuevos).
- Razonamiento matematico como drafter: es la categoria con mayor aceptacion (alpha 0.933, top1 0.937).
- Traduccion checo-ingles: aceptacion alpha 0.825, top1 0.846.
- Modo *thinking* desactivado durante el entrenamiento; no se documenta soporte de etiquetas think en el drafter.
- Tool calling, function calling, agentes multi-paso, vision y audio: no disponibles / no documentados.

## Casos de uso

- Aceleracion de inferencia de Qwen3-8B en produccion: emparejar este drafter con Qwen3-8B mediante decodificacion especulativa para reducir latencia por token, con una ganancia medida de 3.39 frente a 3.31 tokens por paso en Spec-Bench (greedy).
- Servicio de chat de baja latencia: usar el drafter en el camino critico de generacion conversacional, donde la aceptacion en mt_bench es 0.792 (alpha) y 3.39 tokens por paso permiten amortizar el coste del modelo grande.
- Traduccion automatica checo-ingles: la categoria de traduccion muestra la segunda mejor aceptacion (alpha 0.825), adecuada para pipelines de traduccion donde el drafter propone y el modelo grande valida.
- RAG sobre documentos: con aceptacion alpha 0.792 en RAG y 0.784 en la base estandar, es util en sistemas de respuesta aumentada donde el contexto es largo y se busca throughput.
- Resumen de documentos (CNN/DM): aceptacion alpha 0.760, util para tareas de resumen por lotes donde el coste por token es critico.
- Razonamiento matematico y QA (GSM8K, NQ): la categoria math_reasoning alcanza alpha 0.933, lo que lo hace idoneo como drafter en asistentes de resolucion de problemas matematicos.
- Experimentacion en investigacion de decodificacion especulativa: sirve como referencia reproducible de destilacion de drafter con receta documentada (43 min en A100 40GB) para comparar con otras estrategias de entrenamiento de drafters.

## Benchmarks y rendimiento

Aceptacion proxy sobre 700 prompts reservados frente a Qwen3-1.7B estandar (alpha = sum min(p, q); top1 = aceptacion greedy):

| Categoria | alpha | top1 | alpha stock | top1 stock |
|---|---|---|---|---|
| mt_bench | 0.792 | 0.793 | 0.791 | 0.786 |
| translation | 0.825 | 0.846 | 0.820 | 0.821 |
| summarization | 0.760 | 0.774 | 0.757 | 0.754 |
| qa | 0.752 | 0.761 | 0.742 | 0.740 |
| math_reasoning | 0.933 | 0.937 | 0.921 | 0.923 |
| rag | 0.792 | 0.802 | 0.784 | 0.782 |
| overall | 0.810 | 0.817 | 0.804 | 0.802 |

Spec-Bench (60 prompts, k=4, 128 tokens nuevos, A100-SXM4-40GB):

| Estrategia | Aceptacion | Tokens/paso | Aceptacion stock | Tokens/paso stock |
|---|---|---|---|---|
| greedy | 0.609 | 3.39 | 0.588 | 3.31 |
| probabilistic | 0.600 | 3.36 | 0.585 | 3.29 |

Perdida de validacion de destilacion: 1.0575 (paso 0), 0.7222 (paso 438), 0.7261 (paso 876). Acuerdo top-1: 0.8014, 0.8151, 0.8164.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3.5 GB en bf16/fp16 (1.72B parametros), aproximadamente 1.8 GB en int8 y 1 GB en int4 (estimacion a partir del numero de parametros; no documentada por el autor).
- GPU recomendadas: A100 40GB (usada en el entrenamiento y en la evaluacion de Spec-Bench), H100, L40S, A10G; cualquier GPU con al menos 4 GB de VRAM para bf16.
- Cabe en GPU de consumo: si, en RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070/4080/4090 y similares, siempre que se ejecute junto al modelo verificador Qwen3-8B, que es el que domina el consumo de VRAM.
- Opciones de despliegue: el drafter debe integrarse en un motor con soporte de decodificacion especulativa (vLLM con speculative decoding, TGI con drafter, SGLang). No se documentan pesos GGUF ni integracion con llama.cpp u Ollama.
- Latencia y throughput: no se publican cifras absolutas de latencia; la ganancia relativa en Spec-Bench es de 3.39 frente a 3.31 tokens por paso (greedy) y 3.36 frente a 3.29 (probabilistico), es decir, una mejora de aproximadamente el 2-3% en tokens por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alcrid/qwen3-1.7b-kd-qwen3-8b-14k | 1.72B | no disponible | drafter destilado para Qwen3-8B | apache-2.0 | Hugging Face (70 descargas) |
| Qwen/Qwen3-1.7B | 1.72B | no disponible en esta ficha | drafter estandar / modelo pequeno general | apache-2.0 | Hugging Face (oficial) |
| Qwen/Qwen3-8B | 8B | no disponible en esta ficha | modelo verificador / general | apache-2.0 | Hugging Face (oficial) |

Frente a Qwen3-1.7B estandar, este modelo mejora la aceptacion global de 0.804 a 0.810 (alpha) y de 0.802 a 0.817 (top1), y en Spec-Bench de 0.588 a 0.609 (greedy). No se dispone de comparacion con otros drafters destilados de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: su uso previsto es como drafter; utilizarlo de forma autonoma degrada la calidad frente a Qwen3-8B.
- La mejora en aceptacion es modesta (0.804 a 0.810 en alpha global; 0.588 a 0.609 en Spec-Bench), por lo que la ganancia de velocidad en produccion sera limitada.
- Entrenado con *thinking* desactivado; no se documenta comportamiento con etiquetas think activas.
- Dataset de entrenamiento acotado (14.000 prompts) y con sesgo hacia dominios concretos (traduccion checo-ingles, CNN/DM, NQ, GSM8K); el rendimiento en otros dominios o idiomas no esta evaluado.
- Idiomas soportados no documentados; la evaluacion multilingue se limita a traduccion checo-ingles.
- Riesgo de alucinacion: inherente al modelo base y al profesor; la verificacion del modelo grande mitiga el efecto en la salida final, pero no lo elimina.
- Sesgos conocidos: no documentados por el autor.
- Licencia Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones y limitaciones de Qwen3-1.7B y Qwen3-8B; conviene revisar las licencias de los modelos base.
- Repositorio con muy poca traccion (70 descargas, 0 likes) y sin pipeline declarado; no hay garantias de mantenimiento.
- No se publican pesos cuantizados ni integracion con motores de inferencia populares, lo que anade trabajo de integracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alcrid/qwen3-1.7b-kd-qwen3-8b-14k
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-8B
- Paper de decodificacion especulativa (Leviathan et al.): https://arxiv.org/abs/2211.17192
- Paper de decodificacion especulativa (Chen et al.): https://arxiv.org/abs/2302.01318
- Spec-Bench: https://arxiv.org/abs/2402.12348
