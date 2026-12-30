# ggufvault/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-i1-GGUF

## Resumen
Uni-Merge-Qwen3.5-4B-DomainMix-16in1-i1-GGUF es la version cuantizada en formato GGUF (perfil IQ4_XS con iMatrix) del modelo multimodal inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1, que a su vez deriva de Qwen/Qwen3.5-4B. Lo publica el repositorio ggufvault, orientado a cuantizaciones ligeras de modelos open source para su despliegue local. El modelo original es un merge de 16 dominios construido sobre Qwen3.5-4B que combina capacidades de lenguaje, vision y OCR con un conjunto de especializaciones verticales.

El modelo tiene aproximadamente 4.326 millones de parametros (4,66B segun la model card) y arquitectura Qwen3_5ForConditionalGeneration, compatible con el pipeline image-text-to-text. Su relevancia ahora reside en que un VLM de menos de 5B en cuantizacion IQ4_XS cabe en GPU de consumo (el repositorio ocupa 2,8 GB) manteniendo, segun la model card, mejoras sustanciales frente al base en MMMU (+15,89), MMLU (+26,04) y MATH-500 (+28,60).

La publicacion de esta version i1-GGUF esta pensada para ejecutarse con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con soporte de plantilla ChatML (Qwen / Thinking-Ready) y multimodality via mmproj.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision + texto) |
| Parametros totales | 4.326.350.848 (≈4,66B segun model card) |
| Parametros activos | no disponible (no es un MoE, segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix, esta version); Q8_0, Q6_K, Q5_K_M, Q4_K_M en el repo hermano ggufvault/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-GGUF |
| Idiomas soportados | en, zh, multilingual |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp) + mmproj para proyeccion visual |

## Arquitectura y entrenamiento
La trayectoria del modelo es Qwen/Qwen3.5-4B → inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1 → esta cuantizacion GGUF. Sobre el base Qwen3.5-4B se aplica un "merge" de 16 dominios, que combina especializaciones verticales (LLM general, LLM vertical, MLLM general, MLLM vertical, entre otras) sobre la misma arquitectura multimodal. La cuantizacion IQ4_XS se realiza con llama.cpp usando una matriz de importancia (iMatrix) derivada del corpus de calibracion `vlm_multimodal` (VLM Vision / OCR / GUI Calibration Mix), compuesto por probes de OCR/GUI/graficos, Bartowski v5 y teknium/OpenHermes-2.5. Segun la model card, la cuantizacion incluye una proteccion especifica de tensores del proyector visual (vlm_mmproj_sota) para preservar la calidad visual.

No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset original ni si hubo etapas de RLHF o DPO.

## Capacidades
- Generacion de texto conversacional multidialogo y multimodal.
- Generacion de codigo y resolución de problemas matematicos (visibles en benchmarks como MATH-500 y LiveCodeBench).
- Comprension de imagenes: descripcion, VQA, analisis de graficos y OCR de layouts complejos.
- Coordinacion espacial y grounding de coordenadas en imagenes (evaluado en EmbSpatial y ZoomBench).
- Razonamiento multilingue (ingles y chino, con capacidades multilingues adicionales).
- Soporte de tool calling / function calling mediante el formato `<tool_call>` en el template ChatML.
- Modo "thinking" compatible (tag de razonamiento segun el chat template Qwen / Thinking-Ready).

## Casos de uso
- Atencion al cliente con imagenes: el modelo acepta entradas image-text-to-text, pudiendo recibir capturas de pantalla o fotos de facturas y responder en un unico turno conversacional usando ChatML.
- Extraccion de datos de documentos con OCR: el perfil de calibracion incluye OCR y analisis de layouts, por lo que es adecuado para pipelines de digitalizacion de tickets, formularios y recibos en local.
- Analisis de graficos en informes: puede responder preguntas sobre la tendencia o los valores de un grafico, util para asistentes de BI modestos con un VLM de 4,66B.
- Automatizacion de tareas de GUI: los benchmarks de grounding y GUI (ZoomBench, EmbSpatial) sugieren uso para localizacion de elementos en pantalla en agentes de automatizacion.
- Asistente de codigo en IDE o CLI: combinando tool calling con el template Qwen y una ventana no documentada, sirve para explicacion de fragmentos y generacion en entornos locales.
- Despliegue en portatil o equipo sin GPU dedicada: la cuantizacion IQ4_XS (repo 2,8 GB) permite ejecucion via llama.cpp/Ollama con `--jinja` para preservar el template ChatML.
- Procesos de RAG sobre documentos escaneados: al combinar OCR con la capacidad LLM, puede servir de primer paso en pipelines de retrieval locale en inglés y chino.

## Benchmarks y rendimiento
La model card reproduce las cifras del modelo base antes de la cuantizacion (referencia, no medidas sobre esta version GGUF):

| Benchmark | Base | UniMerge | Δ vs Base |
| :--- | ---: | ---: | ---: |
| MMMU | 40.44 | 56.33 | +15.89 |
| BBH | 48.89 | 62.81 | +13.92 |
| HallusionBench | 66.14 | 74.34 | +8.20 |
| C-Eval | 69.69 | 73.25 | +3.56 |
| MMBench-EN | 87.50 | 89.90 | +2.40 |
| MMStar | 65.87 | 68.07 | +2.20 |
| ARC-Challenge | 90.78 | 92.75 | +1.97 |
| Common-8 Improved Avg (7 benchmarks) | 67.04 | 73.92 | +6.88 |

| Categoria | Benchmark | Base | UniMerge | Δ vs Base |
| :--- | :--- | ---: | ---: | ---: |
| LLM General | MMLU | 56.98 | 83.02 | +26.04 |
| LLM General | GSM8K | 75.36 | 94.01 | +18.65 |
| LLM Vertical | AfriMMLU | 38.80 | 44.00 | +5.20 |
| LLM Vertical | BLUEX | 67.60 | 72.60 | +5.00 |
| LLM Vertical | MedMCQA | 65.90 | 66.20 | +0.30 |
| MLLM General | ZoomBench | 46.56 | 50.95 | +4.39 |
| MLLM General | olmOCR-Bench | 44.51 | 47.89 | +3.38 |
| MLLM General | HR-Bench-4K | 72.62 | 75.62 | +3.00 |
| MLLM General | vstar | 79.58 | 80.63 | +1.05 |
| MLLM Vertical | EmbSpatial | 68.60 | 79.60 | +11.00 |
| MLLM Vertical | Chinese-EcomQA | 72.25 | 79.19 | +6.94 |
| MLLM Vertical | VQA-RAD | 54.77 | 56.32 | +1.55 |
| 16K Thinking | MATH-500 | 50.40 | 79.00 | +28.60 |
| 16K Thinking | LiveCodeBench | 28.00 | 30.86 | +2.86 |
| Specialist Improved Avg (15 benchmarks) | — | 58.53 | 67.03 | +8.50 |

No se han publicado resultados de benchmarks especificos para la version cuantizada IQ4_XS en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 3-4 GB con IQ4_XS (peso del modelo IQ4_XS) mas overhead de contexto y del proyector visual (mmproj). Con contexto largo o batch alto, la VRAM puede crecer por encima de 6 GB.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM, por ejemplo RTX 3060 6GB, RTX 4060 8GB, RTX 4070/4080; en servidor, A10, L4 o superiores para mayor throughput.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas de 6 GB o mas con cuantizacion IQ4_XS y etapa visual moderada; con GPU integrada o CPU funcionara pero mas lento.
- Opciones de despliegue: llama.cpp (recomendado, con `--jinja` para el template ChatML), Ollama, LM Studio, Jan, Open WebUI; el tags indica endpoints_compatible, apto para despliegues detras de APIs locales.
- Latencia y throughput estimados: no disponible (no hay datos medidos en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| ggufvault/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-i1-GGUF (este) | 4,66B | no disponible | other | GGUF, HUB | Cuantizacion IQ4_XS con iMatrix y mmproj |
| inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1 | 4,66B | no disponible | other | safetensors, HUB | Modelo base pre-cuantizacion |
| Qwen/Qwen3.5-4B | no disponible | no disponible | no disponible | HUB | Upstream linea Qwen3.5 |
| ggufvault/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-GGUF | 4,66B | no disponible | other | GGUF, HUB | K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |

No se han encontrado datos de comparativa directa con otros VLM cercanos en tamano en la informacion disponible; los datos anteriores provienen de la propia model card y de los repositorios enlazados.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos en la model card; un merge de 16 dominios puede mostrar inconsistencias de comportamiento entre tareas.
- Riesgo de alucinacion: el base Qwen3.5-4B y el merge muestran puntuaciones en HallusionBench (74,34) que, siendo positivas, no eliminan el riesgo de alucinacion sobre imagenes; en produccion conviene verificar salidas OCR/grounding.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto; los idiomas favoritos son ingles y chino, por lo que la calidad en castellano puede ser inferior a la esperada.
- Restricciones de licencia: la licencia es `other`; no se detallan terminos en la model card proporcionada, por lo que es necesario revisar el termino exacto antes de uso comercial.
- Caveat de cuantizacion: esta version IQ4_XS pierde precision respecto al base; los benchmarks mostrados son del base pre-cuantizacion y no miden la degradacion por la cuantizacion en tareas OCR y de grounding.
- Uso del template: requiere `--jinja` en llama.cpp para aplicar correctamente el template ChatML de 7.756 caracteres; sin ello puede degradarse el soporte de tool calling y tool calling con vision.
- Perfil de despliegue: la model card esta orientada a llama.cpp/Ollama/LM Studio; no hay evidencia de que las cuantizaciones funcionen en vLLM/TGI para esta arquitectura multimodal.

## Enlaces
- Repositorio Hugging Face (esta version): https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-i1-GGUF
- Repositorio Hermano GGUF (K-quants estaticos): https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- Autor (ggufvault): https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
