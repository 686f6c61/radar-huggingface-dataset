# Ayaka157/RetNet-0.5B-v21.3-chat

## Resumen

RetNet-0.5B-v21.3-chat es un modelo de lenguaje de 504 millones de parámetros entrenado desde cero por el desarrollador independiente Ayaka157 sobre la arquitectura RetNet (Retentive Network), una alternativa a los transformers clásicos que sustituye la atención por un mecanismo de retención con decaimiento multi-escala. Esta versión v21.3-chat es el resultado de una ronda de post-entrenamiento (SFT más reparación con replay) sobre el checkpoint base v21.1, orientada específicamente a producir respuestas cortas y con parada limpia en un contexto de chat.

El modelo se distribuye como candidato de demostración para un servicio de chat, no como modelo de propósito general. Su relevancia es doble: por un lado, documenta de forma transparente una línea de entrenamiento completa desde cero en una arquitectura poco común (RetNet) a escala 0.5B; por otro, ilustra el uso de métricas de comportamiento concretas (cap-hit, respuestas sin cierre, longitud mediana) como criterios de aceptación de una ronda de post-entrenamiento.

La ventana de contexto de entrenamiento es de solo 2048 tokens, el vocabulario es un BPE ByteLevel de 20.000 entradas y los pesos se almacenan en fp32 (se recomienda cargar en bf16 para inferencia). La licencia es MIT, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetNet (Retentive Network), 20 capas, anchura 1408, 22 cabezas, value/FFN 2816, rama GLA presente con `gla_rank=0` |
| Parametros totales | 504.179.896 (100% activos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; carga recomendada en bf16) |
| Idiomas soportados | no disponible (el prompt de sistema por defecto de la demo está en chino; la model card no declara lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), con código custom (`modeling_retnet.py`, `retention_fast.py`, `fused_ce.py`) y tokenizador BPE (`bpe_tokenizer.json`) |

## Arquitectura y entrenamiento

RetNet sustituye la atención softmax por retención con decaimiento por cabeza: cada cabeza aprende su propio factor de decaimiento gamma, lo que permite formular el cómputo en modo paralelo (entrenamiento) o recurrente (inferencia con coste lineal). El modelo tiene 20 capas, anchura 1408, 22 cabezas y dimensión de value/FFN de 2816, con una rama GLA (Gated Linear Attention) presente pero desactivada (`gla_rank=0`). El vocabulario es un BPE ByteLevel de 20.000 tokens y el contexto de entrenamiento es de 2048 tokens.

El post-entrenamiento de esta versión consta de dos fases: 8.000 pasos de SFT orientado a concisión e instruction-following sobre 117.712 filas alineadas con prompts, seguidos de 2.000 pasos de reparación con replay a learning rate bajo y un 20% de replay del preentrenamiento general. No se documenta uso de RLHF ni DPO. La model card reporta además un intento fallido de entrenamiento de recuperación (retrieval) con gamma congelado que alcanzó precisión 1.0 en needle/item pero colapsó el criterio de 2k a 4.56 (8k) y 6.65 (16k), por lo que no se publicó y no está incluido en este checkpoint.

## Capacidades

- Generación de texto conversacional con respuestas deliberadamente cortas (mediana de 63 tokens con prompt de sistema conciso, 70 tokens sin él).
- Parada limpia: 0% de respuestas que alcanzan el límite de tokens (cap-hit) y 0% de bloques think sin cerrar en la suite de comportamiento de 18 prompts.
- Instruction-following básico: 4/10 en un diagnóstico de 10 ítems fijos en condición concisa, según la propia model card.
- Soporte de prompt de sistema: la demo usa un preset en chino que instruye respuestas de dos frases como máximo, primero la conclusión y sin listas.
- Capacidades multilingües: no declaradas; el vocabulario de 20.000 tokens es reducido y el prompt por defecto está en chino.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no soportado de forma fiable a esta escala.
- Modo thinking: la model card menciona etiquetas think en el contexto de la suite de comportamiento (respuestas sin cierre), pero no se declara un modo de razonamiento extendido.

## Casos de uso

- Demo de chat con respuestas breves: el modelo está pensado como candidato servido en una página de demostración con un prompt de sistema que fuerza concisión; su mediana de 63 tokens y 0% de cap-hit lo hacen adecuado para interfaces donde se esperan contestaciones de una o dos frases.
- Investigación sobre arquitecturas RetNet: sirve como referencia reproducible de una línea de entrenamiento desde cero (épocas 1-3, ronda de reparación, contexto largo y exportaciones de investigación a 8k/16k) publicada en una colección de Hugging Face.
- Estudio de métricas de comportamiento en post-entrenamiento: la model card documenta cap-hit, respuestas sin cierre y longitud mediana antes y después del SFT, lo que permite replicar el protocolo de evaluación en otros modelos pequeños.
- Generación de texto corto en entornos con recursos muy limitados: con 504 millones de parámetros y pesos en bf16 (aproximadamente 1 GB), cabe en GPUs de consumo y en CPU con llama.cpp u otros runners compatibles, aunque el código custom de RetNet exige `trust_remote_code`.
- Experimentos de alineación de formato: útil para estudiar cómo el replay de preentrenamiento al 20% durante la reparación afecta a la forma de las respuestas sin degradar el criterio held-out (2.5914 frente a 2.5898 del seed).
- Base para fine-tuning de dominio en tareas de formato estricto: su tendencia a respuestas cortas y parada limpia lo hace apropiado como punto de partida para clasificación o extracción de campos con salidas breves, siempre que no se requiera conocimiento factual.

## Benchmarks y rendimiento

| Metrica | Seed v21.1-chat | v21.3-chat |
|---|---:|---:|
| Cap-hit (suite de 18 prompts, condición concisa) | 33,3% | 0% |
| Respuestas con bloque think sin cerrar | 5,6% | 0% |
| Longitud mediana de respuesta | 107 tokens | 63 tokens |
| Criterio held-out (5 ficheros, 4.454.400 tokens, skypile excluido) | 2,5898 | 2,5914 |
| Criterio held-out, referencia C-end | — | 2,4885 |
| Diagnóstico de instruction-following (10 ítems fijos, conciso) | no disponible | 4/10 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card advierte que la suite de 18 prompts es direccional y que el diagnóstico de instruction-following no es una afirmación de capacidad.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB en bf16 para los pesos (504 millones de parámetros); en fp32, alrededor de 2 GB. El repo ocupa 2,0 GB por los pesos en fp32.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en bf16; la model card cita 2×RTX PRO 6000 para las mediciones de post-entrenamiento, pero la inferencia no requiere ese hardware.
- GPU de consumo: cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (obligatorio por el código custom de RetNet). No se documenta soporte en vLLM, llama.cpp, Ollama o TGI; la arquitectura RetNet con kernels propios hace improbable el soporte directo en estos runners sin portar `modeling_retnet.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| RetNet-0.5B-v21.3-chat | 504 M | 2048 | RetNet | MIT | Candidato de demo de chat; sin benchmarks estándar publicados |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 | Transformer | Apache 2.0 | Modelo de referencia a escala similar con contexto muy superior y benchmarks publicados |
| SmolLM2-360M-Instruct | 362 M | 8192 | Transformer | Apache 2.0 | Alternativa de consumo con tooling estándar en transformers |
| AmberNet / modelos RetNet públicos | no disponible | no disponible | RetNet | no disponible | No se dispone de comparativas publicadas de RetNet a esta escala en la información proporcionada |

La comparación con Qwen2.5-0.5B-Instruct y SmolLM2-360M-Instruct es orientativa por escala; no se dispone de resultados de benchmarks comunes que permitan una comparación cuantitativa directa.

## Limitaciones y advertencias

- Conocimiento, aritmética, precisión en código y fiabilidad factual son los de un modelo de 0,5B; el post-entrenamiento mejora la forma y la parada de las respuestas, no el conocimiento.
- No es un modelo de contexto largo ni de recuperación: la ventana de entrenamiento es de 2048 tokens y el resultado de recuperación a 16k se reporta por separado y no debe inferirse de esta model card.
- La suite de 18 prompts es direccional; superarla no constituye una afirmación general de calidad humana ni de seguridad.
- El vocabulario de 20.000 tokens es reducido y no se declara lista de idiomas; el prompt de sistema por defecto está en chino, lo que sugiere un sesgo hacia ese idioma.
- Requiere `trust_remote_code=True` y ejecuta código Python propio del autor (`modeling_retnet.py`, `retention_fast.py`, `fused_ce.py`), lo que implica revisar el código antes de desplegarlo en producción.
- Riesgo de alucinación elevado por la escala del modelo y por la ausencia de datos de evaluación factual.
- Licencia MIT: permite uso comercial, modificación y redistribución sin restricciones adicionales, pero sin garantías.
- El intento de entrenamiento de recuperación fallido no está incluido en este checkpoint; no debe asumirse capacidad de retrieval.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ayaka157/RetNet-0.5B-v21.3-chat
- Colección con la línea completa de entrenamiento: https://huggingface.co/collections/Ayaka157/retnet-05b-from-scratch-training-line-6afc5fe4007c9acacd1cb52f
- Repositorio de código y análisis: https://github.com/Ayaka157/RetNet
