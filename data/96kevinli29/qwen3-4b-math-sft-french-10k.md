# 96kevinli29/Qwen3-4B-Math-SFT-French-10k

## Resumen

Qwen3-4B-Math-SFT-French-10k es un ajuste fino de parámetros completos del modelo Qwen3-4B de Alibaba, entrenado por el grupo de investigación de Hongyang Li (Sea-Fill Community) sobre 9.400 trazas de razonamiento matemático de cadena larga escritas en francés. Estas trazas se tradujeron automáticamente al francés a partir del corpus OpenR1-Math, derivado a su vez de DeepSeek-R1. El modelo no busca ser un producto final, sino un control experimental dentro del artículo "What Does Post-Training Change in Multilingual Reasoning?" (arXiv:2609.37104, aceptado en AAAI 2027), que investiga si entrenar simultáneamente en seis idiomas degrada el rendimiento frente a entrenar en uno solo.

Arquitectura transformer causal de 4.411 millones de parámetros (aproximadamente 4,4B), heredada íntegramente de Qwen3-4B, con soporte nativo de modo de razonamiento mediante etiquetas think y una ventana de contexto de 32.768 tokens durante el entrenamiento. El checkpoint publicado corresponde a la época 1 de las 3 configuradas.

Su relevancia es metodológica: sirve como referencia para medir el coste o beneficio del entrenamiento monolingüe en razonamiento matemático, y permite reproducir los resultados del artículo junto con los otros cinco controles lingüísticos (inglés, chino, español, árabe y ruso) publicados por el mismo autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only), base Qwen3-4B |
| Parámetros totales | 4.411.424.256 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (presupuesto de entrenamiento y evaluación) |
| Tipos de cuantización | no disponible en la información proporcionada (pesos en bfloat16; compatible con cuantizaciones estándar de transformers) |
| Idiomas soportados | Francés (entrenamiento y evaluación); evaluado también en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B sin modificaciones estructurales: un transformer causal decoder-only con plantilla de chat de Qwen3 y modo de pensamiento activado, donde el razonamiento se emite entre etiquetas think. El ajuste fino es de parámetros completos (no LoRA) con objetivo de entropía cruzada a nivel de token sobre la respuesta completa, incluyendo la traza de razonamiento.

El entrenamiento se realizó con el trainer SFT de verl sobre FSDP, en 4 GPU A100 de 40 GB en un nodo de MeluXina (LuxProvide). Hiperparámetros: AdamW con lr 2e-5 y decaimiento coseno a 0,1×, warmup ratio 0,01, weight decay 0,1, batch de 4 trazas con contexto de hasta 32.768 tokens, precisión bfloat16 y gradient clipping de 1,0. Se configuraron 3 épocas y se publica el checkpoint de la época 1. El dataset son 9.400 soluciones matemáticas de cadena larga traducidas del inglés al francés desde OpenR1-Math-220k; no se aplicó RLHF ni DPO.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Qwen3.
- Razonamiento matemático de cadena larga (chain-of-thought) en francés, con trazas extensas hasta 24.576 tokens de generación.
- Modo de pensamiento explícito mediante etiquetas think, con razonamiento visible separado de la respuesta final.
- Resolución de problemas de competición (AIME, AMC) con muestreo múltiple y selección por mayoría.
- Capacidad multilingüe residual del modelo base (Qwen3-4B es multilingüe), aunque el ajuste fino se centra en francés.
- Soporte de tool calling y function calling heredado de Qwen3-4B (no validado específicamente en este checkpoint).
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Reproducción de experimentos de investigación: sirve como control monolingüe para comparar con el modelo multilingüe de seis idiomas del mismo autor sobre el mismo conjunto de evaluación (Multilingual-Math-Reasoning-Eval).
- Evaluación de razonamiento matemático en francés: permite medir la calidad de trazas CoT en francés con problemas de competición y presupuesto de 24.576 tokens.
- Estudio del efecto del idioma en post-entrenamiento: comparar este checkpoint con sus equivalentes en inglés, chino, español, árabe y ruso para aislar el impacto del idioma de entrenamiento.
- Generación de soluciones matemáticas paso a paso en francés para entornos educativos francófonos, con razonamiento visible para inspección docente.
- Baseline para ajustes finos posteriores en dominios matemáticos francófonos, dado que parte de Qwen3-4B y es de parámetros completos.
- Análisis de fallos por repetición: el modelo permite estudiar bucles de repetición en problemas largos (13,6% de respuestas no terminadas en francés), útil para investigación sobre estabilidad de decodificación.
- Prototipado de asistentes matemáticos en francés en entornos con recursos limitados, al caber en una GPU de 40 GB en bfloat16.

## Benchmarks y rendimiento

Evaluación sobre 70 problemas de competición (30 AIME-2026 + 40 AMC-2023) por idioma, 16 muestras por problema, temperatura 0,7 y presupuesto de 24.576 tokens. Métrica J = correcto ∧ en idioma ∧ termina.

| Idioma | Correcto | En idioma | No termina | J@1 | J@16 | J@1 Qwen3-4B original | J@1 SFT multilingüe |
|---|---|---|---|---|---|---|---|
| Inglés | 70,9% | 100,0% | 6,2% | 70,7% | 91,4% | 80,4% | 71,7% |
| Francés | 63,4% | 99,6% | 13,6% | 62,9% | 84,3% | 0,0% | 64,6% |

El modelo se evaluó únicamente en francés e inglés. El Qwen3-4B original obtiene 0,0% en J@1 para francés porque no produce el razonamiento en el idioma solicitado, no porque falle matemáticamente.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 8,8 GB de pesos, más overhead de activaciones y KV cache; viable en GPU de 16-24 GB con contexto moderado.
- Contexto completo de 32.768 tokens: requiere GPU de 40 GB o superior (A100-40GB, A100-80GB, H100) para acomodar KV cache y activaciones.
- Cabe en GPU de consumo (RTX 4090 de 24 GB) con contexto reducido o cuantización de 8 bits; en FP16 completo con contexto largo no es recomendable.
- Opciones de despliegue: transformers 4.x y 5.x (soporte declarado), text-generation-inference (tag text-generation-inference), endpoints compatibles; cuantización vía llama.cpp/Ollama no documentada en la información disponible.
- Entrenamiento original: 4 × A100-40GB en un nodo, FSDP con verl.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | J@1 francés | J@1 inglés | Licencia |
|---|---|---|---|---|---|
| Qwen3-4B-Math-SFT-French-10k | 4,4B | 32.768 | 62,9% | 70,7% | Apache 2.0 |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4,4B (base) | 32.768 | 64,6% | 71,7% | Apache 2.0 |
| Qwen3-4B (original) | 4,4B | 32.768 | 0,0% | 80,4% | Apache 2.0 |
| Qwen3-4B-Math-SFT-English-10k | 4,4B | 32.768 | no disponible | no disponible | Apache 2.0 |

El modelo multilingüe supera ligeramente al monolingüe en ambos idiomas evaluados, lo que sugiere que el entrenamiento en seis lenguas no degrada el rendimiento respecto al control monolingüe en este ajuste experimental.

## Limitaciones y advertencias

- Es un checkpoint de control experimental: una semilla, un idioma, solo matemáticas y datos de entrenamiento traducidos automáticamente.
- Riesgo de bucles de repetición en problemas largos: 13,6% de respuestas no terminadas en francés y 6,2% en inglés.
- Solo se evaluó en francés e inglés; el comportamiento en otros idiomas no está documentado.
- El rendimiento en inglés (70,7% J@1) es inferior al del Qwen3-4B original (80,4%), lo que indica cierta degradación por el ajuste monolingüe en francés.
- Riesgo de alucinación en razonamientos matemáticos largos, inherente a los modelos de cadena de pensamiento.
- Sesgos: no documentados en la información proporcionada; al derivar de Qwen3-4B, hereda los sesgos del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está pensado ni validado para producción.
- El autor recomienda usar el modelo multilingüe (Qwen3-4B-Multilingual-Reasoning-SFT) si se busca una base sobre la que construir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-French-10k
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Artículo: https://arxiv.org/abs/2609.37104
- Página del proyecto: https://seafill.info/multilingual-reasoning/
- Código en GitHub: https://github.com/96kevinli29/multilingual-reasoning-post-training
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de evaluación: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Modelo multilingüe recomendado: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Controles: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Chinese-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Spanish-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Arabic-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Russian-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-43k
- Framework de entrenamiento: https://github.com/volcengine/verl
