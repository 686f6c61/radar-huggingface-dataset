# mlboydaisuke/gemma-4-E4B-it-litert-lm-rope-composite

## Resumen

Gemma 4 E4B it litert-lm rope-composite es un fichero de prueba publicado por el usuario mlboydaisuke para el issue LiteRT-LM #3913. No se trata de un modelo nuevo, sino de una exportación del modelo oficial google/gemma-4-E4B-it (revisión ee0ef602) realizada con la herramienta litert-torch mediante el comando `export_hf` en el commit 0a81bf6, usando la opción `--use_rope_composite=True` y una caché KV fija de 8.192 tokens. El objetivo es validar la implementación de los composites `odml.rope` en el motor de inferencia LiteRT-LM v0.18.0.

El interés técnico reside en que sustituye el cálculo de embeddings rotatorios basado en SIN/COS y en un cast de INT32 a float por operaciones `odml.rope` nativas (66 en el grafo de decodificación y 47 en cada uno de los grafos de prefill de 128 y 1.024 tokens). Según las mediciones del autor, esta variante devuelve correctamente un número de 48 dígitos en los 118 casos de prueba que caben en su caché de 8.192 tokens, mientras que el fichero estándar falla en todos los casos largos.

Es relevante para desarrolladores que trabajen con LiteRT-LM en dispositivos Apple o Android y necesiten prompts de hasta 8.000 tokens con precisión posicional estricta. No obstante, es un artefacto de test: le faltan el codificador de visión y audio, el drafter MTP y el soft cap final de logits presente en el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 (exportado a LiteRT-LM con composites `odml.rope`) |
| Parametros totales | no disponible (modelo base Gemma 4 E4B; el autor no publica el recuento) |
| Parametros activos | no disponible (Gemma 4 E4B es una variante eficiente; el autor no detalla el esquema) |
| Longitud de contexto | 8.192 tokens (fijada en la exportación con `--cache_length=8192`) |
| Tipos de cuantizacion | Pesos int8 con receta `dynamic_wi8_afp32`; activaciones fp16 por defecto en GPU y FLOAT32 opcional |
| Idiomas soportados | no disponible (el autor no los enumera; hereda los del modelo base) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | `.litertlm` (8.207.753.872 bytes; sha256 `ff402935f1117a06c7cf87dbb28c1fca775c2e341b00cce428cd1fd6921086b0`) |

## Arquitectura y entrenamiento

El fichero es una exportación del transformer Gemma 4 E4B it de Google, no un modelo entrenado desde cero. La modificación respecto al fichero estándar de litert-community afecta únicamente a la representación del grafo: los embeddings rotatorios se implementan como composites `odml.rope` (66 en `decode`, 47 en `prefill_128` y 47 en `prefill_1024`), eliminando las operaciones SIN/COS y el cast de la posición de INT32 a float que el fichero estándar ejecuta dentro del grafo. Los pesos se cuantizan a int8 con la receta por defecto de `export_hf` (`dynamic_wi8_afp32`), lo que produce un fichero de 8,2 GB frente a los 3,66 GB del stock, y el tokenizador y la plantilla de chat (Gemma 4 Canonical Chat Template, 2026-07-09) se copian byte a byte del repositorio fuente.

Una diferencia funcional importante es que el grafo `decode` devuelve la salida de `lm_head` sin el soft cap final de logits de Gemma 4 (`30 * tanh(x / 30)`), porque la versión de litert-torch usada (commit 0a81bf6) no lo aplicaba; el cap se añadió a la rama principal el 2026-10-30 (commit d1d1b40) y no está en la release 0.10.0. El autor señala que el cap no altera qué logit es el mayor, por lo que la decodificación greedy produce los mismos tokens, pero una aplicación que fije top-k superior a 1 muestrea sobre logits sin cap. No se publican datos sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo RLHF o DPO, ya que corresponden al modelo base y no se detallan en esta model card.

## Capacidades

- Generación de texto autoregresiva con el modelo Gemma 4 E4B it subyacente.
- Copia y reproducción exacta de cadenas largas (números de 48 dígitos) en contextos de hasta 7.993 tokens, validado en 118 casos.
- Procesamiento de prompts largos gracias a la caché KV de 8.192 tokens.
- Inferencia en GPU mediante el delegado WebGPU sobre Metal en macOS y en GPU Adreno en Android.
- Inferencia en CPU mediante XNNPACK, con resultados idénticos a los de GPU en el conjunto `long` (25/25).
- Decodificación greedy determinista (top-k 1, top-p 1, temperatura 0) por defecto en LiteRT-LM v0.18.0 cuando ni el fichero ni la aplicación configuran un sampler.
- No incluye codificador de visión ni de audio: solo sección de texto.
- No incluye drafter MTP (decodificación especulativa desactivada).
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Validación de la implementación de `odml.rope` en LiteRT-LM: sirve como fichero de referencia para reproducir el issue #3913 y comprobar que los composites rotatorios devuelven resultados idénticos en fp16, FLOAT32 y CPU.
- Pruebas de regresión de precisión posicional: con 118 casos de copia de números de 48 dígitos en prompts de 237 a 7.993 tokens, permite detectar degradaciones en el cálculo de posiciones al actualizar el motor o los delegados GPU.
- Inferencia local en Mac con GPU: el autor midió 1.930 tokens/s de prompt y 34,3 tokens/s de decodificación (medianas sobre 118 casos, MTP desactivado) en un M4 Max con WebGPU, adecuado para prototipos en escritorio.
- Inferencia en smartphone Android de gama alta: probado en un Galaxy S26 (SM8850, Adreno 840, 11,7 GB de RAM) con LiteRT-LM v0.18.1 y la herramienta `litert_lm_advanced_main`, útil para validar despliegues móviles con prompts largos.
- Comparación de recetas de cuantización: al convivir con el fichero stock int8 de 3,66 GB, permite medir el impacto en precisión y velocidad de la variante `dynamic_wi8_afp32` de 8,2 GB.
- Investigación sobre el soft cap de logits: al carecer del cap final, sirve para estudiar cómo cambian las probabilidades de muestreo respecto al modelo original en transformers, tal como documenta litert-torch#1382.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son pruebas de copia exacta y velocidades medidas por el runner:

| Prueba | Este fichero | Fichero stock `gemma-4-E4B-it.litertlm` (rev. e6a3892a) |
|---|---|---|
| `short` (237–1.639 tok), GPU fp16 | 15/15 | no medido |
| `baseline` (1.705–2.592 tok), GPU fp16 | 42/42 | no medido |
| `long` (2.094–3.983 tok), GPU fp16 | 25/25 | 0/25 |
| `long`, GPU FLOAT32 | 25/25 | no medido |
| `long`, CPU XNNPACK | 25/25 | no medido |
| `cross4096` (3.983–4.449 tok), GPU fp16 | 30/30 | no medido |
| `xl` t6000 y t8000 (5.995–7.993 tok), GPU fp16 | 6/6 | no medido |

Velocidad registrada por el runner (medianas sobre 118 casos, MTP desactivado, Apple M4 Max, WebGPU/Metal): 1.930 tokens/s de prompt y 34,3 tokens/s de decodificación. El primer dígito incorrecto del fichero stock en `long` aparece entre las posiciones 2.097 y 4.001.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero ocupa 8,2 GB en disco; en ejecución hay que sumar activaciones y caché KV de 8.192 tokens. El autor lo ejecutó en un Galaxy S26 con 11,7 GB de RAM y en un Apple M4 Max.
- GPU recomendadas: Apple M4 Max (Metal 3, delegado WebGPU) y Adreno 840 (Galaxy S26) son las plataformas verificadas. No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras GPU de escritorio; el motor LiteRT-LM está orientado a WebGPU y Android.
- Opciones de despliegue: LiteRT-LM v0.18.0 (paquete Swift para macOS) y v0.18.1 (herramienta Android `litert_lm_advanced_main`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.litertlm` es específico de LiteRT-LM.
- Latencia y throughput: 1.930 tokens/s de prompt y 34,3 tokens/s de decodificación en M4 Max con WebGPU (medianas, MTP desactivado). No se publican cifras para Android.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Precisión en copia larga |
|---|---|---|---|---|---|
| Este fichero (rope composite) | no disponible (base E4B) | 8.192 tok | `.litertlm` int8 | Apache 2.0 | 118/118 casos |
| Stock `litert-community/gemma-4-E4B-it-litert-lm` | no disponible (base E4B) | no disponible | `.litertlm` | Apache 2.0 | 0/25 en `long` |
| `mlboydaisuke/gemma-4-E2B-it-litert-lm-rope-composite` | no disponible (base E2B) | 32.768 tok | `.litertlm` | Apache 2.0 | no disponible en esta ficha |
| `google/gemma-4-E4B-it` (transformers) | no disponible | no disponible | safetensors | licencia Gemma 4 | no medido en este formato |

La comparación directa más relevante es con el fichero stock de litert-community: mismo modelo base, misma licencia, pero distinto tamaño (8,2 GB frente a 3,66 GB), distinta implementación de RoPE y distinto comportamiento en contextos largos. El fichero E2B del mismo autor comparte tokenizador y plantilla de chat, y usa una caché de 32.768 tokens.

## Limitaciones y advertencias

- Es un fichero de prueba para el issue LiteRT-LM #3913, no un reemplazo del fichero stock de litert-community.
- No incluye codificador de visión ni de audio: solo procesa texto.
- No incluye drafter MTP, por lo que no hay decodificación especulativa.
- La caché KV está fijada en 8.192 tokens: prompt y respuesta deben caber en ese límite.
- Los logits se devuelven sin el soft cap final de Gemma 4 (`30 * tanh(x / 30)`); con top-k 1 el resultado greedy coincide, pero con top-k superior a 1 el muestreo se hace sobre logits sin cap y el efecto sobre el texto no se ha medido.
- El fichero pesa 8,2 GB frente a 3,66 GB del stock, lo que complica el despliegue en dispositivos con poca memoria.
- No se han publicado datos de sesgos, alucinación ni rendimiento multilingüe específicos de esta exportación.
- La licencia Apache 2.0 se acompaña del enlace a la licencia de Gemma 4 de Google; conviene revisar las condiciones de uso comercial del modelo base.
- Solo se ha validado en Apple M4 Max con WebGPU y en un Galaxy S26 con Adreno 840; no hay garantías en otras GPU.
- La plantilla de chat se ha modificado para usar `['…']` en lugar de `.get('…')`, lo que puede afectar a herramientas que dependan del formato original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/gemma-4-E4B-it-litert-lm-rope-composite
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Fichero stock de litert-community: https://huggingface.co/litert-community/gemma-4-E4B-it-litert-lm
- Repositorio E2B del mismo autor: https://huggingface.co/mlboydaisuke/gemma-4-E2B-it-litert-lm-rope-composite
- Issue LiteRT-LM #3913: https://github.com/google-ai-edge/LiteRT-LM/issues/3913
- Commit de litert-torch usado en la exportación: https://github.com/google-ai-edge/litert-torch/commit/0a81bf6f3243a6f7c846d05d62afeff4008f2542
- Commit que añade el soft cap: https://github.com/google-ai-edge/litert-torch/commit/d1d1b4084f35
- Issue litert-torch #1382: https://github.com/google-ai-edge/litert-torch/issues/1382
- Runner de pruebas: https://github.com/PowerBeef/agello-litert-lm
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
