# 0x0xx/mt_slm_doc_parse-4b-general-v1

## Resumen

`mt_slm_doc_parse-4b-general-v1` es un modelo de visión-lenguaje especializado en el análisis de documentos, desarrollado por el usuario 0x0xx y publicado en Hugging Face. Su tarea principal es la conversión de imágenes de páginas en Markdown estructurado con cajas de bloque (block boxes), orientado a la arena de evaluación "Microtensor doc_parse-4b-general-v1".

El modelo parte de Qwen/Qwen3.5-4B (licencia Apache 2.0) y se ha obtenido mediante un ajuste supervisado con LoRA, cuyos pesos se han fusionado con el modelo base. El resultado es un checkpoint de unos 4.660 millones de parámetros en formato safetensors, con un tamaño de repositorio de 9,3 GB.

Su relevancia radica en su enfoque muy específico: no es un modelo generalista, sino una herramienta de extracción documental para pipelines de digitalización, donde la salida debe ser Markdown fiel a la estructura de la página, incluyendo la localización espacial de los bloques. La información pública disponible es mínima (una descarga y cero likes en el momento de la consulta), por lo que muchos datos técnicos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer multimodal visión-lenguaje, según `AutoModelForImageTextToText`) |
| Parametros totales | 4.659.865.088 (aproximadamente 4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Metodo de ajuste | LoRA SFT fusionado (`training/recipe.json`) |
| Arena | doc_parse-4b-general-v1 (Microtensor) |
| Tamano del repositorio | 9,3 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B, un transformer multimodal de visión-lenguaje que se carga con la clase `AutoModelForImageTextToText` de la librería `transformers`. La tarea declarada por el autor es `page image -> Markdown with block boxes`, es decir, recibe una imagen de página y produce Markdown con anotaciones de cajas de bloque.

El entrenamiento consistió en un ajuste supervisado (SFT) mediante LoRA sobre el modelo base, con posterior fusión de los adaptadores en los pesos principales. El repositorio incluye un directorio `training/` con el fichero `recipe.json`, que el autor indica como registro requerido por los validadores de la arena; no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Conversión de imágenes de páginas a Markdown estructurado.
- Generación de cajas de bloque (block boxes) asociadas a los elementos detectados en la página.
- Procesamiento multimodal: entrada de imagen y salida de texto.
- Capacidad de seguir instrucciones de formato propias de la tarea `doc_parse-4b-general-v1`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el repositorio no declara idiomas).
- Modo de razonamiento (thinking): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Digitalización de archivos administrativos: el modelo recibe la imagen de cada página escaneada y devuelve Markdown con la estructura de bloques, lo que permite indexar documentos históricos o expedientes sin transcripción manual.
- Extracción de tablas y listas en informes: al generar Markdown con cajas de bloque, se preserva la jerarquía visual de tablas y listas, facilitando su posterior conversión a HTML o JSON.
- Pipelines de OCR estructurado en producción: puede integrarse como etapa intermedia entre el escaneo y un sistema de búsqueda o RAG, sustituyendo a combinaciones de OCR plano más heurísticas de maquetación.
- Procesamiento de facturas y albaranes: la salida Markdown con bloques delimitados permite localizar campos (cabecera, líneas de detalle, totales) por su posición y estructura.
- Análisis de literatura científica: convierte páginas de artículos (columnas, figuras, pies) en Markdown con bloques, útil para construir corpus de investigación.
- Evaluación comparativa en la arena `doc_parse-4b-general-v1`: el modelo está pensado para ser puntuado en esa arena, por lo que sirve como referencia o baseline para medir mejoras en extracción documental.
- Preprocesado para modelos de lenguaje: la salida Markdown estructurada alimenta a un LLM posterior que responde preguntas sobre el documento sin necesidad de re-OCR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,66 B de parámetros en fp16 se requieren aproximadamente 9,3 GB solo de pesos, más memoria para el procesador de visión y el KV cache; en cuantización de 8 bits rondaría los 5 GB y en 4 bits unos 3 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para inferencia en fp16 con margen; RTX 4090 (24 GB) es suficiente en fp16 para una sola petición.
- Cabe en GPU de consumo: sí, en GPUs con 16 GB o más en fp16 (RTX 4080/4090, RTX 3090); en cuantización de 8 o 4 bits cabría en GPUs de 8-12 GB, aunque el autor no publica variantes cuantizadas.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` (método documentado por el autor); vLLM, TGI, llama.cpp u Ollama no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_doc_parse-4b-general-v1 | 4,66 B | no disponible | Imagen de página a Markdown con block boxes | Apache 2.0 | Hugging Face (0x0xx) |
| Qwen/Qwen3.5-4B (base) | aproximadamente 4 B | no disponible | Visión-lenguaje general | Apache 2.0 | Hugging Face (Qwen) |
| Alternativas especializadas en doc parsing de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa posible con la información disponible es frente a su modelo base Qwen3.5-4B: el finetune añade la especialización en extracción documental con block boxes, manteniendo el mismo tamaño (4,66 B) y licencia Apache 2.0. No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un finetune de Qwen3.5-4B hereda los sesgos del modelo base, pero el autor no documenta ninguno.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas de extracción documental existe riesgo de inventar texto o bloques no presentes en la imagen.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están declarados en el repositorio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B, también Apache 2.0 según la model card.
- Caveat de producción: el modelo es altamente especializado en la tarea `doc_parse-4b-general-v1`; no debe esperarse un comportamiento generalista fuera de ese dominio.
- Madurez del repositorio: con una sola descarga y cero likes en el momento de la consulta, no hay evidencia pública de uso en producción ni de validación externa.
- El directorio `training/` contiene ficheros de registro para validadores de la arena y no forma parte de la inferencia; no debe cargarse como pesos del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0x0xx/mt_slm_doc_parse-4b-general-v1
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Documentación de `AutoModelForImageTextToText` (transformers): https://huggingface.co/docs/transformers/model_doc/auto#transformers.AutoModelForImageTextToText
- Paper, blog o repositorio adicional: no disponible
