# moganai/Mogan-ColBERT-TR

## Resumen

Mogan-ColBERT-TR es un recuperador de información turco de tipo multi-vector con interacción tardía (late interaction), desarrollado por moganai. Se inicializa a partir de MoganBERT-Embed, un encoder ModernBERT entrenado desde cero con un corpus íntegramente turco, y no sobre un modelo base extranjero reajustado. El modelo cuenta con 148,9 millones de parámetros y mantiene una representación a nivel de token proyectada de 768 a 128 dimensiones, en lugar de un único vector por texto.

La relevancia del modelo radica en que ofrece recuperación neuronal de calidad tipo ColBERT sin depender de representaciones bilingües o multilingües entrenadas con predominio del inglés. Las consultas se rellenan con `[MASK]` hasta 32 tokens y los documentos se codifican hasta 512 tokens, puntuando mediante MaxSim. Fue entrenado por destilación KL de un cross-encoder (bge-reranker-v2-m3) sobre 1 positivo y 7 negativos duros minados.

La versión del autor subraya un uso en producción de dos etapas: generación de candidatos con MoganBERT-Embed y reordenación con este modelo, dado que el índice multi-vector es decenas de veces mayor que un índice denso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con proyeccion 768→128 y puntuacion MaxSim (late interaction / ColBERT multi-vector) |
| Parametros totales | 148.768.512 (~148,9M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens para documentos; consultas rellenadas a 32 tokens con `[MASK]` |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo se basa en un encoder ModernBERT inicializado desde MoganBERT-Embed (149M parámetros) y adaptado a recuperación multi-vector con interacción tardía. Cada texto se representa mediante vectores por token, proyectados de 768 a 128 dimensiones y puntuados con MaxSim. Las consultas se rellenan a 32 tokens con `[MASK]` y los documentos admiten hasta 512 tokens.

El entrenamiento consistió en una única época de destilación KL desde el cross-encoder `bge-reranker-v2-m3`, con 1 positivo y 7 negativos duros minados, sobre 1×H100. Se usaron dos grupos de parámetros con tasas distintas: 1e-5 para el encoder y 1e-4 para la proyección, al iniciarse esta última de forma aleatoria. Los datos proceden de pares título→pasaje extraídos del corpus de preentrenamiento del autor más dos conjuntos de recuperación turcos basados en preguntas. Los pasajes se dividieron en el dominio de caracteres en fronteras de frase. Los negativos se minaron en el espacio de MoganBERT-Embed y se filtraron con tres reglas simultáneas: descartar el top 10, eliminar candidatos con el mismo identificador de grupo que la consulta y descartar todo lo que superase 0,95 de coseno.

## Capacidades

- Recuperación y reordenación de información en turco mediante representación multi-vector (ColBERT) y puntuación MaxSim.
- Encodificación por token con vectores proyectados de 128 dimensiones.
- Búsqueda sobre índices PLAID mediante la librería PyLate.
- Reordenación de candidatos con `pylate.rank.rerank` tras una etapa de generación de candidatos.
- Compatibilidad con la pipeline `sentence-similarity` y con `text-embeddings-inference`.
- Relleno de consultas a 32 tokens con `[MASK]` para alinear la entrada en recuperación.
- No dispone de capacidades generativas, de tool calling, de agentes ni multimodales.

## Casos de uso

- Buscador documental en turco: desplegar como reordenador de segunda etapa en una arquitectura candidato→rerank, usando un modelo denso para recuperar los primeros cientos de documentos y este modelo para afinarlos con MaxSim.
- Asistente de FAQ web en turco: codificar la base de preguntas frecuentes con `is_query=False` y consultar con `is_query=True`, obteniendo vectores por token que capturan coincidencias léxicas finas que un embedding denso suele perder.
- Recuperación en bases jurídicas turcas: la segmentación en fronteras de frase y la representación token a token ayudan cuando los términos clave aparecen dispersos en pasajes técnicos.
- Reranking en e-commerce turco: reordenar resultados de búsqueda de productos combinando título y descripción, con la ventaja del emparejamiento por token frente a un único vector.
- Investigación académica en IR turca: modelo base para reproducir el benchmark TurkColBERT con la pipeline oficial (PLAID, MaxSim exacto, `document_length=300`, `k=100`).
- Indexación de archivos internos: aplicar un pipeline de dos etapas (MoganBERT-Embed para candidatos, Mogan-ColBERT-TR para reordenar) controlando el coste de almacenamiento del índice multi-vector.

## Benchmarks y rendimiento

Resultados publicados por el autor en TurkColBERT con la pipeline oficial (índice PLAID, MaxSim exacto, `document_length=300`, `k=100`), promediados sobre los cinco conjuntos, todos ellos fuera del corpus de entrenamiento (zero-shot):

| Metrica (media de 5 conjuntos) | Valor |
|---|---|
| nDCG@10 | 31,81 |
| nDCG@100 | 35,53 |
| Recall@100 | 56,98 |
| mAP | 25,13 |

El benchmark evalúa con `document_length=300` mientras el modelo se entrenó con 512, por lo que el autor indica que estos valores son un límite inferior. No se publican resultados comparativos de MMLU, HumanEval ni GSM8K (no aplicables a un modelo de recuperación).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 148,9M parámetros en fp16 el peso ronda los 0,3 GB, pero la memoria real depende del tamaño de lote y de la longitud de documentos (hasta 512 tokens por documento).
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM en fp16 para tareas de codificación por lotes pequeños; el autor entrenó en 1×H100 para el ajuste completo, pero la inferencia es ligera.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (por ejemplo RTX 3060 o superior) para inference; el índice multi-vector es la limitación principal, no el modelo.
- Opciones de despliegue: PyLate (anotación `ColBERT`), `text-embeddings-inference` (endpoints compatibles), y uso de índice PLAID. No se indica soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles. El autor advierte que el índice multi-vector es decenas de veces mayor que uno denso, lo que afecta a memoria y velocidad de búsqueda sobre grandes colecciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mogan-ColBERT-TR | 148,9M | 512 (documentos) / 32 (consultas) | ColBERT multi-vector, turco | Apache 2.0 | Hugging Face (moganai) |
| MoganBERT-Embed | 149M | no disponible | Embedding denso, turco | Apache 2.0 | Hugging Face (moganai) |
| TurkColBERT (referencia del benchmark) | no disponible | no disponible | ColBERT multi-vector, turco | no disponible | no disponible |

No se dispone en la información proporcionada de resultados comparativos frente a TurkColBERT ni de otros modelos ColBERT turcos; los benchmarks del autor solo indican la media sobre TurkColBERT sin desglose por modelo rival.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos; al ser un modelo entrenado sobre un corpus turco, puede heredar sesgos de ese corpus.
- Riesgo de alucinación: no aplica directamente al ser un modelo de recuperación, pero la calidad de los resultados depende de la cobertura del índice; modelos fuera de dominio no están medidos.
- Idioma: únicamente turco, según la model card y los metadatos; no hay capacidades multilingües declaradas.
- Restricción de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la atribución y el tipo de distribución del repo al integrarlo.
- Caveat de producción: el índice multi-vector (PLAID) es decenas de veces más grande que un índice denso; el autor recomienda explícitamente el pipeline de dos etapas (MoganBERT-Embed para candidatos + Mogan-ColBERT-TR para reordenar) en producción.
- Los resultados del benchmark se obtuvieron con `document_length=300` frente a los 512 tokens de entrenamiento, lo que implica un margen de mejora no medido.
- No se informa de cuantizaciones disponibles ni de soporte de vLLM/Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moganai/Mogan-ColBERT-TR
- Modelo base MoganBERT-Embed: https://huggingface.co/moganai/MoganBERT-Embed
- Encoder base MoganBERT-TR: https://huggingface.co/moganai/MoganBERT-TR
- Artículo: https://huggingface.co/papers/2608.26344
- Colección MoganBERT: https://huggingface.co/collections/moganai/moganbert
- Página del modelo en moganai.com: https://moganai.com/en/models/mogan-colbert-tr
