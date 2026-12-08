# 96kevinli29/Qwen3-4B-SFT-Math-ru-10k

## Resumen

Qwen3-4B-SFT-Math-ru-10k es un ajuste fino supervisado (SFT) de Qwen/Qwen3-4B realizado por 96kevinli29 sobre 9.179 trazas de razonamiento matemático en ruso, traducidas automáticamente desde el dataset OpenR1-Math. No es un modelo pensado para producción, sino un checkpoint de control para el artículo "What Does Post-Training Change in Multilingual Reasoning?" (AAAI 2027): su función es aislar el efecto de entrenar en un solo idioma frente a hacerlo en seis simultáneamente. Se libera el checkpoint de la época 1 de un entrenamiento configurado a 3 épocas.

El modelo conserva la arquitectura transformer causal densa de Qwen3-4B, con 4.411.424.256 parámetros reales según los pesos en safetensors, y mantiene la plantilla de chat de Qwen3 con modo thinking activado, de forma que el razonamiento se emite entre etiquetas think. Su relevancia es metodológica: permite medir si el entrenamiento monolingüe en ruso sacrifica capacidad frente al modelo multilingüe de seis idiomas del mismo autor, con evaluación sobre 70 problemas de competición (30 AIME-2026 y 40 AMC-2023).

El ajuste se hizo con entrenamiento de parámetros completos mediante el trainer SFT de verl con FSDP, sobre 4 GPU A100-40GB, con contexto de hasta 32.768 tokens. La licencia es Apache 2.0, heredada del modelo base, y el repo ocupa 8,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), con modo thinking |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento); longitud nativa del base no indicada en la informacion disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bfloat16) |
| Idiomas soportados | Ruso (entrenamiento y evaluacion); evaluado tambien en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer causal denso con modo thinking nativo y plantilla de chat propia. El ajuste es de parámetros completos (no LoRA) con objetivo de entropía cruzada a nivel de token sobre la respuesta completa, incluyendo el razonamiento. El optimizador es AdamW con learning rate 2e-5, decaimiento coseno hasta 0,1x, warmup ratio 0,01 y weight decay 0,1; batch de 4 trazas con contexto de hasta 32.768 tokens, precisión bfloat16 y gradient clipping de 1,0. Se configuraron 3 épocas y solo se publica la época 1.

Los datos de entrenamiento son 9.179 soluciones de cadena de pensamiento larga en ruso, traducidas automáticamente desde las trazas en inglés de OpenR1-Math (open-r1/OpenR1-Math-220k). No hay indicios de RLHF ni DPO en la información disponible: es SFT puro sobre trazas de razonamiento. El entrenamiento se ejecutó en 4 A100-40GB en un nodo de MeluXina (LuxProvide) con el trainer SFT de verl y FSDP. La innovación relevante no es arquitectónica sino experimental: el checkpoint sirve como control monolingüe dentro de un conjunto de controles por idioma (inglés, chino, español, francés, árabe y una variante inglesa de 43K).

## Capacidades

- Generación de texto y razonamiento matemático de competición con cadena de pensamiento larga en ruso.
- Modo thinking de Qwen3 activado por defecto mediante la plantilla de chat; el razonamiento se emite entre etiquetas think.
- Resolución de problemas de tipo AIME y AMC con presupuesto de generación de hasta 24.576 tokens.
- Razonamiento en inglés, aunque el entrenamiento sea monolingüe en ruso; la evaluación del autor cubre ruso e inglés.
- Generación conversacional multi-turno gracias a la plantilla de chat del modelo base.
- No se documenta soporte específico de tool calling ni de uso como agente multi-paso en la información disponible; las capacidades del base Qwen3-4B en ese terreno no se han validado tras el ajuste.

## Casos de uso

- Investigación sobre razonamiento multilingüe: usar el checkpoint como control monolingüe para comparar, sobre los mismos 70 problemas, si el entrenamiento en seis idiomas degrada el rendimiento frente a entrenar solo en ruso.
- Evaluación de fidelidad lingüística del razonamiento: medir la tasa de respuestas cuyo razonamiento visible está efectivamente en ruso (99,7% según el autor) y detectar derivas al inglés en modelos ajustados.
- Reproducción de experimentos de SFT con verl: el autor publica configuración de optimizador, batch, contexto y hardware, lo que permite replicar el pipeline con FSDP en 4 A100-40GB.
- Estudio de bucles de repetición: el 27,9% de respuestas no terminadas en ruso lo convierte en un caso útil para analizar fallos de terminación en cadenas de pensamiento largas.
- Generación de soluciones matemáticas paso a paso en ruso para conjuntos de datos educativos, aceptando revisión humana por tratarse de datos de entrenamiento traducidos automáticamente.
- Base para experimentos de destilación o comparación de trazas traducidas frente a trazas nativas en ruso, dado que el modelo aísla la variable del idioma.

## Benchmarks y rendimiento

Resultados del autor sobre 70 problemas de competición (30 AIME-2026 + 40 AMC-2023) por idioma, 16 muestras por problema a temperatura 0,7 y presupuesto de 24.576 tokens. J@1 exige respuesta correcta, razonamiento en el idioma solicitado y terminación.

| Idioma | Correcto | En idioma | No termina | J@1 | J@16 | J@1 Qwen3-4B liberado | J@1 SFT multilingüe |
|---|---|---|---|---|---|---|---|
| Inglés | 68,1% | 99,7% | 8,1% | 67,9% | 88,6% | 80,4% | 71,7% |
| Ruso | 61,4% | 99,7% | 27,9% | 59,1% | 84,3% | 69,1% | 61,2% |

El modelo fue evaluado únicamente en ruso e inglés.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 9 GB solo para pesos, más caché KV; con 24.576 tokens de generación y contexto de 32.768 el consumo real crece de forma notable.
- GPU recomendadas: A100-40GB u H100 para el presupuesto completo de 24.576 tokens sin cuantizar; el entrenamiento se hizo con 4 A100-40GB.
- Cabe en GPU de consumo (RTX 4090 de 24 GB) en bfloat16 para contextos moderados; para el presupuesto máximo conviene cuantizar, aunque el autor no publica versiones GGUF ni AWQ/GPTQ.
- Opciones de despliegue: transformers 4.x y 5.x (verificado por el autor), text-generation-inference y endpoints compatibles según los tags; vLLM y llama.cpp no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | J@1 ruso | J@1 inglés | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-4B-SFT-Math-ru-10k (este) | 4,41B | 32.768 (entrenamiento) | 59,1% | 67,9% | Apache 2.0 | Hugging Face |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4,41B (base) | no disponible | 61,2% | 71,7% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (base liberado) | 4,41B | no disponible | 69,1% | 80,4% | Apache 2.0 | Hugging Face |
| Qwen3-4B-Math-SFT-English-10k | 4,41B (base) | 32.768 (entrenamiento) | no evaluado | no disponible | Apache 2.0 | Hugging Face |

El dato llamativo de la comparativa es que el modelo base sin ajustar supera a ambos checkpoints ajustados en J@1 en los dos idiomas evaluados, lo que sugiere que este SFT monolingüe no mejora el rendimiento absoluto sino que redistribuye el comportamiento lingüístico del razonamiento.

## Limitaciones y advertencias

- Checkpoint de control experimental: una semilla, un idioma, solo matemáticas y datos de entrenamiento traducidos automáticamente; no está pensado como modelo de producción.
- Bucles de repetición en problemas largos: el 27,9% de respuestas en ruso no terminan, frente al 8,1% en inglés.
- El modelo base sin ajustar obtiene mejor J@1 que este checkpoint en ruso (69,1% frente a 59,1%) e inglés (80,4% frente a 67,9%), por lo que el ajuste no debe presentarse como mejora de capacidad.
- Sesgos de traducción automática: las trazas rusas provienen de traducciones del inglés, con posible pérdida de matices matemáticos o terminológicos.
- Cobertura lingüística limitada: solo se evaluó en ruso e inglés; el comportamiento en otras lenguas no está caracterizado.
- Riesgo de alucinación en pasos intermedios del razonamiento, habitual en cadenas de pensamiento largas y no mitigado específicamente en este ajuste.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está validado para tareas distintas de las matemáticas de competición.
- No se publican cuantizaciones; desplegar con presupuestos de contexto largos requiere hardware con VRAM suficiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-SFT-Math-ru-10k
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Artículo: https://arxiv.org/abs/2609.37104
- Página del proyecto: https://seafill.info/multilingual-reasoning/
- Código: https://github.com/96kevinli29/multilingual-reasoning-post-training
- Dataset de evaluación: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Modelo multilingüe de referencia: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Controles por idioma: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Chinese-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Spanish-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-French-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Arabic-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-43k
- Framework de entrenamiento: https://github.com/volcengine/verl
