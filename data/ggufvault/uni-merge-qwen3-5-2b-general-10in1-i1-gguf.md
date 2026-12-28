# ggufvault/Uni-Merge-Qwen3.5-2B-General-10in1-i1-GGUF

## Resumen

Uni-Merge-Qwen3.5-2B-General-10in1-i1-GGUF es una reedición cuantizada en formato GGUF del modelo de fusión Uni-Merge-Qwen3.5-2B-General-10in1, publicado por inclusionAI y distribuido por el usuario ggufvault. La versión que nos ocupa emplea cuantización IQ4_XS generada con llama.cpp, un método no lineal que combina una matriz de importancia (imatrix) con protección de tensores de salida y embeddings en Q8_0. El resultado es un modelo de texto conversacional (etiquetado también como multimodal en las etiquetas del repositorio) orientado a despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El linaje subyacente es Qwen3.5-2B: un transformer de aproximadamente 1,94 mil millones de parámetros en los pesos completos y 2,27 mil millones según la model card. La fusión "10 en 1" busca mejorar el rendimiento general mediante el merge de especialistas preentrenados, y su modelo base declara mejoras sustanciales en benchmarks como MMLU (de 33,47 a 69,82), GSM8K (de 20,70 a 79,76) y MATH-500 (de 12,00 a 65,80). Su relevancia radica en que cabe en GPUs de consumo y en máquinas con poca memoria.

La ficha describe especificaciones, arquitectura empírica, capacidades y casos de uso; no se dispone de datos sobre longitud de contexto ni sobre despliegue en cuantizaciones específicas más allá de lo publicado en el repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer; etiquetado como multimodal en el repositorio) |
| Parámetros totales | ~1,94 B (metadatos del Hub: 1.942.653.248); 2,27 B según la model card |
| Parámetros activos | no disponible (no es un MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_XS con imatrix y tensores de salida/embeddings en Q8_0 (este repo); cuantizaciones Q8_0, Q6_K, Q5_K_M y Q4_K_M estáticas en el repo hermano ggufvault/Uni-Merge-Qwen3.5-2B-General-10in1-GGUF |
| Idiomas soportados | inglés, chino |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), compatible con Ollama y LM Studio |

## Arquitectura y entrenamiento

La arquitectura es un transformer de la familia Qwen3.5, con la clase Qwen3_5ForConditionalGeneration y plantilla de conversación ChatML pensada para el modo "thinking". La model card incluye una plantilla Jinja2 que contempla imágenes y vídeos como entradas, lo que indica capacidades de visión, pero no se aportan detalles sobre el codificador de visión ni sobre el número de capas, dimensiones ocultas o cabezas de atención.

El entrenamiento original corresponde al modelo base de inclusionAI, descrito como una fusión de diez modelos ("General-10in1") mediante técnicas de merge de pesos. Los benchmarks muestran que la fusión recupera y mejora capacidades muy dispares: los especialistas de razonamiento matemático, OCR multilingüe y visión obtienen cuantiosas ganancias respecto al modelo base. No se informa de RLHF, DPO, tamaño del dataset ni número de tokens de entrenamiento. La cuantización IQ4_XS utiliza una matriz de importancia derivada de datos de calibración y preserva con Q8_0 los tensores de salida y los embeddings para mitigar la degradación.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML y soporte de etiquetas think.
- Razonamiento matemático (MATH-500) y de conocimiento (MMLU, ARC-Challenge, GPQA-Diamond).
- Capacidades de OCR y visión (MMMU, MMBench-EN, HallusionBench, ThaiOCRBench, TurkishOCR-Bench, olmOCR-Bench), según la model card y la plantilla multimodal.
- Generación y evaluación de código en contextos de razonamiento (LiveCodeBench).
- Tool calling y function calling mediante el formato tool_call en la plantilla.
- Soporte para agentes de múltiples pasos, derivado del razonamiento extendido y del uso de herramientas.
- Capacidades multilingües limitadas a inglés y chino (más la OCR de otros idiomas según los benchmarks).
- Compatibilidad directa con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Atención al cliente en local: el modelo puede mantener conversaciones multi-turno en inglés o chino con plantilla ChatML, y su tamaño permite desplegarlo en un PC sin GPU de数据中心.
- Generación de código asistida: con tool calling puede integrarse en pipelines de CI/CD como revisor de cambios o generador de pruebas, ejecutando herramientas externas mediante llamadas estructuradas.
- Análisis de documentos con OCR: las capacidades de OCR y visión del modelo base (ThaiOCRBench, TurkishOCR-Bench, olmOCR-Bench) permiten extraer texto de capturas o documentos escaneados en flujos locales.
- Asistente matemático y educativo: los buenos resultados en MATH-500 y GSM8K lo hacen apto para resolver problemas paso a paso en un entorno de tutoría.
- Agentes de investigación y automatización: el razonamiento con etiquetas think y el soporte de herramientas permiten planificar y ejecutar tareas multi-paso en un entorno controlado.
- Chat y resumen offline en dispositivos con poca memoria: al ocupar un archivo GGUF de unos 1,3 GB en IQ4_XS, el modelo funciona en portátiles con 8 GB de RAM.
- Evaluación comparativa de fusiones: sirve para investigadores que desean reproducir los benchmarks de la model card sin necesidad de infraestructura de GPU.
- Base para post-entrenamiento ligero: su licencia Apache-2.0 y su tamaño lo hacen apto para ajuste fino (LoRA) en hardware de consumo.

## Benchmarks y rendimiento

Los datos proceden de la model card del modelo base (pre-cuantización) y comparan el modelo base con la fusión UniMerge:

| Benchmark | Base | UniMerge | Δ vs Base |
|---|---:|---:|---:|
| MMMU | 36,00 | 48,56 | +12,56 |
| BBH | 37,78 | 42,96 | +5,18 |
| MMBench-EN | 82,30 | 85,80 | +3,50 |
| C-Eval | 54,09 | 57,21 | +3,12 |
| HallusionBench | 68,03 | 69,72 | +1,69 |
| ARC-Challenge | 80,46 | 81,57 | +1,11 |
| Promedio común-8 | 59,78 | 64,30 | +4,53 |
| GSM8K | 20,70 | 79,76 | +59,06 |
| MMLU | 33,47 | 69,82 | +36,35 |
| ThaiOCRBench | 28,33 | 49,73 | +21,40 |
| TurkishOCR-Bench | 79,37 | 93,37 | +14,00 |
| olmOCR-Bench | 46,96 | 49,15 | +2,19 |
| MATH-500 | 12,00 | 65,80 | +53,80 |
| GPQA-Diamond | 4,55 | 38,89 | +34,34 |
| LiveCodeBench | 1,71 | 15,43 | +13,72 |
| Promedio especialistas (8 benchmarks) | 28,39 | 57,74 | +29,36 |

No se han publicado resultados de benchmarks para la versión cuantizada IQ4_XS en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,2-1,5 GB con IQ4_XS (el archivo del repo ocupa 1,4 GB en su totalidad), sin contar el overhead del runtime.
- GPU recomendadas: no se especifican; por tamaño cabe en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y en GPUs de数据中心 como A100 o H100 con holgura.
- Cabe en GPU de consumo: sí, prácticamente cualquier GPU con 4 GB de VRAM o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también es posible cargarlo en transformers con la librería adecuada si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles; dependen de la GPU, la longitud de contexto y el backend.
- También puede ejecutarse en CPU con 8 GB de RAM o en Apple Silicon mediante Metal.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Uni-Merge-Qwen3.5-2B-General-10in1 (este, GGUF IQ4_XS) | ~1,94 B / 2,27 B | no disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (modelo base de linaje) | ~2 B | no disponible | Apache-2.0 | Hugging Face |
| inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1 (pesos completos) | ~2,27 B | no disponible | Apache-2.0 | Hugging Face |
| ggufvault/Uni-Merge-Qwen3.5-2B-General-10in1-GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | ~2,27 B | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; un modelo fusionado de varios especialistas puede heredar sesgos dispares de las fuentes.
- Riesgo de alucinación: no cuantificado; los modelos de menos de 3 B presentan mayor propensión a fabricar datos, especialmente en razonamiento matemático y código.
- Limitaciones de idioma: solo inglés y chino; el soporte de castellano no está declarado.
- Limitaciones de contexto: la longitud de contexto no se indica en la información disponible; no conviene asumir más de 4096 tokens sin comprobación empírica.
- Restricciones de licencia: Apache-2.0 permite uso comercial; sin embargo, las licencias de los modelos de los que procede la fusión (Qwen) pueden imponer condiciones adicionales que no aparecen recogidas en este repositorio.
- La cuantización IQ4_XS introduce pérdida de precisión y puede degradar la coherencia en tareas sensibles al detalle; la model card no incluye métricas de calidad post-cuantización.
- La arquitectura se etiqueta como multimodal en los tags, pero la disponibilidad del codificador visual en el formato GGUF no está confirmada en la información disponible.
- Puede necesitar el uso correcto de la plantilla embedded y de los tokens de parada (im_end, im_start) para evitar generaciones truncadas.
- No se han publicado resultados de benchmarks para esta versión cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-2B-General-10in1-i1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Linaje Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Repo hermano de cuantizaciones estáticas: https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-2B-General-10in1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
