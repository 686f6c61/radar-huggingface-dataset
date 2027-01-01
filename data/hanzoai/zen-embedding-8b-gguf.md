# hanzoai/zen-embedding-8B-GGUF

## Resumen

Zen Embedding 8B GGUF es un modelo de embeddings de texto densos en formato GGUF, publicado bajo la marca Zen LM y co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation. Se trata de una distribucion "Hanzo AI Edition" derivada por ajuste fino del modelo canonico `zenlm/zen-embedding-8B-GGUF`, orientada a despliegues empresariales, entornos agénticos y a la plataforma Hanzo Cloud (`api.hanzo.ai`, `hanzo-engine`).

El modelo resuelve tareas de recuperacion semantica, busqueda vectorial e indexado para pipelines de retrieval-augmented generation (RAG). Su relevancia inmediata radica en que combina un tamano de 7.567.295.488 parametros con licencia Apache-2.0 y pesos cuantizables en GGUF, lo que permite ejecutar un embedding de gran escala en infraestructura propia sin depender de APIs cerradas.

La informacion publicada no detalla la arquitectura interna ni la longitud de contexto; los metadatos del Hub unicamente indican que el modelo base etiquetado es `qwen3`, con idiomas soportados ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta de metadatos: `qwen3`) |
| Parametros totales | 7.567.295.488 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | Ingles (`en`), chino (`zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna, el numero de capas, la dimension de los embeddings ni el regimen de entrenamiento. Los metadatos del Hub etiquetan el modelo con `qwen3`, lo que sugiere una base derivada de la familia Qwen 3, pero no se aporta confirmacion tecnica ni detalles sobre atencion, normalizacion o pooling utilizados para producir el vector de embedding.

Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del corpus, el uso de datos sinteticos, ni si hubo fases de ajuste fino supervisado, DPO o tecnicas de contraste tipo pares positivo/negativo. Lo unico explicito es la relacion de linaje: este repositorio es un ajuste fino (`base_model_relation: finetune`) de `zenlm/zen-embedding-8B-GGUF`.

## Capacidades

- Generacion de embeddings de texto densos para `feature-extraction`.
- Recuperacion semantica y busqueda vectorial (etiqueta `retrieval`).
- Indexado para RAG y almacenes vectoriales.
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con endpoints al estilo de la plataforma Hanzo (`endpoints_compatible`).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision ni audio.

## Casos de uso

- Busqueda semantica en corpus documentales mixtos en ingles y chino: el modelo genera vectores para indexar pasajes y consultas, permitiendo recuperar fragmentos relevantes sin coincidencia lexica exacta.
- RAG sobre documentacion interna empresarial: se usa como torre de embedding en el pipeline de recuperacion, alimentando a un LLM generador con los pasajes mas cercanos a la consulta.
- Duplicados y near-duplicates en bases documentales: comparar embeddings permite detectar documentos casi identicos en procesos de deduplicacion o curaduria de datos.
- Clasificacion y enrutado por similitud: construir prototipos de embedding por categoria (por ejemplo, tickets de soporte) y asignar nuevas entradas al prototipo mas cercano.
- Recomendacion de contenido por afinidad semantica: indexar articulos o catalogos y recuperar los items mas proximos al perfil o consulta del usuario.
- Agrupacion tematica de opiniones o reportes: aplicar clustering sobre los embeddings generados para descubrir topicos recurrentes en encuestas o feedback.
- Monitorizacion de deriva en produccion: comparar la distribucion de embeddings de consultas actuales frente a una linea base historica para detectar cambios de tematica o vocabulario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo denso de ~7.567 millones de parametros requiere aproximadamente 15 GB en FP16/BF16; en cuantizacion de 8 bits rondaria los 8 GB y en 4 bits alrededor de 4-5 GB, sin contar el overhead del runtime ni los buffers de contexto.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para despliegues en servidor; RTX 4090 (24 GB) y RTX A6000 para estaciones de trabajo.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090 y tarjetas de 16 GB o mas en cuantizaciones reducidas; en GPUs de 8 GB solo en cuantizacion 4 bits y con margen ajustado.
- Opciones de despliegue: runtime GGUF generico (llama.cpp y derivados), `hanzo-engine serve -m hanzoai/zen-embedding-8B-GGUF --port 36900` segun la model card, y plataformas compatibles con endpoints de la suite Hanzo. No se documenta soporte explicito de vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| hanzoai/zen-embedding-8B-GGUF | 7.567.295.488 | No disponible | Apache-2.0 | GGUF | Hub de Hugging Face |
| zenlm/zen-embedding-8B-GGUF | No disponible | No disponible | Apache-2.0 | GGUF | Hub de Hugging Face |
| Alternativas de embedding de ~7-8B | No disponibles en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

La unica comparativa fiable que se puede extraer de la informacion disponible es con el modelo canonico `zenlm/zen-embedding-8B-GGUF`, del que este repositorio es un ajuste fino.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; el entrenamiento en ingles y chino puede degradar la calidad en otros idiomas.
- Riesgo de alucinacion: no aplica directamente a un modelo de embedding, aunque los vectores pueden producir recuperaciones poco relevantes si el dominio queda fuera de la distribucion de entrenamiento.
- Limitaciones de contexto e idioma: la longitud maxima de entrada no esta publicada, lo que impide planificar el troceado de documentos con garantias; solo se declaran `en` y `zh`.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y conservacion de avisos; deben revisarse `LICENSE` y `NOTICE` del repositorio.
- Caveats para produccion: el repositorio figura con 0 descargas y 0 likes, creado y actualizado el 2027-01-01, por lo que no hay evidencia publica de validacion externa; la ausencia de benchmarks y de ficha tecnica de arquitectura dificulta justificar su eleccion frente a alternativas.
- El nombre del repositorio incluye "8B" y los metadatos de pesos indican 7.567.295.488 parametros, lo que es coherente, pero no se especifica la dimension del vector de salida ni las variantes de cuantizacion incluidas en el repo de 4,7 GB.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hanzoai/zen-embedding-8B-GGUF
- Modelo base canonico: https://huggingface.co/zenlm/zen-embedding-8B-GGUF
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Coleccion Zen Embedding: https://huggingface.co/collections/zenlm/zen-embedding-semantic-search
- Herramienta de instalacion citada en la model card: https://hanzo.sh
