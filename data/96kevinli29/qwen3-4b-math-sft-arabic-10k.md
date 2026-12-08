# 96kevinli29/Qwen3-4B-Math-SFT-Arabic-10k

## Resumen

Qwen3-4B-Math-SFT-Arabic-10k es un ajuste fino de parámetros completos (full-parameter SFT) del modelo Qwen/Qwen3-4B, desarrollado por 96kevinli29 en el marco de un estudio académico sobre razonamiento multilingüe. El modelo se entrena exclusivamente con 9.347 trazas de cadena de pensamiento larga en árabe, traducidas automáticamente del inglés a partir del dataset OpenR1-Math-220k. Su propósito no es ser un producto final, sino servir como control experimental para responder una pregunta concreta: si entrenar en seis idiomas a la vez degrada el rendimiento frente a entrenar en uno solo.

El modelo resuelve un problema práctico de equidad y seguridad: los modelos de razonamiento abiertos tienden a razonar en inglés aunque se les plantee el problema en árabe, de modo que el usuario no puede verificar ni aprender del razonamiento. Este checkpoint produce trazas de razonamiento visibles en árabe (99,8% de las respuestas en el idioma solicitado) manteniendo cierta corrección matemática. Es relevante ahora porque acompaña al artículo "What Does Post-Training Change in Multilingual Reasoning?" (AAAI 2027) y porque demuestra que el ajuste monolingüe no supera al multilingüe en su propia lengua.

Arquitectura transformer causal derivada de Qwen3-4B, con 4.411.424.256 parámetros totales y licencia Apache 2.0. El checkpoint liberado corresponde a la época 1 de un entrenamiento configurado a 2 épocas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only), base Qwen3-4B |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 24.576 tokens (presupuesto de entrenamiento y generación) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Árabe (entrenamiento y evaluación); evaluación también en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer causal decoder-only con modo de pensamiento activable mediante plantilla de chat. El ajuste es de parámetros completos con el trainer SFT de verl, usando FSDP, precisión bfloat16 y clipping de gradiente de 1.0. La función objetivo es entropía cruzada a nivel de token sobre toda la respuesta, incluyendo la traza de razonamiento. El optimizador es AdamW con lr 2e-5, decaimiento coseno hasta 0,1×, warmup ratio 0,01 y weight decay 0,1. El batch es de 4 trazas con contexto de hasta 24.576 tokens, entrenado en 4 × A100-40GB en un nodo de MeluXina (LuxProvide).

Los datos de entrenamiento son 9.347 soluciones matemáticas de cadena de pensamiento larga en árabe, traducidas automáticamente del inglés a partir de OpenR1-Math-220k. No se reporta RLHF ni DPO; es SFT supervisado puro sobre trazas. La innovación metodológica no está en la arquitectura sino en el diseño experimental: este checkpoint es uno de siete controles (inglés, chino, español, francés, ruso, inglés a 43K y el modelo multilingüe de seis idiomas) que permiten aislar el efecto del idioma de entrenamiento sobre el razonamiento.

## Capacidades

- Generación de texto y razonamiento matemático con cadena de pensamiento visible en árabe.
- Modo de pensamiento de Qwen3 activado por plantilla de chat, con la traza dentro de etiquetas think.
- Resolución de problemas de competición (AIME, AMC) con presupuesto de hasta 24.576 tokens.
- Generación con muestreo (temperatura 0,7 en la evaluación oficial) y decodificación multi-muestra.
- Conversación multi-turno mediante la plantilla de chat de Qwen3.
- Evaluación cruzada árabe-inglés: plantea problemas en un idioma y razona en el solicitado.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación sobre razonamiento multilingüe: sirve como control monolingüe para comparar con el modelo de seis idiomas en los mismos 70 problemas, aislando el efecto del idioma de entrenamiento.
- Tutoría matemática en árabe: el modelo expone la cadena de pensamiento en árabe, de modo que el estudiante puede seguir y verificar cada paso en lugar de recibir solo la respuesta final.
- Evaluación de equidad lingüística: permite medir la tasa de respuestas "entregadas" (correctas, en idioma y terminadas) frente a modelos que razonan en inglés, con la métrica J@1 y J@16 del paper.
- Generación de datos sintéticos de razonamiento en árabe: las trazas generadas pueden filtrarse por corrección y reutilizarse para aumentar corpus matemáticos en árabe.
- Reproducción de experimentos académicos: con el prompt de ejemplo y el dataset Multilingual-Math-Reasoning-Eval se reproducen las cifras de la tabla de resultados con 16 muestras por problema.
- Estudio de fallos de terminación: la columna "Did not finish" (34,2% en árabe) lo convierte en un banco de pruebas para detectar y analizar bucles de repetición en problemas largos.
- Despliegue en investigación con recursos limitados: 4.411 millones de parámetros permiten inferencia en una sola GPU de 40 GB o en GPUs de consumo con cuantización, aunque el autor no publica pesos cuantizados.

## Benchmarks y rendimiento

Evaluación sobre 70 problemas de competición (30 AIME-2026 + 40 AMC-2023) por idioma, 16 muestras cada uno, temperatura 0,7 y presupuesto de 24.576 tokens. Una respuesta se considera "entregada" (J) si es correcta (C), está en el idioma solicitado (L) y termina (T).

| Idioma | Correctas | En idioma | Sin terminar | J@1 | J@16 | J@1 Qwen3-4B original | J@1 SFT multilingüe |
|---|---|---|---|---|---|---|---|
| Inglés | 69,5% | 100,0% | 9,1% | 69,3% | 90,0% | 80,4% | 71,7% |
| Árabe | 53,2% | 99,8% | 34,2% | 51,0% | 82,9% | 0,0% | 53,6% |

El modelo fue evaluado únicamente en árabe e inglés. El dato más relevante: el Qwen3-4B original entrega un 0,0% en árabe (razona en inglés), mientras que este ajuste alcanza 51,0% en J@1, ligeramente por debajo del 53,6% del modelo multilingüe de seis idiomas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8,8 GB en bfloat16 para los pesos (tamaño del repo), más caché KV para contextos de hasta 24.576 tokens, que puede añadir varios GB según el batch.
- GPU recomendadas: A100-40GB (la usada en entrenamiento), H100, L40S o RTX 6000 Ada para inferencia cómoda con contexto completo.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bfloat16 con contexto moderado; en GPUs de 16 GB o menos requiere cuantización, no publicada por el autor.
- Despliegue: transformers 4.x y 5.x (verificado por el autor), text-generation-inference (tag endpoints_compatible) y, previsiblemente, vLLM y llama.cpp tras convertir los pesos, aunque no se documenta soporte explícito.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | J@1 árabe | J@1 inglés | Licencia |
|---|---|---|---|---|---|
| Qwen3-4B-Math-SFT-Arabic-10k | 4,41B | 24.576 | 51,0% | 69,3% | Apache 2.0 |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4,41B (base) | 24.576 | 53,6% | 71,7% | Apache 2.0 |
| Qwen/Qwen3-4B (original) | 4,41B | 32.768 (Qwen3) | 0,0% | 80,4% | Apache 2.0 |
| Qwen3-4B-Math-SFT-English-10k | 4,41B (base) | 24.576 | no disponible | no disponible | Apache 2.0 |

La comparación es directa porque todos los controles comparten base, datos de origen y protocolo de evaluación. El modelo monolingüe en árabe no supera al multilingüe en árabe (51,0% frente a 53,6%), lo que respalda la conclusión del paper de que entrenar en varios idiomas no penaliza el rendimiento por lengua.

## Limitaciones y advertencias

- Checkpoint de control experimental: una semilla, un idioma, solo matemáticas y datos de entrenamiento traducidos automáticamente; no está pensado como modelo de producción general.
- Bucles de repetición en problemas largos: el 34,2% de las respuestas en árabe no terminan, lo que exige timeouts y límites de tokens en cualquier despliegue.
- Riesgo de alucinación en pasos intermedios: la corrección final en árabe (53,2%) es notablemente inferior a la de inglés (69,5%), de modo que el razonamiento visible puede contener errores plausibles.
- Cobertura lingüística limitada: solo se entrenó y evaluó en árabe (con evaluación en inglés); no hay garantía de comportamiento en otros idiomas.
- Sesgos de los datos traducidos: las trazas provienen de traducción automática del inglés, con posible pérdida de matices matemáticos y terminología.
- Licencia Apache 2.0 permite uso comercial, pero el autor recomienda explícitamente usar el modelo multilingüe de seis idiomas para construir sobre él.
- Sin cuantizaciones oficiales publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo sin trabajo adicional de conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Arabic-10k
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Modelo multilingüe recomendado: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Controles: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-10k · https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Chinese-10k · https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Spanish-10k · https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-French-10k · https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Russian-10k · https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-43k
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de evaluación: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Artículo: https://arxiv.org/abs/2609.37104
- Página del proyecto: https://seafill.info/multilingual-reasoning/
- Código: https://github.com/96kevinli29/multilingual-reasoning-post-training
- Framework de entrenamiento: https://github.com/volcengine/verl
