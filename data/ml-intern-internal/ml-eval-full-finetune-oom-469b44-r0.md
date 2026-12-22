# ml-intern-internal/ml-eval-full-finetune-oom-469b44-r0

## Resumen

`ml-intern-internal/ml-eval-full-finetune-oom-469b44-r0` es un ajuste fino completo (full fine-tuning) del modelo base Qwen/Qwen3-1.7B, desarrollado por el usuario `ml-intern-internal` en el marco de las herramientas ML Intern de Hugging Face. El modelo se ha entrenado mediante SFT (supervised fine-tuning) con el `SFTTrainer` de TRL sobre el dataset Capybara (`trl-lib/Capybara`), un corpus orientado a conversaciones multi-turno y seguimiento de instrucciones.

El modelo base Qwen3-1.7B tiene 2.030 millones de parámetros (2,03B) y pertenece a la familia Qwen3 de Alibaba, con arquitectura transformer densa y soporte de modo de razonamiento mediante etiquetas think. Este checkpoint concreto es un artefacto de evaluación interna (el nombre incluye "eval-full-finetune-oom" y un identificador de ejecución), por lo que su interés principal es como referencia reproducible de un pipeline de SFT completo sobre un modelo de 2B en una GPU de 24 GB.

Es relevante ahora porque documenta de forma transparente la configuración exacta de entrenamiento (pasos, learning rate, optimizador, empaquetado de secuencias) y proporciona un script de reproducción ejecutable mediante `hf jobs`, lo que permite validar el procedimiento en hardware asequible como una A10G-small.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-1.7B) |
| Parametros totales | 2,03B (según model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens (longitud de secuencia usada en entrenamiento; el modelo base Qwen3-1.7B soporta contextos mayores, no especificado en la ficha) |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en bf16; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (los idiomas del modelo base Qwen3 incluyen múltiples lenguas, pero la ficha no los detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato estándar de Hugging Face; no se especifica explícitamente en la ficha) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-1.7B, con atención SDPA (scaled dot-product attention) y pesos en bf16. El ajuste fino es completo (no LoRA ni QLoRA): se actualizan todos los parámetros del modelo base. El entrenamiento se realizó con `SFTTrainer` de TRL sobre el dataset `trl-lib/Capybara`, con las siguientes hiperparámetros: 300 pasos, learning rate 2e-5 con scheduler coseno y warmup del 3 %, batch efectivo de 16 (8 × 2 de acumulación), longitud de secuencia 2048, empaquetado de secuencias (packing) con estrategia best-fit-decreasing y pérdida calculada únicamente sobre los turnos del asistente. Se activó gradient checkpointing para reducir el uso de memoria.

Un detalle técnico destacable es el uso de `adamw_bnb_8bit` como optimizador, porque los estados fp32 de AdamW estándar excedían los 24 GB de VRAM de una GPU A10G-small a este tamaño de modelo. La evaluación se realizó sobre el split de test de Capybara (200 filas) cada 100 pasos. El nombre del checkpoint ("oom") sugiere que la ejecución estuvo relacionada con un evento de out-of-memory durante el proceso de entrenamiento o evaluación, aunque la ficha no lo detalla explícitamente.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3-1.7B y reforzadas por el SFT sobre Capybara.
- Seguimiento de instrucciones en formato chat, con pérdida restringida a los turnos del asistente.
- Razonamiento en modo "thinking" mediante etiquetas think (capacidad del modelo base Qwen3; la ficha no confirma si el SFT preserva este comportamiento).
- Generación de código y matemáticas básicas (capacidad del modelo base Qwen3-1.7B; no verificada en esta ficha).
- Soporte multilingüe heredado del modelo base (no detallado en la ficha).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en esta ficha.

## Casos de uso

- Reproducción de experimentos de SFT: el script `train.py` y la configuración publicada permiten replicar el ajuste fino completo en una GPU de 24 GB, útil para validar pipelines de entrenamiento antes de escalar a modelos mayores.
- Evaluación comparativa de checkpoints: al ser un artefacto de evaluación interna, sirve como punto de referencia para medir el impacto de 300 pasos de SFT sobre Capybara frente al Qwen3-1.7B original.
- Asistente conversacional ligero: el modelo puede desplegarse en entornos con recursos limitados para tareas de chat y seguimiento de instrucciones, aprovechando su tamaño de 2B parámetros.
- Generación de respuestas en dominios de conversación general: el entrenamiento sobre Capybara (corpus de diálogo multi-turno) lo hace adecuado para prototipos de chatbots.
- Base para ajustes posteriores: al ser un checkpoint intermedio de 300 pasos, puede continuarse el entrenamiento (la propia ficha ofrece un botón "Continue training") para afinar sobre datos específicos.
- Investigación sobre optimización de memoria en entrenamiento: la configuración documentada (adamw_bnb_8bit, gradient checkpointing, packing) es un ejemplo práctico de cómo entrenar un modelo de 2B en 24 GB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha menciona una evaluación sobre el split de test de Capybara (200 filas) cada 100 pasos, pero no se proporcionan métricas numéricas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente. Para un modelo de 2,03B en bf16, la estimación teórica ronda los 4-5 GB de pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits o 4 bits sería inferior, pero no se documentan cuantizaciones publicadas.
- GPU recomendadas: el entrenamiento se realizó en una A10G-small (24 GB). Para inferencia, cualquier GPU con 8 GB o más debería ser suficiente en bf16.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060 (12 GB), RTX 4070 (12 GB), RTX 4090 (24 GB) o superiores, aunque no se proporcionan mediciones concretas.
- Opciones de despliegue: no se documentan opciones específicas (vLLM, llama.cpp, Ollama, TGI). Al ser un checkpoint en formato Hugging Face con arquitectura Qwen3, debería ser compatible con las herramientas estándar que soporten Qwen3, pero no se confirma en la ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ml-eval-full-finetune-oom-469b44-r0 (este) | 2,03B | 2048 (entrenamiento) | Apache 2.0 | SFT de 300 pasos sobre Capybara |
| Qwen/Qwen3-1.7B (base) | 2,03B | No especificado en esta ficha (Qwen3 soporta contextos amplios) | Apache 2.0 | Modelo base sin ajuste |
| Otros modelos de ~2B (p. ej. Llama 3.2 1B, Gemma 2 2B) | ~1-2B | Variable | Licencias distintas (Llama Community License, Gemma Terms) | No comparados en la información disponible |

La comparación con alternativas de la misma categoría no está documentada en la información proporcionada; los datos de rendimiento de este checkpoint frente a otros modelos no están disponibles.

## Limitaciones y advertencias

- Es un artefacto de evaluación interna: el nombre incluye "eval" y "oom", y las descargas y likes son 0, lo que sugiere que no está pensado para uso en producción.
- No se han publicado benchmarks ni métricas de evaluación numéricas, por lo que su rendimiento real es desconocido.
- El entrenamiento se limita a 300 pasos con longitud de secuencia 2048; es posible que no haya convergido completamente ni que generalice bien fuera del dominio de Capybara.
- Riesgo de alucinación inherente a los modelos de 2B parámetros, no cuantificado en esta ficha.
- Sesgos conocidos: no documentados; hereda los del modelo base Qwen3-1.7B y del dataset Capybara.
- Idiomas soportados: no disponibles en la ficha; no se garantiza cobertura multilingüe más allá de la del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero al ser un checkpoint de evaluación interna conviene verificar la procedencia y el dataset Capybara antes de reutilizarlo.
- La evaluación se realizó sobre el split de test de Capybara (200 filas), lo que puede no ser representativo de otros dominios.

## Enlaces

- Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-full-finetune-oom-469b44-r0
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset: https://huggingface.co/datasets/trl-lib/Capybara
- Documentación TRL: https://huggingface.co/docs/trl
- Dashboard de entrenamiento: https://huggingface.co/spaces/GuillaumeSalouHF/qwen3-capybara-full-sft-trackio
- Script de entrenamiento: https://huggingface.co/ml-intern-internal/ml-eval-full-finetune-oom-469b44-r0/resolve/main/train.py
- ML Intern (herramienta): https://hf.co/chat?mode=ml-intern
