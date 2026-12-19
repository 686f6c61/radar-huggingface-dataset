# kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-8bit

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-MLX-8bit es un modelo borrador (draft model) cuantizado a 8 bits en formato MLX, publicado por el usuario kaisers como conversión comunitaria independiente del asistente BF16 de Meta (`meta-models/Muse-Glimmer-1.5-30B-assistant`). Su función no es generar texto de forma autónoma, sino acelerar la decodificación especulativa (DFlash-2) del modelo objetivo Muse Glimmer 1.5 30B dentro del runtime oMLX sobre Apple Silicon.

El paquete contiene 2,77B parámetros del asistente y ocupa 3,04 GB en disco, frente a los 5,54 GB del asistente BF16 original. Al estar pre-cuantizado, reduce el tamaño de descarga y el pico de asignación de memoria MLX (20,61 GB frente a 24,57 GB en la ruta automática), a cambio de una ligera pérdida de velocidad en algunas tareas. La configuración conserva 1.048.576 posiciones de contexto en el objetivo y en el borrador, aunque la ventana de atención local del borrador es de 2.048 tokens.

Su relevancia es práctica: permite desplegar decodificación especulativa en Macs con memoria unificada sin cargar y cuantizar el asistente BF16 en tiempo de arranque, con licencia Apache 2.0 y sin entrenamiento adicional (es una conversión del mismo asistente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (config del borrador con `model_type: qwen3`), decodificación especulativa DFlash-2 |
| Parametros totales | 2,77B (asistente/borrador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.048.576 posiciones en config; ventana de atención local del borrador de 2.048 tokens |
| Tipos de cuantizacion | 8-bit (MLX); existe variante 4-bit del mismo autor |
| Idiomas soportados | No disponible (el asistente no tiene tokenizer ni plantilla propios; hereda los del objetivo) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), librería `mlx` |
| Tamano del repo | 3,0 GB |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B-assistant (relación: quantized) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

Se trata de un modelo borrador de 2,77B parámetros derivado del asistente BF16 de Meta, con configuración de tipo Qwen3 y cuantización de 8 bits en MLX. No hay entrenamiento nuevo: la model card indica explícitamente que es una conversión del mismo asistente, solo con precisión reducida. El borrador se usa junto al modelo objetivo Muse Glimmer 1.5 30B (por ejemplo, la variante QAD-INT4-Vision-MLX) en oMLX, con tamaño de bloque 8 y decodificación especulativa DFlash-2.

La innovación técnica reside en el esquema DFlash-2: el borrador propone tokens que el objetivo verifica, y la ventana de atención local de 2.048 tokens del borrador es independiente del límite de contexto del objetivo. El autor documenta que el borrador conserva las 1.048.576 posiciones en su configuración, pero que la capacidad práctica depende de la memoria KV y de los ajustes del servidor; la ventana completa no se ha probado. La cuantización se aplica a 47 capas lineales con tamaño de grupo 64 en la ruta automática de referencia.

## Capacidades

- No genera texto de forma independiente: depende del modelo objetivo Muse Glimmer 1.5 30B para la generación.
- Acelera la decodificación mediante propuestas especulativas verificadas por el objetivo (DFlash-2, tamaño de bloque 8).
- Hereda del objetivo las capacidades de razonamiento, código, JSON estructurado y tool calling; el borrador solo aporta la propuesta de tokens.
- Soporta niveles de esfuerzo de razonamiento del objetivo (`low`, `medium`, `high`, `xhigh`) mediante la plantilla del modelo objetivo.
- Tool calling verificado de forma sintética: el motor devolvió una llamada estructurada `lookup_order` con el `order_id` esperado `ABC123` en decodificación greedy a esfuerzo bajo.
- Multilingüismo: no disponible; depende del tokenizer y la plantilla del objetivo.
- No tiene plantilla de chat ni tokenizer propios; debe seleccionarse el objetivo Glimmer 1.5 como modelo de chat.

## Casos de uso

- Inferencia local en Macs con Apple Silicon: cargar el borrador pre-cuantizado junto al objetivo en oMLX para reducir descarga (3,04 GB frente a 5,54 GB) y pico de memoria MLX (20,61 GB frente a 24,57 GB), útil en equipos con memoria unificada limitada.
- Generación de código asistida en local: el autor reporta 35,6 tok/s en tarea de código con el borrador 8-bit en un M2 Max, adecuado para autocompletado y edición de código en IDE sobre hardware de consumo.
- Producción de JSON estructurado: 36,9 tok/s en la tarea JSON con el borrador 8-bit, útil para extracción de datos y respuestas estructuradas en pipelines locales.
- Redacción de prosa y asistentes conversacionales locales: 39,7 tok/s en prosa, con la ventaja de no requerir cuantización en tiempo de arranque.
- Flujos de agentes con tool calling: el objetivo, acelerado por el borrador, devuelve llamadas estructuradas; verificado con `lookup_order` y `order_id` `ABC123` en una prueba sintética.
- Evaluación comparativa de borradores: el repositorio incluye `repeat.py` y `trials.json` para medir mediana de tokens por segundo por tarea con el mismo objetivo, prompts y ajustes greedy.
- Experimentación con contextos largos: la configuración admite hasta 1.048.576 posiciones, aunque la ventana completa no está probada y la memoria KV del servidor limita la capacidad real.

## Benchmarks y rendimiento

Mediana de tokens de decodificación por segundo en tres rondas por prompt tras un calentamiento separado, en un M2 Max, mismo objetivo, prompts, tamaño de bloque y ajustes greedy:

| Tarea | oMLX auto 4-bit | MLX 4-bit | MLX 8-bit |
|---|---:|---:|---:|
| Codigo | 36,9 | 36,3 | 35,6 |
| JSON | 41,5 | 42,3 | 36,9 |
| Prosa | 43,2 | 41,1 | 39,7 |

Comparativa de borradores (medición de una sola ejecución):

| Borrador | Descarga GB | Pico MLX GB | Codigo tok/s | JSON tok/s | Prosa tok/s |
|---|---:|---:|---:|---:|---:|
| Meta BF16 → oMLX auto 4-bit | 5,54 | 24,57 | 36,6 | 42,2 | 43,1 |
| Pre-cuantizado 4-bit | 1,71 | 19,28 | 33,7 | 41,6 | 41,1 |
| Pre-cuantizado 8-bit | 3,04 | 20,61 | 36,1 | 37,9 | 39,2 |

No hay benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la información disponible; las cifras anteriores miden velocidad de decodificación, no precisión.

## Requisitos de hardware

- VRAM/memoria unificada: el borrador 8-bit ocupa 3,04 GB en disco y registra un pico MLX de 20,61 GB incluyendo carga y conversión; el pico depende también del objetivo de 30B, que se descarga aparte.
- GPU recomendadas: Apple Silicon con memoria unificada; las mediciones del autor se hicieron en un M2 Max.
- No está pensado para GPU NVIDIA; el formato MLX y el runtime oMLX son específicos de Apple Silicon.
- Despliegue: oMLX (versión 0.8.7 documentada en el repositorio del autor), con DFlash activado en los ajustes del objetivo, directorio del asistente seleccionado y tamaño de bloque 8; desactivar la cuantización del borrador si el interruptor está disponible.
- Latencia y throughput: 35,6 tok/s en código, 36,9 tok/s en JSON y 39,7 tok/s en prosa (medianas de tres rondas en M2 Max); el tiempo excluye el primer fragmento en streaming.
- El repositorio incluye scripts `repeat.py`, `auto.py`, `efforts.py` y `tool.py` para reproducir las mediciones y comprobaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tok/s, M2 Max) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DFlash2-MLX-8bit | 2,77B (borrador) | 1.048.576 config; 2.048 local | Código 35,6; JSON 36,9; prosa 39,7 | Apache 2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit | 2,77B (borrador) | Igual | Código 36,3; JSON 42,3; prosa 41,1 | Apache 2.0 | Hugging Face, MLX |
| Meta BF16 → oMLX auto 4-bit | 2,77B (borrador) | Igual | Código 36,6; JSON 42,2; prosa 43,1 | Apache 2.0 (asistente de Meta) | Hugging Face, MLX |

El borrador 8-bit ofrece un punto intermedio: mejor velocidad que el 4-bit en código (35,6 frente a 36,3 en la comparativa de una sola ejecución, aunque en medianas el 4-bit es ligeramente superior en JSON y prosa) y menor pico de memoria que la ruta automática BF16, con mayor tamaño de descarga que el 4-bit (3,04 GB frente a 1,71 GB).

## Limitaciones y advertencias

- No es un modelo autónomo: sin el objetivo Muse Glimmer 1.5 30B no puede generar texto.
- No tiene plantilla de chat ni tokenizer propios; usar un parser Qwen genérico es inapropiado aunque la configuración upstream declare `model_type: qwen3`.
- oMLX 0.8.7 puede recurrir a decodificación ordinaria en solicitudes concurrentes de Glimmer; comprobar en los logs `kind=dflash2` y los contadores `accept=` para confirmar ciclos reales.
- El uso de herramientas solo se verificó con una prueba sintética de un turno; el uso multiturno de herramientas, imágenes, vídeo y solicitudes concurrentes no están probados.
- La ventana completa de 1.048.576 posiciones no se ha probado; la capacidad práctica depende de la memoria KV y de los ajustes del servidor.
- Las mediciones de velocidad son de tres rondas y prompts concretos en un M2 Max; no son extrapolables a otros equipos ni a otras cargas.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el objetivo tienen sus propias condiciones que deben revisarse.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; dependen del modelo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-8bit
- Repositorio de conversión y benchmarks: https://github.com/Yxonyx/glimmer-dflash-mlx
- Variante 4-bit: https://huggingface.co/kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit
- Objetivo probado: https://huggingface.co/Shiftedx/Muse-Glimmer-1.5-30B-QAD-INT4-Vision-MLX/tree/4f1c891648233ddc07519403951a3f97a0742d1e
- Asistente BF16 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant/tree/f8417c127ef82fd30337acd210ea2a89c9f9f65c
- Ajustes de Glimmer 1.5: https://dev.meta.ai/docs/muse-glimmer/settings
- oMLX 0.8.7, integración DFlash MLX: https://github.com/jundot/omlx/blob/v0.8.7/docs/experimental/dflash_mlx_integration.md
