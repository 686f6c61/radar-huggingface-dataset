# 96kevinli29/Qwen3-4B-SFT-Math-zh-10k

## Resumen

Qwen3-4B-Math-SFT-Chinese-10k es un ajuste fino de parámetros completos (full-parameter SFT) del modelo Qwen3-4B de Alibaba, desarrollado por Hongyang Li y colaboradores (Universidad de Luxemburgo y Sea-Fill Community) y publicado bajo el identificador 96kevinli29. El modelo se ha entrenado exclusivamente sobre 9.334 trazas de razonamiento matemático en chino, traducidas automáticamente desde las trazas en inglés del dataset OpenR1-Math-220k, con el objetivo de producir cadenas de pensamiento largas en chino.

La finalidad del modelo no es el uso general, sino servir como control experimental en el artículo "What Does Post-Training Change in Multilingual Reasoning?" (arXiv:2609.37104, aceptado en AAAI 2027). La pregunta que responde es si entrenar en seis idiomas simultáneamente degrada el rendimiento frente a entrenar en uno solo. Por tanto, es un checkpoint de investigación, no un modelo de producción.

Arquitectura transformer causal de 4.411 millones de parámetros (4,4B), con ventana de contexto de 32.768 tokens durante el entrenamiento y presupuesto de generación de 24.576 tokens en evaluación. Se distribuye en safetensors con licencia Apache 2.0 y soporte nativo para transformers 4.x y 5.x.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), decoder-only |
| Parámetros totales | 4.411.424.256 (4,4B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en entrenamiento; 24.576 tokens de presupuesto de generación en evaluación |
| Tipos de cuantización | no disponible en la información proporcionada (pesos en bfloat16; compatible con cuantización estándar vía transformers/llama.cpp) |
| Idiomas soportados | chino (entrenamiento); evaluado en chino e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only con atención causal estándar y modo de razonamiento (thinking) activado mediante la plantilla de chat de Qwen3. El ajuste fino es de parámetros completos con objetivo de entropía cruzada a nivel de token sobre toda la respuesta, incluyendo la traza de razonamiento. Se usó el entrenador SFT de verl con FSDP, AdamW con lr 2e-5 y decaimiento coseno hasta 0,1×, warmup ratio 0,01, weight decay 0,1, precisión bfloat16 y gradient clipping de 1,0. El batch fue de 4 trazas con contexto de hasta 32.768 tokens.

El dataset de entrenamiento son 9.334 soluciones matemáticas de cadena de pensamiento larga en chino, traducidas automáticamente desde las trazas en inglés de OpenR1-Math-220k. Se configuraron 3 épocas, pero solo se publica el checkpoint de la época 1. El entrenamiento se ejecutó en 4 × A100-40GB en un nodo de MeluXina (LuxProvide). No hubo RLHF ni DPO: es SFT supervisado puro. La innovación metodológica no está en la arquitectura sino en el diseño experimental: este checkpoint es el control monolingüe (chino) frente al modelo multiidioma de seis lenguas del mismo artículo.

## Capacidades

- Generación de texto y razonamiento matemático con cadenas de pensamiento largas en chino.
- Modo thinking activado por defecto mediante la plantilla de chat de Qwen3; el razonamiento se emite entre etiquetas think.
- Resolución de problemas de competición (AIME, AMC) con muestreo a temperatura 0,7 y hasta 16 muestras por problema.
- Generación multi-turno conversacional (pipeline text-generation, plantilla de chat).
- Capacidades heredadas de Qwen3-4B: generación de código, matemáticas e instrucciones generales, aunque el ajuste se centra en matemáticas en chino.
- Soporte de tool calling y function calling: no documentado específicamente para este checkpoint; heredado potencialmente de la base, pero no validado en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este checkpoint.
- Capacidades multilingües: limitadas al chino en entrenamiento; evaluado también en inglés, con caída de rendimiento respecto a la base.

## Casos de uso

- Control experimental en investigación sobre razonamiento multilingüe: sirve para aislar el efecto del idioma de entrenamiento comparando con el modelo de seis lenguas sobre los mismos 70 problemas de AIME-2026 y AMC-2023.
- Evaluación de la degradación por traducción automática: permite medir cuánto pierde un modelo entrenado con trazas traducidas frente a trazas nativas, útil para estudiar calidad de datos sintéticos.
- Estudio de repetición y no finalización en cadenas de pensamiento largas: con un 17,5% de respuestas no terminadas en chino, es un banco de pruebas para técnicas de control de bucles.
- Réplica de experimentos de SFT matemático: el artículo y el código en GitHub permiten reproducir el pipeline completo con verl y FSDP sobre 4 × A100-40GB.
- Generación de soluciones matemáticas en chino para datasets de evaluación: puede producir trazas etiquetadas por idioma para construir benchmarks como Multilingual-Math-Reasoning-Eval.
- Fine-tuning posterior como punto de partida monolingüe: base para experimentos de alineación o RL sobre razonamiento matemático en chino, aunque el autor recomienda usar el modelo multiidioma para construir.

## Benchmarks y rendimiento

Evaluación sobre 70 problemas de competición (30 AIME-2026 + 40 AMC-2023) del dataset Multilingual-Math-Reasoning-Eval, 16 muestras por problema, temperatura 0,7, presupuesto de 24.576 tokens. Una respuesta se considera "entregada" (J@k) cuando es correcta, está en el idioma solicitado y termina.

| Idioma | Correcto | En idioma | No termina | J@1 | J@16 | J@1 Qwen3-4B publicado | J@1 SFT multiidioma |
|---|---|---|---|---|---|---|---|
| Inglés | 66,5% | 99,8% | 12,1% | 66,2% | 88,6% | 80,4% | 71,7% |
| Chino | 60,4% | 99,9% | 17,5% | 60,2% | 84,3% | 73,8% | 57,3% |

El modelo solo se evaluó en chino e inglés. El checkpoint monolingüe supera al multiidioma en chino (60,2% vs 57,3% J@1) pero queda por debajo del Qwen3-4B original en ambos idiomas.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 8,8 GB solo para pesos; con caché KV para 24.576 tokens de contexto se recomienda al menos 24 GB.
- GPU recomendadas: A100-40GB (la usada en entrenamiento), H100, L40S; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) para contexto reducido.
- Cabe en GPU consumer de 24 GB con cuantización de 8 bits o 4 bits; en bfloat16 completo requiere 24 GB o más para contexto largo.
- Opciones de despliegue: transformers (4.x y 5.x), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp y Ollama mediante conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | J@1 chino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Math-SFT-Chinese-10k | 4,4B | 32.768 | 60,2% | Apache 2.0 | Hugging Face |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4,4B (base) | 32.768 | 57,3% | Apache 2.0 | Hugging Face |
| Qwen3-4B (publicado) | 4,4B | 32.768 | 73,8% | Apache 2.0 | Hugging Face |

El modelo multiidioma cubre seis lenguas en un solo checkpoint y es la opción recomendada por el autor para construir; el Qwen3-4B original obtiene el mejor J@1 en chino, lo que sugiere que el SFT monolingüe con datos traducidos no supera a la base en ese idioma.

## Limitaciones y advertencias

- Checkpoint de control: una semilla, un idioma, solo matemáticas y datos de entrenamiento traducidos automáticamente.
- Puede entrar en bucles de repetición en problemas largos; un 17,5% de respuestas en chino no terminan.
- Rendimiento inferior al Qwen3-4B original en chino (60,2% vs 73,8% J@1) e inglés (66,2% vs 80,4%).
- Entrenado únicamente en chino; no se garantiza calidad en otros idiomas, y el inglés solo se evaluó, no se entrenó.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está pensado para producción y su valor es experimental.
- No hay datos publicados sobre sesgos, alucinación fuera del dominio matemático ni comportamiento en tool calling.
- El checkpoint publicado es la época 1 de 3 configuradas; el rendimiento final del entrenamiento completo no se documenta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-SFT-Math-zh-10k
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Artículo: https://arxiv.org/abs/2609.37104
- Página del proyecto: https://seafill.info/multilingual-reasoning/
- Código en GitHub: https://github.com/96kevinli29/multilingual-reasoning-post-training
- Dataset de evaluación: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Modelo multiidioma de seis lenguas: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Control en inglés: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-10k
- Control en español: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Spanish-10k
- Control en francés: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-French-10k
- Control en árabe: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Arabic-10k
- Control en ruso: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Russian-10k
- Control en inglés a 43K: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-43k
- Framework de entrenamiento verl: https://github.com/volcengine/verl
