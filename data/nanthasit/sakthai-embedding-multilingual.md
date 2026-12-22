# Nanthasit/sakthai-embedding-multilingual

## Resumen

SakThai Multilingual Embedding es un modelo de embeddings de frases basado en BERT, desarrollado por el usuario Nanthasit dentro de la familia SakThai. Se trata de un fine-tuning de `microsoft/Multilingual-MiniLM-L12-H384` que produce vectores densos de 384 dimensiones y está orientado a similitud semántica, recuperación de información (retrieval) y pipelines RAG multilingües. Con 117.653.760 parámetros y un repositorio de 0,5 GB, es un modelo ligero pensado para inferencia en CPU y despliegue en entornos edge.

Su relevancia práctica radica en que permite comparar frases con el mismo significado en distintos idiomas sin pasar por traducción intermedia: una consulta en inglés puede recuperar documentos en tailandés, francés o japonés dentro del mismo espacio vectorial. El modelo se publica bajo licencia MIT y es compatible con `sentence-transformers` y con Text Embeddings Inference, lo que facilita su integración en infraestructuras de búsqueda semántica existentes.

La ficha se basa en los metadatos del Hub y en la model card del autor. La evaluación formal (MTEB/STS) está pendiente según la propia documentación, por lo que los datos de rendimiento disponibles son comprobaciones internas no verificadas y no deben tratarse como resultados de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (familia MiniLM L12-H384) |
| Parametros totales | 117.653.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de la ventana del tokenizador MiniLM; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite cuantizacion por herramientas externas) |
| Idiomas soportados | Multilingüe, más de 50 idiomas según la model card (vocabulario MiniLM de 250.000 tokens) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 384 |
| Modelo base | microsoft/Multilingual-MiniLM-L12-H384 |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity / feature-extraction |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo encoder BERT, derivado del checkpoint `microsoft/Multilingual-MiniLM-L12-H384` mediante fine-tuning. La arquitectura MiniLM L12-H384 corresponde a 12 capas y una dimensión oculta de 384, con un tokenizador multilingüe de 250.000 tokens que cubre más de 50 idiomas. La salida es un vector de 384 dimensiones por frase, normalizado L2 por defecto (`normalize_embeddings=True`), adecuado para similitud por producto escalar o coseno.

El entrenamiento se realizó sobre un conjunto de datasets publicados por el mismo autor en el Hub: `Nanthasit/sakthai-combined-v6`, `Nanthasit/sakthai-combined-v7`, `Nanthasit/sakthai-kaggle-notebooks`, `Nanthasit/sakthai-irrelevance-supplement`, `Nanthasit/food-penguin-v1`, `Nanthasit/SimpleToolCalling` y `Nanthasit/sakthai-bench-v1`. La model card no detalla el número de tokens de entrenamiento, la composición exacta del corpus ni si se emplearon técnicas de contraste tipo Multiple Negatives Ranking Loss, DPO o RLHF. No se documenta ninguna innovación arquitectónica adicional (atención lineal, decodificación especulativa, etc.); las mejoras se atribuyen al ajuste fino sobre los datasets citados.

## Capacidades

- Generación de embeddings de frases de 384 dimensiones para similitud semántica y búsqueda semántica.
- Recuperación cross-lingual: consultas en un idioma y documentos en otro dentro del mismo espacio vectorial.
- Soporte de feature extraction a nivel de frase (pipeline `feature-extraction`).
- Integración nativa con `sentence-transformers` y compatibilidad con Text Embeddings Inference y endpoints.
- Inferencia en CPU verificada localmente según la model card, y orientación explícita a entornos edge.
- Uso en pipelines RAG como etapa de retrieval.
- Soporte multilingüe declarado de más de 50 idiomas.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica multilingüe: indexar un corpus con documentos en varios idiomas y recuperar los más relevantes ante una consulta en cualquier otro idioma soportado, gracias a que las representaciones de frases equivalentes quedan próximas en el espacio de 384 dimensiones.
- Etapa de retrieval en pipelines RAG: generar embeddings de chunks de documentación y de la pregunta del usuario para seleccionar los fragmentos más relevantes antes de pasarlos a un modelo generador, con la ventaja de que el modelo cabe en CPU y no requiere GPU dedicada.
- Deduplicación y agrupamiento de contenidos: calcular similitud coseno entre pares de frases o documentos para detectar duplicados, near-duplicates o clusters temáticos en corpus multilingües.
- Clasificación zero-shot por similitud: comparar la embedding de un texto con las embeddings de etiquetas o prototipos de clase para asignar categorías sin entrenar un clasificador específico.
- Sistemas de recomendación basados en contenido: representar ítems y perfiles de usuario como vectores de 384 dimensiones y ordenar candidatos por similitud coseno.
- Despliegue en entornos edge o sin GPU: servir la búsqueda semántica en dispositivos con recursos limitados o en contenedores CPU, aprovechando el tamaño reducido del modelo (0,5 GB de repo) y la compatibilidad con Text Embeddings Inference.
- Moderación y detección de similitud de plantillas: comparar mensajes entrantes con una base de patrones conocidos para señalar coincidencias semánticas en varios idiomas.

## Benchmarks y rendimiento

Los únicos datos disponibles son los declarados por el autor en el `model-index` de la model card. No son ejecuciones formales de MTEB y la mayoría están marcadas como no verificadas.

| Tarea | Dataset | Metrica | Valor | Verificado | Notas |
|---|---|---|---|---|---|
| sentence-similarity | SakThai cron eval 2026-07-31 | Cosine similarity (self-check) | 0,92 | No | Autocomprobación de inferencia en vivo; no es una ejecución formal de MTEB |
| sentence-similarity | SakThai cross-lingual smoke 2026-08-01 | Cross-lingual EN↔FR cosine | 0,9142 | Sí | Artefacto de smoke benchmark comprometido el 2026-08-01 |
| retrieval | Multilingual retrieval/STS pending | STS-Spearman | null | No | Pendiente de resultados formales de MTEB/STS; el autor espera un rango de ~0,75-0,85 propio de la familia MiniLM L12 multilingüe |

No se han publicado resultados de benchmarks formales (MTEB, MIRACL, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 117,6 M de parámetros, los pesos en fp32 ocupan aproximadamente 470 MB según la model card, por lo que la huella en memoria es inferior a 1 GB en fp32 y menor aún en fp16 o cuantizado.
- GPU recomendadas: no se especifican; el modelo está diseñado para inferencia en CPU y entornos edge, por lo que cualquier GPU consumer (por ejemplo, RTX 3060 o superiores) es sobrada. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1 GB de memoria libre; también funciona en CPU.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI) y endpoints compatibles; la model card menciona compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La model card indica que la inferencia en CPU está verificada localmente, pero no publica cifras de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| SakThai Multilingual Embedding | 117,6 M | 384 | no disponible | MIT | Hugging Face | Fine-tuning de Multilingual-MiniLM-L12-H384; evaluación formal pendiente |
| microsoft/Multilingual-MiniLM-L12-H384 | ~118 M (misma arquitectura) | 384 | no disponible | MIT (según el modelo base) | Hugging Face | Modelo base; referencia natural de comparación |
| Modelos de la familia MiniLM multilingüe | ~118 M | 384 | no disponible | MIT | Hugging Face | El autor sitúa el rendimiento esperado en el rango ~0,75-0,85 de STS-Spearman para la familia |

No se dispone de comparativas publicadas con otros modelos de embeddings multilingües en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks publicados son comprobaciones internas del autor, en su mayoría no verificadas, y no sustituyen a una evaluación formal de MTEB o de recuperación multilingüe.
- El rendimiento esperado en STS-Spearman (~0,75-0,85) es una estimación del autor basada en la familia MiniLM L12 multilingüe, no una medición del modelo.
- La longitud máxima de contexto no está documentada en la model card; conviene verificar la ventana del tokenizador MiniLM antes de usarlo con documentos largos.
- El modelo es exclusivamente de embeddings: no genera texto, no razona ni soporta tool calling o agentes.
- Al estar entrenado sobre datasets del propio autor (incluidos `SimpleToolCalling` y `sakthai-bench-v1`), existe riesgo de sesgo hacia los dominios y estilos presentes en esos corpus; no se documenta análisis de sesgos.
- No se documentan evaluaciones por idioma; el soporte de más de 50 idiomas es una afirmación de la model card y el rendimiento puede variar notablemente entre ellos.
- La licencia MIT permite uso comercial sin restricciones declaradas, pero el modelo base y los datasets de entrenamiento deben revisarse por separado si se requiere trazabilidad completa.
- La model card menciona 224 descargas en los metadatos del Hub y 627 en el texto; la discrepancia refleja fechas de captura distintas y no debe interpretarse como una métrica estable de adopción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-embedding-multilingual
- Perfil del autor en Hugging Face: https://huggingface.co/Nanthasit
- Colección SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- GitHub del autor: https://github.com/beer-sakthai
- Modelo base: https://huggingface.co/microsoft/Multilingual-MiniLM-L12-H384
- Modelo hermano: https://huggingface.co/Nanthasit/sakthai-embedding
