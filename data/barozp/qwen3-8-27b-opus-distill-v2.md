# barozp/Qwen3.8-27B-Opus-Distill-v2

## Resumen

Qwen3.8-27B-Opus-Distill-v2 es un ajuste fino (fine-tune) del modelo multimodal Qwen/Qwen3.8-27B, publicado por el usuario barozp en Hugging Face. El modelo parte de la base Qwen3.8-27B y se ha entrenado mediante LoRA (posteriormente fusionado en los pesos base) sobre 11.130 trazas de razonamiento generadas por Claude Opus, con el objetivo de transferir parte de la capacidad de razonamiento del modelo de Anthropic a un modelo abierto de 27.000 millones de parámetros con licencia Apache 2.0.

La versión v2 corrige un fallo reproducible de la v1: al combinar la instrucción "no prose" con una segunda restricción de formato como "no markdown", el modelo entraba en un bucle de autoverificación que consumía todo el presupuesto de tokens sin producir salida visible. El autor reconstruyó el dataset eliminando las filas que contenían ese patrón de bucle y volvió a entrenar el modelo, manteniendo la mayor parte de la mejora en razonamiento respecto al modelo base.

El modelo es relevante porque demuestra que un ajuste fino relativamente económico (unas 4 horas y 15 minutos en una sola A100 80 GB, 696 pasos) sobre un modelo multimodal abierto puede mejorar de forma medible tareas de razonamiento científico (GPQA-Diamond) sin degradar el conocimiento general (MMLU) ni la perplejidad de lenguaje (wikitext). El repositorio ocupa 55,6 GB en safetensors BF16 e incluye la torre de visión y la cabeza MTP heredadas sin modificar del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de Qwen3.8 con 16 capas de atención completa y 64 capas totales, proyecciones Gated DeltaNet, torre de visión y cabeza MTP (según la model card) |
| Parámetros totales | 27B (según el nombre del modelo y el modelo base; recuento no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el entrenamiento usó MAX_SEQ=4096) |
| Tipos de cuantización | BF16 (repo principal); GGUF de BF16 a IQ1_M; FP8 block-wise; MLX 4-bit y 8-bit; MTPLX 3-bit y 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF, FP8, MLX y MTPLX en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.8-27B: un transformer híbrido con 64 capas, de las cuales 16 son de atención completa y el resto emplean proyecciones Gated DeltaNet (un mecanismo de atención lineal). Incluye además una torre de visión para entrada image-text-to-text y una cabeza MTP (multi-token prediction) que permite decodificación especulativa. Tanto la torre de visión como la cabeza MTP se copiaron sin entrenar desde el checkpoint base tras la fusión del LoRA.

El ajuste fino se realizó con LoRA de rango 64, alpha 64 y dropout 0,05, aplicado a las proyecciones q/k/v/o de las 16 capas de atención completa y a las proyecciones gate/up/down de las 64 capas FFN; las proyecciones Gated DeltaNet no se entrenaron. Los adaptadores se fusionaron en los pesos base. El entrenamiento usó el dataset barozp/opus-reasoning-distill-v2 (11.716 filas, dividido 95/5 con semilla 42: 11.130 para entrenamiento y 586 para validación), una época (696 pasos), learning rate 1e-4 con scheduler coseno y 3 % de warmup, batch efectivo 16 (micro-batch 1 × acumulación 16), MAX_SEQ de 4096, precisión bf16 y aproximadamente 4 horas y 15 minutos en una A100 80 GB. La pérdida de validación final fue 0,4334 (frente a 0,4647 en v1 y 0,805 en una ejecución intermedia entrenada solo con lordx64/reasoning-distill-claude-opus-4-7-max). El dataset v2 se reconstruyó a partir del de v1 eliminando las filas con el patrón de bucle de autoverificación, trazando cada fila a una traza original de Opus.

## Capacidades

- Generación de texto y razonamiento multi-paso, con especial énfasis en razonamiento científico y de múltiples opciones (mejora medida en GPQA-Diamond y ARC-Challenge).
- Modo de razonamiento con etiquetas think, heredado del modelo base y reforzado por las trazas de Opus.
- Capacidades de visión: pipeline image-text-to-text con torre de visión heredada del base.
- Generación de código, incluyendo el cumplimiento de restricciones de formato combinadas ("no prose" + "no markdown", "no prose" + "no comments") sin caer en bucles.
- Decodificación especulativa mediante cabeza MTP (disponible en los formatos MTPLX para Apple Silicon).
- Conversación multi-turno mediante plantilla de chat de Qwen.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento científico asistido: el modelo mejora GPQA-Diamond de 0,2323 a 0,4697 (loglikelihood, sin thinking) respecto al base, por lo que es adecuado para responder preguntas de nivel posgrado en física, química y biología en entornos de investigación donde se necesita un modelo abierto y desplegable en local.
- Generación de código con restricciones de formato estrictas: la corrección del bucle de autoverificación permite usarlo en pipelines que exigen salida sin prosa ni markdown (por ejemplo, generación de parches o fragmentos de código para CI/CD), donde la v1 fallaba consumiendo todo el presupuesto de tokens.
- Análisis de documentos con imágenes: al conservar la torre de visión del base, puede procesar capturas, diagramas o figuras junto con texto en tareas de extracción y descripción.
- Evaluación comparativa de modelos destilados: sirve como referencia reproducible para estudiar la transferencia de razonamiento de Claude Opus a modelos abiertos, con protocolo de evaluación documentado (lm-evaluation-harness, 0-shot, loglikelihood).
- Despliegue en Apple Silicon: las variantes MLX 4-bit/8-bit y MTPLX 3-bit/4-bit con cabeza MTP permiten ejecutar el modelo en Macs con memoria unificada, incluyendo decodificación especulativa para reducir latencia.
- Servicio de inferencia en GPU con FP8: la variante block-wise FP8 para sglang y transformers reduce el footprint de memoria frente a BF16 en despliegues de producción.
- Experimentación académica con LoRA: la receta completa (rango, targets, hiperparámetros, dataset) está documentada, lo que facilita reproducir o extender el ajuste fino.

## Benchmarks y rendimiento

Resultados publicados por el autor con lm-evaluation-harness, 0-shot, loglikelihood (opción múltiple), plantilla de chat desactivada y --limit 500 por tarea. Base y destilado se evaluaron con el mismo protocolo, por lo que la columna delta es la comparación relevante; los valores absolutos no son comparables con los de otros harness.

| Tarea | Métrica | Base | v2 | Delta | Delta v1 |
|---|---|---:|---:|---:|---:|
| wikitext | perplejidad por palabra (menor es mejor) | 8,4335 | 8,3788 | −0,055 | −0,09 |
| mmlu | acc | 0,8494 | 0,8476 | −0,002 | −0,001 |
| hellaswag | acc_norm | 0,7420 | 0,7500 | +0,008 | −0,002 |
| arc_challenge | acc_norm | 0,5880 | 0,6220 | +0,034 | +0,042 |
| gpqa_diamond | acc_norm | 0,2323 | 0,4697 | +0,237 | +0,263 |

Comprobación de la corrección del bug (temperatura 0, semilla 1234, prompt fib(n)):

| Prueba | v1 | v2 |
|---|---|---|
| "no prose" + "no markdown" | 3000/3000 tokens, sin salida visible | 87/4096 tokens, código devuelto |
| "no prose" + "no comments" | 3000/3000 tokens, sin salida visible | 73/4096 tokens, código devuelto |
| Mismas restricciones, otra tarea | no ejecutado | 43/4096 tokens, código devuelto |

Las tres pruebas cerraron las etiquetas think con normalidad y devolvieron código. El autor advierte que GPQA-Diamond se mide aquí por loglikelihood sin thinking, por lo que el base puntúa cerca del azar (25 %) y no debe compararse con la cifra publicada por Qwen (medida con thinking y otro harness). En ARC-Challenge, con 500 muestras, deltas de ±0,01 en HellaSwag y ARC están dentro del ruido.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el checkpoint ocupa 55,6 GB, por lo que se necesitan al menos 64 GB de memoria de GPU para cargarlo completo (el autor indica "GPUs que puedan alojar el checkpoint de 55,6 GB").
- GPU recomendadas: A100 80 GB (usada para el entrenamiento), H100 80 GB; para FP8, GPUs con soporte de FP8 block-wise vía sglang o transformers.
- GPU de consumo: el BF16 no cabe en GPUs consumer de 24 GB; las variantes GGUF (de BF16 a IQ1_M) y MLX 4-bit/8-bit permiten ejecución en hardware con menos memoria, incluidas Macs con memoria unificada.
- Opciones de despliegue: transformers (repo principal), llama.cpp (GGUF con mmproj para visión), sglang y transformers (FP8), mlx-vlm (MLX 4-bit y 8-bit), MTPLX con cabeza MTP para decodificación especulativa en Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento requirió unas 4 h 15 min en una A100 80 GB para 696 pasos con MAX_SEQ 4096.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| barozp/Qwen3.8-27B-Opus-Distill-v2 | 27B | no disponible | Apache 2.0 | Este modelo; corrige el bucle de v1; GPQA-Diamond +0,237 sobre el base |
| barozp/Qwen3.8-27B-Opus-Distill (v1) | 27B | no disponible | Apache 2.0 | Versión anterior con el bug de bucle de autoverificación; GPQA-Diamond +0,263 |
| rico03/Qwen3.8-27B-Claude-Opus-Reasoning-Distilled | 27B | no disponible | no disponible | Otro fine-tune de Opus sobre Qwen3.8-27B; no comparado con este modelo en el protocolo del autor |
| timteh673/Qwen3.8-27B-Opus-Reasoning-Control-BF16 | 27B | no disponible | no disponible | Fine-tune de Opus sobre Qwen3.8-27B; no comparado con este modelo en el protocolo del autor |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | no disponible | Modelo base; referencia de los deltas de la tabla de benchmarks |

## Limitaciones y advertencias

- El recuento de parámetros (27B) procede del nombre del modelo y no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El autor no documenta sesgos conocidos; al entrenarse sobre trazas de Claude Opus, puede heredar sesgos de estilo y de contenido de ese modelo, no evaluados en la model card.
- Riesgo de alucinación: no evaluado en la información proporcionada; las mejoras se miden en tareas de opción múltiple por loglikelihood, no en generación abierta.
- El fallo de bucle está corregido en las tres pruebas del reporter, pero no se ha verificado de forma exhaustiva con otras combinaciones de restricciones de formato.
- Los deltas en HellaSwag y ARC-Challenge (±0,01 con 500 muestras) están dentro del ruido; no deben interpretarse como mejoras robustas.
- GPQA-Diamond se mide sin thinking y por loglikelihood; no es comparable con las cifras publicadas por Qwen.
- La longitud de contexto del modelo no está documentada; el entrenamiento usó MAX_SEQ 4096, por lo que no hay garantía de comportamiento óptimo más allá de esa longitud.
- Idiomas soportados no documentados; no hay evaluación multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B y los datos de destilación de Opus pueden estar sujetos a condiciones adicionales que la model card no detalla.
- La torre de visión y la cabeza MTP no se entrenaron; su comportamiento es el del modelo base, sin mejoras por destilación.
- El autor no registró las versiones de transformers ni de PEFT usadas, lo que dificulta la reproducibilidad exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Versión v1: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill
- Discusión del bug en v1: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill/discussions/1
- Dataset de destilación v2: https://huggingface.co/datasets/barozp/opus-reasoning-distill-v2
- GGUF (BF16 a IQ1_M, con mmproj): https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-GGUF
- FP8 block-wise: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-FP8
- MLX 4-bit: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-MLX-4bit
- MLX 8-bit: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-MLX-8bit
- MTPLX 3-bit con cabeza MTP: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-MTPLX-3bit
- MTPLX 4-bit con cabeza MTP: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-MTPLX-4bit
- Alternativa de la comunidad: https://huggingface.co/rico03/Qwen3.8-27B-Claude-Opus-Reasoning-Distilled
- Alternativa de la comunidad: https://huggingface.co/timteh673/Qwen3.8-27B-Opus-Reasoning-Control-BF16
