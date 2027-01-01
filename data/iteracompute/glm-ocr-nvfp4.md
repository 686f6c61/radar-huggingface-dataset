# IteraCompute/GLM-OCR-NVFP4

## Resumen
GLM-OCR-NVFP4 es una cuantización de pesos en formato NVFP4 (perfil W4A16 de `compressed-tensors`) del modelo `zai-org/GLM-OCR`, un modelo de visión-lenguaje especializado en OCR y comprensión de documentos. La publica IteraCompute, un tercero que no es el autor original del modelo base, y está pensada para despliegues en GPUs de borde con 2-4 GB de VRAM. La cuantización reduce los pesos de 2,47 GiB (BF16) a 1,77 GiB, un 28,3 % menos, manteniendo en BF16/FP32 las capas sensibles (torre de visión, merger, embeddings, `lm_head` y normalizaciones).

El modelo resuelve tareas de lectura y extracción de información de imágenes de documentos: reconocimiento de texto, transcripción de tablas o formularios y comprensión imagen-texto conversacional. Está etiquetado en Hugging Face con el pipeline `image-text-to-text` y los idiomas inglés y chino, lo que lo limita a esas dos lenguas.

La relevancia actual radica en que permite ejecutar un VLM de OCR en portátiles y GPUs de borde sin servidor, con licencia MIT heredada del upstream. No obstante, no hay benchmarks ni validaciones de precisión tarea a tarea más allá de la SQNR de reconstrucción de pesos, por lo que debe evaluarse en el caso de uso concreto antes de producción.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el modelo base `zai-org/GLM-OCR` es un modelo de visión-lenguaje `GlmOcrForConditionalGeneration` (transformer multimodal con torre visual) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 W4A16 (`compressed-tensors`); 102 matrices lineales cuantificadas (0,27 GiB empaquetados) y 1,50 GiB de módulos sensibles en BF16/FP32 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (1 shard; 1,90 GB en disco / 1,77 GiB de pesos) |

## Arquitectura y entrenamiento
No se dispone de información detallada sobre el entrenamiento del modelo base en la documentación proporcionada. El upstream es `zai-org/GLM-OCR`, un modelo `GlmOcrForConditionalGeneration` de arquitectura multimodal con torre visual (`model.visual.*`) y capacidad conversacional, orientado a OCR y comprensión de documentos.

IteraCompute ha aplicado una cuantización consciente de la arquitectura: cuantifica 102 matrices lineales a NVFP4 W4A16 mediante `compressed-tensors`, mientras preserva byte a byte la torre visual, el merger/downsample de visión, los embeddings, el `lm_head` y las normalizaciones en BF16/FP32. La reconstrucción de pesos medida presenta una SQNR media de 20,443 dB (mínima 20,42 dB, equivalente a un RMSE del 9,50 %). El autor no declara si hubo RLHF o DPO en el upstream. No consta proceso de destilación ni de decodificación especulativa asociado a esta cuantización.

## Capacidades
- Generación de texto a partir de imágenes (image-text-to-text) y comprensión de documentos.
- OCR: reconocimiento y transcripción de texto en imágenes.
- Extracción de información estructurada de documentos (formularios, tablas, facturas), según la propuesta de la etiqueta `document-understanding`.
- Conversación multimodal multi-turno (`conversational`).
- Soporte multilingüe limitado a inglés y chino.
- Perfil de pesos optimizado para edge-ai con cuantización NVFP4 compatible con vLLM.
- No se documentan tool calling, function calling ni modo de razonamiento (etiquetas think) en la información proporcionada.

## Casos de uso
- Digitalización de archivo documental: el modelo puede transcribir lotes de escaneos en una GPU de borde, reduciendo la necesidad de enviar datos a la nube gracias a sus pesos de 1,77 GiB.
- Extracción de datos de facturas y recibos: se puede usar en un pipeline que pase la imagen y pida campos concretos en inglés o chino, útil para contabilidad automatizada con equipo local.
- Procesamiento de pasaportes, DNI y formularios: la preservación en BF16 de la torre visual mantiene la lectura de texto pequeño, adecuada para entornos de verificación documental con GPU modesta.
- Asistente de accesibilidad en dispositivo: lectura de documentos o etiquetas mediante una laptop con GPU integrada, usando vLLM o transformers para inferencia local.
- Indexación de repositorios de PDF escaneados: el modelo puede alimentar un sistema de búsqueda o RAG que convierta imágenes de páginas en texto antes de mandar los fragmentos a un motor de búsqueda vectorial.
- Automatización de atención al cliente bancaria o administrativa: interpretación de capturas de comprobantes enviados por usuarios en conversaciones multi-turno, con contexto confidencial que no sale del entorno local.
- Integración en aplicaciones de escritorio: al ser safetensors con `compressed-tensors`, puede cargarse en un asistente de escritorio tipo IteraBot para lectura de documentos sin conexión.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tarea en la información disponible. El model-index declara una lista `results` vacía y el autor indica explícitamente que no se afirma ninguna reclamación de precisión tarea a tarea más allá del upstream.

| Métrica | Valor |
|---|---|
| SQNR media de reconstrucción de pesos | 20,443 dB |
| SQNR mínima | 20,42 dB |
| RMSE equivalente | 9,50 % |
| Huella de pesos | 1,77 GiB (1,90 GB, -28,3 % frente a BF16) |
| Matrices cuantificadas | 102 |
| Verificación NaN/Inf | Cero valores detectados |

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 2-3 GB de pesos más activaciones y cache KV, por lo que se ha diseñado para una GPU de borde de 2-4 GB.
- GPU recomendadas: GPU de borde o portátiles con 2-4 GB; no se recomienda ni se indica compatibilidad con A100, H100 ni RTX 4090, ya que son sobredimensionadas para este tamaño.
- ¿Cabe en consumer GPU?: sí, según el autor, en GPUs de 2-4 GB; el formato NVFP4 está orientado a hardware que soporte FP4 o, en su defecto, simulación vía `compressed-tensors`.
- Opciones de despliegue: vLLM (etiqueta explícita), transformers (library_name `transformers`) y `compressed-tensors`; no se menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/GLM-OCR-NVFP4 (esta ficha) | No disponible | No disponible | safetensors NVFP4 `compressed-tensors` | MIT | Hugging Face, vLLM |
| zai-org/GLM-OCR | No disponible | No disponible | safetensors BF16 | MIT | Hugging Face |
| IteraCompute/GLM-OCR-MXFP4 | No disponible | No disponible | safetensors MXFP4 | MIT (heredada) | Hugging Face |

El autor compara exclusivamente con el modelo upstream BF16 (2,47 GiB) y con su variante MXFP4. No hay datos de benchmarks comparativos con otros modelos de OCR o VLM, por lo que no es posible establecer una comparativa de rendimiento con alternativas como Qwen-VL, LLaVA o PaddleOCR.

## Limitaciones y advertencias
- Riesgo de alucinación no cuantificado: no hay evaluación de precisión tarea a tarea; el autor recomienda evaluar en el hardware destino antes de producción.
- La SQNR de 20,443 dB indica una reconstrucción aproximada de pesos; el impacto exacto en la precisión de OCR no está medido.
- Idiomas limitados a inglés y chino; no se declara soporte de español ni de otros idiomas europeos.
- Longitud de contexto no disponible, lo que impide garantizar el manejo de documentos muy largos o conversaciones extensas.
- La licencia MIT se hereda del upstream; conviene verificar los términos del modelo base `zai-org/GLM-OCR` antes de uso comercial.
- Es una cuantización de tercero (IteraCompute), no oficial de Zhipu AI; la reproducibilidad depende de la revisión fijada del upstream (`2e85a62840ccac27daa451df36c736c4636b8628`).
- El README enlaza servicios de pago de IteraCompute (API con comisión de pago del 8 %); su uso no es obligatorio para ejecutar los pesos, pero conviene distinguir esos servicios de la licencia MIT del modelo.
- El formato NVFP4 requiere hardware o software compatible; en GPUs sin soporte FP4 nativo puede no rendir o no cargar correctamente.
- No se documenta soporte de tool calling ni modo de razonamiento, por lo que no es adecuado para flujos de agentes complejos sin trabajo adicional.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/IteraCompute/GLM-OCR-NVFP4
- Modelo base: https://huggingface.co/zai-org/GLM-OCR
- Variante MXFP4: https://huggingface.co/IteraCompute/GLM-OCR-MXFP4
- Hub de IteraCompute: https://huggingface.co/IteraCompute
- Librería compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Plataforma API de IteraCompute: https://iteracompute.com/
- Documentación de la API: https://iteracompute.com/docs.html
- IteraBot: https://iteracompute.com/harness/
- Releases de IteraBot: https://github.com/IteraCompute/IteraBot-Releases
- Nota: no se han encontrado papers ni demos adicionales en la información proporcionada.
