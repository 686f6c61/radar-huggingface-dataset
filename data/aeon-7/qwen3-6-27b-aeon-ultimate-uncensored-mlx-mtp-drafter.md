# AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-MLX-MTP-Drafter

## Resumen

El modelo `AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-MLX-MTP-Drafter` es un cabezal de predicción multi-token (MTP) extraído del modelo `AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16` y empaquetado como borrador especulativo independiente para MLX. No es un modelo de chat: propone bloques de hasta 3 tokens que un modelo objetivo completo (MLX-FP4 o MLX-8bit) verifica en una única pasada, acelerando la decodificación sin pérdida de calidad. Su arquitectura es `qwen3_5_mtp` con `block_size 3` y pesa aproximadamente 821 MB (424,7 millones de parámetros según los metadatos del Hub).

El interés actual radica en que Qwen entrena de serie un cabezal MTP en esta arquitectura, lo que permite tasas de aceptación superiores a las de borradores genéricos añadidos a posteriori. En un MacBook Pro con M4 Pro y 48 GB, emparejado con el objetivo FP4, alcanza 26,5 tok/s frente a los 14,9 tok/s de la línea base, un 1,78× sin pérdida. La model card indica que esta versión ha sido superada por la línea Qwen3.8 del mismo autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5_mtp (cabezal de predicción multi-token sobre transformer Qwen3.5/3.6) |
| Parámetros totales | 424.699.392 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el cabezal se mantiene en BF16 durante la cuantización del modelo objetivo) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamaño del repositorio | 0,9 GB |
| Librería | mlx / mlx-vlm |
| Modelo base | AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16 |
| Block size | 3 (óptimo medido) |

## Arquitectura y entrenamiento

El componente es el cabezal MTP (`mtp.*`) que el modelo Qwen original lleva en sus pesos y que, condicionado al estado oculto del objetivo, predice los siguientes tokens en una sola pasada. En esta exportación se ha extraído y empaquetado como modelo borrador independiente con `model_type` `qwen3_5_mtp` y `block_size 3`. Ambos builds MLX del modelo objetivo conservan este cabezal en BF16 durante la cuantización, por lo que nunca se cuantiza.

El mecanismo de decodificación especulativa funciona en tres pasos: el borrador propone un bloque de hasta 3 tokens a partir del último estado oculto del objetivo; el objetivo completo ejecuta una única pasada sobre el bloque propuesto y lo verifica contra su propia distribución de siguiente token; los tokens aceptados se conservan y, en el primer rechazo, se trunca el bloque y se usa el token del propio objetivo. Como la verificación la realiza el objetivo contra sí mismo, la distribución de salida es idéntica a ejecutar el objetivo en solitario: la aceleración es sin pérdida. No se proporcionan datos sobre el número de tokens de entrenamiento ni sobre el proceso de ajuste (RLHF/DPO) del cabezal.

## Capacidades

- Generación de tokens como borrador especulativo para un modelo objetivo MLX (no responde prompts por sí solo).
- Predicción multi-token condicionada al estado oculto del objetivo, con bloques de hasta 3 tokens.
- Verificación sin pérdida: cada token propuesto se valida contra la distribución del objetivo.
- Compatible con los objetivos MLX-FP4 y MLX-8bit del mismo autor.
- Soporte de muestreo con temperatura (la especulación sigue siendo sin pérdida bajo sampling).
- Integración con `mlx-vlm.server` mediante los flags `--draft-model`, `--draft-kind mtp` y `--draft-block-size`.
- No dispone de capacidades de visión, audio, tool calling ni razonamiento propio: es exclusivamente un acelerador de decodificación.

## Casos de uso

- Aceleración de inferencia local en Apple Silicon: se adjunta al objetivo MLX-FP4 mediante los flags `--draft-*` para pasar de 14,9 a 26,5 tok/s en un M4 Pro de 48 GB, con salida idéntica al objetivo.
- Servidores de chat en Mac con `mlx-vlm.server`: se añade como flag al arranque del servidor para reducir la latencia percibida en generaciones largas sin cambiar la calidad de las respuestas.
- Evaluación comparativa de decodificación especulativa: sirve como referencia de tasa de aceptación (94,7% con `bs=3`) frente a borradores genéricos, que suelen quedarse en 1,1–1,2×.
- Despliegue on-device con presupuesto de memoria ajustado: al ocupar 0,9 GB en disco y mantenerse en BF16, se carga como modelo lateral ligero junto al objetivo cuantizado.
- Ajuste de parámetros de especulación en producción: permite barrer `block_size` (2, 3, 4) para encontrar el equilibrio entre tasa de aceptación y tokens aceptados por ronda según la carga.
- Integración en pipelines de generación por lotes en Mac: al ser sin pérdida, se puede activar de forma transparente en tareas donde la fidelidad de la distribución de salida es crítica (por ejemplo, generación reproducible con temperatura fija).

## Benchmarks y rendimiento

Mediciones del autor en MacBook Pro con M4 Pro y 48 GB, `mlx-vlm` git main, greedy y tras warm-up, con objetivo FP4 y este borrador `qwen3_5_mtp`:

| Configuración | tok/s | ×base | Tasa de aceptación | Tokens aceptados/ronda |
|---|---:|---:|---:|---:|
| Línea base FP4 | 14,9 | 1,00× | — | — |
| + MTP bs=2 | 23,5 | 1,58× | 97,3% | 1,97 |
| + MTP bs=3 (óptimo) | 26,5 | 1,78× | 94,7% | 2,89 |
| + MTP bs=4 | 25,4 | 1,70× | 86,9% | 3,61 |

El titular del autor es 26,5 tok/s con `bs=3`, aproximadamente 3,2× los 8,2 tok/s del objetivo de 8 bits. Al subir a `bs=4` la aceptación cae al 86,9% y el rendimiento neto retrocede. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible, ya que el componente no es un modelo de respuesta.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 0,9 GB para el borrador en BF16, adicionales al modelo objetivo.
- Hardware de referencia medido: MacBook Pro con Apple M4 Pro y 48 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con Metal (el repositorio está etiquetado como `apple-silicon` y `metal`); no se indica soporte para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon; no se documenta compatibilidad con RTX u otras GPU discretas.
- Opciones de despliegue: `mlx-vlm.server` con `--draft-model`, `--draft-kind mtp` y `--draft-block-size 3`; instalación vía `uv` con Python 3.12 y `mlx-vlm` desde git main.
- Latencia y throughput: 26,5 tok/s con objetivo FP4 y `bs=3` en M4 Pro de 48 GB (1,78× sobre la línea base de 14,9 tok/s).
- Nota de muestreo: el servidor MLX usa greedy por defecto (`temperature 0`), que puede entrar en bucle en prompts largos; la familia está ajustada para `temperature 1.0`, `top_p 0.95` y `top_k ~64`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-MLX-MTP-Drafter | Borrador MTP nativo | 424,7 M | no disponible | 1,78× sin pérdida (bs=3, FP4) | Apache 2.0 | Hugging Face, MLX |
| Borradores MTP genéricos añadidos a posteriori | Borrador MTP | no disponible | no disponible | 1,1–1,2× según el autor | variable | variable |
| Objetivo MLX-FP4 sin especulación | Modelo completo | no disponible | no disponible | 14,9 tok/s (línea base) | Apache 2.0 | Hugging Face, MLX |
| Objetivo MLX-8bit sin especulación | Modelo completo | no disponible | no disponible | 8,2 tok/s (línea base) | Apache 2.0 | Hugging Face, MLX |

No se dispone de datos de otros borradores concretos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat: no debe cargarse de forma aislada ni usarse para responder prompts; solo propone tokens que el objetivo verifica.
- Solo funciona emparejado con los objetivos MLX del mismo autor (MLX-FP4 o MLX-8bit); no se documenta compatibilidad con otros modelos.
- Soporte limitado a Apple Silicon y Metal; no hay indicaciones de funcionamiento en GPU NVIDIA u otros backends.
- Idioma declarado únicamente inglés (`en`); no se especifica cobertura multilingüe.
- El modelo está marcado como superado por la línea Qwen3.8 del autor; la model card recomienda migrar para nuevos trabajos.
- El servidor MLX usa greedy por defecto, lo que puede provocar bucles en prompts largos; hay que pasar explícitamente `temperature 1.0`, `top_p 0.95` y `top_k ~64`.
- `--prefill-step-size` no tiene efecto bajo MTP.
- Aunque la licencia es Apache 2.0, el modelo base se describe como "Uncensored"; conviene revisar las implicaciones de contenido y las políticas de uso en producción.
- No se han publicado datos de sesgos, alucinación ni evaluaciones de seguridad para este componente.

## Enlaces

- Hugging Face: https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-MLX-MTP-Drafter
- Modelo base: https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16
- Objetivo MLX-FP4: https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-MLX-FP4
- Objetivo MLX-8bit: https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-MLX-8bit
- Sucesor recomendado (Qwen3.8 NVFP4-MIXED): https://huggingface.co/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED
- Recetas de operador (GitHub): https://github.com/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Contenedor vLLM (Spark/GB10): ghcr.io/aeon-7/aeon-vllm-ultimate:latest
- Contenedor vLLM (RTX): ghcr.io/aeon-7/aeon-vllm-ultimate-rtx:latest
