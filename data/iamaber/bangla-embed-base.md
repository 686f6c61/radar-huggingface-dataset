# iamaber/bangla-embed-base

## Resumen

`bangla-embed-base` (nombre interno `banglatok-embed-base`) es un modelo de embeddings de frases orientado a recuperación de información en bengalí (Bangla), banglish (bengalí romanizado) e inglés. Lo desarrolla el usuario `iamaber` y se publica en Hugging Face bajo la librería `sentence-transformers`. Su propósito es cubrir un hueco concreto: los modelos multilingües genéricos rinden mal cuando la consulta y el documento están en sistemas de escritura distintos (bengalí nativo frente a transliteración latina), un escenario muy habitual en búsqueda web y RAG en Bangladesh.

El modelo tiene 106.783.488 parámetros (unos 107 M) y un repositorio de 0,4 GB, lo que lo sitúa como una alternativa compacta frente a codificadores multilingües de mayor tamaño como BGE-M3 (el autor indica que es 5,3 veces más pequeño). Está construido sobre una arquitectura tipo RoBERTa y utiliza un tokenizador propio, `banglatok` (`bn-bpe-28k`, versión v0.6.3), diseñado específicamente para bengalí y texto romanizado.

La relevancia actual del modelo reside en su enfoque en recuperación híbrida (densa + BM25) y en escenarios code-mixed, con resultados declarados por el autor en benchmarks como Belebele, IndicQA, MIRACL, WANDS y pares bitexto de Dakshina y BanglaTLit. La licencia es CC-BY-SA-4.0, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (encoder transformer, uso como sentence embedding) |
| Parametros totales | 106.783.488 (~107 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; cuantizaciones derivadas no documentadas) |
| Idiomas soportados | bn (bengalí), en (inglés); incluye banglish / bengalí romanizado y texto code-mixed |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

Datos adicionales de metadatos: pipeline `sentence-similarity`, librería `sentence-transformers`, tamaño del repositorio 0,4 GB, compatible con Text Embeddings Inference (`text-embeddings-inference`) y con endpoints compatibles.

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia RoBERTa con 107 M de parámetros, empleado como codificador de frases para similitud semántica y extracción de características. El tokenizador es propio del proyecto `banglatok` (`bn-bpe-28k`, v0.6.3), entrenado con BPE sobre corpus bengalí y romanizado, lo que explica su comportamiento en consultas banglish frente a pasajes en escritura bengalí nativa.

La model card cita destilación de conocimiento (`knowledge-distillation`) como técnica de entrenamiento y menciona el uso de conjuntos de datos de recuperación y QA multilingües: `miracl/miracl`, `castorini/mr-tydi`, `nthakur/swim-ir-monolingual`, `google-research-datasets/tydiqa`, `google-research-datasets/dakshina`, `facebook/belebele` y `ai4bharat/IndicQA`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron etapas de RLHF/DPO (poco habituales en modelos de embeddings). Tampoco se documentan innovaciones como atención lineal o decodificación especulativa; el modelo es un encoder estándar orientado a representaciones vectoriales.

El autor promueve el uso combinado con búsqueda híbrida: los benchmarks incluyen resultados con BM25 ponderado (`w=0.10`) junto a la recuperación densa.

## Capacidades

- Generación de embeddings de frases y pasajes para similitud semántica y extracción de características.
- Recuperación de información (retrieval) densa y combinada con BM25 (búsqueda híbrida).
- Búsqueda semántica y construcción de pipelines RAG.
- Manejo de bengalí nativo (escritura bengalí) y bengalí romanizado (banglish), incluyendo correspondencia entre ambos sistemas de escritura (cross-script).
- Texto code-mixed bengalí-inglés.
- Capacidad multilingüe limitada a bengalí e inglés (según la etiqueta de idiomas `bn`, `en`).
- No es un modelo generativo: no soporta tool calling, function calling, agentes ni razonamiento multi-paso por sí mismo; su función es producir representaciones vectoriales que otros sistemas consumen.
- No dispone de modo de visión, audio ni etiquetas think.

## Casos de uso

- Búsqueda web en bengalí con consultas romanizadas: un usuario escribe "dhaka theke sylhet train er time koto?" y el modelo recupera pasajes en escritura bengalí nativa. Los resultados declarados en Belebele-bn-Latn (nDCG@10 de 77,35 en denso, Recall@10 de 88,44) respaldan este escenario, habitual en buscadores de Bangladesh donde la gente teclea en banglish.
- RAG sobre documentación en bengalí: indexar artículos, manuales o bases de conocimiento en bengalí y recuperar fragmentos relevantes para un LLM generador. Su tamaño de 107 M permite desplegarlo junto al generador con coste de memoria reducido.
- Atención al cliente en bengalí e inglés: recuperar respuestas de una FAQ o base de conocimiento ante consultas mezcladas en bengalí, inglés o banglish, usando la búsqueda híbrida (densa + BM25) para mejorar la precisión (nDCG@10 híbrido de 90,06 en Belebele-bn y 90,10 en IndicQA-bn-eval).
- Deduplicación y agrupación de documentos bengalíes: calcular similitud entre textos para eliminar duplicados o clusterizar noticias y contenidos en bengalí.
- Búsqueda en catálogos de comercio electrónico con consultas en inglés o bengalí: el benchmark WANDS-en (nDCG@10 denso de 64,84; híbrido 69,85) indica un rendimiento razonable en recuperación de productos en inglés en modo zero-shot.
- Normalización y emparejamiento cross-script: enlazar registros escritos en bengalí nativo con sus transliteraciones latinas (nombres, topónimos, entidades) gracias a los resultados en Dakshina-bn-test (nDCG@10 de 99,71) y BanglaTLit-bn-test (nDCG@10 de 99,21).
- Filtrado semántico previo a un LLM: seleccionar los k pasajes más relevantes de un corpus grande antes de pasarlos a un modelo generativo, reduciendo coste de contexto.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Dataset | Configuracion | Metrica | Valor |
|---|---|---|---|
| Belebele-bn-Latn (romanizado a bengalí, zero-shot) | ben_Latn, test | nDCG@10 (denso) | 77,35 |
| Belebele-bn-Latn | ben_Latn, test | Recall@10 (denso) | 88,44 |
| Belebele-bn-Latn | ben_Latn, test | MRR@10 (denso) | 73,80 |
| Belebele-bn (bengalí nativo, zero-shot) | ben_Beng, test | nDCG@10 (denso) | 88,20 |
| Belebele-bn | ben_Beng, test | nDCG@10 (híbrido BM25 w=0,10) | 90,06 |
| IndicQA-bn-eval (bengalí nativo, zero-shot, 250 docs) | indicqa.bn, test | nDCG@10 (denso) | 83,91 |
| IndicQA-bn-eval | indicqa.bn, test | nDCG@10 (híbrido BM25 w=0,10) | 90,10 |
| MIRACL-bn-dev (bengalí nativo, in-domain, 297k docs) | bn, dev | nDCG@10 (denso) | 77,80 |
| MIRACL-bn-dev | bn, dev | nDCG@10 (híbrido BM25 w=0,10) | 78,70 |
| WANDS-en (inglés e-commerce, zero-shot, 43k docs) | full | nDCG@10 (denso) | 64,84 |
| WANDS-en | full | nDCG@10 (híbrido BM25 w=0,10) | 69,85 |
| BanglaTLit-bn-test (bitexto cross-script, in-domain) | test | nDCG@10 (denso) | 99,21 |
| BanglaTLit-bn-test | test | Recall@10 (denso) | 99,56 |
| BanglaTLit-bn-test | test | MRR@10 (denso) | 99,09 |
| Dakshina-bn-test (bitexto cross-script, in-domain) | test | nDCG@10 (denso) | 99,71 |
| Dakshina-bn-test | test | Recall@10 (denso) | 99,88 |
| Dakshina-bn-test | test | MRR@10 (denso) | 99,66 |

La model card resume además dos comparaciones frente a alternativas: 0,774 frente a 0,387 de nDCG@10 en bengalí romanizado zero-shot, y 0,833 frente a 0,849 de nDCG@10 en la media de bengalí nativo (modo denso). No se especifica en la información disponible qué modelos concretos se usaron en esas dos cifras agregadas; el gráfico de comparación menciona `multilingual-e5-base`, `multilingual-e5-large` y `bge-m3`.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, los 107 M de parámetros ocupan aproximadamente 0,43 GB; en FP16/BF16, unos 0,21 GB; en INT8, unos 0,11 GB. A ello hay que sumar el coste de los embeddings en memoria y el índice vectorial, que depende del corpus.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para inferencia por lotes moderados; no requiere A100 ni H100. Funciona en GPUs de consumo como RTX 3060, RTX 4060 o superiores, e incluso en CPU para volúmenes bajos.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna, y también en CPU.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI, etiqueta `text-embeddings-inference`), endpoints compatibles del Hub; no se documentan en la información disponible integraciones específicas con Ollama o llama.cpp (el formato GGUF no está indicado).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 bengalí nativo (media, denso) | nDCG@10 romanizado zero-shot | Licencia |
|---|---|---|---|---|---|
| banglatok-embed-base | ~107 M | no disponible | 0,833 (según autor) | 0,774 (según autor) | CC-BY-SA-4.0 |
| multilingual-e5-base | ~278 M | no disponible | no disponible | 0,387 (según autor) | MIT (según fuente externa, no en la info) |
| multilingual-e5-large | ~560 M | no disponible | no disponible | no disponible | MIT (según fuente externa, no en la info) |
| bge-m3 | ~568 M | no disponible | 0,849 (según autor) | no disponible | MIT (según fuente externa, no en la info) |

Notas: las cifras de `multilingual-e5-base`, `multilingual-e5-large` y `bge-m3` provienen de la comparación publicada por el autor en la model card; no se detalla en la información disponible qué fila corresponde a cada modelo salvo el par 0,774 frente a 0,387 (romanizado) y 0,833 frente a 0,849 (bengalí nativo). El autor indica que el modelo es 5,3 veces más pequeño que BGE-M3.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); conviene reproducirlos en el dominio propio antes de adoptar el modelo en producción.
- Cobertura de idiomas limitada a bengalí e inglés; el rendimiento en otros idiomas no está documentado.
- La longitud máxima de contexto no se especifica en la información disponible, lo que impide planificar la fragmentación de documentos largos sin consultar la configuración del tokenizador y del modelo.
- Riesgo de alucinación no aplicable en sentido generativo (es un modelo de embeddings), pero sí existe riesgo de recuperación incorrecta en dominios muy alejados de los datos de entrenamiento; el rendimiento en WANDS-en zero-shot (nDCG@10 de 64,84) es notablemente inferior al obtenido en bengalí in-domain.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución y obliga a compartir las obras derivadas bajo la misma licencia; hay que revisar las implicaciones para productos propietarios.
- Al ser un modelo de 107 M, su capacidad semántica es menor que la de codificadores multilingües más grandes en tareas fuera de bengalí; la media de bengalí nativo (0,833) es ligeramente inferior a la reportada para BGE-M3 (0,849).
- El modelo depende de un tokenizador propio (`banglatok`); cualquier cambio de tokenizador invalida los embeddings precalculados.
- No se documentan sesgos conocidos ni evaluación de robustez frente a texto ofensivo o dominios sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamaber/bangla-embed-base
- Repositorio del proyecto de embeddings: https://github.com/iamaber/banglatok-embed
- Tokenizador en Hugging Face: https://huggingface.co/iamaber/banglatok-bn-bpe-28k
- Repositorio del tokenizador: https://github.com/iamaber/banglatok
- Playground del tokenizador: https://huggingface.co/spaces/iamaber/banglatok-playground
- Gráfico de comparación de benchmarks (SVG): https://huggingface.co/iamaber/banglatok-embed-base/resolve/main/assets/benchmark_comparison.svg
