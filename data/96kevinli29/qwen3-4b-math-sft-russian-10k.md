# 96kevinli29/Qwen3-4B-Math-SFT-Russian-10k

## Resumen

Qwen3-4B-Math-SFT-Russian-10k es un ajuste fino de parámetros completos (full-parameter SFT) del modelo base Qwen3-4B de Alibaba Qwen, entrenado exclusivamente sobre trazas de razonamiento matemático en ruso. Lo desarrolla el autor 96kevinli29 en el marco de un estudio académico sobre razonamiento multilingüe, publicado en arXiv (2609.37104) y aceptado en AAAI 2027. El modelo no busca ser un asistente general, sino servir como control experimental: responde a la pregunta de si entrenar en seis idiomas a la vez degrada el rendimiento frente a entrenar en uno solo.

El modelo parte de Qwen3-4B, un transformer causal denso de 4.411.424.256 parámetros (4,4 mil millones), y se ajusta sobre 9.179 soluciones matemáticas de cadena de pensamiento larga escritas en ruso, traducidas automáticamente de las trazas en inglés del dataset OpenR1-Math-220k. Se libera el checkpoint de la época 1 de un entrenamiento configurado a 3 épocas.

Su relevancia es metodológica más que de producto: proporciona un punto de comparación reproducible para medir el coste del multilingüismo en el post-entrenamiento de razonamiento. El autor recomienda explícitamente usar el modelo de seis idiomas (Qwen3-4B-Multilingual-Reasoning-SFT) si el objetivo es construir sobre él, y reservar este checkpoint para experimentación y evaluación controlada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (familia Qwen3) |
| Parámetros totales | 4.411.424.256 (4,4 mil millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32.768 tokens en entrenamiento; ventana nativa de Qwen3-4B no especificada en la información disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; compatible con cuantización estándar vía transformers/llama.cpp, no confirmado por el autor) |
| Idiomas soportados | ruso (entrenamiento y evaluación); evaluado también en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,8 GB) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-4B original: un transformer causal denso con atención completa, sin mezcla de expertos ni mecanismos híbridos SSM. El ajuste es de parámetros completos (no LoRA) mediante el trainer SFT de verl con FSDP, en bfloat16, sobre 4 GPU A100-40GB en un nodo de MeluXina (LuxProvide). El objetivo es entropía cruzada a nivel de token sobre toda la respuesta, incluyendo la traza de razonamiento.

Los hiperparámetros son AdamW con lr 2e-5 y decaimiento coseno hasta 0,1×, warmup ratio 0,01, weight decay 0,1, batch de 4 trazas con contexto de hasta 32.768 tokens y gradient clipping de 1,0. Se configuraron 3 épocas y se libera la época 1. Los datos son 9.179 soluciones de matemáticas de competición en ruso, traducidas automáticamente desde las trazas en inglés de OpenR1-Math-220k; no hay RLHF ni DPO, solo SFT supervisado. El modelo conserva la plantilla de chat de Qwen3 con modo thinking activado, de modo que el razonamiento se emite entre etiquetas think.

## Capacidades

- Generación de texto y razonamiento matemático de competición (AIME, AMC) con cadena de pensamiento larga en ruso.
- Razonamiento multi-paso con presupuesto de hasta 24.576 tokens de generación en la evaluación publicada.
- Modo thinking nativo de Qwen3 (razonamiento visible entre etiquetas think).
- Conversación multi-turno mediante la plantilla de chat de Qwen3.
- Capacidad multilingüe residual heredada del modelo base, aunque el ajuste se centra en ruso; evaluado en ruso e inglés.
- No se documenta soporte específico de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes, visión ni audio.

## Casos de uso

- Control experimental en investigación sobre razonamiento multilingüe: sirve para aislar el efecto de entrenar en un solo idioma frente a seis, comparando con el modelo multilingüe sobre el mismo conjunto de problemas.
- Evaluación de degradación por traducción automática: al entrenarse sobre datos traducidos, permite medir cuánto rendimiento se pierde respecto a trazas nativas en inglés.
- Generación de soluciones matemáticas en ruso para docencia: puede producir explicaciones paso a paso de problemas de competición en ruso, útil para materiales educativos.
- Estudio de bucles de repetición: su tasa de respuestas no terminadas (27,9% en ruso) lo convierte en un caso de análisis para investigar fallos de terminación en modelos de razonamiento.
- Benchmarking de infraestructura de inferencia: con 4,4 mil millones de parámetros y contexto de 32K, es un banco de pruebas manejable para medir throughput de decodificación larga en vLLM o TGI.
- Reproducción de resultados académicos: permite replicar las cifras del paper (J@1 y J@16 por idioma) con el script de evaluación publicado.
- Punto de partida para ajustes posteriores en ruso: aunque el autor recomienda el modelo multilingüe, este checkpoint puede servir como inicialización para SFT específico en ruso con datos nativos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 70 problemas de competición (30 AIME-2026 + 40 AMC-2023) por idioma, 16 muestras a temperatura 0,7 y presupuesto de 24.576 tokens. J@1 y J@16 miden respuestas "entregadas" (correctas, en el idioma solicitado y terminadas).

| Idioma | Correctas | En idioma | No terminadas | J@1 | J@16 | J@1 Qwen3-4B original | J@1 SFT multilingüe |
|---|---|---|---|---|---|---|---|
| Inglés | 68,1% | 99,7% | 8,1% | 67,9% | 88,6% | 80,4% | 71,7% |
| Ruso | 61,4% | 99,7% | 27,9% | 59,1% | 84,3% | 69,1% | 61,2% |

El modelo fue evaluado únicamente en ruso e inglés.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 9 GB solo para pesos, más caché KV; con contexto de 24K-32K la huella crece de forma notable.
- GPU recomendadas: A100-40GB u H100 para contexto largo sin cuantizar; el entrenamiento se realizó con 4 × A100-40GB.
- Cabe en GPU de consumo: sí en RTX 4090 (24 GB) o RTX 3090 (24 GB) en bfloat16 con contexto moderado; en GPUs de 16 GB o menos requiere cuantización (4-bit u 8-bit) para contexto largo.
- Opciones de despliegue: transformers 4.x y 5.x (confirmado por el autor), text-generation-inference (tag endpoints_compatible), y previsiblemente vLLM y llama.cpp con conversión a GGUF, aunque no confirmado en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | J@1 ruso | J@1 inglés | Licencia | Notas |
|---|---|---|---|---|---|---|
| Qwen3-4B-Math-SFT-Russian-10k (este) | 4,4B | 32K en entrenamiento | 59,1% | 67,9% | Apache 2.0 | Control monolingüe ruso |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4,4B | 32K en entrenamiento | 61,2% | 71,7% | Apache 2.0 | Seis idiomas, recomendado por el autor |
| Qwen3-4B original | 4,4B | no disponible | 69,1% | 80,4% | Apache 2.0 | Base sin SFT de razonamiento en ruso |
| Qwen3-4B-Math-SFT-English-10k | 4,4B | 32K en entrenamiento | no disponible | no disponible | Apache 2.0 | Control monolingüe inglés |

El dato llamativo es que el Qwen3-4B original supera a ambos modelos ajustados en J@1, lo que sugiere que el SFT sobre trazas traducidas no mejora —y de hecho degrada— la entrega de respuestas correctas en este protocolo de evaluación.

## Limitaciones y advertencias

- Checkpoint de control: una sola semilla, un solo idioma, solo matemáticas y datos de entrenamiento traducidos automáticamente; no es un modelo de propósito general.
- Bucles de repetición: puede entrar en bucles en problemas largos, con un 27,9% de respuestas no terminadas en ruso.
- Rendimiento inferior al modelo base en J@1 (59,1% frente a 69,1% en ruso; 67,9% frente a 80,4% en inglés).
- Evaluado solo en ruso e inglés; el comportamiento en otros idiomas no está caracterizado.
- Riesgo de alucinación en demostraciones matemáticas no verificado más allá del conjunto de evaluación.
- Sesgos: no documentados en la información disponible, pero hereda los del modelo base y los de la traducción automática del dataset.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está pensado ni validado para producción.
- El autor recomienda usar el modelo multilingüe para cualquier aplicación real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Russian-10k
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Modelo multilingüe recomendado: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de evaluación: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Paper: https://arxiv.org/abs/2609.37104
- Página del proyecto: https://seafill.info/multilingual-reasoning/
- Código: https://github.com/96kevinli29/multilingual-reasoning-post-training
- Trainer SFT: https://github.com/volcengine/verl
- Controles adicionales: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Chinese-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Spanish-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-French-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Arabic-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-43k
