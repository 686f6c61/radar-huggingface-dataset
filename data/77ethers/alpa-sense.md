# 77ethers/alpa-sense

## Resumen

Alpa-Sense (अल्पार्थ) es un sistema de análisis morfológico y traducción para sánscrito, hindi e inglés desarrollado por el autor independiente 77ethers. Su versión 0.6 se distribuye como dos modelos especializados en formato WebAssembly (WASM) que se ejecutan íntegramente en el navegador sin dependencias externas: una primera etapa de análisis paniniano (segmentación de *sandhi*, lematización y etiquetado gramatical) y una segunda etapa de traducción que genera hindi e inglés a partir del análisis canónico producido por la primera.

La arquitectura es asimétrica y poco convencional. La etapa 1 es un encoder fonémico "looped" (3×4) de inspiración paniniana con ventana RoPE de 384 fonemas, acoplado a un decoder Flan-T5-small de 8 capas mediante un puente lineal aprendido. La etapa 2 parte de `google/gemma-3-270m-it`, podado a un vocabulario de 24.576 tokens y reducido a 18 capas con atención multi-query 4:1 y RoPE dual. El conjunto total pesa 124,73 MiB en cuantización INT8/Q5_0, lo que permite inferencia local en CPU.

El modelo resulta relevante por su enfoque de "sentido primero" (*sense-first*) aplicado a una lengua clásica con morfología extremadamente compleja, y por demostrar que un pipeline de dos etapas pequeñas y cuantizadas puede superar a modelos notablemente mayores en tareas de *sandhi* y traducción de versos. La licencia es dual: Apache-2.0 para la etapa 1 y el código, y Gemma Terms of Use para la etapa 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: (1) encoder fonémico paniniano looped 3×4 + decoder Flan-T5-small; (2) Gemma-3-270m-it podado (18 capas, MQA 4:1, RoPE dual, sliding_window=512) |
| Parametros totales | 157,6 M (41,5 M etapa 1 + 116,1 M etapa 2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana RoPE de 384 fonemas (encoder etapa 1); sliding_window=512 (etapa 2) |
| Tipos de cuantizacion | INT8 (ALPAQ8V1) etapa 1; Q5_0 cuerpo + Q8_0 embeddings atados (ALPAG3V1) etapa 2 |
| Idiomas soportados | Sánscrito (sa), hindi (hi), inglés (en) |
| Licencia | Dual: Apache-2.0 (etapa 1, código y releases previos) + Gemma Terms of Use (etapa 2) |
| Formato de pesos | WASM (C99 SIMD128 + Atomics); ONNX INT8 en releases v0.1–v0.5 |

## Arquitectura y entrenamiento

La etapa 1 (Alpa-Transfer-Small, 41,5 M) emplea un encoder fonémico de 512 dimensiones organizado en un bucle 3×4 sobre una ventana de 384 fonemas con RoPE, conectado mediante un puente lineal aprendido (`enc_to_dec`) a un decoder Flan-T5-small de 8 capas. Se entrenó con orden "sense-first" (etiquetas de sandhi, sentido de frase y palabra) sobre el dataset `dataset-v6-stage1` de 256.469 filas sin fugas, con 188.465 sustituciones de glosas contextuales uno a uno y 1.366 ejercicios de sandhi externo canónico. Incluye drills de *kāraka*, enclíticos, causativos, pasivos, gerundivos, absolutos locativos y privativos *nañ*.

La etapa 2 (116,1 M) es un ajuste fino de `google/gemma-3-270m-it` con vocabulario podado a 24.576 tokens, 18 capas, atención multi-query con ratio 4:1, RoPE dual y ventana deslizante de 512. Lee el análisis paniniano canónico de la etapa 1 y genera traducciones de verso completo en hindi e inglés. La cuantización se realizó con un pipeline propio en C99 compilado a WASM (37 KB + 26 KB de módulos), con paridad verificada: la versión Q5_0/Q8_0 obtiene 54,38 frente a 54,50 chrF en inglés respecto a bf16 (99,8% de paridad) y diferencia máxima de logits de 0,00e+0 entre ejecución multihilo y monohilo. En la versión 0.5 se verificó paridad bit a bit PyTorch ↔ ONNX con diferencia máxima de logits de 2,98e-06.

## Capacidades

- Segmentación de *sandhi* a nivel de fonema con etiquetado de lemas y tags de *dhātu*, *vibhakti* y *lakāra*.
- Análisis morfológico paniniano con validación mediante *round-trip* contra Vidyut.
- Traducción directa de verso completo a hindi e inglés a partir del análisis canónico.
- Glosas contextuales de tarjetas de palabra (188.465 filas actualizadas).
- Manejo de *kāraka*, enclíticos, causativos, pasivos, gerundivos, absolutos locativos y privativos.
- Ejecución offline en navegador mediante WebAssembly SIMD128 con soporte de multihilo (Atomics).
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Lectura asistida de textos sánscritos en el navegador: la aplicación de alpa.blog/sense/ ejecuta ambos modelos localmente sin conexión, permitiendo consultar versos con segmentación de sandhi y traducción bilingüe en tiempo real.
- Investigación filológica: el analizador produce etiquetas de *dhātu*, *vibhakti* y *lakāra* verificables contra Vidyut, útiles para anotar corpus y contrastar interpretaciones gramaticales.
- Enseñanza de sánscrito: la separación de sandhi y las glosas contextuales permiten construir materiales didácticos que muestran la descomposición morfológica de cada verso.
- Digitalización de manuscritos: integrado en pipelines de OCR posteriores, el modelo puede normalizar y analizar versos extraídos de ediciones digitales.
- Aplicaciones educativas offline: al pesar 124,73 MiB y ejecutarse en WASM, puede embeberse en aplicaciones web o de escritorio sin servidor ni GPU.
- Traducción asistida hindi-inglés de literatura clásica: la etapa 2 genera ambas salidas de forma simultánea, útil para ediciones bilingües.
- Análisis de sandhi externo: los drills y la precisión del 88,20% en sandhi exacto lo hacen adecuado para herramientas de segmentación de compuestos largos.

## Benchmarks y rendimiento

| Benchmark | v0.6 | v0.5 | Referencia |
|---|---:|---:|---|
| Alpa-Unseen-40 precisión inglés (jueces ciegos) | 3,125 / 5 | 2,788 / 5 | 2 jueces: Claude Sonnet 5.5 + Gemini 3.8 Flash |
| Alpa-Unseen-40 hindi directo | 3,125 / 5 | no disponible | nuevo en v0.6 |
| Fluidez inglés | 3,362 / 5 | 3,250 / 5 | — |
| Polaridad | 87,5% | 80,0% | — |
| Precisión kāraka | 55,0% | 46,2% | — |
| test.jsonl sandhi exacto (2.500) | 88,20% | 87,92% | v0.5 con 134,2 M |
| test.jsonl sandhi F1 | 94,48% | no disponible | — |
| test.jsonl precisión lema | 88,28% | 88,04% | — |
| test.jsonl precisión tipo | 89,71% | no disponible | — |
| Pruebas Vidyut round-trip (1.327/1.405) | 94,45% | no disponible | — |
| test_yaugika.jsonl Vidyut (1.861/2.138) | 87,04% | 85,92% | +1,12% vs v5-small |
| Alpa-173 LINE chrF | 0,4855 | no disponible | 100% válido |
| Alpa-173 JOINT | 0,4713 | no disponible | 0,4770 multi-line |
| Ablación sin parser etapa 1 (ENacc) | −0,888 | — | mismo peso etapa 2 |
| chrF inglés etapa 2 Q5_0 vs bf16 | 54,38 vs 54,50 | — | 99,8% paridad |

## Requisitos de hardware

- Inferencia en CPU: el pipeline completo (124,73 MiB) se ejecuta en el navegador vía WASM SIMD128 sin GPU, con latencia de aproximadamente 1,14 s por śloka en la versión 0.5.
- VRAM: no requiere GPU; en caso de ejecutarse sobre acelerador, el peso cuantizado ocupa menos de 200 MiB.
- GPU recomendadas: no aplica; cualquier GPU con soporte de WebGPU podría acelerar la ejecución, aunque no se documenta soporte explícito.
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles, dado el tamaño reducido.
- Opciones de despliegue: WASM en navegador (principal), ONNX Runtime para los releases v0.1–v0.5; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: no disponible; solo se reporta latencia por śloka en CPU para v0.5.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Alpa-Sense v0.6 | 157,6 M (41,5 + 116,1) | 384 fonemas / 512 | Análisis paniniano + traducción bilingüe | Apache-2.0 + Gemma TOU | WASM, ONNX |
| Alpa-Sense v0.5 | 175,7 M (41,5 + 134,2) | 384 fonemas | Traducción inglés con Flan-T5-base | Apache-2.0 | ONNX INT8 |
| google/gemma-3-270m-it | 270 M | no disponible | Modelo generalista ajustado | Gemma TOU | Hugging Face |
| Flan-T5-small / base | 41,5 M / 134,2 M | 512 | Traducción generalista | Apache-2.0 | Hugging Face |

La comparativa directa con modelos especializados en sánscrito no está disponible en la información proporcionada; el autor menciona un *shootout* de 14 modelos open-weight de sánscrito usado para seleccionar al profesor DeepSeek-V4-Pro, pero no se detallan sus resultados individuales.

## Limitaciones y advertencias

- El ámbito lingüístico se limita a sánscrito, hindi e inglés; no se documenta soporte para otras lenguas.
- La licencia es dual y la etapa 2 está sujeta a los Gemma Terms of Use, lo que impone restricciones adicionales para uso comercial sobre esa parte del pipeline.
- La precisión en traducción es moderada: 3,125 sobre 5 en inglés y en hindi según jueces ciegos, con precisión kāraka del 55,0%.
- El rendimiento en textos védicos o upaniṣádicos es inferior al de otras categorías (3,08 sobre 5 en inglés), lo que sugiere mayor dificultad en registros arcaicos.
- El contexto es corto (ventana de 384 fonemas en la etapa 1 y 512 en la etapa 2), adecuado para versos pero no para pasajes extensos.
- Riesgo de alucinación en glosas y traducciones no verificadas contra Vidyut; el propio autor reporta tasas de validación del 87–94% en pruebas de round-trip.
- No dispone de tool calling ni capacidades de agente, lo que limita su integración en pipelines automatizados complejos.
- El formato WASM propietario (ALPAQ8V1, ALPAG3V1) no es estándar y requiere los módulos C99 del autor para su ejecución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/77ethers/alpa-sense
- Aplicación web offline: https://alpa.blog/sense/
- Modelo base de la etapa 2: https://huggingface.co/google/gemma-3-270m-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
