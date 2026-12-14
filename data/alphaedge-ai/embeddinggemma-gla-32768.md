# alphaedge-ai/embeddinggemma-gla-32768

## Resumen

embeddinggemma-gla-32768 es una version reducida mediante la tecnica de trimming del modelo de embeddings google/embeddinggemma-300m, publicada por alphaedge-ai y optimizada especificamente para el idioma gaelico escoces (codigo ISO gd). El proceso de trimming reduce el vocabulario del tokenizador de 262.144 a 32.768 tokens (una reduccion del 87,50%), lo que recorta el numero de parametros de 307.581.696 a 131.420.928 (un 57,27% menos) y el tamano del repositorio a aproximadamente 0,5 GB.

Se trata de un modelo de embeddings de frases (pipeline sentence-similarity) basado en la arquitectura gemma3_text, pensado para tareas de recuperacion semantica, similitud entre textos y busqueda vectorial en gaelico escoces. Su relevancia radica en que demuestra como la poda del vocabulario permite adaptar un modelo multilingue grande a un idioma de bajos recursos, reduciendo drasticamente los requisitos de memoria y almacenamiento sin reentrenar desde cero.

El modelo se distribuye en formato safetensors, es compatible con sentence-transformers y text-embeddings-inference, y hereda la licencia Gemma del modelo original de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer encoder para embeddings) |
| Parametros totales | 131.420.928 (126.702.336 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | gaelico escoces (gd) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-300m, un modelo de embeddings basado en la arquitectura gemma3_text. La modificacion principal consiste en la aplicacion de la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se reduce el vocabulario del tokenizador de 262.144 a 32.768 tokens, lo que elimina las filas correspondientes de la matriz de embeddings y de la capa de salida, reduciendo el total de parametros en un 57,27%.

Para determinar que tokens conservar, el autor realizo un proceso de mineria sobre 195.647 textos del dataset lbourdois/fineweb-2-trimming, seleccionando el vocabulario relevante para el gaelico escoces. El modelo resultante no es un modelo reentrenado desde cero, sino una version podada y adaptada del modelo base, por lo que conserva las capacidades de representacion aprendidas durante el entrenamiento original de EmbeddingGemma. No se dispone de informacion detallada sobre el proceso de destilacion, RLHF/DPO ni datos de entrenamiento adicionales en la informacion proporcionada.

## Capacidades

- Generacion de embeddings de frases y documentos para tareas de similitud semantica.
- Recuperacion de informacion y busqueda vectorial en gaelico escoces.
- Soporte de codificacion diferenciada de queries y documentos (encode_query / encode_document).
- Compatibilidad con el ecosistema sentence-transformers.
- Integracion con text-embeddings-inference y endpoints compatibles del Hub.
- Capacidades multilingues limitadas: el modelo esta optimizado exclusivamente para gaelico escoces (gd).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, audio ni tool calling, al ser un modelo de embeddings.

## Casos de uso

- Busqueda semantica en gaelico escoces: el modelo genera embeddings de consultas y documentos para construir indices vectoriales que permitan recuperar pasajes relevantes en corpus en gaelico, aprovechando su vocabulario reducido y especializado.
- Sistemas de preguntas y respuestas sobre documentacion en gaelico: se codifican preguntas y fragmentos de documentos para seleccionar los pasajes mas similares antes de pasarlos a un modelo generador.
- Clasificacion y agrupacion de textos en gaelico: los embeddings permiten agrupar articulos, noticias o registros por similitud tematica sin necesidad de etiquetas previas.
- Deduplicacion de contenido: comparar embeddings de documentos para detectar duplicados o near-duplicates en repositorios de texto en gaelico.
- Recomendacion de contenido: calcular similitudes entre articulos o entradas para sugerir contenido relacionado en aplicaciones editoriales o educativas en gaelico.
- Filtrado y moderacion de contenido: usar la similitud con frases de referencia para detectar mensajes que se aproximen a categorias definidas.
- Despliegue en entornos con recursos limitados: al ocupar aproximadamente 0,5 GB en safetensors y contar con la mitad de parametros que el modelo original, es adecuado para servidores modestos o despliegues en contenedores con poca memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fp32) para los 131 millones de parametros; aproximadamente 0,5 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 1 GB de VRAM.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (TEI), y despliegue via endpoints compatibles del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idioma | Licencia | Contexto |
|---|---|---|---|---|---|
| embeddinggemma-gla-32768 | 131.420.928 | 32.768 | gaelico escoces (gd) | Gemma | no disponible |
| google/embeddinggemma-300m | 307.581.696 | 262.144 | multilingue | Gemma | no disponible |
| Otros modelos de embeddings para idiomas de bajos recursos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es frente al modelo base google/embeddinggemma-300m, del que deriva: embeddinggemma-gla-32768 reduce el vocabulario un 87,50% y los parametros un 57,27%, a costa de perder cobertura multilingue y centrarse en gaelico escoces. No se dispone de datos de rendimiento comparativo en benchmarks.

## Limitaciones y advertencias

- El modelo esta optimizado exclusivamente para gaelico escoces; su rendimiento en otros idiomas sera previsiblemente muy inferior al del modelo base.
- El proceso de trimming puede degradar la calidad de las representaciones para tokens poco frecuentes o ausentes del vocabulario reducido.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero la similitud semantica puede producir recuperaciones imprecisas en dominios muy especializados.
- La licencia Gemma Terms of Use impone restricciones de uso comercial que deben revisarse antes de desplegar el modelo en produccion.
- El modelo no esta afiliado ni respaldado por Google.
- No se dispone de informacion sobre la longitud de contexto soportada ni sobre cuantizaciones oficiales.
- El numero de descargas (23) y likes (0) es bajo, por lo que la validacion comunitaria del modelo es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-gla-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
