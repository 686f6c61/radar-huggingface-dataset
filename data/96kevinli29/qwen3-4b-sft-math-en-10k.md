# 96kevinli29/Qwen3-4B-SFT-Math-en-10k

## Resumen

Qwen3-4B-Math-SFT-English-10k es un ajuste fino de parámetros completos del modelo base Qwen3-4B, desarrollado por 96kevinli29 (Hongyang Li y colaboradores) como checkpoint de control para el artículo "What Does Post-Training Change in Multilingual Reasoning?" (AAAI 2027). El modelo se ha entrenado sobre 9.800 trazas de razonamiento matemático en inglés extraídas del dataset OpenR1-Math-220k, con el objetivo de aislar el efecto del idioma de los datos de entrenamiento frente al ajuste multilingüe de seis lenguas que los autores evalúan en el mismo trabajo.

La relevancia de este checkpoint es metodológica más que práctica: sirve para demostrar que el ajuste supervisado monolingüe en inglés no recupera el rendimiento del modelo original (80,4% en inglés frente a 71,3%), y que el modelo sigue razonando en inglés aunque se le planteen problemas en español, francés o árabe. No está pensado como modelo de producción, sino como referencia experimental reproducible.

Arquitectónicamente es un transformer causal denso de 4.411.424.256 parámetros (4,4B), con la plantilla de chat de Qwen3 y modo de razonamiento activado, entrenado con el framework verl sobre 4 GPU A100-40GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) |
| Parámetros totales | 4.411.424.256 (4,4B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento); ventana nativa de Qwen3-4B no especificada en la información disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors bfloat16; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | inglés (entrenamiento y entrega); el modelo base Qwen3-4B es multilingüe y conserva comprensión de otros idiomas, pero no entrega razonamiento en ellos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer causal denso con atención estándar y plantilla de chat con modo de razonamiento (etiquetas think). El ajuste es de parámetros completos (full-parameter SFT), no LoRA, con objetivo de entropía cruzada a nivel de token sobre toda la respuesta, incluyendo la traza de razonamiento. Se usó el trainer SFT de verl con FSDP, precisión bfloat16, AdamW con learning rate 2e-5 y decaimiento coseno a 0,1×, warmup ratio 0,01, weight decay 0,1 y gradient clipping de 1,0. El batch fue de 4 trazas con contexto de hasta 32.768 tokens, y se libera la época 1 de las 3 configuradas. El entrenamiento se ejecutó en 4 × A100-40GB en MeluXina (LuxProvide).

Los datos son 9.800 soluciones matemáticas de cadena de pensamiento larga en inglés procedentes de OpenR1-Math-220k. No se aplicó RLHF ni DPO: es SFT puro sobre trazas de razonamiento. La innovación del trabajo no está en el modelo sino en el diseño experimental: comparar este control monolingüe inglés con el ajuste de seis lenguas y con el Qwen3-4B original permite atribuir la caída de precisión al mezclar idiomas en el entrenamiento, no al ajuste en sí.

## Capacidades

- Generación de texto y razonamiento matemático de competición (AIME, AMC) con cadenas de pensamiento largas.
- Modo de razonamiento activado mediante la plantilla de chat de Qwen3 (etiquetas think); el razonamiento visible se emite en inglés.
- Resolución de problemas en inglés con entrega correcta del 71,3% y finalización del 95,8% en el conjunto de evaluación de los autores.
- Comprensión de problemas planteados en español, francés y árabe (precisión del 66,7%, 67,8% y 67,4% respectivamente), aunque la respuesta visible se emite en inglés.
- Soporte de tool calling y function calling: heredado del modelo base Qwen3-4B, no validado específicamente en este checkpoint.
- Capacidades de agente y razonamiento multi-paso: parcialmente heredadas del base, sin evaluación publicada en esta ficha.
- Multilingüismo: limitado en la práctica; el modelo no entrega razonamiento en el idioma solicitado salvo inglés, chino y ruso (99,9% y 99,3% de entrega en idioma, respectivamente).

## Casos de uso

- Reproducción de experimentos de investigación: sirve como control monolingüe para estudios sobre el efecto del idioma en el post-entrenamiento de razonadores matemáticos, comparándolo con el ajuste multilingüe y con Qwen3-4B original.
- Evaluación de la fidelidad lingüística del razonamiento: permite medir si un SFT en un solo idioma preserva o degrada la capacidad de responder en el idioma de la pregunta, usando el dataset Multilingual-Math-Reasoning-Eval.
- Generación de soluciones matemáticas en inglés para pipelines de datos sintéticos: con 71,3% de precisión en problemas de competición, puede emplearse para producir trazas de razonamiento en inglés que luego se filtran por corrección.
- Análisis de ablación de datasets: al existir variantes por idioma (chino, español, francés, árabe, ruso) y una versión inglesa de 43K, permite aislar el efecto del volumen y del idioma de los datos.
- Tutoría matemática en inglés con razonamiento visible: el modelo expone la cadena de pensamiento completa, útil para entornos educativos donde se quiera auditar el proceso, no solo el resultado.
- Benchmarking de infraestructura de inferencia: con 4,4B parámetros y contexto de 32K, es un candidato manejable para medir throughput y latencia de stacks como vLLM o TGI en GPUs de 24-40 GB.

## Benchmarks y rendimiento

Resultados sobre 70 problemas de competición (30 AIME-2026 + 40 AMC-2023) por idioma, 16 muestras a temperatura 0,7 y presupuesto de 24.576 tokens. J@1 mide entrega correcta, en idioma y terminada.

| Idioma | Correcto | En idioma | Sin terminar | J@1 | J@16 | J@1 Qwen3-4B original | J@1 SFT multilingüe |
|---|---|---|---|---|---|---|---|
| Inglés | 71,3% | 100,0% | 4,2% | 71,3% | 90,0% | 80,4% | 71,7% |
| Chino | 61,0% | 99,9% | 11,6% | 60,7% | 84,3% | 73,8% | 57,3% |
| Español | 66,7% | 0,0% | 3,5% | 0,0% | 0,0% | 0,1% | 64,6% |
| Francés | 67,8% | 0,0% | 2,8% | 0,0% | 0,0% | 0,0% | 64,6% |
| Árabe | 67,4% | 0,0% | 2,1% | 0,0% | 0,0% | 0,0% | 53,6% |
| Ruso | 55,2% | 99,3% | 23,3% | 54,0% | 78,6% | 69,1% | 61,2% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9 GB solo para pesos, más KV cache; con contexto de 24K-32K se recomienda al menos 24 GB.
- GPU recomendadas: A100-40GB u H100 para contexto completo y batch; RTX 4090 (24 GB) para contexto moderado en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090 con bf16 y contexto reducido, o en GPUs de 16-24 GB con cuantización de 8 bits (no publicada por el autor, habría que generarla).
- Opciones de despliegue: transformers 4.x y 5.x (soporte oficial), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | J@1 inglés | J@1 español | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-4B-Math-SFT-English-10k | 4,4B | 32K (entrenamiento) | 71,3% | 0,0% | Apache 2.0 | Hugging Face |
| Qwen3-4B (original) | 4,4B | no disponible | 80,4% | 0,1% | Apache 2.0 | Hugging Face |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4,4B | 32K (entrenamiento) | 71,7% | 64,6% | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Checkpoint de control experimental: una sola semilla, datos solo en inglés y solo matemáticas; no es un modelo para producción general.
- No corrige el idioma del razonamiento: en español, francés y árabe la entrega en idioma es del 0,0%, aunque la precisión sea del 66-68%.
- Degrada el rendimiento respecto al Qwen3-4B original en inglés (71,3% frente a 80,4%) y en chino y ruso.
- Riesgo de alucinación en matemáticas: el 4,2% de las respuestas en inglés no termina y las trazas largas pueden contener pasos plausibles pero incorrectos.
- Sesgos: no documentados por el autor; al entrenar solo con datos en inglés, puede amplificar sesgos lingüísticos y culturales del corpus OpenR1-Math.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B arrastra sus propias condiciones; conviene revisarlas antes de desplegar.
- El dataset de evaluación está construido por los propios autores, lo que puede introducir sesgo de selección en las cifras reportadas.
- No se han publicado cuantizaciones oficiales ni resultados de benchmarks estándar, lo que dificulta comparaciones externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-SFT-Math-en-10k
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Artículo: https://arxiv.org/abs/2609.37104
- Página del proyecto: https://seafill.info/multilingual-reasoning/
- Código: https://github.com/96kevinli29/multilingual-reasoning-post-training
- Dataset de evaluación: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Variante multilingüe: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Control inglés 43K: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-43k
- Framework de entrenamiento: https://github.com/volcengine/verl
