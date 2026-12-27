# ggufvault/Infinity-Parser3-Preview-i1-GGUF

## Resumen

Infinity-Parser3-Preview es un modelo de vision-lenguaje (VLM) de aproximadamente 2,21 mil millones de parámetros desarrollado por infly, orientado específicamente al parseo de documentos: extracción de texto con OCR, reconstrucción de maquetación a Markdown, análisis de gráficos y grounding de coordenadas. Deriva de la linea base Qwen/Qwen3.5-2B y emplea la arquitectura Qwen3_5ForConditionalGeneration, con torre visual y procesador multimodal (mmproj) en el ecosistema GGUF.

Esta ficha cubre la reedición cuantizada publicada por ggufvault: Infinity-Parser3-Preview-i1-GGUF, una build iMatrix generada con llama.cpp en perfiles IQ4_NL e IQ4_XS, pensada para inferencia local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. La relevancia de esta reedición está en que reduce un VLM de ~2,2B a un repo de 2,7 GB manteniendo el mmproj separado, lo que permite ejecutar OCR y document parsing en GPUs de consumo.

El modelo soporta chat multi-turno con plantilla ChatML (compatible con modo thinking y con tool calling mediante bloques `tool_call`) e ingesta de imágenes y vídeo a través de tokens especiales de visión. Su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-lenguaje) |
| Parametros totales | 2,21B segun la model card; 1.881.825.088 segun metadatos del Hub |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix, perfil de proteccion de tensores vlm_mmproj_sota); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo hermano ggufvault/Infinity-Parser3-Preview-GGUF |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos del modelo + fichero mmproj para la torre visual) |

## Arquitectura y entrenamiento

El modelo base es infly/Infinity-Parser3-Preview, un VLM construido sobre Qwen/Qwen3.5-2B con la clase Qwen3_5ForConditionalGeneration. La integración multimodal se realiza mediante tokens especiales `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`, de modo que las imágenes y los fotogramas de vídeo se insertan como segmentos en la secuencia de texto; la torre visual se distribuye aparte en el fichero mmproj dentro del formato GGUF. La plantilla de chat embebida (7.755 caracteres, lista para `--jinja`) emite bloques `<tool_call>` con el formato `<function=...>` y `<parameter=...>` cuando se le pasan herramientas.

La cuantizacion i1-GGUF se ha generado con llama.cpp aplicando una iMatrix ponderada y un perfil de proteccion de tensores denominado vlm_mmproj_sota. El corpus de calibracion es `vlm_multimodal`, una mezcla de sondas VLM de OCR, GUI y gráficos junto con Bartowski v5 y teknium/OpenHermes-2.5, orientada a prompts de maquetación OCR, análisis de gráficos, grounding por coordenadas y diálogo multimodal. No consta información sobre el número de tokens de preentrenamiento del modelo original, la composición del dataset de instrucción ni si hubo RLHF o DPO.

## Capacidades

- Extracción de texto por OCR y parseo de documentos con reconstrucción de estructura a Markdown.
- Comprensión de maquetación (tablas, encabezados, columnas) y de gráficos o diagramas.
- Grounding espacial y devolución de coordenadas sobre la imagen.
- Diálogo multimodal multi-turno con imágenes y vídeo interpolados en la conversación.
- Soporte de tool calling / function calling mediante bloques `tool_call` en plantilla ChatML.
- Plantilla "thinking-ready" de Qwen, compatible con modo de razonamiento cuando el prompt lo activa.
- Capacidad conversacional genérica en inglés y chino.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con flujo image-text-to-text de Transformers.

## Casos de uso

- Digitalización de archivo empresarial: pasar lotes de facturas, albaranes y contratos escaneados al modelo con el mmproj cargado para obtener Markdown estructurado con tablas reconstruidas, sustituyendo pipelines OCR + heurísticas frágiles.
- Extracción de tablas financieras: enviar páginas de balances o informes anuales y pedir la conversión a Markdown o CSV, aprovechando la calibración del modelo en prompts de maquetación OCR.
- Automatización de captura de recibos en una app móvil: un backend con llama.cpp u Ollama expone el endpoint image-text-to-text y devuelve importes y fechas en JSON, con coste marginal bajo al tratarse de un modelo cuantizado de 2,7 GB.
- Accesibilidad y lectura asistida: descripción en inglés o chino del contenido de una imagen o de un vídeo de varias escenas en una conversación multi-turno con seguimiento de preguntas de seguimiento.
- Agente documental con herramientas: usar el soporte de `tool_call` para encadenar extracción de un documento con llamadas a una base de datos o a un gestor de archivos, con la respuesta del tool reinyectada en el contexto.
- Grounding de coordenadas para automatización de GUI: analizar capturas de pantalla y devolver posiciones de controles, útil para agentes de navegador o RPA sobre interfaces de escritorio.
- Enriquecimiento de corpus para RAG: procesar PDFs y presentaciones en local antes de chunking e indexación vectorial, manteniendo los documentos dentro de la infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 2,7 GB, de modo que con IQ4_XS o IQ4_NL la inferencia cabe aproximadamente en 3 a 4 GB de VRAM teniendo en cuenta el fichero mmproj y la caché KV; el contexto efectivo dependerá de la ventana configurada, no especificada en la información disponible.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM es suficiente; RTX 3060 (12 GB), RTX 4070 y RTX 4090 permiten dejar margen para contextos largos o lotes de imágenes. Para servidores, A10G, L4, A100 y H100 son sobredimensionadas para este tamaño y solo se justifican por concurrencia.
- Cabe en GPU de consumo: sí, en GPUs de 6-8 GB o superiores con cuantización IQ4 y el mmproj cargado; también es viable en CPU con llama.cpp, a costa de mayor latencia.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card; el repo hermano de k-quants cubre Q8_0, Q6_K, Q5_K_M y Q4_K_M.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Infinity-Parser3-Preview-i1-GGUF | ~2,21B | No disponible | Parseo de documentos, OCR, VLM orientado a maquetación | Apache 2.0 | GGUF en HF (IQ4_NL, IQ4_XS) |
| ggufvault/Infinity-Parser3-Preview-GGUF | ~2,21B | No disponible | Misma tarea, cuantizaciones estáticas K-quant (Q8_0 a Q4_K_M) | Apache 2.0 | GGUF en HF |
| infly/Infinity-Parser3-Preview | ~2,21B | No disponible | Modelo base completo sin cuantizar | Apache 2.0 | Pesos originales en HF |
| Qwen/Qwen3.5-2B | ~2B | No disponible | LM de texto; linea base del anterior | No disponible | Pesos en HF |

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino: el rendimiento en castellano no está garantizado y no hay evidencia en la información proporcionada de calidad en otros idiomas.
- Es una cuantización de 4 bits (IQ4_NL, IQ4_XS): degradación previsible en OCR de texto pequeño, tablas densas y grounding fino de coordenadas frente a los pesos originales; conviene validar sobre el dominio real antes de producción.
- Riesgo de alucinación en campos ausentes o ilegibles: un VLM de este tamaño puede inventar celdas o importes en documentos borrosos; recomienda esquemas con validación posterior y detección de campos vacíos.
- La longitud de contexto no está documentada en la información disponible, lo que dificulta planificar el chunking de documentos extensos.
- Requiere cargar el fichero mmproj junto a los pesos del modelo; un despliegue que solo cargue el GGUF principal pierde por completo la capacidad visual.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación en producción.
- La etiqueta base_model_relation: quantized implica que la responsabilidad sobre sesgos y calidad del modelo subyacente recae en el autor original de infly/Infinity-Parser3-Preview.
- Aunque la licencia Apache 2.0 permite uso comercial, deben revisarse las condiciones heredadas del modelo base Qwen subyacente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Infinity-Parser3-Preview-i1-GGUF
- Modelo base: https://huggingface.co/infly/Infinity-Parser3-Preview
- Repo hermano con k-quants: https://huggingface.co/ggufvault/Infinity-Parser3-Preview-GGUF
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-2B
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Recursos de marca: https://huggingface.co/datasets/ggufvault/brand-assets
