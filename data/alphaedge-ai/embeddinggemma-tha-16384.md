# alphaedge-ai/embeddinggemma-tha-16384

## Resumen

`alphaedge-ai/embeddinggemma-tha-16384` es un modelo de embeddings de frases derivado de `google/embeddinggemma-300m` y adaptado al tailandes mediante la tecnica de *trimming*, que reduce drasticamente el vocabulario del modelo. El resultado es una version un 61,36 % mas pequena que el original (118,8 M de parametros frente a 307,6 M), con un vocabulario de 16.384 tokens frente a los 262.144 del modelo base.

El modelo esta pensado para tareas de similitud semantica y recuperacion de informacion en tailandes: genera representaciones vectoriales de consultas y documentos que se comparan mediante similitud coseno. Al reducir el vocabulario a los tokens mas relevantes para el idioma, se obtiene un modelo mucho mas ligero y rapido de desplegar, manteniendo la arquitectura `gemma3_text` del original.

Es relevante porque demuestra una via practica de especializacion linguistica de modelos de embeddings: en lugar de reentrenar, se recorta el vocabulario con datos del idioma objetivo y se conserva la mayor parte de la capacidad del modelo base. El repositorio ocupa 0,5 GB y esta publicado bajo licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (transformer, encoder de embeddings) |
| Parametros totales | 118.838.016 (metadatos del Hub: 114.119.424) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | tailandes (th) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un encoder de la familia Gemma 3 orientado a generar embeddings de texto, y aplica un proceso de *trimming* documentado por Hugging Face. El trimming consiste en reducir el vocabulario del tokenizador y de la matriz de embeddings a un subconjunto de tokens representativos del idioma objetivo: en este caso, 16.384 tokens (una reduccion del 93,75 % respecto a los 262.144 del vocabulario original).

Para seleccionar los tokens se usaron 200.000 textos del conjunto de datos `lbourdois/fineweb-2-trimming`. Tras el recorte, el modelo pasa de 307.581.696 a 118.838.016 parametros (reduccion del 61,36 %). No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset ni si hubo fases de ajuste adicionales (RLHF, DPO u otras) mas alla del procedimiento de trimming descrito.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica y recuperacion.
- Soporte de codificacion diferenciada de consultas y documentos (`encode_query` / `encode_document`), orientada a pipelines de busqueda.
- Especializacion en tailandes como idioma principal de trabajo.
- Integracion con la libreria `sentence-transformers` y con Text Embeddings Inference (endpoints compatibles).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en tailandes: indexar documentos con `encode_document` y consultar con `encode_query` para recuperar fragmentos relevantes por similitud coseno, aprovechando el modelo reducido para desplegar en infraestructura modesta.
- Sistemas RAG sobre corpus en tailandes: generar embeddings de chunks para alimentar un almacen vectorial y recuperar contexto antes de pasarlo a un LLM generador.
- Deduplicacion y agrupacion de documentos: calcular similitudes entre embeddings para detectar duplicados o clusterizar noticias y articulos en tailandes.
- Clasificacion y enrutamiento de tickets: representar consultas de usuarios y compararlas contra prototipos de categorias para asignar tickets o intenciones.
- Recomendacion de contenido: construir embeddings de articulos o productos en tailandes y recomendar elementos similares a partir de la similitud entre vectores.
- Moderacion y deteccion de casi-duplicados en foros: comparar mensajes entrantes contra una base de mensajes conocidos para identificar spam o contenido repetido.
- Evaluacion de calidad de traduccion: comparar el embedding de una frase original con el de su traduccion al tailandes para medir proximidad semantica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene unos 118,8 M de parametros; en fp32 ocupa aproximadamente 0,5 GB y en fp16/bf16 alrededor de 0,25 GB, mas el overhead de activaciones y del tokenizador.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; no requiere GPU de datacenter.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria; tambien es viable en CPU para cargas por lotes.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI) con endpoints compatibles, y despliegue en CPU o GPU segun el volumen.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/embeddinggemma-tha-16384` | 118,8 M | 16.384 | no disponible | Gemma Terms of Use | Hugging Face (20 descargas) |
| `google/embeddinggemma-300m` | 307,6 M | 262.144 | no disponible | Gemma Terms of Use | Hugging Face |
| Otros modelos de embeddings en tailandes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es con el modelo base: el modelo recortado reduce parametros y vocabulario en un 61,36 % y un 93,75 % respectivamente, a cambio de perder cobertura multilingue general y quedar especializado en tailandes.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en tailandes; su rendimiento en otros idiomas no esta garantizado y probablemente sea degradado tras el recorte de vocabulario.
- No se han publicado benchmarks que cuantifiquen la perdida de calidad frente al modelo base tras el trimming.
- Riesgo de sesgos heredados del modelo base y de los datos de minado (`lbourdois/fineweb-2-trimming`), no evaluado en la informacion disponible.
- La licencia Gemma Terms of Use impone condiciones de uso; es necesario revisarlas antes de un despliegue comercial.
- El modelo no esta afiliado ni respaldado por Google.
- Al ser un modelo de embeddings, no genera texto: no debe usarse para tareas generativas ni de razonamiento.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita la planificacion de chunks en pipelines de recuperacion.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-tha-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
