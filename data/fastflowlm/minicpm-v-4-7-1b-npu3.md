# FastFlowLM/MiniCPM-V-4.7-1B-NPU3

## Resumen

MiniCPM-V-4.7-1B-NPU3 es una conversión de pesos del modelo multimodal openbmb/MiniCPM-V-4.7-1B (revisión `ad9bf379feb71204c888b22923d63322452407f9`) realizada por FastFlowLM para su despliegue en aceleradores NPU3 (aie_next) de AMD mediante el runtime FastFlowLM. El modelo original es un MLLM de aproximadamente 1.000 millones de parámetros desarrollado por OpenBMB, orientado a comprensión de imagen única, múltiples imágenes y vídeo en dispositivos con recursos limitados.

La relevancia de esta variante es de despliegue: los archivos están en el formato propietario `.q4nx` de FastFlowLM, con proyecciones del LLM, `lm_head` y el codificador visual en BF16, convertidos desde el checkpoint original. No es cargable con `transformers` pese a declarar esa librería en los metadatos; debe usarse con el runtime FastFlowLM.

El modelo base destaca por su densidad de capacidades por parámetro: según la model card, en modo Instruct supera a Qwen3.5 0.8B tanto en puntuación global como en eficiencia de inferencia, y emplea compresión temprana de tokens visuales dentro del ViT (técnica de LLaVA-UHD v4) con compresión mixta 4x/16x.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM `qwen3_5_text` + torre de visión ViT con compresión intra-ViT temprana) |
| Parametros totales | ~1B (variante 1B del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `.q4nx` (formato propietario de FastFlowLM); el modelo base ofrece GGUF, BNB, AWQ, GPTQ y FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.q4nx` (FastFlowLM); no cargable por `transformers` |

## Arquitectura y entrenamiento

El modelo combina un LLM denominado `qwen3_5_text` con un codificador visual que aplica compresión temprana de tokens dentro del propio ViT, inspirada en LLaVA-UHD v4, reduciendo el cómputo en las capas posteriores del encoder. Soporta compresión mixta de tokens visuales 4x/16x, lo que permite ajustar el equilibrio entre detalle visual y coste de inferencia según la tarea.

En esta conversión de FastFlowLM, las proyecciones del LLM, la `lm_head` y la torre de visión se mantienen en BF16, partiendo del checkpoint BF16 original. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. El modelo base incorpora además un método de ajuste fino denominado Self-Replay Fine-Tuning (SRFT), orientado a extender capacidades con bajo coste y reduciendo el olvido catastrófico.

## Capacidades

- Comprensión de imagen única, múltiples imágenes y vídeo (pipeline `image-text-to-text`).
- Generación de texto conversacional a partir de entradas visuales.
- Compresión configurable de tokens visuales (4x/16x) para balancear detalle y coste.
- Ejecución en dispositivo (on-device) en iOS, Android y HarmonyOS, y soporte day-0 en plataformas de Rockchip, Houmo, Intel, AMD y Arm.
- Compatibilidad con frameworks de inferencia del modelo base: SGLang, vLLM, llama.cpp y Ollama.
- Compatibilidad con frameworks de ajuste fino: SWIFT y LLaMA-Factory.
- Soporte de tool calling, agentes o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Asistente visual en portátiles con NPU AMD: el modelo se ejecuta mediante FastFlowLM sobre NPU3 (aie_next), permitiendo descripción de imágenes y preguntas y respuestas visuales sin depender de la GPU ni de la nube.
- Accesibilidad en dispositivos móviles: integrado en apps iOS, Android o HarmonyOS para leer en voz alta contenido de capturas o fotografías, aprovechando el tamaño de 1B parámetros.
- Digitalización de documentos y recibos: extracción de texto y campos estructurados de fotografías de documentos; el proyecto MiniCPM-OCR del mismo ecosistema reporta resultados SOTA en Real5-OmniDocBench y OCRBench v2.
- Moderación de contenido visual en el borde: clasificación y descripción de imágenes subidas por usuarios en un servicio local antes de reenviarlas, reduciendo latencia y coste de red.
- Análisis de vídeo de corta duración en local: resumen de clips grabados por cámaras domésticas o de vigilancia, con compresión 16x de tokens visuales para reducir el coste por fotograma.
- Prototipado de agentes multimodales: uso del modelo base con vLLM o SGLang para construir pipelines de pregunta-respuesta sobre imágenes en entornos de desarrollo, y posterior despliegue en NPU con la conversión de FastFlowLM.
- Fine-tuning de dominio con SWIFT o LLaMA-Factory sobre el checkpoint original, por ejemplo para clasificación de defectos industriales a partir de imágenes.

## Benchmarks y rendimiento

La model card incluye gráficas comparativas (frontera rendimiento-eficiencia y rendimiento global del 1B en modo Instruct) pero no publica cifras numéricas en texto. La única afirmación cuantitativa disponible es que el 1B en modo Instruct supera a Qwen3.5 0.8B en puntuación global y en eficiencia de inferencia.

| Modelo | Resultado reportado |
|---|---|
| MiniCPM-V 4.7 1B (Instruct) | Supera a Qwen3.5 0.8B en puntuación global y eficiencia (sin cifras) |
| Qwen3.5 0.8B | Referencia de comparación (sin cifras) |

No se han publicado resultados numéricos de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con ~1B parámetros en BF16 el peso ronda los 2 GB; el repositorio ocupa 3,1 GB, coherente con pesos BF16 más el formato `.q4nx`.
- GPU recomendadas: no aplica para esta variante, diseñada para NPU3 (aie_next) de AMD mediante FastFlowLM.
- Cabe en GPU de consumo: el modelo base de 1B sí es apto para GPUs de consumo, pero esta conversión `.q4nx` no es cargable por `transformers` ni por los runtimes estándar.
- Opciones de despliegue: FastFlowLM (runtime obligatorio para esta variante). El modelo base soporta vLLM, SGLang, llama.cpp, Ollama y despliegue en iOS, Android y HarmonyOS.
- Latencia y throughput: no disponibles. La model card afirma mejor eficiencia de inferencia que Qwen3.5 0.8B sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V 4.7 1B (este, NPU3) | ~1B | no disponible | Imagen, multi-imagen, vídeo | Apache-2.0 | `.q4nx` para FastFlowLM |
| openbmb/MiniCPM-V-4.7-1B | ~1B | no disponible | Imagen, multi-imagen, vídeo | Apache-2.0 | `transformers`, GGUF, AWQ, GPTQ, FP8 |
| Qwen3.5 0.8B | ~0.8B | no disponible | no disponible | no disponible | no disponible |

Según la model card, el 1B de MiniCPM-V 4.7 supera a Qwen3.5 0.8B en puntuación global y eficiencia de inferencia en modo Instruct; no se aportan cifras.

## Limitaciones y advertencias

- Los pesos están en formato `.q4nx` y no son cargables con `transformers`, aunque los metadatos declaren `library_name: transformers`. Requiere el runtime FastFlowLM.
- Es una conversión de terceros (FastFlowLM), no un checkpoint oficial de OpenBMB; la revisión base está fijada a `ad9bf379feb71204c888b22923d63322452407f9`.
- Licencia Apache-2.0 heredada del modelo original; se debe conservar el archivo `LICENSE` del modelo base.
- No se especifican idiomas soportados ni longitud de contexto, lo que dificulta evaluar su idoneidad para casos multilingües o de contexto largo.
- Riesgo de alucinación en descripciones visuales y OCR: no hay métricas publicadas en texto para cuantificarlo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia comunitaria de uso en producción.
- La cuantización a 4 bits del formato `.q4nx` puede degradar la precisión respecto al checkpoint BF16 original, especialmente en tareas de OCR fino.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FastFlowLM/MiniCPM-V-4.7-1B-NPU3
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- Variante DSpark: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-DSpark
- FastFlowLM (GitHub): https://github.com/FastFlowLM/FastFlowLM
- MiniCPM-V (GitHub): https://github.com/openbmb/MiniCPM-V
- Documentación de MiniCPM-V 4.7: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/minicpm_v4dot7_en.md
- Documentación de despliegue: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/deployment_en.md
- API: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/api.md
- Cookbook: https://github.com/OpenSQZ/MiniCPM-V-CookBook
- Demo: https://huggingface.co/spaces/openbmb/MiniCPM-V-4.7-Demo
- MiniCPM-OCR: https://github.com/OpenBMB/MiniCPM-OCR
- LLaVA-UHD v4: https://github.com/THUMAI-Lab/LLaVA-UHD-v4
- Blog sobre SRFT: https://openbmb.cn/en/blog/self-replay-fine-tuning
