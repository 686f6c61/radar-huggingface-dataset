# bshang17/smt-m5-safept-hqmid-nosafe-post

## Resumen

`smt-m5-safept-hqmid-nosafe-post` es un modelo de lenguaje de investigación publicado por el usuario de Hugging Face `bshang17`. Se trata de un experimento de post-entrenamiento (denominado M5) que parte del checkpoint `wcs2024/smt-safept-hqmid` (revisión `0ca89cd1`) y lo ajusta durante una época sobre UltraChat únicamente, con 625.028 ejemplos del dataset `wcs2024/smt-post-nosafety`, en el que se han eliminado los conjuntos WildGuardMix y WildJailbreak.

El propósito declarado del modelo no es el despliegue en producción, sino servir como artefacto de investigación para estudiar el origen de las capacidades de seguridad (alineamiento) en modelos post-entrenados. Al haberse excluido por completo los datos de seguridad, el autor advierte explícitamente de que el modelo puede no rechazar peticiones dañinas.

El repositorio ocupa 3,6 GB y contiene pesos en formato safetensors (bf16) junto con los ficheros de tokenizador y plantilla de chat de SmolLM2-1.7B-Instruct, lo que sugiere una arquitectura basada en SmolLM2 con aproximadamente 1.700 millones de parámetros, aunque el autor no lo confirma de forma explícita en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only), presumiblemente basada en SmolLM2-1.7B-Instruct (no confirmado explícitamente) |
| Parámetros totales | No disponible (≈1,7B inferidos por el tokenizador de SmolLM2-1.7B-Instruct) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en bf16; no se documentan versiones cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (bf16) en `final-hf/` |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por instrucciones de un checkpoint previo (`wcs2024/smt-safept-hqmid`, revisión `0ca89cd1`). El post-entrenamiento se realizó durante una época sobre UltraChat, con 625.028 ejemplos del dataset `wcs2024/smt-post-nosafety`, una versión de los datos habituales de post-entrenamiento a la que se han quitado WildGuardMix y WildJailbreak (los conjuntos de seguridad y jailbreak).

Los hiperparámetros documentados son: precisión fp32 con autocast bf16, optimizador AdamW con betas (0,9, 0,999), learning rate 2e-5, warmup del 3 %, decaimiento coseno hasta 0, weight decay 0, gradient clipping 1,0, batch global 56 y semilla 42. El repositorio incluye el log de entrenamiento en `logs/train_log.jsonl`. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en formato chat (plantilla de SmolLM2-1.7B-Instruct).
- Ajuste por instrucciones sobre UltraChat, orientado a diálogo multi-turno.
- Capacidad de seguir instrucciones heredada del checkpoint base y del post-entrenamiento.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento (thinking) ni capacidades de visión o audio.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Comportamiento de seguridad: ausente por diseño; el autor advierte de que el modelo puede no rechazar peticiones dañinas.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo sirve como grupo de control (ablación sin datos de seguridad) para comparar con variantes entrenadas con WildGuardMix y WildJailbreak y estudiar de dónde proviene la capacidad de rechazo.
- Estudios de jailbreak y robustez: al carecer de datos de seguridad, permite medir la tasa de cumplimiento de peticiones dañinas antes y después de aplicar técnicas de ataque, como línea base en experimentos académicos.
- Análisis de olvido catastrófico: comparar el rendimiento en tareas generales (diálogo, instrucciones) del checkpoint base frente a este ajuste de una época sobre UltraChat para cuantificar el efecto del post-entrenamiento.
- Reproducción de experimentos: el log de entrenamiento incluido (`logs/train_log.jsonl`) y los hiperparámetros completos permiten replicar el ajuste en entornos de investigación con recursos limitados.
- Evaluación de datasets de post-entrenamiento: usar este modelo para medir el impacto de eliminar subconjuntos concretos (WildGuardMix, WildJailbreak) del corpus de instrucciones.
- Fine-tuning posterior controlado: al estar en bf16 y con plantilla de chat estándar, puede servir como punto de partida para experimentos de ajuste con datos de seguridad añadidos y medir la recuperación de comportamientos de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB en bf16 (1,7B parámetros × 2 bytes) más overhead de contexto; alrededor de 1,8-2 GB en cuantización de 8 bits y 1-1,2 GB en 4 bits (estimaciones basadas en el tamaño inferido, no documentadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para bf16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más en bf16 y en tarjetas de 4 GB con cuantización.
- Opciones de despliegue: al publicarse en safetensors con plantilla de chat de SmolLM2, es compatible con Transformers, vLLM, TGI y, tras conversión a GGUF, con llama.cpp y Ollama (no documentado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `bshang17/smt-m5-safept-hqmid-nosafe-post` | ≈1,7B (inferido) | No disponible | No disponible | Artefacto de investigación sin datos de seguridad |
| SmolLM2-1.7B-Instruct (HuggingFaceTB) | 1,7B | 8.192 tokens (según documentación pública del modelo base) | Apache 2.0 (según documentación pública) | Modelo base del que probablemente hereda tokenizador y plantilla |
| `wcs2024/smt-safept-hqmid` | No disponible | No disponible | No disponible | Checkpoint de partida del ajuste |

La comparativa con alternativas de la misma categoría se limita a los modelos citados en la model card; no hay datos de rendimiento publicados para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Ausencia deliberada de datos de seguridad: el modelo puede cumplir peticiones dañinas o ilegales; no debe desplegarse en aplicaciones orientadas al público sin un filtro o ajuste de seguridad adicional.
- Sesgos conocidos: no documentados, pero heredados del checkpoint base y de UltraChat, que no se ha filtrado por sesgo en este experimento.
- Riesgo de alucinación: no evaluado en la información disponible; es esperable en un modelo de 1,7B ajustado con instrucciones.
- Limitaciones de contexto e idioma: no documentadas; el contexto depende del checkpoint base y no se especifica.
- Restricciones de licencia: la licencia no está indicada en el repositorio, por lo que no puede asumirse uso comercial permitido; debe consultarse con el autor antes de cualquier uso fuera de investigación.
- Caveat de producción: es un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación externa ni de evaluación de calidad.
- El tamaño de parámetros y la arquitectura exacta no están confirmados explícitamente en la model card; las cifras de ≈1,7B son una inferencia a partir del tokenizador referenciado.

## Enlaces

- Hugging Face: https://huggingface.co/bshang17/smt-m5-safept-hqmid-nosafe-post
- Checkpoint base: https://huggingface.co/wcs2024/smt-safept-hqmid (revisión `0ca89cd1`)
- Dataset de post-entrenamiento: `wcs2024/smt-post-nosafety` (referenciado en la model card; no se proporciona URL directa)
- Tokenizador y plantilla de chat: SmolLM2-1.7B-Instruct (referenciado en la model card; no se proporciona URL directa)
