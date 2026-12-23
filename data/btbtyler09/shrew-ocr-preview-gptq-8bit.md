# btbtyler09/shrew-ocr-preview-GPTQ-8bit

## Resumen

`shrew-ocr-preview-GPTQ-8bit` es una cuantización de 8 bits con GPTQ del modelo vision-language `shrew-ocr-preview` v0.6, publicada por el usuario `btbtyler09`. El modelo original está construido sobre `ibm-granite/granite-vision-5.0-4b` (Apache-2.0) y está orientado a inteligencia documental: OCR, extracción estructurada de tablas y fórmulas, y generación de texto a partir de imágenes para pipelines de RAG.

La cuantización aplica GPTQ de 8 bits, grupo de tamaño 32 y esquema simétrico sobre las 280 capas lineales del modelo de lenguaje; la torre de visión y los proyectores se mantienen en bf16. El resultado es un checkpoint de 30,9 GB pensado para servirse con vLLM, con una receta de despliegue explícita para GPUs AMD MI100 (gfx908) en configuración tensor-parallel de 4.

Su relevancia radica en que ofrece una alternativa abierta y de licencia permisiva para tareas de extracción estructurada sobre documentos, con un servidor complementario (`shrew-server`) que convierte PDFs en salida estructurada. El modelo está etiquetado únicamente en inglés y su ventana de contexto en la receta de despliegue se fija en 32 768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en `ibm-granite/granite-vision-5.0-4b` (transformer con torre de visión y proyectores) |
| Parametros totales | No disponible (el recuento publicado no está verificado; no debe inferirse el tamaño a partir de los pesos) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | 32 768 tokens (según `--max-model-len 32768` en la receta de despliegue) |
| Tipos de cuantizacion | GPTQ 8 bits, group size 32, simétrico; 280 capas lineales del LM cuantizadas, torre de visión y proyectores en bf16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 30,9 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint `shrew-ocr-preview` v0.6, que a su vez se apoya en `ibm-granite/granite-vision-5.0-4b`. La arquitectura combina una torre de visión (mantenida en bf16 tras la cuantización) con proyectores multimodales y un modelo de lenguaje de 280 capas lineales cuantizadas a 8 bits mediante GPTQ con grupo de 32 y cuantización simétrica. El pipeline declarado es `image-text-to-text`.

La model card documenta el origen de los datos de entrenamiento: pasajes y páginas originales de libros de OpenStax (Rice University) bajo licencia CC BY 4.0, usados como prosa en renders sintéticos de documentos y como imágenes de página rasterizadas a 200 dpi para un conjunto de entrenamiento de tablas y fórmulas. Se excluyeron las obras con licencia CC BY-NC-SA y las figuras con créditos de terceros. No se detalla el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

Como innovación técnica destacable, la cuantización incluye una corrección específica de zero-point para W8A16 en gfx908, que requiere una imagen concreta de vLLM ROCm (`btbtyler09/vllm-rocm-gfx908:v0.28.0rc10.dev-q38fn-w8a16fix`); las compilaciones anteriores fallan al cargar con un error de forma de `qzeros`.

## Capacidades

- Generación de texto a partir de imágenes (`image-text-to-text`), con foco en documentos.
- OCR y reconocimiento de texto impreso en páginas de documentos.
- Extracción estructurada de tablas, fórmulas y contenido con layout complejo.
- Generación de descripciones, títulos, resúmenes y palabras clave para fragmentos documentales (según la atribución de datos de la model card).
- Integración en pipelines de RAG mediante el servidor complementario `shrew-server` (conversión de PDF a salida estructurada vía `POST /v1/convert`).
- Conversacional en modo multimodal (etiqueta `conversational`), con una única imagen por prompt en la receta recomendada (`--limit-mm-per-prompt '{"image":1}'`).
- Soporte multilingüe: limitado a inglés según la etiqueta de idioma.
- No se documenta soporte de tool calling, function calling, agentes o modo de razonamiento extendido en la información disponible.

## Casos de uso

- Digitalización de PDFs con estructura compleja: el modelo recibe páginas rasterizadas y devuelve texto, tablas y fórmulas en formato estructurado, adecuado para libros técnicos y materiales académicos como los usados en su entrenamiento.
- Construcción de bases de conocimiento para RAG: combinado con `shrew-server`, convierte documentos PDF en fragmentos con títulos, resúmenes y palabras clave listos para indexar en un sistema de recuperación.
- Extracción de tablas de informes financieros o científicos: la ventana de 32 768 tokens permite procesar páginas densas y mantener contexto suficiente para tablas de gran extensión.
- Procesamiento de documentación técnica y manuales: el modelo puede extraer procedimientos, especificaciones y diagramas descritos en texto para alimentar sistemas de soporte interno.
- Enriquecimiento de archivos documentales: generación automática de metadatos (títulos, resúmenes, keywords) sobre corpus escaneados, reduciendo el trabajo manual de catalogación.
- Pipelines de OCR en producción sobre infraestructura AMD: la receta oficial para 4x MI100 con vLLM y tensor-parallel 4 permite desplegar el modelo en clústeres ROCm sin depender de GPUs NVIDIA.
- Extracción de fórmulas matemáticas de material educativo: el entrenamiento con páginas de OpenStax de álgebra, física y química lo hace adecuado para digitalizar contenido STEM con notación matemática.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la tarjeta principal de `shrew-ocr-preview` para resultados y ajustes, pero esos datos no están incluidos en la información proporcionada.

## Requisitos de hardware

- El repositorio ocupa 30,9 GB en disco; el checkpoint cuantizado a 8 bits requiere VRAM proporcional a ese tamaño más las cachés de atención y los buffers de activación.
- La receta oficial recomienda 4x AMD MI100 (gfx908) con `--tensor-parallel-size 4`, `--dtype half`, `--max-model-len 32768`, `--gpu-memory-utilization 0.88` y backend de atención `TRITON_ATTN`.
- No se proporciona una estimación de VRAM para una sola GPU ni se indica si cabe en GPUs de consumo (RTX 4090, etc.); con 30,9 GB de pesos, una GPU de 24 GB no sería suficiente sin cuantización adicional.
- Opciones de despliegue documentadas: vLLM (imagen ROCm específica `btbtyler09/vllm-rocm-gfx908:v0.28.0rc10.dev-q38fn-w8a16fix` para gfx908) y `shrew-server` 0.6.0 o superior como capa de servicio.
- No se documentan latencia ni throughput estimados.
- La receta desactiva el prefix caching (`--no-enable-prefix-caching`) y limita a una imagen por prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| shrew-ocr-preview-GPTQ-8bit | No disponible (base 4B según `granite-vision-5.0-4b`) | 32 768 tokens | Apache-2.0 | Cuantización GPTQ 8 bits para vLLM; solo inglés; foco en OCR y extracción estructurada |
| shrew-ocr-preview (v0.6) | No disponible | No disponible | Apache-2.0 | Modelo original sin cuantizar; misma base y datos de entrenamiento |
| ibm-granite/granite-vision-5.0-4b | 4B (según el nombre del checkpoint base) | No disponible | Apache-2.0 | Modelo base de propósito general vision-language; no especializado en OCR documental |
| Alternativas OCR/VLM open source (p. ej. Qwen2-VL, InternVL) | No disponible en la información proporcionada | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Idioma: el modelo está etiquetado únicamente en inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Una sola imagen por prompt en la configuración recomendada (`--limit-mm-per-prompt '{"image":1}'`), lo que limita el procesamiento de documentos de varias páginas en una misma llamada.
- El prefijo caching está desactivado en la receta oficial, lo que puede afectar al throughput en cargas con prompts repetidos.
- Dependencia de una imagen concreta de vLLM ROCm para gfx908; versiones anteriores fallan al cargar por un error de forma en `qzeros`.
- La cuantización GPTQ de 8 bits puede introducir degradación en tareas de extracción fina (fórmulas, tablas densas) respecto al modelo original; no se publican métricas comparativas en la información disponible.
- Riesgo de alucinación inherente a los modelos generativos aplicados a OCR: el modelo puede completar texto o estructuras ausentes en la imagen, por lo que se recomienda validación en flujos críticos.
- Los datos de entrenamiento proceden de un conjunto acotado de libros de OpenStax (CC BY 4.0), lo que puede sesgar el rendimiento hacia dominios académicos y layout de libro de texto frente a formularios, facturas o documentos manuscritos.
- El recuento de parámetros no está verificado; no deben inferirse requisitos de VRAM a partir de él.
- Licencia Apache-2.0 permisiva para uso comercial, pero deben respetarse las atribuciones de los datos de entrenamiento CC BY 4.0 descritas en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/btbtyler09/shrew-ocr-preview-GPTQ-8bit
- Modelo base: https://huggingface.co/btbtyler09/shrew-ocr-preview
- Modelo base original: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- Servidor complementario: https://github.com/btbtyler09/shrew-server
- Imagen vLLM ROCm para gfx908: `btbtyler09/vllm-rocm-gfx908@sha256:b6bafc292bee12ee04e2c6631c629463129fdb64b7cd77d8d19997dd70942d3e`
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- OpenStax: https://openstax.org/details/books/algebra-and-trigonometry (y resto de títulos listados en la model card)
