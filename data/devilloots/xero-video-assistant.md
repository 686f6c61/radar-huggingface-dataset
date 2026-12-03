# devilloots/xero-video-assistant

## Resumen

xero-video-assistant es un modelo de lenguaje de tipo tiny-llm (10,62 millones de parámetros) desarrollado por el usuario devilloots, diseñado específicamente para tareas de video question answering sobre transcripciones. Se construye desde cero sobre la base devilloots/xero-small-english-base y se distribuye como pesos safetensors en formato FP16 (unos 20,27 MB), con una variante cuantizada Q8_0 en GGUF de aproximadamente 11 MB. Su reducido tamaño lo sitúa en la categoría de modelos embebibles, pensados para ejecutarse en CPU o en hardware muy limitado.

La versión v5, etiquetada como "Focused-Context Hybrid", introduce mejoras orientadas a la comprensión de contexto: alineación mediante BM25 con contexto enfocado sin coste de memoria adicional, comprensión de preguntas booleanas (BoolQ) y de negación, sugerencia de cinco elementos anclada a líneas y una política estricta de rechazo (refusal grounding) cuando la respuesta no está respaldada por la transcripción. El modelo está entrenado únicamente en inglés y se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia radica en el nicho: ofrece un asistente de transcripciones de vídeo con un coste computacional mínimo, apto para despliegues en el borde o en entornos con recursos restringidos, donde modelos de mayor tamaño no son viables. No obstante, la información pública disponible es muy escasa: no se detallan datos de entrenamiento, benchmarks ni especificaciones de contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (tiny-llm), según tags del repositorio; detalles no disponibles |
| Parámetros totales | 10.623.360 (10,62 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP16 (20,27 MB); Q8_0 GGUF (~11 MB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo se describe como un tiny-llm con arquitectura de transformer tipo Llama, construido desde cero sobre el modelo base devilloots/xero-small-english-base. Con 10,62 millones de parámetros, se trata de un modelo de escala muy reducida, orientado a tareas acotadas de comprensión de transcripciones de vídeo más que a generación abierta generalista.

La versión v5 incorpora varias innovaciones técnicas según la model card: alineación de contexto enfocado mediante BM25 sin incremento de memoria (0-MB), comprensión de preguntas booleanas y de negación (BoolQ + Negation), sugerencia de cinco elementos anclada a líneas (Line-Grounded Suggest-5) y una política estricta de rechazo fundamentado (Refusal grounding). No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Respuesta a preguntas sobre transcripciones de vídeo (video QA) en inglés.
- Comprensión de preguntas booleanas (sí/no) y de construcciones con negación.
- Sugerencia de cinco elementos anclados a líneas concretas de la transcripción.
- Rechazo fundamentado: el modelo declina responder cuando la información no está respaldada por el contexto proporcionado.
- Alineación de contexto mediante recuperación BM25 para enfocar el fragmento relevante de la transcripción.
- Generación de texto limitada al dominio de transcripciones; no se documentan capacidades de código, matemáticas, visión, audio ni tool calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Resumen de transcripciones de vídeo: dado el texto de un vídeo, el modelo puede responder preguntas concretas sobre su contenido, apoyándose en la alineación BM25 para localizar el fragmento relevante.
- Búsqueda de respuestas en vídeos educativos: un estudiante plantea preguntas sobre una clase grabada y el modelo responde solo si la transcripción lo respalda, gracias al refusal grounding.
- Verificación de afirmaciones: el modelo permite comprobar si una declaración aparece o no en la transcripción, con comprensión de negación para evitar falsos positivos.
- Generación de puntos clave: la función Suggest-5 produce cinco elementos anclados a líneas, útil para resúmenes con trazabilidad a la fuente.
- Asistente embebido en el borde: con ~11 MB en Q8_0, puede desplegarse en dispositivos con recursos mínimos (Raspberry Pi, móviles, navegador) para consultas sobre transcripciones sin conexión.
- Moderación de contenido de vídeo: al responder preguntas booleanas sobre presencia de temas en la transcripción, sirve como filtro previo de bajo coste.
- Indexación de archivos multimedia: integrado en un pipeline de recuperación, permite enriquecer metadatos de vídeos con respuestas estructuradas sobre su contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 (~40 MB incluidos buffers) y en torno a 20-30 MB en Q8_0 GGUF.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; funciona también en CPU.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090, etc.) y en hardware integrado.
- Opciones de despliegue: llama.cpp y Ollama para la variante GGUF; transformers para los pesos safetensors; vLLM y TGI son viables pero sobredimensionados para este tamaño.
- Latencia y throughput: no disponibles; por el tamaño, se espera latencia de milisegundos en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| xero-video-assistant (v5) | 10,62 M | no disponible | inglés | Apache 2.0 | Video QA sobre transcripciones |
| TinyLlama-1.1B | 1.100 M | 2.048 tokens | multilingüe | Apache 2.0 | LLM generalista |
| Qwen2.5-0.5B | 494 M | 32.768 tokens | multilingüe | Apache 2.0 | LLM generalista |
| SmolLM-135M | 135 M | 2.048 tokens | inglés/multilingüe | Apache 2.0 | LLM generalista |

No se dispone de benchmarks del modelo para una comparación cuantitativa de rendimiento; la comparativa se limita a escala, licencia y enfoque.

## Limitaciones y advertencias

- Modelo de escala muy reducida (10,62 M de parámetros): capacidad de razonamiento y generación limitada frente a LLM de mayor tamaño.
- Entrenado exclusivamente en inglés; no soporta castellano ni otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar el truncado de transcripciones largas.
- Riesgo de alucinación mitigado parcialmente por el refusal grounding, pero no eliminado; conviene validar las respuestas contra la transcripción.
- No se documentan sesgos específicos; al derivar de un modelo base propio, los sesgos del corpus de entrenamiento no son públicos.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; no debe asumirse su disponibilidad.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y conservación del aviso de licencia.
- Escasa documentación y ausencia de benchmarks: para producción, es recomendable evaluar el modelo en el dominio concreto antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/devilloots/xero-video-assistant
- Modelo base: https://huggingface.co/devilloots/xero-small-english-base
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
