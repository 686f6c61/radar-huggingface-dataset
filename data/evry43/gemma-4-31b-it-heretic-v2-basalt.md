# evry43/Gemma-4-31B-it-Heretic-v2-Basalt

## Resumen

Gemma-4-31B-it-Heretic-v2-Basalt es un paquete de pesos precompilado en formato `.basalt` del modelo `llmfan46/gemma-4-31B-it-uncensored-heretic-v2`, un fine-tune sin censura (uncensored) del Gemma 4 31B de Google. Lo publica el usuario evry43 y su función principal no es la investigación de un modelo nuevo, sino el empaquetado optimizado para inferencia de alto rendimiento en GPUs NVIDIA Blackwell (sm_120, por ejemplo RTX 5090) y Hopper/Ada, con cuantización FP8 y NVFP4 y decodificación especulativa integrada.

El modelo base es multimodal (image-text-to-text) con 31B parámetros, visión y una plantilla de chat oficial de julio de 2026 que soporta tool calling y etiquetas think. Este paquete concreto incluye tres componentes empaquetados en un único contenedor autocontenido: los pesos del modelo en dos variantes de precisión, el encoder de visión en BF16 sin pérdida y el drafter de decodificación especulativa oficial de Google en FP8. Todo ello verificado con SHA-256 en las 8 secciones internas del contenedor.

Su relevancia es práctica: permite desplegar un modelo de 31B con visión y decodificación especulativa en una sola GPU consumer de 32 GB (RTX 5090) con la variante NVFP4-F8, o en GPUs de 48-96 GB con la variante Full-FP8, usando el motor Basalt v0.7.1+ con API compatible con OpenAI. Al ser un fine-tune "heretic", el modelo base está alineado para reducir rechazos y moderación, lo que cambia el perfil de uso respecto al Gemma 4 oficial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Gemma 4; no se detalla la arquitectura interna en la información disponible |
| Parámetros totales | 31B (según nombre del modelo base); no se especifica el desglose exacto |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Full-FP8 (F8_E4M3 en MLP y atención) y NVFP4-F8 (NVFP4 en 180 tensores MLP, F8_E4M3 en atención y drafter); visión en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor `.basalt` (single-file autocontenido); checksums SHA-256 sidecar |

## Arquitectura y entrenamiento

El modelo base es un fine-tune "uncensored/heretic" del Gemma 4 31B instruction-tuned de Google, realizado por llmfan46. La información disponible no detalla el proceso de entrenamiento del fine-tune (número de tokens, composición del dataset, uso de RLHF o DPO). El pipeline declarado es image-text-to-text, lo que confirma que conserva la torre de visión del Gemma 4 original.

La innovación técnica de este paquete reside en el empaquetado y la cuantización, no en el modelo en sí. El contenedor `.basalt` integra el encoder de visión de 27 capas en BF16/F32 (1.118 GiB, sin pérdida), el drafter de decodificación especulativa oficial `google/gemma-4-31B-it-assistant` en FP8 (71 tensores `assistant.*`) y la plantilla de chat canónica de julio de 2026 (18.683 bytes). La variante NVFP4-F8 se cuantizó con redondeo FP4 CUDA bit-exacto (PR #1393 de Basalt, compilado con `-O3 -fmad=false -arch=sm_120`, 4/4 tests de identidad bit a bit frente a la referencia NumPy). El KLD esperado es de ~0.004 para Full-FP8 y ~0.0319 para NVFP4-F8.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes (image-text-to-text) gracias al encoder de visión de 27 capas integrado.
- Tool calling y function calling, soportados por la plantilla de chat canónica de julio de 2026 y por la API compatible con OpenAI de Basalt.
- Etiquetas think para razonamiento explícito, según la plantilla oficial de Gemma 4.
- Decodificación especulativa automática mediante el drafter integrado, sin ficheros externos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Perfil "uncensored": el fine-tune heretic reduce los rechazos y la moderación respecto al Gemma 4 oficial.

## Casos de uso

- Despliegue en GPU consumer de 32 GB: la variante NVFP4-F8 (24.334 GiB) cabe en una RTX 5090 con margen amplio para caché KV, lo que permite servir un modelo de 31B con visión en una sola tarjeta de gama alta.
- Servicio de chat con API compatible con OpenAI: Basalt expone `/v1/chat/completions` con streaming, tool calling e imágenes (`image_url`), lo que permite sustituir un endpoint OpenAI por uno local sin cambiar el código cliente.
- Asistentes con tool calling en producción: la plantilla de chat canónica y el soporte de function calling permiten integrar el modelo en agentes que invocan herramientas externas (APIs, bases de datos, ejecución de código).
- Análisis de imágenes y documentos escaneados: el encoder de visión sin pérdida (BF16) permite describir, extraer y razonar sobre imágenes en flujos de digitalización o atención al cliente con adjuntos.
- Generación de contenido sin moderación restrictiva: el perfil uncensored lo hace adecuado para investigación creativa, redacción de ficción o escenarios donde el Gemma 4 oficial rechaza peticiones legítimas.
- Inferencia de alto throughput en Blackwell: la variante NVFP4-F8 alcanza ~165+ tok/s en sm_120, útil para procesamiento por lotes, generación masiva de borradores o pipelines de datos sintéticos.
- Evaluación de fine-tunes y cuantizaciones: los checksums internos y externos permiten reproducir despliegues y comparar fidelidad (KLD) entre FP8 y NVFP4 en un mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de fidelidad de cuantización (KLD esperado) y de rendimiento de inferencia en Blackwell:

| Métrica | Full-FP8 | NVFP4-F8 |
|---|---|---|
| KLD esperado | ~0.004 | ~0.0319 |
| Tamaño del fichero | 32.812 GiB | 24.334 GiB |
| Throughput en Blackwell sm_120 | no disponible | ~165+ tok/s |

## Requisitos de hardware

- VRAM estimada: 32.812 GiB para Full-FP8; 24.334 GiB para NVFP4-F8 (más caché KV adicional).
- GPU recomendadas para Full-FP8: RTX PRO 6000 Blackwell, RTX 6000 Ada, H100, A100 80GB (48-96 GB de VRAM).
- GPU recomendadas para NVFP4-F8: RTX 5090 (32 GB) y GPUs Blackwell sm_120; también Hopper/Ada según la model card.
- Cabe en GPU consumer: sí, la variante NVFP4-F8 en una RTX 5090 de 32 GB con margen para caché KV.
- Opciones de despliegue: motor Basalt v0.7.1+ (`basalt serve`), con API compatible con OpenAI. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~165+ tok/s en Blackwell sm_120 con NVFP4-F8 (dato del autor); no se publica latencia ni throughput para Full-FP8.
- Descarga: se recomienda `hf` (Hugging Face CLI) con `HF_XET_HIGH_PERFORMANCE=1`; el repo ocupa 61.4 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma-4-31B-it-Heretic-v2-Basalt (este) | 31B | no disponible | Sí | FP8, NVFP4-F8 | Apache-2.0 | HF (formato .basalt) |
| llmfan46/gemma-4-31B-it-uncensored-heretic-v2 | 31B | no disponible | Sí | BF16 | no disponible | HF (safetensors) |
| google/gemma-4-31B-it | 31B | no disponible | Sí | BF16 y otras | Gemma (no Apache-2.0) | HF |
| google/gemma-4-31B-it-assistant | drafter | no disponible | no disponible | FP8 en este paquete | no disponible | HF |

La diferencia clave frente al fine-tune original es el formato: este paquete ofrece cuantización FP8/NVFP4 y drafter integrado para Basalt, mientras que el original se distribuye en BF16 safetensors. Frente al Gemma 4 oficial, cambia el perfil de alineación (uncensored) y la licencia (Apache-2.0 heredada del fine-tune, según la model card).

## Limitaciones y advertencias

- El fine-tune "heretic/uncensored" reduce la moderación y los rechazos; puede generar contenido sensible, ofensivo o inseguro y no es adecuado para aplicaciones con requisitos de seguridad estrictos sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad en la información disponible.
- La licencia declarada es Apache-2.0, pero el modelo deriva de Gemma 4 de Google; conviene verificar la compatibilidad de la licencia del modelo base antes de uso comercial.
- Dependencia del motor Basalt v0.7.1+ y del formato `.basalt`: no hay soporte indicado para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- La variante NVFP4-F8 tiene mayor degradación de fidelidad (KLD ~0.0319 frente a ~0.004 de Full-FP8); para tareas sensibles a la precisión conviene usar Full-FP8.
- No se especifican la longitud de contexto ni los idiomas soportados, lo que impide garantizar comportamiento multilingüe o conversaciones de contexto largo.
- El rendimiento de ~165+ tok/s está medido en Blackwell sm_120; en Hopper/Ada no se publican cifras.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y sin validación comunitaria.
- El modelo se creó y actualizó en diciembre de 2026 según los metadatos; verificar que los checksums SHA-256 coinciden tras la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/evry43/Gemma-4-31B-it-Heretic-v2-Basalt
- Modelo base (fine-tune uncensored): https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v2
- Gemma 4 31B oficial: https://huggingface.co/google/gemma-4-31B-it
- Drafter oficial: https://huggingface.co/google/gemma-4-31B-it-assistant
- Plantilla de chat canónica: https://huggingface.co/google/gemma-4-31B-it/blob/main/chat_template.jinja
- Motor Basalt: https://github.com/jesdga95/basalt
- Basalt PR #1393 (cuantizador FP4 CUDA): https://github.com/jesdga95/basalt/pull/1393
- Releases de Basalt: https://github.com/jesdga95/basalt/releases
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
