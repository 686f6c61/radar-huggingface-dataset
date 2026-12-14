# alphaedge-ai/embeddinggemma-fry-32768

## Resumen

`embeddinggemma-fry-32768` es una version recortada (trimmed) del modelo de embeddings `google/embeddinggemma-300m`, publicada por el usuario `alphaedge-ai` y optimizada para el idioma frisio (codigo `fy`). La tecnica de trimming reduce el vocabulario original de 262.144 tokens a 32.768 tokens (una reduccion del 87,50%), lo que a su vez disminuye el numero de parametros del modelo de 307.581.696 a 131.420.928 (una reduccion del 57,27% segun la model card; los metadatos del Hub reportan 126.702.336 parametros de pesos completos).

El modelo se distribuye en formato `safetensors` y se integra con la libreria `sentence-transformers`, con pipeline `sentence-similarity`. Su proposito es generar representaciones vectoriales (embeddings) de textos en frisio para tareas de busqueda semantica, recuperacion de informacion y similitud entre frases, con un coste computacional y de almacenamiento mucho menor que el modelo base.

Es relevante porque demuestra una via practica de especializacion linguistica de modelos de embeddings: en lugar de reentrenar, se recorta el vocabulario a los tokens realmente utiles para un idioma minoritario, manteniendo la arquitectura del modelo original. El repo ocupa 0,5 GB y acumula 27 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (modelo de embeddings derivado de EmbeddingGemma) |
| Parametros totales | 131.420.928 segun la model card; 126.702.336 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag indica `base_model:quantized`) |
| Idiomas soportados | frisio (`fy`) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors |
| Vocabulario | 32.768 tokens (frente a 262.144 del original) |
| Tamano del repo | 0,5 GB |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` de `google/embeddinggemma-300m`, un modelo encoder de texto disenado para producir embeddings de frases y documentos. La modificacion principal es el recorte del vocabulario mediante la tecnica de trimming documentada en el blog de Hugging Face: se seleccionan los 32.768 tokens mas relevantes para el frisio y se eliminan las filas correspondientes de la matriz de embeddings, reduciendo el tamano total del modelo en un 57,27%.

El proceso de minado de vocabulario utilizo 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo fases de ajuste fino adicionales (RLHF, DPO u otras) tras el recorte. Tampoco se detallan innovaciones tecnicas adicionales mas alla del propio trimming.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion en frisio.
- Soporte de codificacion diferenciada de consultas y documentos (`encode_query` y `encode_document`), orientada a pipelines de busqueda.
- Calculo de similitudes entre embeddings mediante `model.similarity`.
- Integracion con `sentence-transformers` y con Text Embeddings Inference (tag `text-embeddings-inference`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad multilingue limitada al frisio; no se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes, ya que se trata de un modelo de embeddings.

## Casos de uso

- Busqueda semantica en frisio: indexar un corpus de documentos en frisio y recuperar los mas relevantes para una consulta mediante similitud coseno entre embeddings. El modelo es adecuado por su vocabulario especializado y su tamano reducido.
- Sistemas de preguntas y respuestas (RAG) para contenido en frisio: usar los embeddings como etapa de recuperacion en un pipeline RAG, reduciendo el coste de almacenamiento vectorial frente al modelo base de 300M.
- Deduplicacion y agrupacion de textos en frisio: calcular similitudes entre documentos para detectar duplicados o clusterizar noticias y articulos.
- Clasificacion de textos por similitud con prototipos: comparar embeddings de documentos con embeddings de etiquetas o ejemplos representativos para tareas de moderacion o categorizacion.
- Sistemas de recomendacion de contenido en frisio: representar articulos o publicaciones como vectores y recomendar items similares a partir del historial del usuario.
- Deteccion de parafrasis y similitud entre frases: evaluar si dos frases en frisio expresan la misma idea, util en correccion de estilo o control de calidad de traducciones.
- Despliegue en entornos con recursos limitados: al ocupar 0,5 GB y tener un 57,27% menos de parametros que el original, puede ejecutarse en CPU o en GPUs de gama baja para servicios de embeddings a pequena escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 131,4M de parametros en safetensors (aproximadamente 0,5 GB en pesos), la inferencia en precision completa requiere del orden de 1 GB de VRAM; en cuantizacion de 8 bits o 4 bits seria inferior, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: no disponible. Por tamano, el modelo cabe en GPUs consumer como RTX 3060, RTX 4060 o superiores, y tambien en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU consumer: si, por su tamano reducido (0,5 GB de repo).
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles. No se documenta soporte de llama.cpp, Ollama, vLLM ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/embeddinggemma-fry-32768` | 131,4M (card) / 126,7M (Hub) | no disponible | frisio | Gemma | Version trimmed del base, vocabulario de 32.768 tokens |
| `google/embeddinggemma-300m` | 307,6M | no disponible | multilingue | Gemma | Modelo base original, vocabulario de 262.144 tokens |
| Otros modelos de embeddings para frisio | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion de alternativas comparables en la busqueda |

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en frisio; su rendimiento en otros idiomas no esta documentado y previsiblemente sera degradado tras el recorte de vocabulario.
- Al ser una version trimmed, puede perder cobertura en dominios o terminologia en frisio que no estuviera representada en los 200.000 textos usados para el minado.
- No se han publicado benchmarks que permitan verificar la calidad de los embeddings frente al modelo base ni frente a alternativas.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y de redistribucion; es necesario revisar los terminos antes de usar el modelo en produccion.
- El modelo no esta afiliado ni respaldado por Google, segun indica la propia model card.
- Riesgo de alucinacion: no aplica directamente al ser un modelo de embeddings, pero los resultados de similitud pueden ser poco fiables si el texto de entrada contiene ruido o mezcla de idiomas.
- No se documentan sesgos conocidos ni limitaciones de contexto especificas.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-fry-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
