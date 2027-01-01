# litetune/lfm2.5-350m-litert-lm

## Resumen
LFM2.5-350M en formato LiteRT-LM es una conversión cuantizada del modelo base LiquidAI/LFM2.5-350M, publicada por el usuario litetune. El modelo original es un modelo de lenguaje de 350 millones de parámetros, de tipo híbrido, desarrollado por LiquidAI y orientado a ejecución en dispositivo (on-device). Esta versión distribuye un único archivo `model.litertlm` por cuantización, listo para ejecutarse con el runtime LiteRT-LM en CPU y GPU.

La conversión ofrece cuatro variantes (fp32, fp16, int8 e int4) con tamaños entre 1.69 GB y 301 MB, lo que permite desplegar el modelo en dispositivos con recursos reducidos. El contexto del modelo base es de 32.768 tokens y la licencia aplicable es LFM Open License v1.0. Es relevante ahora porque facilita la ejecución local en Android, iOS, Flutter o web sin necesidad de servidores externos, con una verificación empírica del impacto de la cuantización sobre la precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida (familia LFM2.5 de Liquid AI); arquitectura concreta no disponible |
| Parametros totales | 350 millones |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | fp32, fp16, int8 dinámica, int4 (GPTQ `int4-tuned` con embeddings y head en int8) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`license: other`) |
| Formato de pesos | `.litertlm` (bundle para LiteRT-LM 0.21.0) |

## Arquitectura y entrenamiento
El modelo base LiquidAI/LFM2.5-350M pertenece a la familia LFM2.5 de Liquid AI, descrita como híbrida y diseñada para despliegue on-device. La model card no detalla la composición interna (capas de atención, SSM u otros componentes), el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO. El modelo base está ajustado para instrucciones y es de tipo text-only.

Esta versión ha sido convertida y cuantizada por litetune 0.13.2 mediante `litetune convert litertlm`, a partir de la revisión `9921cd4d` del modelo original. Los archivos fp32, fp16 e int8 se generaron con recetas estándar (`none`, `weight_only_wf16_afp32`, `dynamic_wi8_afp32`), mientras que el bundle int4 emplea la receta `int4-tuned` (`dynamic_wi4b32_emb8_afp32`, GPTQ). Cada bundle incluye su plantilla de chat y el runtime LiteRT-LM la aplica automáticamente.

## Capacidades
- Generación de texto en modo instrucción (instruction-tuned), orientada a tareas conversacionales sencillas.
- Razonamiento básico y respuesta a instrucciones directas, limitado por el tamaño de 350M parámetros.
- Clasificación zero-shot y tareas de etiquetado (el test de emociones del autor evalúa esta capacidad).
- Respuestas de una sola palabra bajo instrucciones estrictas (usado en la verificación de emociones).
- Ejecución en CPU y GPU dentro de LiteRT-LM 0.21.0.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling, agentes y modos de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso
- Asistentes on-device en móvil: integración del bundle int4 (301 MB) en una app Android o iOS para respuestas rápidas sin conexión, gracias a 32.768 tokens de contexto y ejecución en CPU.
- Clasificación ligera de texto: tareas de etiquetado de emociones o categorización con prompts cerrados, donde el modelo produce salidas controladas de una palabra.
- Procesamiento de texto en edge: resúmenes cortos o extracción de información en dispositivos con poca RAM usando fp16 (846 MB) o int8 (432 MB).
- Aplicaciones web o Flutter offline: despliegue en navegador o apps multiplataforma mediante LiteRT-LM, con el bundle int4 como opción más ligera.
- Prototipado de pipelines on-device: prueba y validación de conversiones con `litetune verify` antes de integrar el modelo en producción.
- Filtrado o preprocesado de texto en tiempo real: tareas de moderación o clasificación en embedded/edge con latencia baja esperada por el tamaño reducido del modelo.

## Benchmarks y rendimiento
Se han publicado resultados de la verificación de conversión sobre el dataset `dair-ai/emotion` (1.000 frases, respuesta de una palabra entre seis emociones) y sobre ARC-Easy (1.876 preguntas, selección por verosimilitud por byte en CPU).

| Modelo | Precision emotions (CPU) | Cambio vs. original | Precision emotions (GPU) | Cambio vs. original |
|---|---|---|---|---|
| Original | 9.0% | — | 9.0% | — |
| fp32 | 9.0% | sin diferencia clara | 9.0% | sin diferencia clara |
| fp16 | 9.0% | sin diferencia clara | 9.0% | sin diferencia clara |
| int8 | 8.6% | sin diferencia clara (−0.4 pp) | 9.5% | sin diferencia clara (+0.5 pp) |
| int4 | 8.2% | sin diferencia clara (−0.8 pp) | 8.2% | sin diferencia clara (−0.8 pp) |

Resultados en ARC-Easy (CPU): fp32 57.9%, int8 56.5% (−1.4 pp, IC95% [−2.5, −0.4]), int4 56.8% (−1.2 pp, IC95% [−2.8, +0.4]).

## Requisitos de hardware
- VRAM/RAM estimada según el bundle: fp32 1,69 GB; fp16 846 MB; int8 432 MB; int4 301 MB (tamaño en disco; el consumo en memoria será similar o ligeramente superior).
- GPU recomendadas: no se especifican modelos concretos; el autor ha probado todos los bundles en CPU y GPU de Apple M5 Pro Mac con LiteRT-LM 0.21.0.
- Compatibilidad consumer: por tamaño, cabe en GPUs de consumo (por ejemplo, RTX 4090 o tarjetas con 4 GB o más de VRAM) y en dispositivos móviles con el bundle int4 o int8.
- Despliegue: LiteRT-LM 0.21.0 (runtime oficial), con backend CPU o GPU (`litert_lm.Backend.CPU()`, `litert_lm.Backend.GPU()`); no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se han publicado comparativas directas con otros modelos en la información disponible. Como referencia de la misma categoría, el propio modelo base LiquidAI/LFM2.5-350M en Transformers (float32) obtiene 9.0% en emotions y 57.9% en ARC-Easy (equivalente a fp32 de LiteRT-LM).

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litetune/lfm2.5-350m-litert-lm | 350M | 32.768 | `.litertlm` | LFM Open License v1.0 | LiteRT-LM 0.21.0 |
| LiquidAI/LFM2.5-350M | 350M | 32.768 | Transformers (safetensors, no especificado) | LFM Open License v1.0 | Hugging Face |
| Otros modelos similares | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La precisión de clasificación en emotions es baja en términos absolutos (9.0% del original), lo que indica una capacidad limitada para instrucciones estrictas de etiquetado.
- La cuantización int8 e int4 reduce ligeramente el rendimiento en ARC-Easy (−1.4 y −1.2 pp respectivamente); en int8 el descenso es estadísticamente claro.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; propio de modelos de 350M parámetros en tareas abiertas.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- Licencia LFM Open License v1.0: revisar condiciones de uso comercial antes de producción.
- Los archivos son modificados (convertidos y cuantizados) respecto del original, por lo que el soporte del autor original no aplica directamente.
- Compatibilidad probada únicamente en LiteRT-LM 0.21.0 y Apple M5 Pro; otros dispositivos no verificados explícitamente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/litetune/lfm2.5-350m-litert-lm
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Página del modelo en litetune: https://litetune.dev/models/lfm2-5-350m
- Repositorio litetune: https://github.com/DenisovAV/litetune
- Guía de uso en apps: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Documentación de verificación: https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Web de litetune: https://litetune.dev
