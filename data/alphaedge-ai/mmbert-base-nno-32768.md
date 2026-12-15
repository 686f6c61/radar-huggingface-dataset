# alphaedge-ai/mmBERT-base-nno-32768

## Resumen

mmBERT-base-nno-32768 es una versión recortada (trimmed) del modelo codificador multilingüe jhu-clsp/mmBERT-base, publicada por alphaedge-ai y optimizada específicamente para noruego nynorsk (código de idioma `nn`). El recorte consiste en reducir el vocabulario original de 256.000 tokens a 32.768 tokens, lo que elimina los tokens poco frecuentes en el idioma objetivo y reduce el tamaño del modelo un 55,86 % (de 306.939.648 a 135.497.472 parámetros) y la huella de memoria de forma proporcional. El resultado es un modelo de extracción de características y fill-mask mucho más ligero, pensado para despliegues en entornos con recursos limitados donde solo se necesita procesar texto en nynorsk.

La arquitectura subyacente es ModernBERT, un encoder transformer con atención lineal y soporte de contexto largo, según la referencia al paper mmBERT (arXiv:2509.06888). El modelo se distribuye en formato safetensors bajo licencia MIT, con 135,5 millones de parámetros y un repositorio de 0,5 GB. Es relevante ahora porque demuestra una técnica práctica de compresión de vocabulario para modelos multilingües de gran vocabulario, permitiendo adaptar encoders masivos a un idioma concreto sin reentrenar desde cero y con una reducción drástica de parámetros y memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, según paper mmBERT) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no especificada) |
| Idiomas soportados | noruego nynorsk (`nn`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Datos adicionales: tamaño del repositorio 0,5 GB; pipeline `fill-mask` y `feature-extraction`; librería `transformers`; modelo base `jhu-clsp/mmBERT-base`; relación con el modelo base: cuantizado/recortado.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de jhu-clsp/mmBERT-base, un encoder multilingüe basado en ModernBERT descrito en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (Marone et al., 2025). ModernBERT emplea atención lineal y está diseñado para contextos largos y eficiencia computacional, aunque la longitud de contexto concreta de esta versión recortada no se detalla en la información disponible.

El proceso de adaptación no es un reentrenamiento completo, sino un recorte de vocabulario (trimming) documentado en el blog de Hugging Face "Introduction to Trimming". Se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en nynorsk y eliminar el resto del vocabulario original de 256.000 tokens, dejando 32.768. Esto reduce el vocabulario un 87,20 % y el total de parámetros un 55,86 %. No se indica en la información disponible si hubo ajuste fino posterior, RLHF/DPO ni detalles sobre la composición exacta del dataset de entrenamiento del modelo base.

## Capacidades

- Extracción de características (embeddings) para texto en noruego nynorsk, orientada a tareas de representación y clasificación.
- Relleno de máscaras (fill-mask) mediante la cabeza de lenguaje enmascarado del encoder.
- Procesamiento de texto en nynorsk con un vocabulario especializado que cubre los tokens más frecuentes del idioma.
- Integración con la librería `transformers` mediante `AutoModel` y `AutoTokenizer`.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documentan capacidades de generación libre, tool calling, agentes, visión, audio ni modo de razonamiento extendido; el modelo es un encoder, no un modelo generativo de chat.

## Casos de uso

- Clasificación de texto en nynorsk: usar los embeddings del modelo como entrada para un clasificador ligero (por ejemplo, análisis de sentimiento o detección de spam en contenido noruego), aprovechando su vocabulario reducido y su menor huella de memoria.
- Búsqueda semántica y recuperación de información: generar embeddings de documentos y consultas en nynorsk para un motor de búsqueda vectorial, con un coste de almacenamiento menor al del modelo base completo.
- Rellenado de texto en aplicaciones editoriales: utilizar la tarea fill-mask para sugerir palabras enmascaradas en herramientas de corrección o asistencia de redacción en nynorsk.
- Sistemas de moderación de contenido: clasificar comentarios o publicaciones en nynorsk con un modelo de 135 millones de parámetros desplegable en CPU o GPU de gama baja.
- Extracción de características para pipelines de NLP downstream: servir como backbone congelado para tareas de etiquetado de secuencias o reconocimiento de entidades en nynorsk.
- Despliegue en entornos con recursos limitados: ejecutar el modelo en servidores sin GPU o en dispositivos edge, gracias a la reducción del 55,86 % de parámetros respecto al modelo base.
- Prototipado rápido en investigación: evaluar técnicas de trimming y comparar el rendimiento del modelo recortado frente al original en tareas específicas de nynorsk.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que el modelo recortado "debería comportarse de forma similar al original" con 32.768 tokens, sin cifras concretas de MMLU, GLUE ni otras evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 135,5 millones de parámetros en fp32 serían aproximadamente 0,54 GB de pesos, y en fp16 unos 0,27 GB, sin contar activaciones ni overhead.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU es suficiente para inferencia.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño reducido de 0,5 GB del repositorio.
- Opciones de despliegue: `transformers` (método documentado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-nno-32768 | 135.497.472 | 32.768 | nynorsk (`nn`) | MIT | no disponible |
| jhu-clsp/mmBERT-base (original) | 306.939.648 | 256.000 | multilingüe | no disponible en la información | no disponible |

El modelo recortado reduce un 55,86 % los parámetros y un 87,20 % el vocabulario respecto a su modelo base, a cambio de perder cobertura multilingüe. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está optimizado únicamente para noruego nynorsk; los tokens de otros idiomas fueron eliminados del vocabulario, por lo que su rendimiento en otros idiomas será pobre o nulo.
- Al ser un encoder y no un modelo generativo, no es adecuado para generación de texto libre, chat ni tareas de razonamiento complejo.
- Riesgo de alucinación no aplica en el mismo sentido que en modelos generativos, pero la tarea fill-mask puede producir predicciones incorrectas en contextos ambiguos.
- No se han publicado benchmarks que confirmen el rendimiento real del modelo recortado frente al original; la afirmación de rendimiento similar es una expectativa del autor, no un dato verificado.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base jhu-clsp/mmBERT-base, cuya licencia no se detalla en la información disponible.
- El modelo tiene muy pocas descargas (25) y ningún like, lo que sugiere poca validación comunitaria; para producción se recomienda evaluar su rendimiento en el dominio concreto antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-nno-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
