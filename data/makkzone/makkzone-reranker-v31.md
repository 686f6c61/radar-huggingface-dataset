# makkzone/makkzone-reranker-v31

## Resumen
makkzone-reranker-v31 es un modelo de reranking en inglés desarrollado por el usuario makkzone, publicado en Hugging Face con el identificador `makkzone/makkzone-reranker-v31`. Su función es ordenar una lista corta de títulos de preguntas de programación según la intención de duplicado, es decir, identificar qué títulos plantean la misma pregunta que una consulta dada. Requiere un recuperador previo que genere el conjunto de candidatos, ya que las puntuaciones dependen del resto de títulos presentes en la lista.

El modelo no es un transformer único, sino un ensamblaje (ensemble) que combina tres componentes preentrenados congelados o ajustados: un cross-encoder MiniLM ajustado para clasificación de pares, encodings de frase de 192 tokens de Yuan-embedding-2.0-en y BGE-small-en-v1.5, además de características a nivel de lista como solapamiento léxico, un clasificador de texto y estadísticas de frecuencia, relevancia y coocurrencia de títulos indexadas por hash. Fue entrenado específicamente sobre el split de entrenamiento de StackOverflowDupQuestions, con 19.335 listas de consultas.

Es relevante ahora porque añade una capa especializada de reranking en dominio de preguntas técnicas duplicadas, con evaluación local documentada (MAP 0,58651, nDCG@10 0,65804 y MRR 0,60396 sobre 2.992 consultas de test), y porque explicita sus limitaciones de generalización y sus posibles sesgos hacia títulos familiares. Su tamaño de repositorio es de 0,1 GB y la licencia no está declarada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensemble de cross-encoder MiniLM (48 tokens de par), encodings de frase de 192 tokens (Yuan) y encodings bidireccionales de 24 tokens (BGE, capas 8 y 12) más características a nivel de lista |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventanas de componente: 192 tokens de frase, 48 tokens de par MiniLM, 24 tokens BGE) |
| Tipos de cuantización | no disponible (pesos safetensors; no se documentan cuantizaciones GGUF ni otras) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors, con código Python (`reranker.py`) para inferencia |

## Arquitectura y entrenamiento
El modelo combina tres rutas de puntuación: un cross-encoder MiniLM ajustado sobre pares de 48 tokens, encodings de frase de 192 tokens obtenidos de Yuan-embedding-2.0-en, y encodings bidireccionales sobre entradas de 24 tokens de BGE-small-en-v1.5 utilizando las capas 8 y 12 para una cabeza de tokens. A esto se añaden características a nivel de lista, entre ellas solapamiento léxico, un clasificador de texto y contadores de frecuencia de títulos de entrenamiento, relevancia y coocurrencia indexados mediante hashes.

El entrenamiento se realizó sobre el split de entrenamiento de StackOverflowDupQuestions, con 19.335 listas de consultas; 300 listas adicionales ajustaron los pesos de fusión y 200 seleccionaron la configuración. El split excluyó coincidencias normalizadas de consulta con la partición de test. Versiones anteriores del proyecto evaluaron el mismo benchmark de test y usaron ejemplos de desarrollo de AskUbuntuDupQuestions, StackOverflowDupQuestions y SciDocsRR, aunque no se emplearon etiquetas de relevancia de test para ajustar la versión V31. El solapamiento con el preentrenamiento de los modelos base es desconocido. El modelo y el empaquetado se desarrollaron con Codex.

## Capacidades
- Reranking de listas cortas de títulos de preguntas de programación por intención de duplicado.
- Puntuación condicionada al conjunto de candidatos: las puntuaciones dependen del resto de títulos de la lista.
- Combinación de señales semánticas (cross-encoder y encodings de frase) con señales léxicas y estadísticas de lista.
- Uso en pipelines de recuperación en dos etapas: recuperador previo más reranker.
- Inferencia mediante script Python (`reranker.py`) con dependencias fijadas: Python 3.11, torch 2.9.1, transformers 4.57.6, scikit-learn 1.9.1, numpy, safetensors y huggingface_hub.
- Reproducibilidad mediante el parámetro `revision` con el mismo commit del Hub.
- Soporte únicamente en inglés; no se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso
- Deduplicación de preguntas en foros técnicos: el modelo ordena una lista de títulos candidatos y coloca los que expresan la misma intención que la consulta, facilitando el cierre o fusión de duplicados.
- Mejora de búsqueda interna en bases de conocimiento de programación: tras un recuperador léxico o vectorial, se reordenan los resultados para priorizar preguntas equivalentes.
- Enrutado de tickets de soporte técnico: dado un título de incidencia, se ordenan títulos históricos para localizar incidencias ya resueltas con la misma causa.
- Construcción de un sistema de preguntas frecuentes: se agrupan títulos con intención duplicada antes de redactar respuestas consolidadas.
- Evaluación de recuperadores: como componente de reranking en experimentos de information retrieval con métricas MAP, nDCG@10 y MRR.
- Moderación y curación de contenido: priorizar títulos candidatos a revisión manual por posible duplicado en un corpus de preguntas de programación.
- Prototipado de pipelines RAG en dominio de programación: rerankear chunks o títulos recuperados antes de pasar el contexto al generador.

## Benchmarks y rendimiento
Evaluación local con pytrec_eval sobre 2.992 consultas de test de StackOverflowDupQuestions y 89.470 pares, usando puntuaciones de componente en caché:

| Métrica | Valor |
|---|---|
| MAP | 0,58651 |
| nDCG@10 | 0,65804 |
| MRR | 0,60396 |

La diferencia de MAP emparejada frente a V29 fue de +0,13 puntos en una escala de 100, con un intervalo de confianza bootstrap al 95 % por consulta de −0,12 a +0,39. El autor indica que la ganancia es inconcluyente y no reclama generalización a nuevos dominios. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- Tamaño de repositorio: 0,1 GB, por lo que cabe en GPU consumer con holgura.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio y los componentes (MiniLM, BGE-small, Yuan-embedding-2.0-en), es previsible que quepa en GPUs consumer de 8 GB o menos, aunque el dato no está confirmado.
- GPU recomendadas: no disponible; cualquier GPU con soporte PyTorch 2.9.1 debería ser suficiente para los componentes declarados.
- Opciones de despliegue: inferencia mediante el script `reranker.py` del repositorio con PyTorch y transformers. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| makkzone-reranker-v31 | Ensemble de cross-encoder y encodings de frase | en | no disponible (ventanas de componente 24-192 tokens) | no disponible | Hugging Face |
| cross-encoder/ms-marco-MiniLM-L6-v2 | Cross-encoder | en | no disponible en la información | no disponible en la información | Hugging Face (usado como componente) |
| BAAI/bge-small-en-v1.5 | Encoder de embeddings | en | no disponible en la información | no disponible en la información | Hugging Face (usado como componente) |
| IEITYuan/Yuan-embedding-2.0-en | Encoder de embeddings | en | no disponible en la información | no disponible en la información | Hugging Face (usado como componente) |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias
- Modelo en dominio: entrenado sobre StackOverflowDupQuestions; el autor no reclama generalización a nuevos dominios.
- Las puntuaciones dependen del conjunto de candidatos; deben compararse rankings generados con el mismo conjunto.
- Las características de lista incluyen frecuencia de títulos de entrenamiento, relevancia y coocurrencia indexadas por hash, lo que puede favorecer títulos familiares y sesgar los resultados.
- Los hashes permiten emparejar títulos conocidos y no constituyen una garantía de anonimato; se recomienda evitar entradas sensibles.
- Las preguntas largas y los bloques de código pueden truncarse (ventanas de 192, 48 y 24 tokens según componente).
- El solapamiento con los datos de preentrenamiento de los modelos base es desconocido.
- Licencia no declarada: no hay una licencia de reutilización separada para las contribuciones originales, lo que supone un riesgo para uso comercial o redistribución.
- La ganancia frente a V29 no es concluyente según el propio autor (intervalo bootstrap cruza cero).
- Requiere un recuperador previo; no es un modelo generativo ni autónomo para búsqueda.
- Modelo recién publicado en el Hub (creado el 2026-12-27) con 0 descargas y 0 likes, sin ecosistema de terceros validado.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/makkzone/makkzone-reranker-v31
- Modelo base MiniLM: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2/tree/233902d25c440f23af6f7d6e94d2946bac0bee0a
- Modelo base Yuan: https://huggingface.co/IEITYuan/Yuan-embedding-2.0-en
- Modelo base BGE: https://huggingface.co/BAAI/bge-small-en-v1.5
- Dataset: https://huggingface.co/datasets/mteb/StackOverflowDupQuestions
