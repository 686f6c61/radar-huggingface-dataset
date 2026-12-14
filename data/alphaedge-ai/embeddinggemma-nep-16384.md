# alphaedge-ai/embeddinggemma-nep-16384

## Resumen

`embeddinggemma-nep-16384` es una version recortada del modelo de embeddings `google/embeddinggemma-300m`, adaptada al nepalí mediante reduccion del vocabulario con la tecnica de trimming. El modelo lo publica el usuario alphaedge-ai sobre la arquitectura `gemma3_text` y se distribuye en formato sentence-transformers con pesos safetensors, orientado a tareas de similitud semantica y recuperacion de informacion en nepalí.

La reduccion es significativa: el vocabulario pasa de 262.144 a 16.384 tokens (-93,75%) y el numero de parametros baja de 307,58 M a 118,84 M (-61,36%), lo que reduce el tamano del repositorio a aproximadamente 0,5 GB y facilita el despliegue en entornos con recursos limitados. El proceso de minado del vocabulario se realizo sobre 29.721 textos del dataset `lbourdois/fineweb-2-trimming`.

Su relevancia radica en que ofrece una alternativa ligera y especifica para nepalí dentro del ecosistema EmbeddingGemma, con soporte directo en `sentence-transformers` y compatibilidad con text-embeddings-inference y endpoints. La licencia es Gemma Terms of Use, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (`gemma3_text`), modelo de embeddings derivado de `google/embeddinggemma-300m` |
| Parametros totales | 118.838.016 (model card); 114.119.424 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos safetensors; el modelo base aparece como `base_model:quantized`) |
| Idiomas soportados | nepalí (`ne`) |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un encoder de texto basado en la familia Gemma 3 (`gemma3_text`) disenado para generar representaciones vectoriales de frases y documentos. Sobre esa base se aplica la tecnica de trimming descrita en el blog de Hugging Face: se reduce el vocabulario original de 262.144 tokens a 16.384, eliminando los tokens menos relevantes para nepalí y ajustando las matrices de embedding y de salida en consecuencia. El resultado conserva la arquitectura transformer del modelo original pero con una huella de parametros mucho menor.

El vocabulario reducido se selecciono mediante minado sobre 29.721 textos del dataset `lbourdois/fineweb-2-trimming`. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion completa del dataset, ni sobre si hubo fases de ajuste con RLHF o DPO. La model card no detalla innovaciones tecnicas adicionales mas alla del propio proceso de trimming y de la herencia de las capacidades de EmbeddingGemma.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion en nepalí.
- Soporte de codificacion diferenciada de consultas y documentos mediante `encode_query` y `encode_document`.
- Calculo de similitudes y ranking de documentos con la API de `sentence-transformers`.
- Compatibilidad con pipelines de text-embeddings-inference y endpoints.
- Capacidades multilingues limitadas al nepalí segun el campo `language: ne`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, audio, tool calling ni agentes, al tratarse de un modelo de embeddings.

## Casos de uso

- Busqueda semantica en nepalí: el modelo genera embeddings de consultas y documentos para construir un indice vectorial y recuperar los fragmentos mas relevantes por similitud coseno.
- Sistemas de preguntas y respuestas sobre corpus en nepalí: se indexan pasajes y se recuperan los mas proximos a la consulta antes de pasarlos a un modelo generador.
- Clasificacion y agrupacion de textos en nepalí: los embeddings permiten clustering de noticias, tickets o comentarios y clasificacion por similitud con prototipos.
- Deduplicacion y deteccion de contenido casi duplicado: se comparan embeddings de documentos para identificar repeticiones o versiones proximas en grandes volumenes de texto.
- Recomendacion de contenido: se calculan similitudes entre articulos o items para sugerir lecturas o productos relacionados en nepalí.
- Filtrado y moderacion de contenido: se comparan embeddings de mensajes con embeddings de referencia de contenido no deseado para detectar casos proximos.
- Integracion en pipelines de RAG ligeros: al ocupar aproximadamente 0,5 GB y 118,84 M de parametros, puede desplegarse en entornos con recursos moderados para recuperacion en nepalí.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 118,84 M de parametros en safetensors, la inferencia en FP32 ronda los 0,5 GB de pesos y en FP16 aproximadamente 0,25 GB, sin contar activaciones ni el indice vectorial.
- GPU recomendadas: no disponible; por tamano, el modelo es apto para GPUs consumer y para ejecucion en CPU.
- Cabe en GPU consumer: si, por el reducido numero de parametros (118,84 M) y el tamano del repositorio de 0,5 GB.
- Opciones de despliegue: `sentence-transformers`, text-embeddings-inference y endpoints compatibles; no se documentan otras opciones en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/embeddinggemma-nep-16384` | 118.838.016 (model card) / 114.119.424 (Hub) | 16.384 | no disponible | Gemma Terms of Use | Hugging Face |
| `google/embeddinggemma-300m` | 307.581.696 | 262.144 | no disponible | Gemma Terms of Use | Hugging Face |
| Otros modelos de embeddings para nepalí | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es frente al modelo base: el recorte reduce parametros un 61,36% y vocabulario un 93,75%, a cambio de especializarse en nepalí. No se dispone de datos de rendimiento comparado entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en nepalí (`language: ne`); su rendimiento en otros idiomas no esta documentado y previsiblemente sera inferior al del modelo base.
- La reduccion de vocabulario puede degradar la cobertura de terminos poco frecuentes o de prestamos linguisticos que si estaban en el vocabulario original.
- No se han publicado benchmarks que permitan verificar la calidad de los embeddings tras el trimming.
- Riesgo de alucinacion: no aplica directamente al ser un modelo de embeddings, pero los sistemas que lo usen para recuperacion pueden devolver pasajes irrelevantes si el indice o las consultas no estan bien construidos.
- Restricciones de licencia: el uso se rige por los Gemma Terms of Use; es necesario revisar las condiciones para uso comercial y de redistribucion.
- El modelo no esta afiliado ni respaldado por Google, segun indica la propia model card.
- Existe una discrepancia entre el numero de parametros de la model card (118.838.016) y el metadato del Hub (114.119.424); conviene verificarlo antes de planificar el despliegue.
- No se documentan la longitud de contexto ni los tipos de cuantizacion soportados.
- El modelo tiene un uso muy limitado en el Hub (29 descargas, 0 likes en el momento de la consulta), lo que reduce la evidencia externa sobre su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-nep-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
