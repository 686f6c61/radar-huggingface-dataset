# luxfi/zen-embedding-4B

## Resumen

Zen Embedding 4B es un modelo de embeddings de texto densos publicado bajo la marca Zen LM, un proyecto co-desarrollado por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation (entidad 501(c)(3)). Su propósito es generar representaciones vectoriales de textos para búsqueda semántica, recuperación aumentada por generación (RAG) e indexación vectorial.El modelo forma parte del catálogo Zen Embedding dentro de la suite Zen LM.

Arquitectura: derivado de la familia Qwen3, con 4.021.774.336 parámetros (aproximadamente 4B) y un repositorio de 8,1 GB en formato safetensors. Se carga mediante la librería `sentence-transformers` y expone el pipeline `feature-extraction`, lo que lo hace directamente utilizable en pipelines de recuperación de información. Su licencia Apache-2.0 permite uso comercial sin restricciones relevantes.

Actualmente el modelo no registra descargas ni "likes" en el Hub, y la model card no documenta datos de entrenamiento, longitud de contexto, benchmarks ni configuración de cuantización; esta ficha recoge únicamente lo disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (familia Qwen3) |
| Parametros totales | 4.021.774.336 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | English (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio de 8,1 GB) |
| Libreria / pipeline | sentence-transformers; feature-extraction |
| Dimension de embedding | no disponible |

## Arquitectura y entrenamiento

La model card indica que el modelo pertenece a la familia Qwen3 y que se expone como `feature-extraction` dentro de `sentence-transformers`. El tamaño de pesos del Hub es de 4.021.774.336 parámetros. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas como RLHF/DPO, ni innovaciones técnicas específicas (atención lineal, decodificación especulativa, pooling o dimensión del vector de embedding).

Tampoco se indica si el modelo usa pooling medio o CLS, ni si requiere normalización de embeddings. Al no haber documentación adicional, cualquier uso en producción debe validarse empíricamente con datos propios antes de adoptarlo.

## Capacidades

- Generación de embeddings densos de texto para búsqueda semántica y recuperación de información.
- Uso en pipelines de RAG (retrieval-augmented generation) con bibliotecas compatibles con `sentence-transformers` y `text-embeddings-inference`.
- Indexación vectorial para bases de datos vectoriales.
- Soporte multilingüe limitado a inglés y chino según los metadatos.
- Compatibilidad con los endpoints del Hub (`endpoints_compatible`).
- No se documentan capacidades de generación de texto, tool calling, visión, audio ni modo razonamiento: es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda semántica en corpus bilingües inglés-chino: el modelo puede indexar documentos y consultas en ambos idiomas y devolver los pasajes más similares por similitud de coseno.
- RAG sobre documentación técnica: integrado en el pipeline de recuperación para seleccionar pasajes relevantes antes de pasarlos a un LLM generador.
- Clasificación y deduplicación de contenido: los embeddings permiten agrupar textos similares o detectar duplicados por distancia en el espacio vectorial.
- Motores de recomendación de contenido: vectores de artículos, títulos o descripciones para recuperar ítems relacionados con baja latencia.
- Filtrado de spam o moderación auxiliar: comparar contenido entrante contra un banco de vectores de casos etiquetados.
- Construcción de índices híbridos (búsqueda léxica + semántica): el modelo actúa como rama densa en pipelines combinados con BM25.
- Evaluación de similitud semántica en tareas de NLP: puntuación de pares de frases para datasets de pares de QA o entailment.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8-9 GB solo para pesos (4.021.774.336 parámetros × 2 bytes), más overhead de activaciones y tokenizador.
- VRAM estimada en cuantización 8 bits: aproximadamente 4-5 GB; en 4 bits: aproximadamente 2,5-3 GB (estimaciones generales, no confirmadas por el autor, ya que no se documentan tipos de cuantización oficiales).
- GPU recomendadas: A100 40/80 GB, H100, L40S para inferencia de alto throughput; GPU consumer de 16 GB (RTX 4090, RTX 4080) suficiente para FP16; GPU de 8-12 GB viable con cuantización.
- Cabe en GPU consumer: sí, en RTX 4090 en FP16; en RTX 3060/4060 de 12 GB probablemente solo con cuantización.
- Opciones de despliegue: `sentence-transformers` (Python), `text-embeddings-inference` (TGI embeddings), vLLM (soporte de embeddings en versiones recientes, a validar), y los endpoints gestionados del Hub por compatibilidad declarada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| zen-embedding-4B | 4,02 B | no disponible | en, zh | Apache-2.0 | Embeddings densos, sentence-transformers |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se han listado modelos de referencia en la información proporcionada |

No se dispone de modelos comparables documentados en la información suministrada; se recomienda evaluar frente a otros modelos de embeddings de tamaño similar (familia Qwen3 y equivalentes) antes de sustituir un modelo en producción.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos; al entrenarse con datos no descritos, existe riesgo de sesgo genérico no cuantificado.
- Alucinación: al ser un modelo de embeddings no genera texto, pero su calidad depende de la del entrenamiento, no documentado.
- Idiomas: solo inglés y chino según los metadatos; rendimiento en castellano u otros idiomas no está garantizado.
- Contexto máximo: no documentado, lo que limita conocer la longitud máxima de entrada soportada; con 4B parámetros es probable un contexto amplio típico de Qwen3, pero debe verificarse.
- Licencia: Apache-2.0 permite uso comercial, redistribución y modificación con atribución; revisar `LICENSE` y `NOTICE` del repositorio.
- Repositorio sin descargas ni "likes": el modelo es de publicación reciente y no ha sido validado por la comunidad; no hay benchmarks públicos para verificar calidad.
- Identificador inconsistente: el repositorio en el Hub es `luxfi/zen-embedding-4B`, mientras la model card referencia `zenlm/zen-embedding-4B`; verificar la ruta correcta al cargar el modelo.
- Sin documentación de cuantizaciones oficiales ni de dimensión del embedding; la integración en sistemas existentes debe validarse con pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/luxfi/zen-embedding-4B
- Sitio del proyecto: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Colección Zen Embedding: https://huggingface.co/collections/zenlm/zen-embedding-semantic-search
