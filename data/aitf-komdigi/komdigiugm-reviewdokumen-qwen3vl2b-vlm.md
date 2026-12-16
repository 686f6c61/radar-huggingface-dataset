# aitf-komdigi/KomdigiUGM-ReviewDokumen-Qwen3VL2B-VLM

## Resumen

KomdigiUGM-ReviewDokumen-Qwen3VL2B-VLM es un modelo de vision-lenguaje publicado por el usuario aitf-komdigi en Hugging Face, derivado de Qwen3-VL-2B-Instruct del equipo Qwen (Alibaba). El modelo resuelve tareas de comprensión conjunta de imagen y texto, como revisión y extracción de información de documentos escaneados, con soporte de conversación multi-turno. La model card incluida en el repositorio corresponde íntegramente a la del modelo base Qwen3-VL-2B-Instruct, por lo que las capacidades descritas deben atribuirse a la familia Qwen3-VL y no a un entrenamiento específico documentado en este repositorio.

La arquitectura es un transformer multimodal (categoría `qwen3_vl`, pipeline `image-text-to-text`) con encoder de visión ViT y un LLM de 2B parámetros en variante densa. El contexto nativo declarado para la familia es de 256K tokens, ampliable a 1M. El repositorio ocupa 12,3 GB en safetensors, lo que sugiere pesos en precisión alta (bf16/fp16) junto con artefactos adicionales, aunque el tamaño de pesos no está verificado. La licencia Apache 2.0 y la compatibilidad con `transformers` y endpoints lo hacen directamente desplegable.

Su relevancia radica en que ofrece capacidades de agente visual, OCR multilingüe (32 idiomas declarados) y razonamiento multimodal en un tamaño de 2B parámetros, apto para GPUs de consumo, orientado a un caso de uso concreto: la revisión de documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL): encoder ViT + LLM denso |
| Parametros totales | 2B (según denominación del modelo base; no verificado en el repo) |
| Parametros activos | No aplica (variante densa) |
| Longitud de contexto | 256K nativo, ampliable a 1M (según model card de la familia) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no listadas en el repo) |
| Idiomas soportados | No disponible (OCR declarado en 32 idiomas para la familia) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Qwen3-VL, con arquitectura de transformer multimodal que combina un encoder de visión ViT con un LLM denso. La model card de la familia destaca tres innovaciones técnicas: Interleaved-MRoPE, que asigna frecuencias posicionales sobre tiempo, ancho y altura para razonamiento de vídeo de largo horizonte; DeepStack, que fusiona características ViT de múltiples niveles para mejorar el alineamiento imagen-texto; y alineamiento texto-marca temporal (text-timestamp alignment) para localización temporal de eventos en vídeo. El modelo base Qwen3-VL-2B-Instruct se distribuye en variantes Instruct y Thinking (razonamiento mejorado).

No se dispone de información sobre el entrenamiento específico de este repositorio derivado (aitf-komdigi): no hay datos de número de tokens, composición del dataset, ni si hubo ajuste fino, RLHF o DPO. La model card reproduce la del modelo base sin documentar el proceso de adaptación para la tarea de revisión de documentos. Tampoco se detalla el dataset de entrenamiento del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y comprensión de imagen (image-text-to-text) con conversación multi-turno.
- Agente visual: reconocimiento de elementos en interfaces PC/móvil, comprensión de funciones e invocación de herramientas (según model card de la familia).
- Codificación visual: generación de Draw.io, HTML, CSS y JS a partir de imágenes o vídeos.
- Percepción espacial avanzada: posiciones de objetos, puntos de vista, oclusiones, grounding 2D y 3D.
- Comprensión de vídeo de larga duración y contexto largo (256K, hasta 1M).
- OCR ampliado a 32 idiomas, robusto ante poca luz, desenfoque e inclinación; mejor manejo de caracteres raros y jerga; parseo de estructura de documentos largos.
- Razonamiento multimodal en STEM/matemáticas con análisis causal.
- Reconocimiento visual amplio (personajes, productos, monumentos, flora/fauna).
- Comprensión de texto comparable a LLMs puros mediante fusión texto-visión.
- Soporte de tool calling y razonamiento multi-paso (declarado para la familia Qwen3-VL).
- Modo thinking en las variantes Thinking de la familia (no confirmado para este checkpoint concreto).

## Casos de uso

- Revisión de documentos escaneados: el modelo procesa imágenes de documentos y extrae o verifica campos, aprovechando el OCR multilingüe y el parseo de estructura de documentos largos declarado para la familia; el nombre del repositorio apunta a este caso de uso.
- Digitalización y extracción estructurada de formularios: a partir de una imagen de formulario, el modelo puede devolver campos en JSON mediante tool calling, integrándose en pipelines de ingesta documental.
- Atención al cliente con soporte visual: gestión de conversaciones multi-turno donde el usuario adjunta capturas o fotos, con contexto de hasta 256K tokens para mantener el historial.
- Automatización de agentes GUI: reconocimiento de elementos de interfaz y ejecución de tareas en escritorio o móvil, según las capacidades de visual agent de la familia.
- Generación de código a partir de mockups: conversión de capturas de interfaces en HTML/CSS/JS o diagramas Draw.io.
- Análisis de vídeo de vigilancia o auditoría: localización temporal de eventos con alineamiento texto-marca temporal en clips de larga duración.
- Asistencia educativa STEM: resolución de problemas matemáticos o científicos a partir de imágenes de enunciados o pizarras.
- Accesibilidad: descripción de imágenes y documentos para usuarios con discapacidad visual, con soporte multilingüe de OCR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza dos imágenes con gráficas de rendimiento multimodal y de texto puro de la familia Qwen3-VL (comparando variantes 2B a 32B), pero los valores numéricos no están incluidos en el texto proporcionado y no se pueden transcribir.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Como referencia orientativa para un modelo de 2B parámetros en bf16, se requerirían aproximadamente 4-5 GB de pesos más overhead de activaciones y del encoder de visión; en cuantización de 4 bits podría situarse en torno a 2-3 GB. Estas cifras son estimaciones generales, no datos del repositorio.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, el modelo sería apto para GPUs de consumo como RTX 4090, RTX 3090 o RTX 4080 en bf16, y para GPUs de datacenter (A100, H100) en despliegues por lotes.
- Cabe en consumer GPU: previsiblemente sí, en GPUs con 8 GB o más de VRAM en cuantización, aunque no está confirmado en la documentación.
- Opciones de despliegue: transformers (con `Qwen3VLForConditionalGeneration` y `AutoProcessor`), con recomendación de `flash_attention_2` para aceleración y ahorro de memoria en escenarios multi-imagen y vídeo. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KomdigiUGM-ReviewDokumen-Qwen3VL2B-VLM | 2B (según base) | 256K (hasta 1M, familia) | Apache 2.0 | Hugging Face (transformers) |
| Qwen3-VL-2B-Instruct (base) | 2B | 256K (hasta 1M) | Apache 2.0 | Hugging Face, ModelScope |
| Qwen2.5-VL | No disponible en la información | No disponible | No disponible | Hugging Face |
| Qwen3-VL (variantes MoE y densas mayores) | Hasta 32B+ (según gráficas de la card) | 256K (hasta 1M) | Apache 2.0 | Hugging Face |

El modelo de este repositorio es un derivado del Qwen3-VL-2B-Instruct; la comparativa con alternativas de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La model card del repositorio reproduce la del modelo base Qwen3-VL-2B-Instruct sin documentar el ajuste específico para revisión de documentos; no hay evidencia publicada del rendimiento en esa tarea concreta.
- El repositorio tiene 2 descargas y 0 likes, y fue creado y actualizado el mismo día (15-12-2026): no hay validación comunitaria ni histórico de uso.
- El tamaño de pesos no está verificado; el repo ocupa 12,3 GB, superior a lo esperable para 2B parámetros en bf16, por lo que puede contener artefactos adicionales o pesos en mayor precisión.
- Riesgo de alucinación inherente a modelos de 2B parámetros, especialmente en OCR de documentos con caracteres raros, baja calidad o estructura compleja.
- Sesgos conocidos: no documentados en la información disponible; los modelos de visión pueden presentar sesgos en reconocimiento de personas y contextos culturales.
- Idiomas: no se especifica la lista de idiomas del modelo; el OCR de 32 idiomas corresponde a la familia, no confirmado para este checkpoint.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene verificar que el derivado cumple las condiciones de la licencia del modelo base.
- Para producción: no hay benchmarks publicados, ni datos de latencia, ni integraciones documentadas con servidores de inferencia de alto rendimiento (vLLM, TGI); se recomienda validar en el caso de uso concreto antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aitf-komdigi/KomdigiUGM-ReviewDokumen-Qwen3VL2B-VLM
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Demo (Space): https://huggingface.co/spaces/akhaliq/Qwen3-VL-2B-Instruct
- Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
- Qwen2.5-VL Technical Report: https://arxiv.org/abs/2502.13923
- Referencia arXiv adicional en tags: https://arxiv.org/abs/2409.12191
- Referencia arXiv adicional en tags: https://arxiv.org/abs/2308.12966
- Repositorio transformers (instalación desde fuente): https://github.com/huggingface/transformers
