# Myric/NemoChonk-Nano-95B-A7B-Preview-APEX-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview APEX GGUF es una cuantización del modelo Mistral 5 Nano (Mistral × NVIDIA Nemotron Coalition), desarrollada por el usuario Myric y distribuida en formato GGUF para su uso con llama.cpp. Se trata de un modelo de arquitectura MoE (mixture-of-experts) con 95 mil millones de parámetros totales y aproximadamente 7 mil millones activos por token, lo que permite una inferencia más eficiente que un modelo denso equivalente.

Esta ficha cubre la versión cuantizada APEX a 4.9 bits por peso (bpw), que reduce el checkpoint bf16 de 59,9 GB a 49 GB manteniendo una calidad prácticamente idéntica (perplejidad en wikitext-2 de 6,8800 frente a 6,8535 del bf16, diferencia dentro del ruido estadístico). La cuantización preserva los bancos de expertos en su formato nativo MXFP4 entrenado, sin pasar por un intermedio con pérdida.

El modelo resulta relevante para desarrolladores que necesitan desplegar un LLM de gran escala en hardware con VRAM limitada, ya que la versión GGUF permite ejecutarlo con llama.cpp, y el autor ha publicado mediciones de calidad en tareas de codificación agéntica (42/42 tareas superadas). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts), arquitectura `nemochonk` en llama.cpp |
| Parámetros totales | 95B (según nombre del modelo; no verificado) |
| Parámetros activos | ~7B (según nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF APEX 4.9 bpw (con bancos de expertos en MXFP4 nativo) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (archivo principal de 49 GB), más imatrix y recipe |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano, desarrollado por Mistral AI en colaboración con NVIDIA (Nemotron Coalition). La arquitectura es MoE con 512 expertos enrutados distribuidos en 44 capas enrutadas (~51,5 B parámetros en el banco de expertos), además de expertos compartidos (shortcut MoE). El banco de expertos fue entrenado nativamente en MXFP4 (Mistral entrenó con Muon/AdamW en MXFP8→MXFP4), por lo que no existe una versión bf16 de los pesos de expertos.

La cuantización APEX realizada por Myric utiliza una asignación estructural de tipos por tensor: atención en Q6_K, expertos compartidos en Q8_0, sesgos de router y normas en F32, embeddings/salida en Q6_K, cabeza MTP en Q4_K. Se calcularon dos matrices de importancia (imatrix): una con corpus ponderado hacia código (`laguna_calib_codeweighted`, 857.088 tokens) usada para la cuantización publicada, y otra con corpus de prosa general (`calibration_datav3`). La conversión se realizó con llama.cpp en el commit `28c8a81`, que incorpora la arquitectura `nemochonk` fusionada, leyendo directamente el `params.json` de Mistral con `--mistral-format`.

No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en modo texto-entrada/texto-salida (la versión GGUF publicada no incluye el proyector multimodal; los pesos de visión no se cuantizaron).
- Razonamiento con niveles de esfuerzo configurables mediante la plantilla de chat: `low`, `high` y `max` (por defecto `high`).
- Codificación agéntica: el autor reporta 42/42 tareas superadas en una suite de 42 tareas (25 generales, 5 de reparación difícil, 9 frontier, 3 multiarchivo) evaluadas con ejecuciones de pytest.
- Modo de razonamiento extendido (etiquetas think) gestionado por la plantilla de chat.
- Capacidad MoE con 512 expertos enrutados y expertos compartidos, orientada a eficiencia computacional.
- No se ha confirmado soporte de tool calling o function calling en la información disponible.
- Capacidades multilingües: no disponibles.
- Decodificación especulativa MTP: el drafter no está incluido en el repositorio, pero el usuario puede construirlo a partir de la arquitectura fusionada.

## Casos de uso

- Despliegue local de un LLM de 95B en hardware con VRAM limitada: la cuantización APEX 4.9 bpw reduce el checkpoint a 49 GB, permitiendo ejecutar el modelo en GPUs de 48-80 GB con llama.cpp y `-ngl 99`, algo inviable con el bf16 de 59,9 GB en GPUs de 48 GB.
- Asistencia de codificación agéntica en pipelines de desarrollo: el modelo ha demostrado capacidad para resolver tareas de reparación de código y tareas multiarchivo (42/42 en la suite del autor), por lo que puede integrarse en flujos de generación y corrección automática de código con validación mediante pytest.
- Servidor de inferencia con llama-server: el comando `llama-server -m ... -ngl 99 --jinja` permite exponer el modelo como API compatible con plantillas de chat, incluyendo control del nivel de esfuerzo de razonamiento.
- Razonamiento de alto esfuerzo en tareas complejas: el modo `max` de esfuerzo de razonamiento permite configurar el modelo para problemas que requieren cadenas de pensamiento largas, a costa de mayor latencia y consumo de tokens.
- Investigación y evaluación de cuantizaciones MoE: el repositorio incluye dos matrices de importancia (código y prosa) y un recipe de asignación por tensor, lo que permite reproducir y comparar el impacto de distintas cuantizaciones sobre la perplejidad.
- Prototipado de aplicaciones con presupuesto de memoria ajustado: al ser un MoE con ~7B parámetros activos, el coste computacional por token es menor que el de un modelo denso de 95B, lo que reduce la latencia en entornos con ancho de banda de memoria limitado (el autor reporta 39,4 tok/s en tg128 con 8 hilos).

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Suite agéntica de codificación (42 tareas, pytest) | 42/42 superadas, 0 anuladas, 100,0% de puntuación media; 88.917 tokens de salida; 56 min en NVIDIA GB10 |
| Perplejidad wikitext-2 (chunks exactos, 577@512) — bf16 pass-through | 6,8535 ± 0,0445 |
| Perplejidad wikitext-2 — APEX 4.9 bpw estructural | 6,8800 ± 0,0448 (+0,0265, ~0,4σ, dentro del ruido) |
| llama-bench (8 hilos) pp512 | 1.008 ± 12 |
| llama-bench (8 hilos) tg128 | 39,4 ± 0,02 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 49 GB, por lo que se requiere al menos ~50 GB de VRAM para cargar todos los pesos en GPU (`-ngl 99`). Con descarga parcial de capas a CPU se puede reducir el requisito, a costa de latencia.
- GPU recomendadas: NVIDIA GB10 (usada por el autor para la suite de evaluación), GPUs con 48-80 GB de VRAM (A100 80GB, H100, RTX A6000 48GB). En GPUs consumer de 24 GB (RTX 4090) no cabe el modelo completo en VRAM; sería necesario usar offloading a RAM del sistema.
- Cabe en consumer GPU: no en su totalidad; solo con descarga parcial de capas a CPU y RAM suficiente (al menos ~50 GB de RAM del sistema).
- Opciones de despliegue: llama.cpp (commit `28c8a81` o posterior, arquitectura `nemochonk`), llama-server con `--jinja`, llama-quantize con `--tensor-type-file` para reproducir la cuantización. No se mencionan vLLM, Ollama ni TGI para esta versión GGUF.
- Latencia y throughput estimados: 39,4 tok/s en generación (tg128) y 1.008 tok/s en prefill (pp512) con 8 hilos en el entorno de prueba del autor (NVIDIA GB10). La suite de 42 tareas requirió 56 minutos de tiempo de pared y 88.917 tokens de salida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview APEX GGUF (este) | 95B totales / ~7B activos | no disponible | mistral-5-ecosystem-open-weight-license | GGUF 4.9 bpw | Hugging Face, 0 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / ~7B activos | no disponible | mistral-5-ecosystem-open-weight-license | safetensors (bf16 pass-through, 59,9 GB) | Hugging Face (modelo base) |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La versión GGUF publicada es solo texto-entrada/texto-salida: los pesos de visión no se cuantizaron y el proyector multimodal no está incluido.
- El drafter MTP para decodificación especulativa no está incluido; el usuario debe construirlo a partir de la arquitectura fusionada.
- Requiere llama.cpp en el commit `28c8a81` o posterior para soportar la arquitectura `nemochonk`; versiones anteriores no cargarán el modelo.
- La conversión requiere `mistral-common` en el entorno de conversión y el formato `params.json` de Mistral (no usa `config.json`).
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" con términos específicos; es necesario revisar el enlace de licencia antes de uso comercial.
- Los bancos de expertos están en MXFP4 nativo: no existe una versión bf16 de los expertos, por lo que la cuantización se realiza desde un formato ya cuantizado nativamente, lo que limita la comparación con cuantizaciones desde bf16 puro.
- No hay datos sobre sesgos, idiomas soportados ni longitud de contexto en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; no hay evidencia de validación comunitaria extensa.
- El alcance del recuento de parámetros no está verificado; el tamaño de 95B/A7B proviene del nombre del modelo y no debe inferirse de los pesos del archivo.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Myric/NemoChonk-Nano-95B-A7B-Preview-APEX-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Commit de llama.cpp con arquitectura `nemochonk`: https://github.com/ggml-org/llama.cpp/commit/28c8a81
