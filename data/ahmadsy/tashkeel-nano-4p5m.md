# ahmadsy/tashkeel-nano-4p5m

## Resumen

Tashkeel Nano 4.5M es un modelo de clasificación de tokens a nivel de carácter especializado en diacritización del árabe (tashkeel), es decir, la predicción de las marcas diacríticas (fatha, damma, kasra, shadda, tanwin, sukun) para cada letra árabe de un texto. Lo desarrolla el autor ahmadsy y su propósito es resolver un problema clásico del procesamiento del árabe: la recuperación de los harakat ausentes en texto escrito, una tarea crítica para síntesis de voz, traducción automática y recuperación de información en árabe.

Con 4.488.160 parámetros (4,49 M) y un tamaño de 17,2 MB en safetensors fp32, el modelo emplea una arquitectura de encoder Transformer bidireccional a nivel de carácter con una cabeza de clasificación de 15 clases. Según la model card, obtiene un DER (CE) de 9,91 y un WER (CE) de 31,03 en el benchmark publicado SadeedDiac-25, lo que lo sitúa por delante de todos los sistemas de 7B-13B en la tabla de resultados.

Es relevante ahora por su relación calidad-tamaño: un modelo de 4,49 M compite con modelos de miles de millones de parámetros en esa tarea concreta, aunque el autor indica que ya ha sido superado por su sucesor más pequeño, `ahmadsy/tashkeel-nano-1p1m` (1,08 M, DER (CE) 3,78 / WER (CE) 12,73 en el mismo benchmark).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder Transformer bidireccional a nivel de carácter + cabeza de diacríticos de 15 clases |
| Parámetros totales | 4.488.160 (4,49 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo ofrece fp32 en safetensors y también ONNX) |
| Idiomas soportados | árabe (ar) y inglés (en) |
| Licencia | research-only (research only; licencia "other" con license_name: research-only) |
| Formato de pesos | safetensors (fp32, 17,2 MB) y ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer bidireccional que procesa el texto a nivel de carácter y aplica sobre las representaciones una cabeza de clasificación de 15 clases para predecir las marcas diacríticas de cada letra árabe. El checkpoint publicado corresponde al paso 19.500 (con el mejor `val_loss` de 0,1758) de un entrenamiento de 20.000 pasos sobre el corpus completo v3.

El código de entrenamiento, junto con el pipeline completo de datos, entrenamiento y evaluación, está disponible en el repositorio GitHub del autor (`github.com/ahmadmhmdsy/tashkeel-nano`). No se dispone de más detalles sobre la composición exacta del dataset, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO; no disponibles en la información proporcionada.

Una particularidad técnica destacable es la gestión del orden de las marcas: este paquete emite la shadda antes de la vocal (orden "shadda-first"), herencia de un renderizador anterior a la corrección de orden NFC aplicada el 2026-10-11. Este orden coincide con la convención del gold de SadeedDiac-25, de modo que las métricas no requieren normalización, pero no es Unicode canónico. El sucesor `tashkeel-nano-1p1m` incorpora el renderizador corregido y emite NFC real.

## Capacidades

- Predicción de marcas diacríticas árabes (fatha, damma, kasra, shadda, tanwin, sukun) para cada letra árabe del texto.
- Clasificación de tokens a nivel de carácter (pipeline `token-classification`).
- Formato de salida con orden shadda-first compatible con el gold de SadeedDiac-25 (no NFC).
- Disponibilidad en safetensors y ONNX para inferencia local.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo árabe (tarea) e inglés (etiqueta de idioma); no disponible para otras lenguas.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Síntesis de voz (TTS) en árabe: el modelo restaura los harakat ausentes en texto sin diacritizar para que el motor TTS pronuncie correctamente cada palabra; su tamaño de 4,49 M permite integrarlo como paso de preprocesamiento en pipelines de baja latencia.
- Traducción automática árabe-castellano u otro idioma: la diacritización previa reduce la ambigüedad léxica y gramatical de las palabras árabes antes de alimentar al traductor.
- Preprocesamiento para recuperación de información y búsqueda: normalizar texto árabe con diacríticos consistentes mejora la indexación y la coincidencia léxica en corpus jurídicos, religiosos o clásicos.
- Educación y aprendizaje del árabe: generar texto árabe completamente vocalizado para materiales didácticos de estudiantes principiantes o de corrientes clásicas.
- Digitalización de textos históricos o clásicos: recuperar la diacritización de manuscritos o ediciones de prensa antigua donde las marcas se han perdido o son inconsistentes.
- Evaluación comparativa y benchmarking de diacritización: al estar entrenado y evaluado sobre el corpus público SadeedDiac-25 con el evaluador oficial, sirve de referencia reproducible para medir modelos generativos en árabe.
- Integración en pipelines de PLN en producción: al ser un modelo ONNX y safetensors de 17,2 MB, se puede desplegar en CPU o en GPUs de gama baja para preprocesar lotes de texto árabe a bajo coste.

## Benchmarks y rendimiento

Resultados declarados por el autor en SadeedDiac-25 (split test), evaluados con el evaluador propio del benchmark (`misraj-ai/Sadeed`, `Eval_code.ipynb`) y `gt_missing_diacritic_is_error=False`. `CE` = case endings; menor es mejor.

| Sistema | Parámetros | DER (CE) | WER (CE) | DER (w/o CE) | WER (w/o CE) |
|---|---|---|---|---|---|
| Claude-3.7-Sonnet | - | 1,39 | 4,67 | 0,77 | 2,31 |
| Gemini-Flash-2.0 | - | 3,19 | 7,99 | 2,38 | 5,50 |
| tashkeel-nano-1p1m | 1,08 M | 3,78 | 12,73 | 2,25 | 7,41 |
| GPT-4 | - | 3,86 | 5,27 | 3,86 | 10,93 |
| Sadeed (Kuwain 1.5B) | ~1,5 B | 7,29 | 13,74 | 5,26 | 9,92 |
| **tashkeel-nano-4p5m (este modelo)** | **4,49 M** | **9,91** | **31,03** | **5,01** | **15,73** |
| Aya-23-8B | 8 B | 25,63 | 47,49 | 19,76 | 40,25 |
| ALLaM-7B-Instruct | 7 B | 50,36 | 70,34 | 39,41 | 67,09 |
| Yehia-7B | 7 B | 50,88 | 70,23 | 39,77 | 67,15 |
| Jais-13B | 13 B | 78,68 | 99,75 | 60,73 | 99,57 |
| Gemma-2-9B | 9 B | 78,86 | 99,79 | 60,92 | 99,59 |
| SILMA-9B-Instruct-v1.0 | 9 B | 78,66 | 99,74 | 60,71 | 99,56 |

Según el autor, este modelo ocupa el puesto 6 de 12 en DER (CE) y el 5 en DER (w/o CE), por delante de Aya-23-8B y de todos los sistemas de 7B-13B.

Métrica propia del proyecto (`der_registered`, a nivel de palabra, media de fadel_test / sadeed25 / wikinews2014):

| Modelo | Parámetros | fadel_test | sadeed25 | wikinews2014 | Media |
|---|---|---|---|---|---|
| tashkeel-nano-1p1m (centered) | 1,08 M | 5,20 | 11,71 | 17,64 | 11,51 |
| tashkeel-nano-4p5m (este modelo) | 4,49 M | 14,30 | 22,59 | 31,81 | 22,90 |

Comparación de orden de marcas ofrecida por el autor:

| Modelo | DER (CE) | WER (CE) | DER (w/o CE) | WER (w/o CE) |
|---|---|---|---|---|
| tashkeel-nano-1p1m, tal cual (NFC) | 8,78 | 31,14 | 6,19 | 22,73 |
| tashkeel-nano-1p1m, normalizado | 3,78 | 12,73 | 2,25 | 7,41 |
| tashkeel-nano-4p5m (este, orden legacy) | 9,91 | 31,03 | 5,01 | 15,73 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (los pesos ocupan 17,2 MB), por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, RTX 4090 o cualquier GPU consumer; no necesita A100 ni H100.
- Cabe en consumer GPU: sí, en todas las GPU actuales y en CPU; incluso en entornos sin GPU.
- Opciones de despliegue: inferencia con ONNX Runtime, PyTorch (safetensors) y cualquier framework compatible con `token-classification`; no se ha confirmado compatibilidad con vLLM, llama.cpp ni Ollama (arquitectura de encoder pequeño, no orientada a generación).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | DER (CE) en SadeedDiac-25 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tashkeel-nano-4p5m | 4,49 M | no disponible | 9,91 | research-only | Hugging Face, safetensors y ONNX |
| tashkeel-nano-1p1m | 1,08 M | no disponible | 3,78 | no disponible | Hugging Face |
| Sadeed (Kuwain 1.5B) | ~1,5 B | no disponible | 7,29 | no disponible | Hugging Face |
| Aya-23-8B | 8 B | no disponible | 25,63 | no disponible | Hugging Face |

El autor indica que el sucesor `tashkeel-nano-1p1m` obtiene 3,78 / 12,73 en el mismo benchmark con 4,14 veces menos parámetros, y recomienda usarlo en lugar de este modelo. El resto de comparaciones detalladas se recogen en la tabla de benchmarks anterior.

## Limitaciones y advertencias

- **Modelo superado**: la propia model card indica que esta versión está superseded por `ahmadsy/tashkeel-nano-1p1m`, que obtiene mejores métricas con menos parámetros.
- **Licencia restrictiva**: la licencia es research-only, lo que impide el uso comercial sin autorización expresa del autor.
- **Orden de marcas no canónico**: este paquete emite shadda-first (no Unicode NFC), lo que provoca discrepancias con referencias NFC en cualquier letra geminada. Debe normalizarse si el consumidor espera NFC.
- **Sesgos y composición de datos**: no disponible información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.
- **Riesgo de alucinación**: al ser un modelo de clasificación de tokens, el riesgo relevante es de predicciones incorrectas de marcas diacríticas, no de generación de texto libre; no se han publicado estudios sobre tasas de error por dominio.
- **Idioma**: la tarea está orientada exclusivamente al árabe; el soporte en inglés se declara como etiqueta de idioma pero no hay evidencia de capacidades en inglés.
- **Longitud de contexto**: no disponible; no se ha especificado la ventana máxima de caracteres o tokens.
- **Uso en producción**: antes de usarlo en datos de dominio específico (jurídico, religioso, dialectal) conviene evaluarlo con el evaluador Sadeed para verificar el rendimiento fuera del benchmark.
- **Evaluación**: las métricas declaradas están marcadas como `verified: false` en el model-index; las comparaciones se basan en el evaluador oficial del benchmark, pero la verificación no es automática.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmadsy/tashkeel-nano-4p5m
- Sucesor recomendado: https://huggingface.co/ahmadsy/tashkeel-nano-1p1m
- Dataset SadeedDiac-25: https://huggingface.co/datasets/Misraj/SadeedDiac-25
- Evaluador Sadeed: https://github.com/misraj-ai/Sadeed
- Código de entrenamiento y evaluación: https://github.com/ahmadmhmdsy/tashkeel-nano
- Licencia: archivo LICENSE dentro del repositorio del modelo (https://huggingface.co/ahmadsy/tashkeel-nano-4p5m/blob/main/LICENSE)
