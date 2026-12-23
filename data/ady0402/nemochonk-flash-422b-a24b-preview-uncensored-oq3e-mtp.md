# ady0402/NemoChonk-Flash-422B-A24B-Preview-Uncensored-oQ3e-mtp

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-oQ3e-mtp es una cuantización mixta de precisión, nativa de oMLX, del modelo Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored, que a su vez es una versión "abliterated" (sin mecanismos de rechazo) de mistralai/NemoChonk-Flash-422B-A24B-Preview (Mistral 5 Flash Preview). El modelo original es un transformer de mezcla de expertos (MoE) con 422,1B parámetros totales y 24,1B activos, con capacidad multimodal de entrada de texto e imagen.

La ficha corresponde a un checkpoint cuantizado de aproximadamente 190,8 GiB en disco, con una media efectiva de unos 3,76 bits por peso, que conserva el modelo de lenguaje, el codificador de visión y la cabeza de predicción multi-token (MTP) para decodificación especulativa. Está pensado para ejecutarse en Apple Silicon con oMLX ≥ 0.8.7 y aproximadamente 256 GB de memoria unificada.

Su relevancia radica en que permite desplegar un modelo MoE de escala 422B en hardware de escritorio de gama alta (Mac Studio con M5 Ultra), manteniendo capacidades multimodales y decodificación especulativa, aunque con las advertencias propias de un modelo sin entrenamiento de seguridad añadido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mistral_large5) con codificador de visión y cabeza MTP |
| Parametros totales | 422,1B (modelo base); 435,47B pesos lógicos en el checkpoint cuantizado |
| Parametros activos | 24,1B |
| Longitud de contexto | No disponible de forma explícita; se menciona una prueba con prompt de 128K tokens |
| Tipos de cuantizacion | oQ3e (mixta): affine 3-bit grupo 64 (93,20%), affine 8-bit grupo 64 (3,77%), MXFP4 grupo 32 (2,59%), BF16 sin cuantizar (0,44%); media efectiva 3,76 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (otra) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 422,1B parámetros totales y 24,1B activos, que acepta texto e imágenes como entrada. Incluye un codificador de visión de 1,70B parámetros lógicos y una cabeza de predicción multi-token (MTP) de 11,54B parámetros lógicos, que permite decodificación especulativa en oMLX.

Esta versión concreta es una cuantización realizada con oMLX 0.8.7 sobre un Mac Studio (M5 Ultra, 256 GB de memoria unificada). El esquema oQ3e combina una asignación de bits por capa basada en medición de sensibilidad con calibración mediante matriz de importancia (imatrix) sobre 128 muestras de código y multilingües (`oqe_code_multilingual`, 512 tokens cada una), sin rotación de Hadamard. Las capas sensibles (proyecciones de atención como `o_proj`, `wqkv_gate`, `wq_b`, `qkv_proj`, MLPs densos, expertos compartidos, proyecciones latentes de expertos enrutados, `embed_tokens` y `lm_head`) se mantienen en 8 bits, mientras que todos los expertos enrutados del modelo de lenguaje permanecen en 3 bits. La imatrix cubrió 36.342 de 36.864 expertos enrutados (98,6%).

El modelo original fue sometido a "abliteration" para eliminar el comportamiento de rechazo; esta cuantización no añade ningún entrenamiento de seguridad. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, con modo de esfuerzo de razonamiento configurable (se menciona "reasoning effort high").
- Capacidad multimodal de entrada: texto e imagen (pipeline image-text-to-text).
- Generación de código y tareas de ingeniería inversa (se evalúa con un conjunto privado de 16 tareas de ingeniería inversa).
- Razonamiento de contexto largo: se reporta una tarea de aproximadamente 106K tokens resuelta correctamente y un prompt de 128K tokens ejecutado sin problemas de memoria.
- Decodificación especulativa mediante la cabeza MTP conservada.
- Capacidades multilingües: la calibración imatrix incluyó muestras multilingües, pero no se detallan los idiomas soportados.
- Comportamiento sin rechazo (uncensored/abliterated): no aplica mecanismos de negativa ante solicitudes.
- No se menciona soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Inferencia local en Apple Silicon de gama alta: el checkpoint está diseñado para ejecutarse en Mac Studio con M5 Ultra y 256 GB de memoria unificada mediante oMLX ≥ 0.8.7, permitiendo servir un modelo de 422B parámetros en hardware de escritorio.
- Análisis de imágenes con descripción textual: al conservar el codificador de visión, el modelo puede procesar entradas image-text-to-text para tareas de descripción, extracción de información o razonamiento visual.
- Tareas de ingeniería inversa y análisis de código: el conjunto de evaluación privado incluye tareas de trazado de rutas de llamada y análisis de funciones, donde el modelo obtuvo 111/114 respuestas correctas.
- Razonamiento de contexto largo: con prompts de hasta 128K tokens y tareas de ~106K tokens evaluadas correctamente, es adecuado para análisis de documentos extensos o repositorios de código completos.
- Generación de código con calibración específica: la imatrix se calibró sobre muestras de código, lo que orienta la asignación de bits hacia capas relevantes para tareas de programación.
- Investigación sobre modelos sin censura: para estudios que requieren respuestas sin mecanismos de rechazo, aunque con las advertencias de seguridad correspondientes.
- Despliegue mediante API compatible con OpenAI: oMLX expone un servidor en el puerto 8000 con endpoint `/v1/chat/completions`, facilitando la integración en aplicaciones existentes.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| Conjunto privado de ingeniería inversa (16 tareas, 114 respuestas evaluadas, reasoning effort high, hasta 131.072 tokens de salida) | 111/114 (97,4%); 96,1% tras penalización de 0,5 puntos por respuesta incorrecta | Niveles de dificultad L1–L5 al 100% (tareas de contexto largo puntuadas aparte). Las 16 tareas finalizaron sin truncamiento ni bucles de repetición. Los 3 fallos provienen de una tarea de ~10K tokens. La tarea de contexto largo de ~106K tokens fue completamente correcta. Tiempo total: 67 minutos. |
| Misma prueba con configuración de 4 tareas | No disponible (el texto de la model card está truncado) | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 190,8 GiB solo para los pesos; se recomienda un límite de GPU de unos 212–220 GiB para dejar espacio a la caché KV y al sistema. Probado con límite de memoria de oMLX de 212 GiB: un prompt de 128K tokens alcanzó un pico de ~201 GB de memoria de proceso sin presión de memoria.
- Hardware recomendado: Apple Silicon Mac con ~256 GB de memoria unificada (probado en Mac Studio con M5 Ultra, 256 GB).
- No cabe en GPU consumer convencionales (RTX 4090, etc.) ni en GPUs de centro de datos estándar (A100, H100) por el tamaño del checkpoint y porque el formato MLX está orientado a Apple Silicon.
- Espacio en disco: ~205 GB libres para la descarga.
- Opciones de despliegue: oMLX ≥ 0.8.7 (servidor compatible con OpenAI en el puerto 8000 y aplicación de escritorio). oMLX 0.8.5 y anteriores no pueden cargarlo porque no soportan `model_type: mistral_large5`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explícita; se menciona un tiempo total de 67 minutos para una ejecución de 16 tareas con hasta 131.072 tokens de salida y MTP activado, con una solicitud a la vez.
- Ajuste del sistema: es necesario elevar el límite de memoria cableada de la GPU con `sudo sysctl iogpu.wired_limit_mb=221184` (unos 216 GiB) y cerrar aplicaciones que consuman mucha memoria.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-oQ3e-mtp (esta ficha) | 422,1B / 24,1B (435,47B pesos lógicos cuantizados) | No disponible (prueba con 128K tokens) | mistral-5-ecosystem-open-weight-license | Hugging Face, formato MLX, ~190,8 GiB |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,1B / 24,1B | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (modelo original con seguridad) |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored | 422,1B / 24,1B | No disponible | No disponible | Hugging Face (versión abliterated sin cuantizar) |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: los pesos originales fueron sometidos a abliteration para eliminar el comportamiento de rechazo y esta cuantización no añade entrenamiento de seguridad. Puede generar contenido inapropiado o peligroso sin filtros.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; como cualquier LLM, puede inventar información.
- Requisitos de hardware muy elevados: ~256 GB de memoria unificada y ~205 GB de disco; no es viable en equipos convencionales.
- Dependencia de oMLX ≥ 0.8.7: versiones anteriores no cargan el modelo por falta de soporte de `model_type: mistral_large5`.
- Idiomas soportados no documentados: no se especifica qué idiomas maneja correctamente.
- Licencia restrictiva: mistral-5-ecosystem-open-weight-license; es necesario revisar los términos para uso comercial.
- Contexto máximo no documentado de forma explícita: aunque se probó con 128K tokens, no se confirma el límite oficial.
- Cuantización agresiva (media 3,76 bits/peso): puede degradar la calidad respecto al modelo original en tareas sensibles a la precisión numérica.
- El texto de la model card está truncado en la sección de evaluación, por lo que faltan resultados de la configuración de 4 tareas.
- Recuento de parámetros sin verificar según la información de Hugging Face; no se debe inferir el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/ady0402/NemoChonk-Flash-422B-A24B-Preview-Uncensored-oQ3e-mtp
- Modelo base (abliterated): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- oMLX (repositorio): https://github.com/jundot/omlx
