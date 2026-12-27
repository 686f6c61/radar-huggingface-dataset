# ggufvault/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-9B-DomainMix-16in1 es un modelo multimodal de tipo image-text-to-text derivado de la familia Qwen3.5 y publicado por inclusionAI, una mezcla de dominios construida a partir de 16 especializaciones sobre la base Qwen/Qwen3.5-9B. El repositorio reseñado es una cuantización estática en GGUF realizada por ggufvault, pensada para ejecución local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo combina un backbone de lenguaje con capacidad de visión (se distribuye también un fichero mmproj para el proyector visual) y mantiene una plantilla de chat ChatML compatible con razonamiento y llamadas a herramientas. La mezcla de dominios (DomainMix-16in1) aporta mejoras notables frente a la base en tareas de razonamiento matemático, código, OCR, comprensión de documentos y grounding visual, según las cifras publicadas por el autor.

Su relevancia ahora radica en que ofrece capacidades multimodales y de razonamiento de nivel 9B en formato cuantizado de 4, 5 y 6 bits, con licencia Apache 2.0 y compatibilidad directa con el ecosistema llama.cpp/Ollama, lo que permite desplegarlo en estaciones de trabajo con GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con torre de visión y proyector mmproj) |
| Parametros totales | 9,65 B (9.197.093.888 según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada (se referencia HR-Bench-4K y una ventana de razonamiento de 16K) |
| Tipos de cuantizacion | GGUF estáticos Q6_K, Q5_K_M, Q4_K_M; iQuants ponderados (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repositorio separado i1-GGUF |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con fichero mmproj para visión); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa texto e imágenes (pipeline image-text-to-text) mediante un proyector visual distribuido aparte en formato mmproj. El repositorio GGUF es una cuantización estática de tipo K-quant generada con llama.cpp, calibrada con un corpus denominado `vlm_multimodal` orientado a visión, OCR y GUI, compuesto por sondas de OCR/GUI/gráficos, Bartowski v5 y teknium/OpenHermes-2.5. Esta calibración está pensada para prompts de layout OCR, análisis de gráficas, grounding de coordenadas y diálogo multimodal.

La variante DomainMix-16in1 de inclusionAI combina 16 dominios especializados sobre la base Qwen3.5-9B, con mejoras reportadas por el autor en razonamiento matemático, código, tareas verticales y comprensión visual. La plantilla de chat es ChatML (compatible con modo thinking y con el ajuste `--jinja` de llama.cpp) e incluye tokens especiales `<|im_start|>`, `<|im_end|>`, `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>`, además de soporte de llamadas a herramientas mediante `<tool_call>`. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset de la mezcla ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos.
- Comprensión de imágenes (image-text-to-text) con proyector visual mmproj.
- OCR y análisis de documentos, con soporte de prompts de layout (referencia olmOCR-Bench).
- Análisis de gráficas y grounding de coordenadas (referencia ScreenSpot-Pro, ZoomBench, Chart/OCR probes).
- Razonamiento matemático y de código (referencias MATH-500 y LiveCodeBench).
- Soporte de tool calling / function calling mediante la etiqueta `<tool_call>`.
- Plantilla ChatML con soporte de modo thinking y stop tokens de control.
- Capacidades multilingües (inglés, chino y multilingüe; referencia FLORES-200 y C-Eval).

## Casos de uso

- OCR y extracción de datos de documentos: el modelo puede procesar capturas o PDFs convertidos a imagen y extraer texto estructurado gracias a su calibración específica en layout OCR y su mejora reportada en olmOCR-Bench.
- Agentes GUI y automatización de pantallas: con capacidad de grounding de coordenadas y buen desempeño reportado en ScreenSpot-Pro, puede utilizarse para localizar elementos de interfaz y ejecutar acciones en flujos de automatización.
- Análisis de gráficas y dashboards: permite introducir una imagen de gráfica y obtener resúmenes, tendencias o comparativas, útil en informes y monitorización.
- Asistente multimodal de atención al cliente: combina diálogo multi-turno con entrada de imágenes (capturas de error, capturas de producto) en un formato ChatML compatible con APIs conversacionales.
- Generación de código en pipelines de desarrollo: con soporte de tool calling y buen rendimiento reportado en LiveCodeBench, puede integrarse como componente de redacción de código o generación de tests con llamadas a herramientas.
- Tutoría y resolución de problemas matemáticos: las cifras reportadas en MATH-500 y GSM8K lo hacen adecuado para asistencia matemática educativa paso a paso con modo thinking.
- Comprensión visual de dominio vertical: con mejoras reportadas en PathVQA, EmbSpatial y tareas verticales, puede aplicarse a question answering sobre imágenes médicas o de orientación espacial en prototipos.

## Benchmarks y rendimiento

Los datos siguientes proceden de las cifras publicadas por el autor del modelo base antes de la cuantización (referencia pre-quantización; el repositorio GGUF no publica resultados de evaluación propios tras la cuantización).

| Benchmark | Base | UniMerge | Δ |
|---|---:|---:|---:|
| MMStar | 67,53 | 70,53 | +3,00 |
| MMMU | 57,78 | 60,33 | +2,55 |
| BBH | 52,44 | 53,78 | +1,34 |
| MMBench-EN | 89,90 | 90,60 | +0,70 |
| C-Eval | 77,27 | 77,86 | +0,59 |
| Media común-8 (5 benchmarks) | 68,98 | 70,62 | +1,64 |
| GSM8K | 69,75 | 95,38 | +25,63 |
| MMLU | 67,23 | 84,63 | +17,40 |
| AfriMMLU | 41,80 | 50,00 | +8,20 |
| FLORES-200 | 60,55 | 62,13 | +1,58 |
| Jev-Decisions | 55,40 | 66,50 | +11,10 |
| HR-Bench-4K | 72,62 | 78,63 | +6,01 |
| ScreenSpot-Pro | 41,75 | 46,87 | +5,12 |
| ZoomBench | 48,70 | 51,66 | +2,96 |
| olmOCR-Bench | 49,62 | 50,40 | +0,78 |
| EmbSpatial | 70,40 | 81,60 | +11,20 |
| Chinese-EcomQA | 74,57 | 77,46 | +2,89 |
| PathVQA | 36,90 | 37,30 | +0,40 |
| MATH-500 (16K thinking) | 51,20 | 81,00 | +29,80 |
| LiveCodeBench (16K thinking) | 26,86 | 38,29 | +11,43 |
| Media especialistas (14 benchmarks) | 54,81 | 64,42 | +9,61 |

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de 9,65 B en GGUF, aproximadamente 7–8 GB en Q4_K_M, 9–10 GB en Q5_K_M y 11–12 GB en Q6_K, más overhead de contexto y del proyector mmproj.
- GPU recomendadas: A100, H100 o GPUs de 16–24 GB para mayor contexto y throughput; RTX 4090 (24 GB) y RTX 3090/4080 (16–24 GB) son adecuadas para las cuantizaciones Q4_K_M y Q5_K_M.
- GPU de consumo: cabe en GPUs consumer de 12 GB (Q4_K_M) y 16 GB (Q5_K_M); Q6_K requiere 12–16 GB o descarga parcial en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio también etiqueta compatibilidad con transformers y se menciona `--jinja` para la plantilla de chat.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-DomainMix-16in1 (GGUF) | 9,65 B | no disponible | Multimodal (image-text-to-text) | apache-2.0 | Hugging Face, GGUF para llama.cpp/Ollama |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible | Multimodal | no detallada en la información disponible | Hugging Face |
| inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 (original) | 9,65 B | no disponible | Multimodal | apache-2.0 | Hugging Face |
| ggufvault i1-GGUF (iQuants) | 9,65 B | no disponible | Multimodal | apache-2.0 | Hugging Face |

No se dispone de datos comparativos de benchmarks entre el modelo cuantizado y terceros en la información proporcionada; la comparativa de rendimiento se limita a las cifras base frente a UniMerge publicadas por el autor.

## Limitaciones y advertencias

- El repositorio se ha creado y actualizado el 2026-12-27 y registra 0 descargas y 0 likes; no hay evidencia pública de uso o validación independiente.
- No se han publicado resultados de benchmarks del modelo cuantizado; las cifras corresponden al modelo base pre-cuantización y pueden degradarse con Q4_K_M.
- La información sobre el contexto máximo, la composición del dataset de entrenamiento y la existencia de RLHF/DPO no está disponible.
- Riesgo de alucinación habitual en modelos de 9 B, especialmente en tareas de razonamiento largo y grounding visual bajo oclusión.
- La disponibilidad de idiomas se describe como multilingüe, pero el soporte más sólido documentado es inglés y chino; los resultados en otros idiomas pueden variar.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia y los términos de los modelos y datasets de los que deriva la mezcla.
- Para ejecución local, el proyector visual (mmproj) debe cargarse correctamente para evitar pérdida de capacidades de visión; sin él, no se dispone de confirmación de que el modelo mantenga su rendimiento multimodal.

## Enlaces

- GGUF: https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- iQuants (i1-GGUF): https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-i1-GGUF
- Organización ggufvault: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
