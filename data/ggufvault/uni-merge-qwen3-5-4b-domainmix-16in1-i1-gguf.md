# ggufvault/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-i1-GGUF

## Resumen

Uni-Merge-Qwen3.5-4B-DomainMix-16in1 (edición i1-GGUF) es una cuantización en formato GGUF realizada por ggufvault sobre el modelo de fusión de dominios inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1, derivado a su vez de Qwen/Qwen3.5-4B. Se trata de un modelo multimodal de tipo image-text-to-text, orientado a conversación con soporte de visión, OCR, análisis de gráficos y diálogo con imágenes.

El modelo combina una base de 4,66B de parámetros con una fusión de 16 dominios que mejora de forma notable las métricas de la línea base: MMLU pasa de 56,98 a 83,02, GSM8K de 75,36 a 94,01 y MMMU de 40,44 a 56,33. Esta edición GGUF emplea cuantización ponderada con iMatrix sobre el perfil IQ4_XS, con un corpus de calibración específicamente multimodal (VLM Vision / OCR / GUI), pensado para despliegue local.

Es relevante porque permite ejecutar un modelo multimodal con capacidades de razonamiento y visión en hardware de consumo, con compatibilidad directa con Ollama, llama.cpp, LM Studio, Jan y Open WebUI, y con el chat template ChatML de Qwen ya embebido en el GGUF. El repositorio ocupa 2,8 GB, y la separación entre pesos y fichero mmproj facilita usar solo la parte de texto cuando no se necesita visión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector visual mmproj) |
| Parámetros totales | 4,66B (4.326.350.848 según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ4_XS con iMatrix ponderada (esta edición); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo estático separado |
| Idiomas soportados | Inglés (en), chino (zh) y multilingüe |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp), con fichero mmproj para la torre de visión |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3_5ForConditionalGeneration, una familia de transformers multimodales cuyo pipeline es image-text-to-text: una torre de visión se une a un LLM vía proyector (mmproj en el caso de los GGUF), permitiendo entrada de imágenes y texto y salida de texto. No hay detalles de número de capas, dimensión de atención ni número de tokens de entrenamiento en la información disponible.

El modelo no se entrena desde cero sino que se obtiene por fusión de dominios (DomainMix 16-in-1) sobre Qwen3.5-4B, lo que explica las ganancias de la tabla de evaluación del autor. La cuantización está calibrada con el corpus «vlm_multimodal», compuesto por «VLM OCR/GUI/Chart Probes», «Bartowski v5» y «teknium/OpenHermes-2.5», con protección tensorial para las capas visuales (vlm_mmproj_sota). La plantilla de chat es ChatML de Qwen con soporte de modo *thinking* (etiquetas think) y la plantilla Jinja2 está embebida en el GGUF (7.756 caracteres, lista para `--jinja`). Los tokens de parada son `<|im_end|>` y `<|im_start|>`. No se indica si hubo RLHF o DPO en el proceso de entrenamiento.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento y matemáticas (MATH-500, GSM8K, ARC-Challenge mejorados respecto a la base).
- Comprensión multimodal: OCR, layout, análisis de gráficos, coordinación de coordenadas y diálogo con imágenes.
- Capacidades de visión adicionales: MMBench-EN, MMStar, ZoomBench, HR-Bench-4K, EmbSpatial.
- Dominio vertical: MedMCQA (sanidad), Chinese-EcomQA (e-commerce), Jev-Decisions (decisiones/legales), BLUEX y AfriMMLU (multilingüe).
- Soporte de tool / function calling, con bloque `<tool_call>{\"name\": ..., \"arguments\": ...}</tool_call>` documentado en la model card.
- Modo *thinking* preparado vía chat template (etiquetas think), con mejoras tipo 16K Thinking.
- Capacidad multilingüe: inglés, chino y soporte multilingüe general.

## Casos de uso

- **Procesado local de documentos con OCR**: el modelo puede extraer texto y estructura de capturas y PDFs escaneados aprovechando el fichero `mmproj` y la calibración específica en OCR layout. Es adecuado porque la fusión mejora directamente olmOCR-Bench (44,51 → 47,89).
- **Análisis de gráficas e informes**: pide el resumen o la extracción de valores de un gráfico en una imagen; la mejora en ZoomBench (46,56 → 50,95) y HR-Bench-4K (72,62 → 75,62) respalda esta tarea.
- **Asistente de accesibilidad o lectura de capturas de aplicaciones**: en local en un portátil con GPU consumer, se analizan capturas o pantallas de escritorio y se devuelve una descripción o acciones sugeridas.
- **Atención al cliente de e-commerce en chino/inglés**: con soporte multilingüe y la mejora en Chinese-EcomQA (72,25 → 79,19), es apto para flujos de consulta de producto con imágenes.
- **Asistente médico de segunda opinión en triajes de triaje o preguntas médicas**: con MedMCQA 66,20, adecuado para uso interno de apoyo documental, nunca diagnóstico; requiere validación humana.
- **Razonamiento matemático y problemas de competición en local**: la subida de MATH-500 (50,40 → 79,00) y GSM8K (75,36 → 94,01) convierte al modelo en una opción adecuada para herramientas educativas offline.
- **Agente con tool calling en pipelines de automatización**: con plantilla `tool_call` y `--jinja`, puede integrarse en agentes que llamen a APIs locales (calendario, búsqueda, ejecución) con razonamiento multi-paso.
- **Asistente de visión espacial o de mapas**: con EmbSpatial 79,60 (mejora +11,00), útil para tareas de localización o interpretación de planos.

## Benchmarks y rendimiento

Resultados del modelo base antes y después de la fusión (cifras del autor; se aplican a la versión cuantizada como referencia):

| Benchmark | Base | UniMerge | Δ |
|---|---:|---:|---:|
| MMMU | 40,44 | 56,33 | +15,89 |
| BBH | 48,89 | 62,81 | +13,92 |
| HallusionBench | 66,14 | 74,34 | +8,20 |
| C-Eval | 69,69 | 73,25 | +3,56 |
| MMBench-EN | 87,50 | 89,90 | +2,40 |
| MMStar | 65,87 | 68,07 | +2,20 |
| ARC-Challenge | 90,78 | 92,75 | +1,97 |
| Media Common-8 (7 bench.) | 67,04 | 73,92 | +6,88 |
| MMLU | 56,98 | 83,02 | +26,04 |
| GSM8K | 75,36 | 94,01 | +18,65 |
| Jev-Decisions | 56,00 | 65,60 | +9,60 |
| AfriMMLU | 38,80 | 44,00 | +5,20 |
| BLUEX | 67,60 | 72,60 | +5,00 |
| MedMCQA | 65,90 | 66,20 | +0,30 |
| ZoomBench | 46,56 | 50,95 | +4,39 |
| olmOCR-Bench | 44,51 | 47,89 | +3,38 |
| HR-Bench-4K | 72,62 | 75,62 | +3,00 |
| vstar | 79,58 | 80,63 | +1,05 |
| EmbSpatial | 68,60 | 79,60 | +11,00 |
| Chinese-EcomQA | 72,25 | 79,19 | +6,94 |
| VQA-RAD | 54,77 | 56,32 | +1,55 |
| MATH-500 | 50,40 | 79,00 | +28,60 |
| LiveCodeBench | 28,00 | 30,86 | +2,86 |
| Media Specialist (15 bench.) | 58,53 | 67,03 | +8,50 |

No hay benchmarks propios medidos sobre la cuantización IQ4_XS publicados en la model card; las cifras anteriores son del modelo de fusión pre-cuantización.

## Requisitos de hardware

- VRAM estimada con IQ4_XS: el repositorio ocupa 2,8 GB (incluyendo los ficheros de pesos y `mmproj`), por lo que la inferencia requiere aproximadamente 3–4 GB de VRAM con KV-cache corta, y cómodamente 6–8 GB con contexto amplio.
- GPU de consumo compatibles: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB, RTX 4080 y RTX 4090; también GPUs Apple Silicon con 16 GB o más de memoria unificada.
- GPU de datacenter recomendadas para producción: A100 40/80 GB, H100 y L40S; no obstante, por el tamaño reducido de 4,66B el despliegue en A100/H100 es sobredimensionado salvo para concurrencia alta.
- Despliegue: llama.cpp (con `--jinja` y fichero `mmproj` para multimodal), Ollama, LM Studio, Jan, Open WebUI, y servidor OpenAI-compatible en llama.cpp. TGI y vLLM podrían servir la versión no cuantizada en safetensors del modelo base, no el GGUF directamente.
- Latencia y throughput estimados: no disponibles. En RTX 4090, un modelo 4B en IQ4_XS suele generar del orden de 60–100 tokens/s en modo texto; el dato no lo publica el autor, así que debe considerarse orientativo y medirse en destino.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| Uni-Merge-Qwen3.5-4B-DomainMix-16in1 (i1-GGUF) | 4,66B | no disponible | other | multimodal, 16 dominios, cuantización IQ4_XS con iMatrix |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | otras licencias de Qwen (según repositorio) | sin fusión de dominios; MMMU 40,44, MMLU 56,98, GSM8K 75,36 |
| inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1 (base no cuant.) | 4,66B | no disponible | other | referencia pre-cuantización de esta edición |
| ggufvault/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-GGUF (estático) | 4,66B | no disponible | other | cuantizaciones Q8_0/Q6_K/Q5_K_M/Q4_K_M sin iMatrix |

Alternativas de la misma categoría (VLM 4B) como Gemma 3 4B o SmolVLM están disponibles en el ecosistema pero no dispongo de datos de comparación directa en la información proporcionada.

## Limitaciones y advertencias

- Licencia `other`: hay que consultar el texto completo de la licencia en el repositorio antes de usarlo comercialmente; no está garantizada la compatibilidad con uso empresarial.
- Riesgo de alucinación en preguntas médicas, legales y numéricas; el benchmark MedMCQA (66,20) no es una garantía de fiabilidad clínica.
- Sesgo potencial derivado de los datasets de calibración y fusión; no se documenta un análisis de sesgos.
- La fusión de dominios puede degradar o alterar comportamientos específicos de la base; no hay ablación pública por dominio.
- El modelo está calibrado con cuantización IQ4_XS sobre corpus VLM; la calidad puede bajar en usos sin visión. Existe un repo alternativo con cuantizaciones estándar (Q8_0/Q6_K/Q5_K_M/Q4_K_M) si se requiere mayor precisión.
- Cobertura de idiomas: multilingüe declarada, pero con datos sólidos sobre todo en inglés y chino; el idioma español no figura como prioritario en las evaluaciones.
- Compatibilidad con tool calling documentada con la plantilla Jinja; en otros harness de agentes puede fallar la sintaxis `<tool_call>` si no se usa `--jinja`.
- La longitud de contexto no está documentada en la ficha; conviene verificarla en la configuración del GGUF o en el repositorio del modelo base antes de usarlo con entradas extensas.
- Repositorio recién creado (descargas y likes cero en el momento de la consulta); no hay evidencia publicada de validación comunitaria de la cuantización.

## Enlaces

- GGUF i1 (este repositorio): https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-i1-GGUF
- GGUF estático del mismo modelo: https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-GGUF
- Modelo base de fusión: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.5-4B
- Autor de cuantizaciones: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Assets de marca de ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets
