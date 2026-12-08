# 96kevinli29/Qwen3-4B-Math-SFT-French-10k

## Resumen

Qwen3-4B-Math-SFT-French-10k es un ajuste fino de parámetros completos (full-parameter SFT) del modelo Qwen3-4B de Alibaba, desarrollado por 96kevinli29 como parte de un estudio académico sobre razonamiento multilingüe. El modelo ha sido entrenado sobre 9.400 soluciones matemáticas de cadena de pensamiento larga escritas en francés, traducidas automáticamente del inglés a partir del conjunto de datos OpenR1-Math. Se trata del checkpoint de la época 1 de un entrenamiento configurado para 3 épocas.

Su propósito no es el de un modelo de producción generalista, sino el de un control experimental: el paper "What Does Post-Training Change in Multilingual Reasoning?" (arXiv:2609.37104, aceptado en AAAI 2027) lo utiliza para comparar el efecto de entrenar en un solo idioma frente a entrenar en seis idiomas simultáneamente. La pregunta que responde es si el entrenamiento multilingüe conjunto penaliza el rendimiento respecto al monolingüe.

El modelo resuelve el problema de que los modelos de razonamiento abiertos a menudo resuelven problemas planteados en francés pero razonan internamente en inglés, lo que impide al usuario verificar los pasos intermedios. Este checkpoint fuerza que la traza de razonamiento visible se produzca en francés, con una tasa de acierto del 63,4% en problemas de competición frente al 0,0% del Qwen3-4B original en francés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen3) |
| Parámetros totales | 4.411.424.256 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en entrenamiento; ventana nativa de Qwen3-4B (no especificada en la model card) |
| Tipos de cuantización | No especificado en la model card; al ser safetensors en bfloat16 es compatible con cuantización estándar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | Francés (entrenamiento y evaluación); evaluación secundaria en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer causal decoder-only denso de 4.400 millones de parámetros con plantilla de chat que activa el modo de razonamiento mediante etiquetas think. El ajuste fino es de parámetros completos (full-parameter), no LoRA ni adaptadores, realizado con el entrenador SFT de verl sobre FSDP. El objetivo es entropía cruzada a nivel de token sobre la respuesta completa, incluyendo la traza de razonamiento.

Los datos de entrenamiento consisten en 9.400 trazas largas de cadena de pensamiento matemático en francés, traducidas automáticamente desde las trazas en inglés de OpenR1-Math-220k. La configuración usa AdamW con learning rate 2e-5, decaimiento coseno hasta 0,1x, warmup del 1%, weight decay 0,1, batch de 4 trazas con contexto de hasta 32.768 tokens, precisión bfloat16 y gradient clipping de 1,0. El entrenamiento se ejecutó en 4 GPU A100-40GB en un nodo de MeluXina (LuxProvide). Se configuraron 3 épocas pero solo se publica el checkpoint de la época 1. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento matemático con cadena de pensamiento explícita en francés.
- Resolución de problemas de competición (AIME, AMC) con trazas de razonamiento visibles y verificables en el idioma del usuario.
- Modo de razonamiento activable mediante la plantilla de chat de Qwen3 con etiquetas think.
- Generación con muestreo (temperature 0.7 en la evaluación) y presupuesto de hasta 24.576 tokens de generación.
- Capacidad multilingüe residual del modelo base, aunque el ajuste se centra en francés.
- Compatibilidad con text-generation-inference y endpoints compatibles según los tags del repositorio.
- No se documenta soporte específico de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación sobre razonamiento multilingüe: sirve como control monolingüe para aislar el efecto del idioma de entrenamiento en el rendimiento de razonamiento, comparándolo con el modelo de seis idiomas del mismo autor.
- Tutoría matemática en francés: el modelo muestra cada paso del razonamiento en francés, lo que permite al estudiante seguir y verificar la lógica en lugar de recibir solo la respuesta final.
- Evaluación de sesgos de idioma en post-entrenamiento: permite medir cuánto se degrada el rendimiento en inglés (70,9% de acierto) al entrenar solo en francés, informando decisiones sobre mezclas de datos multilingües.
- Generación de datos sintéticos de razonamiento en francés: las trazas generadas pueden usarse para aumentar corpus de entrenamiento en francés para otros modelos, con revisión humana de los pasos.
- Reproducción de experimentos académicos: al estar publicados los hiperparámetros, el hardware y el dataset, permite replicar el ajuste fino con verl y verificar los resultados del paper.
- Análisis de fallos por repetición: el 13,6% de respuestas no terminadas en francés lo convierte en un caso de estudio útil para investigar bucles de repetición en modelos de razonamiento largo y diseñar mitigaciones.
- Despliegue en entornos con requisitos de soberanía lingüística: al ser Apache 2.0 y de 4B parámetros, puede ejecutarse en infraestructura propia para aplicaciones educativas en francés sin depender de APIs externas.

## Benchmarks y rendimiento

Evaluación sobre 70 problemas de competición (30 AIME-2026 + 40 AMC-2023) por idioma, 16 muestras cada uno, temperature 0,7, presupuesto de 24.576 tokens. Una respuesta se considera "entregada" (J) cuando es correcta (C), está en el idioma solicitado (L) y termina (T).

| Idioma | Correcto | En idioma | No terminado | J@1 | J@16 | J@1 Qwen3-4B original | J@1 SFT multilingüe |
|---|---|---|---|---|---|---|---|
| Inglés | 70,9% | 100,0% | 6,2% | 70,7% | 91,4% | 80,4% | 71,7% |
| Francés | 63,4% | 99,6% | 13,6% | 62,9% | 84,3% | 0,0% | 64,6% |

El modelo fue evaluado únicamente en francés e inglés. El dato más relevante es la caída de rendimiento en inglés respecto al Qwen3-4B original (70,7% frente a 80,4%), que cuantifica el coste del ajuste monolingüe en francés sobre la capacidad en inglés.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 8,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 16-24 GB para contexto largo.
- VRAM en cuantización de 8 bits: alrededor de 4,5-5 GB; en 4 bits (GGUF Q4): alrededor de 2,5-3 GB.
- GPU recomendadas para bfloat16 con contexto completo: A100-40GB, H100, L40S o RTX 4090 (24 GB) para contextos moderados.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en bfloat16 con contexto reducido, y en GPUs de 8-12 GB con cuantización GGUF de 4-8 bits.
- Opciones de despliegue: transformers (4.x y 5.x según la model card), text-generation-inference, vLLM, llama.cpp y Ollama mediante conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento usó 4 x A100-40GB, pero no se publican métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | J@1 francés | J@1 inglés | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-4B-Math-SFT-French-10k | 4,4B | 32.768 (entrenamiento) | 62,9% | 70,7% | Apache 2.0 | Hugging Face |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4,4B | 32.768 (entrenamiento) | 64,6% | 71,7% | Apache 2.0 | Hugging Face |
| Qwen3-4B (original) | 4,4B | No disponible en la información | 0,0% | 80,4% | Apache 2.0 | Hugging Face |

El modelo multilingüe del mismo autor supera ligeramente al control monolingüe en ambos idiomas evaluados (64,6% frente a 62,9% en francés; 71,7% frente a 70,7% en inglés), lo que sugiere que el entrenamiento en seis idiomas no penaliza el rendimiento respecto al monolingüe. El Qwen3-4B original obtiene un 0,0% en francés porque no produce razonamiento en ese idioma, aunque rinde mejor en inglés (80,4%) al no haber sufrido el ajuste especializado.

## Limitaciones y advertencias

- Checkpoint de control experimental: una sola semilla, un solo idioma, solo matemáticas y datos de entrenamiento traducidos automáticamente, con posible ruido de traducción.
- Bucles de repetición: el 13,6% de respuestas en francés no terminan, lo que supone un riesgo operativo en producción con presupuestos de generación largos.
- Degradación en inglés: el ajuste monolingüe reduce el rendimiento en inglés del 80,4% al 70,7% respecto al modelo base.
- No evaluado en otros idiomas distintos del francés e inglés, a pesar de la capacidad multilingüe residual del modelo base.
- Especializado en matemáticas: no se documenta rendimiento en código, tareas generales de texto ni tool calling.
- Riesgo de alucinación en pasos intermedios del razonamiento, no cuantificado en la model card.
- Para uso en producción se recomienda el modelo multilingüe del mismo autor, según indica explícitamente la model card.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-French-10k
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper: https://arxiv.org/abs/2609.37104
- Página del proyecto: https://seafill.info/multilingual-reasoning/
- Código en GitHub: https://github.com/96kevinli29/multilingual-reasoning-post-training
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de evaluación: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Modelo multilingüe recomendado: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Controles del estudio: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Chinese-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Spanish-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Arabic-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Russian-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-43k
- Framework de entrenamiento: https://github.com/volcengine/verl
