# Enntity/Qwen3-Embedding-4B-NVFP4-Sparkle

## Resumen

Qwen3-Embedding-4B-NVFP4-Sparkle es una conversión del modelo de embeddings Qwen3-Embedding-4B de Alibaba Qwen, empaquetada por Enntity para ejecutarse en Glitter, su runtime de inferencia, sobre una única NVIDIA DGX Spark. El modelo original resuelve tareas de extracción de características (feature-extraction): convierte texto en vectores densos de alta calidad para búsqueda semántica, recuperación de información, clustering y sistemas RAG. Esta versión no reentrena el modelo, sino que lo cuantiza a NVFP4 para reducir la huella de memoria y encajarlo en hardware de un solo nodo.

La innovación del pack está en el formato de despliegue: las proyecciones de atención y MLP se almacenan en NVFP4 (formato de coma flotante de 4 bits de NVIDIA), mientras que los embeddings y las capas de normalización se mantienen en BF16 para preservar la precisión de la representación vectorial. El pack incluye un manifiesto `sparkle.json` con tamaños y checksums SHA-256 de cada fichero, y Glitter lo sirve en el endpoint `/v1/embeddings` con interfaz compatible con OpenAI.

Es relevante para desarrolladores que despliegan pipelines de recuperación en infraestructura DGX Spark y quieren servir un modelo de embeddings de 4B parámetros junto a un modelo de lenguaje en la misma caja, sin depender de TensorRT ni de GPUs de datacenter adicionales. El repo ocupa 2,8 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo de embeddings derivado de Qwen3), proyecciones en NVFP4 |
| Parametros totales | 4B (heredados de Qwen3-Embedding-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 para proyecciones de atencion y MLP; BF16 para embeddings y normas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.glit` (formato propietario de Glitter), `tokenizer.json`, manifiesto `sparkle.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-Embedding-4B, un transformer encoder de 4B parámetros especializado en generar representaciones vectoriales de texto. Esta versión no introduce cambios en los pesos entrenados: Enntity ha convertido las proyecciones de atención y de las capas MLP al formato NVFP4, mientras que la capa de embeddings y las normalizaciones permanecen en BF16. Esa decisión de diseño busca minimizar la pérdida de calidad en la salida vectorial, que es precisamente lo que se evalúa en tareas de recuperación.

El empaquetado no emplea motores TensorRT, lo que desacopla el pack de una versión concreta del runtime de NVIDIA. Glitter carga el fichero `.glit` directamente y verifica la integridad de cada componente contra el SHA-256 registrado en `sparkle.json`. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens, ni si hubo fases de RLHF o DPO, ya que la model card del pack no los detalla.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación densa.
- Extracción de características (feature-extraction) para clasificación, clustering y deduplicación.
- Soporte de similitud vectorial para pipelines RAG y motores de búsqueda.
- Servicio vía API compatible con `/v1/embeddings`, lo que facilita la integración con clientes OpenAI.
- Carga conjunta con un modelo de lenguaje en el perfil de caja única de SparkLive.
- Verificación de integridad de ficheros mediante checksums SHA-256 en el manifiesto.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Búsqueda semántica en documentación interna: indexar manuales y tickets con los embeddings del modelo y servir consultas por similitud coseno desde el endpoint `/v1/embeddings`, aprovechando la ventana de contexto del modelo base para fragmentos largos.
- Pipeline RAG en una DGX Spark: cargar el pack junto al modelo de lenguaje mediante SparkLive y resolver la fase de recuperación en la misma máquina, evitando llamadas a servicios externos de embeddings.
- Deduplicación de catálogos: generar vectores de productos o artículos y agrupar por distancia para eliminar duplicados en bases de datos grandes.
- Clasificación de tickets de soporte: usar los embeddings como entrada de un clasificador ligero que asigne categorías y prioridades sin reentrenar el modelo.
- Moderación y clustering de contenido: agrupar textos similares para detectar campañas de spam o contenido repetido en foros y comentarios.
- Evaluación de calidad de traducciones: comparar la similitud semántica entre original y traducción mediante embeddings para detectar desviaciones de significado.
- Motor de recomendación basado en contenido: representar ítems y perfiles de usuario en el mismo espacio vectorial y recuperar candidatos por vecindad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 2,8 GB, lo que sugiere una huella de inferencia en el entorno de 3 a 4 GB con overhead del runtime; no se dispone de cifra oficial.
- GPU objetivo: NVIDIA DGX Spark (un único nodo), según la model card.
- Compatibilidad con GPU de consumo: no confirmada; el formato NVFP4 y el runtime Glitter están orientados a hardware NVIDIA con soporte de FP4.
- Opciones de despliegue: Glitter (`glitter install qwen3-embedding`), con servicio en `/v1/embeddings`; integración con SparkLive en perfil de caja única.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Embedding-4B-NVFP4-Sparkle | 4B | no disponible | `.glit` (NVFP4/BF16) | Apache 2.0 | Hugging Face, runtime Glitter |
| Qwen3-Embedding-4B (original) | 4B | no disponible | safetensors | Apache 2.0 | Hugging Face |
| Otros modelos de embeddings de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la información proporcionada no incluye datos de rendimiento ni especificaciones de alternativas equivalentes.

## Limitaciones y advertencias

- La cuantización NVFP4 en las proyecciones puede introducir una ligera degradación en la calidad de los embeddings frente al modelo en BF16; no se han publicado métricas de esa pérdida.
- El pack está atado al runtime Glitter y al formato `.glit`; no es directamente cargable con vLLM, llama.cpp, Ollama ni TGI.
- El hardware objetivo es una DGX Spark; el soporte en otras GPU NVIDIA no está documentado.
- No se especifican los idiomas soportados ni la longitud de contexto efectiva en esta conversión.
- Riesgo de alucinación no aplicable en sentido estricto (es un modelo de embeddings), pero sí de recuperaciones semánticamente pobres si el dominio se aleja de los datos de entrenamiento originales.
- Licencia Apache 2.0 permite uso comercial, pero el fichero `NOTICE` documenta los cambios de Enntity y debe conservarse.
- El repo registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del pack.

## Enlaces

- [Hugging Face: Enntity/Qwen3-Embedding-4B-NVFP4-Sparkle](https://huggingface.co/Enntity/Qwen3-Embedding-4B-NVFP4-Sparkle)
- [Modelo base: Qwen/Qwen3-Embedding-4B](https://huggingface.co/Qwen/Qwen3-Embedding-4B)
- [Repositorio Glitter](https://github.com/Enntity/glitter)
- [Repositorio SparkLive](https://github.com/Enntity/sparklive)
