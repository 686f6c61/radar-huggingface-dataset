# ggufvault/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-4B-DomainMix-16in1-GGUF es la version cuantizada en formato GGUF del modelo multimodal inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1, publicado por el usuario ggufvault el 27 de diciembre de 2026. Se trata de una fusión (merge) de 16 dominios construida sobre la línea Qwen3.5-4B de Alibaba, con arquitectura `Qwen3_5ForConditionalGeneration` y 4,66B parámetros, orientada a tareas de imagen-texto (OCR, análisis de gráficas, grounding de coordenadas y diálogo multimodal).

El modelo base mejora de forma sustancial al Qwen3.5-4B original en benchmarks de visión y lenguaje: +15,89 puntos en MMMU, +13,92 en BBH, +26,04 en MMLU y +28,60 en MATH-500 en modo thinking de 16K. Esta versión GGUF permite ejecutar el modelo en local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, incluyendo el proyector multimodal (`mmproj`) necesario para el procesamiento de imágenes.

Su relevancia actual reside en que ofrece capacidades multimodales de nivel 4B con cuantizaciones estáticas K-quants (Q6_K, Q5_K_M y Q4_K_M) calibradas específicamente con un corpus VLM de OCR/GUI/gráficas, lo que facilita el despliegue en estaciones de trabajo con GPU de consumo sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de visión) |
| Parametros totales | 4,66B (4.326.350.848 según metadatos del Hub; la model card indica 4,66B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-quants estáticos); iQuants IQ4_NL, IQ4_XS, IQ3_M en repo separado i1-GGUF |
| Idiomas soportados | inglés (en), chino (zh) y multilingüe |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp) + mmproj para visión |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal que combina un backbone de lenguaje Qwen3.5-4B con un proyector de visión para entrada de imagen. El modelo base es una fusión de 16 dominios (DomainMix-16in1) realizada por inclusionAI sobre Qwen/Qwen3.5-4B, lo que explica las mejoras simultáneas en tareas de visión (MMMU, MMStar, MMBench-EN) y de lenguaje (MMLU, GSM8K, MATH-500).

La cuantización GGUF fue generada con llama.cpp usando cuantizaciones estáticas K-quants y una calibración específica con el corpus `vlm_multimodal`, compuesto por sondas VLM de OCR/GUI/gráficas, Bartowski v5 y teknium/OpenHermes-2.5. El objetivo declarado de esta calibración es preservar el rendimiento en prompts de layout OCR, análisis de gráficas, grounding de coordenadas y diálogo multimodal. La plantilla de chat es ChatML de Qwen, compatible con modo thinking y con invocación de herramientas (`tools` / `tool_call`). No se detallan en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML de Qwen.
- Comprensión de imágenes: OCR, análisis de gráficas, grounding de coordenadas y preguntas visuales (VQA).
- Razonamiento en modo thinking (evaluado en ventana de 16K en MATH-500 y LiveCodeBench).
- Razonamiento matemático y de código (GSM8K, MATH-500, LiveCodeBench reportados en el modelo base).
- Soporte de tool calling / function calling mediante el formato `# Tools` y `<tool_call>` de la plantilla.
- Capacidades multilingües: inglés, chino y multilingüe (evaluado en C-Eval, AfriMMLU, BLUEX y Chinese-EcomQA).
- Conocimiento vertical: médico (MedMCQA, VQA-RAD) y dominios especializados.
- Ejecución local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Digitalización de documentos con OCR: el modelo puede procesar imágenes de documentos y extraer texto estructurado gracias a su calibración específica en OCR/layout y su benchmark olmOCR-Bench (47,89 en la versión UniMerge).
- Análisis de gráficas financieras o científicas: a partir de una imagen de gráfica, responder preguntas sobre tendencias y valores; la calibración incluye chart analysis.
- Automatización de interfaces (GUI agents): el grounding de coordenadas permite localizar elementos de pantalla y generar acciones sobre ellos, útil en RPA.
- Asistente médico de apoyo: responder preguntas sobre imágenes médicas (VQA-RAD) y conocimiento clínico (MedMCQA), siempre como herramienta de apoyo, no de diagnóstico.
- Atención al cliente multimodal: gestionar conversaciones con imágenes adjuntas (capturas de error, facturas) usando la plantilla ChatML y tool calling para consultar sistemas externos.
- Tutoría matemática: resolver problemas paso a paso con el modo thinking de 16K, aprovechando la mejora de +28,60 en MATH-500 del modelo base.
- Despliegue en local para privacidad de datos: ejecutar en Ollama o LM Studio en una estación de trabajo, sin enviar imágenes a servicios externos.
- Generación de código asistida con herramientas: usar tool calling para integrar el modelo en pipelines de desarrollo con contexto de imagen (capturas de stack traces).

## Benchmarks y rendimiento

Resultados copiados de la model card del modelo base (cifras previas a cuantización):

| Benchmark | Base | UniMerge | Δ vs Base |
|---|---|---|---|
| MMMU | 40,44 | 56,33 | +15,89 |
| BBH | 48,89 | 62,81 | +13,92 |
| HallusionBench | 66,14 | 74,34 | +8,20 |
| C-Eval | 69,69 | 73,25 | +3,56 |
| MMBench-EN | 87,50 | 89,90 | +2,40 |
| MMStar | 65,87 | 68,07 | +2,20 |
| ARC-Challenge | 90,78 | 92,75 | +1,97 |
| Media Common-8 (7 benchmarks) | 67,04 | 73,92 | +6,88 |

| Categoría | Benchmark | Base | UniMerge | Δ vs Base |
|---|---|---|---|---|
| LLM general | MMLU | 56,98 | 83,02 | +26,04 |
| LLM general | GSM8K | 75,36 | 94,01 | +18,65 |
| LLM general | Jev-Decisions | 56,00 | 65,60 | +9,60 |
| LLM vertical | AfriMMLU | 38,80 | 44,00 | +5,20 |
| LLM vertical | BLUEX | 67,60 | 72,60 | +5,00 |
| LLM vertical | MedMCQA | 65,90 | 66,20 | +0,30 |
| MLLM general | ZoomBench | 46,56 | 50,95 | +4,39 |
| MLLM general | olmOCR-Bench | 44,51 | 47,89 | +3,38 |
| MLLM general | HR-Bench-4K | 72,62 | 75,62 | +3,00 |
| MLLM general | vstar | 79,58 | 80,63 | +1,05 |
| MLLM vertical | EmbSpatial | 68,60 | 79,60 | +11,00 |
| MLLM vertical | Chinese-EcomQA | 72,25 | 79,19 | +6,94 |
| MLLM vertical | VQA-RAD | 54,77 | 56,32 | +1,55 |
| Thinking 16K | MATH-500 | 50,40 | 79,00 | +28,60 |
| Thinking 16K | LiveCodeBench | 28,00 | 30,86 | +2,86 |
| Media Specialist (15 benchmarks) | — | 58,53 | 67,03 | +8,50 |

No se han publicado resultados específicos de las cuantizaciones GGUF (es decir, la degradación tras Q4_K_M/Q5_K_M/Q6_K no está medida en la información disponible).

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 10,4 GB; el archivo Q4_K_M ronda ~2,8 GB, Q5_K_M ~3,3 GB y Q6_K ~3,9 GB (estimaciones habituales para 4,66B; los tamaños exactos por archivo no están detallados en la información proporcionada). Añadir espacio para el `mmproj` (proyector de visión) y la caché KV.
- Cabe en GPU de consumo: sí. RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 (24 GB) ejecutan cómodamente Q4_K_M a Q6_K con contexto amplio.
- GPU recomendadas para mayor throughput: RTX 4090, L40S, A100 y H100.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; compatible con endpoints.
- Latencia y throughput: no disponible (no se han publicado mediciones para esta cuantización).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-4B-DomainMix-16in1 (GGUF) | 4,66B | no disponible | sí | other | Fusión 16 dominios, calibr. VLM |
| Qwen/Qwen3.5-4B | ~4B | no disponible | sí (según línea Qwen3.5) | no disponible | Modelo base de la línea; MMMU 40,44, MMLU 56,98 |
| inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1 | 4,66B | no disponible | sí | other | Modelo base sin cuantizar |
| ggufvault/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-i1-GGUF | 4,66B | no disponible | sí | other | Variante con iQuants (IQ4_NL, IQ4_XS, IQ3_M) |

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo ni de seguridad del modelo.
- Riesgo de alucinación inherente a modelos de 4B; en tareas médicas (MedMCQA, VQA-RAD) el margen de mejora es pequeño (+0,30 y +1,55) y no debe usarse para diagnóstico.
- La ventana de contexto no está documentada en la información disponible; las evaluaciones de thinking se hicieron en 16K, pero el máximo soportado no se indica.
- Idiomas: el modelo está entrenado principalmente en inglés y chino; el castellano no figure entre los idiomas declarados, por lo que el rendimiento en español no está garantizado.
- Licencia `other`: no se detallan los términos de uso comercial; es imprescindible revisar la licencia del modelo base inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1 antes de producción.
- La cuantización Q4_K_M introduce degradación respecto al modelo en precisión completa; no hay mediciones publicadas de esa pérdida.
- El modelo requiere el archivo `mmproj` para tareas de visión; sin él, las capacidades multimodales no funcionan.
- El repositorio tiene 0 likes y 776 descargas en el momento de la consulta; la comunidad de validación es reducida.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Línea Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante i1-GGUF: https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
