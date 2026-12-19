# alexLam03/OvisOCR3-6bit-mlx

## Resumen

OvisOCR3-6bit-mlx es una conversión cuantizada a 6 bits del modelo ATH-MaaS/OvisOCR3, un modelo unificado de OCR y comprensión de documentos de 0,8B de parámetros, afinado a partir de Qwen/Qwen3.5-0.8B (arquitectura `qwen3_5`). La conversión la firma alexLam03 y está pensada para ejecutarse en MLX, el framework de Apple para inferencia en silicio propio (series M de Apple), con el objetivo de habilitar el procesamiento de documentos en dispositivos iOS y macOS.

El checkpoint aplica cuantización afín de 6 bits con tamaño de grupo 64 al modelo de lenguaje (incluida la capa de embeddings y la LM head), manteniendo la torre de visión en BF16. El resultado pesa 813 MB en disco frente a los 1,71 GB del original en BF16, con 7,63 bits efectivos por peso, lo que reduce sustancialmente los requisitos de memoria para ejecución local.

Su relevancia radica en que permite desplegar un modelo especializado en extracción de texto, tablas, fórmulas y estructura de documentos en hardware de consumo Apple sin necesidad de GPU dedicada, manteniendo una fidelidad de salida verificada idéntica al original en BF16 para decodificación greedy sobre una página de prueba sintética.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5` (transformer multimodal, modelo base Qwen/Qwen3.5-0.8B) |
| Parametros totales | 0,8B (según model card del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit afín, group size 64 (7,63 bits efectivos por peso); torre de visión en BF16 |
| Idiomas soportados | en, ru, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), un solo shard de 813 MB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `qwen3_5` de Qwen, un transformer multimodal que combina un modelo de lenguaje con una torre de visión para tareas de imagen-a-texto. Sobre esa base, ATH-MaaS realizó un ajuste fino específico para OCR y comprensión de documentos, dando lugar a OvisOCR3. La conversión de alexLam03 no reentrena el modelo, sino que aplica cuantización afín de 6 bits con group size 64 únicamente al componente de lenguaje, dejando la torre de visión en BF16 para preservar la calidad de la extracción visual.

La conversión se realizó con mlx-vlm 0.8.5 (MLX 0.33.0) sobre la revisión `5836ee09721235682afe7229595b688e7ba750bb` del modelo base. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el afinado original.

## Capacidades

- Generación de texto a partir de imágenes: OCR de texto impreso y manuscrito en inglés, ruso y chino.
- Reconocimiento de fórmulas matemáticas con salida en LaTeX.
- Extracción de estructura de documentos: tablas en HTML, listas numeradas, encabezados y párrafos.
- Conversión de páginas a Markdown (`document_markdown`) y a salida estructurada (`document_structured`).
- Análisis de layout de documentos (`document_layout`).
- OCR de regiones específicas (`region_ocr`) y OCR plano (`plain_ocr`).
- Modo conversacional con soporte de chat template (etiquetas think, desactivables mediante `enable_thinking=False`).
- Procesamiento de vídeo (incluye `video_preprocessor_config.json` en el repositorio).

## Casos de uso

- Digitalización de documentos en dispositivos Apple: el checkpoint está optimizado para MLX y cabe en 813 MB, por lo que puede ejecutarse en un iPhone o Mac con memoria unificada sin GPU dedicada, convirtiendo páginas escaneadas a Markdown directamente en el dispositivo.
- Extracción de tablas de informes financieros: mediante el prompt `document_markdown` el modelo genera tablas HTML a partir de imágenes de páginas, útil para pipelines de ingesta de documentos contables.
- Reconocimiento de fórmulas en artículos científicos: el prompt `formula_recognition` produce LaTeX a partir de ecuaciones impresas, adecuado para digitalizar literatura técnica en ruso, inglés o chino.
- Procesamiento de documentos multilingües: al soportar en, ru y zh, es apto para archivos administrativos o técnicos en esos tres idiomas sin cambiar de modelo.
- Análisis de layout para sistemas de gestión documental: el prompt `document_layout` permite segmentar una página en regiones (títulos, párrafos, tablas) antes de aplicar OCR selectivo.
- Aplicaciones de accesibilidad en iOS/macOS: lectura en voz alta de documentos escaneados en tiempo real gracias a la inferencia local en MLX sin conexión a red.
- Integración en servidor local con `mlx_vlm.server`: despliegue de un endpoint HTTP en una máquina Apple para servir OCR a otras aplicaciones de la red local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios en la información disponible para este checkpoint cuantizado. La model card indica que el modelo base en BF16 reporta cifras de MDPBench y OmniDocBench, pero no se incluyen en la información proporcionada.

La única medición disponible es una comprobación cualitativa del autor: sobre una página sintética en ruso/inglés con encabezado, dos párrafos, una tabla, una fórmula y una lista numerada, la salida `document_markdown` de 253 tokens fue idéntica entre el checkpoint de 6 bits y el original en BF16 con decodificación greedy. El tiempo de generación en un Apple M4 Pro fue de 5,4 s para el modelo de 6 bits frente a 3,4 s para BF16, en una única página y sin benchmark controlado, por lo que debe tratarse como indicativo.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint pesa 813 MB en disco; en ejecución en MLX se requiere memoria unificada suficiente para pesos más activaciones y KV cache, no disponible como cifra exacta.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4), incluido el M4 Pro citado en la model card.
- No está diseñado para GPU NVIDIA; la cuantización y el formato son específicos de MLX.
- Cabe en dispositivos de consumo Apple con 8 GB o más de memoria unificada, incluidos iPhone y iPad recientes según el autor (app LamoMLX para iOS y macOS).
- Opciones de despliegue: mlx-vlm >= 0.3.12 (probado con 0.8.5) mediante API Python (`load`, `generate`) o servidor HTTP con `mlx_vlm.server`.
- Latencia estimada: 5,4 s para una página de 253 tokens de salida en M4 Pro (medición única, indicativa).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| OvisOCR3-6bit-mlx (este) | 0,8B | no disponible | MLX safetensors 6-bit | Apache-2.0 | Apple Silicon |
| ATH-MaaS/OvisOCR3 (BF16) | 0,8B | no disponible | safetensors BF16 | Apache-2.0 | GPU/CPU genérica |
| Qwen/Qwen3.5-0.8B | 0,8B | no disponible | safetensors | no disponible | GPU/CPU genérica |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La precisión sobre documentos escaneados reales no se midió en esta conversión; la model card remite a las cifras de MDPBench y OmniDocBench del modelo base en BF16.
- La cuantización a 6 bits puede degradar la calidad en casos límite no cubiertos por la prueba sintética del autor.
- Solo se declaran tres idiomas (en, ru, zh); el rendimiento en castellano no está verificado.
- Los prompts oficiales incluidos en `prompts/` definen el contrato de salida y deben usarse literalmente; modificarlos puede alterar el formato de salida.
- Requiere mlx-vlm >= 0.3.12; versiones anteriores no reconocen la arquitectura `qwen3_5`.
- El orden de entrada debe ser imagen primero y luego texto, con thinking desactivado y decodificación greedy (temperature 0.0) para reproducir el comportamiento esperado.
- Licencia Apache-2.0 permite uso comercial, pero el autor original de los pesos, prompts y tokenizer es ATH-MaaS y debe respetarse la atribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un checkpoint recién publicado sin validación comunitaria extensa.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/alexLam03/OvisOCR3-6bit-mlx
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR3
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Aplicación LamoMLX: https://github.com/AlexandrLm/LamoMLX
