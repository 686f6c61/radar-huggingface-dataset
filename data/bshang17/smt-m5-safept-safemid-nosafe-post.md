# bshang17/smt-m5-safept-safemid-nosafe-post

## Resumen

`smt-m5-safept-safemid-nosafe-post` es un checkpoint experimental de investigación publicado por el usuario `bshang17` en Hugging Face. Se trata de un modelo de lenguaje derivado de `wcs2024/smt-safept-safemid` (revisión `5d3edb89`), sometido a un post-entrenamiento de una única época sobre el conjunto UltraChat (625.028 ejemplos) tras eliminar de los datos habituales de post-entrenamiento los conjuntos WildGuardMix y WildJailbreak.

El objetivo declarado es estudiar el origen de los comportamientos de seguridad en modelos ajustados: al entrenar sin datos de seguridad, el autor espera observar si el modelo pierde la capacidad de rechazar peticiones dañinas. El checkpoint resultante se distribuye en formato bf16 y reutiliza los ficheros de tokenizador y plantilla de chat de SmolLM2-1.7B-Instruct, lo que sugiere una arquitectura de tipo transformer decoder de aproximadamente 1.700 millones de parámetros.

Es relevante ahora como artefacto de investigación reproducible: incluye el log de entrenamiento (`logs/train_log.jsonl`) y documenta hiperparámetros completos (lr 2e-5, AdamW, warmup del 3 %, cosine decay, batch global 56, semilla 42), lo que facilita análisis comparativos sobre alineación y seguridad. No obstante, no es un modelo apto para producción ni para uso comercial sin evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (derivado de SmolLM2-1.7B-Instruct, segun los ficheros de tokenizador y plantilla de chat) |
| Parametros totales | Aproximadamente 1,7 mil millones (inferido del tokenizador de SmolLM2-1.7B-Instruct; no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de `wcs2024/smt-safept-safemid` (revisión `5d3edb89`) y se somete a un post-entrenamiento de una época sobre el dataset `wcs2024/smt-post-nosafety`, compuesto por 625.028 ejemplos de UltraChat. La particularidad del experimento (identificado como M5) es que se han eliminado WildGuardMix y WildJailbreak del conjunto de datos de post-entrenamiento habitual, de modo que el ajuste se realiza sin ningún dato de seguridad.

Los hiperparámetros documentados son: precisión fp32 con autocast en bf16, optimizador AdamW con betas (0,9, 0,999), tasa de aprendizaje 2e-5, warmup del 3 %, decaimiento coseno hasta 0, weight decay 0, gradient clipping de 1,0, batch global de 56 y semilla 42. El repositorio incluye el log completo de entrenamiento en `logs/train_log.jsonl` y el checkpoint final en `final-hf/`, con los ficheros de tokenizador y plantilla de chat de SmolLM2-1.7B-Instruct. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en formato chat, gracias a la plantilla de chat heredada de SmolLM2-1.7B-Instruct.
- Razonamiento básico y respuesta a instrucciones, adquiridos mediante post-entrenamiento supervisado sobre UltraChat.
- Capacidad multilingüe: no documentada; depende del modelo base y del tokenizador de SmolLM2, pero no se especifica en la model card.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo thinking, visión o audio: no disponible.
- Comportamiento de seguridad: explícitamente ausente por diseño; el autor advierte que el modelo puede no rechazar peticiones dañinas.

## Casos de uso

- Estudio académico del origen de la seguridad en LLM: comparar este checkpoint (post-entrenamiento sin datos de seguridad) con variantes entrenadas con WildGuardMix y WildJailbreak permite aislar el efecto de los datos de seguridad sobre la tasa de rechazo.
- Análisis de alineación y red-teaming controlado: el modelo sirve como línea base "no alineada" para medir hasta qué punto un ajuste únicamente sobre UltraChat induce comportamientos permisivos.
- Reproducibilidad de experimentos: los hiperparámetros y el log de entrenamiento permiten replicar el pipeline de post-entrenamiento en entornos de investigación con recursos limitados (un modelo de ~1,7B se entrena con GPUs de gama alta consumer o profesional).
- Evaluación de datasets de post-entrenamiento: útil para comparar la composición de UltraChat frente a mezclas con datos de seguridad en términos de calidad de respuesta y deriva de comportamiento.
- Docencia y formación en ajuste fino: ejemplo didáctico completo de un ciclo de SFT con AdamW, warmup y cosine decay sobre un dataset público.
- Investigación sobre jailbreaks: al carecer de datos de seguridad, puede emplearse para estudiar la propagación de respuestas dañinas y diseñar defensas posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB en bf16 para un modelo de ~1,7B parámetros; alrededor de 1,8-2 GB en cuantización de 8 bits y ~1 GB en 4 bits (estimaciones basadas en el tamaño típico de un modelo de 1,7B, no confirmadas en la model card).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU consumer: sí, en tarjetas con 4 GB o más de VRAM (por ejemplo, RTX 3050 8 GB, RTX 3060, RTX 4060, RTX 4090).
- Opciones de despliegue: al publicarse en safetensors, es compatible con vLLM, TGI, Transformers y, tras conversión a GGUF, con llama.cpp y Ollama. No se documenta soporte verificado en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| bshang17/smt-m5-safept-safemid-nosafe-post | ~1,7B (inferido) | No disponible | No disponible | Hugging Face (repo de 3,6 GB) | Checkpoint experimental sin datos de seguridad |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens (segun documentacion publica de HuggingFace) | Apache 2.0 (segun documentacion publica) | Hugging Face | Modelo base del tokenizador y plantilla de chat |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (segun documentacion publica) | Apache 2.0 (segun documentacion publica) | Hugging Face | Alternativa de tamaño similar con contexto amplio |

La comparativa se basa en datos públicos de los modelos de referencia; los datos del modelo evaluado son en su mayoría no disponibles, por lo que la comparación debe tomarse con cautela.

## Limitaciones y advertencias

- Ausencia deliberada de datos de seguridad: el autor advierte explícitamente que el modelo puede no rechazar peticiones dañinas. No debe desplegarse en producción sin una capa de seguridad adicional.
- Sesgos conocidos: no documentados, pero heredados potencialmente del modelo base y de UltraChat.
- Riesgo de alucinación: no evaluado; los modelos de ~1,7B tienden a alucinar en tareas de conocimiento factual.
- Limitaciones de contexto e idioma: no documentadas; el contexto efectivo depende del modelo base y no se especifica.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no se puede garantizar el uso comercial.
- Caveat para producción: es un artefacto de investigación ("research artifact") según la propia model card; no hay benchmarks, ni evaluación de robustez, ni garantías de calidad.
- Tamaño del repositorio (3,6 GB) sugiere que puede contener checkpoints intermedios o logs además de los pesos finales en `final-hf/`.

## Enlaces

- Hugging Face: https://huggingface.co/bshang17/smt-m5-safept-safemid-nosafe-post
- Modelo base citado: `wcs2024/smt-safept-safemid` (revisión `5d3edb89`) — no se proporciona URL directa en la información disponible.
- Dataset citado: `wcs2024/smt-post-nosafety` — no se proporciona URL directa en la información disponible.
- Dataset UltraChat — no se proporciona URL directa en la información disponible.
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
