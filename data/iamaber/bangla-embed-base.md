# iamaber/bangla-embed-base

## Resumen

`iamaber/bangla-embed-base` es un modelo de embeddings de recuperación (retrieval) de 106,8 millones de parámetros desarrollado por el usuario iamaber, diseñado específicamente para bangla, banglish (bengalí romanizado), inglés y texto code-mixed. Se construye sobre una arquitectura RoBERTa encoder de 12 capas y 768 dimensiones, y emplea el tokenizador `bn-bpe-28k` de 27.760 tokens del proyecto banglatok en lugar del vocabulario XLM-R de 250k, lo que reduce los parámetros de embedding de 256M a 21,3M y deja el modelo completo en 427 MB en disco.

El modelo resuelve un problema concreto: la recuperación semántica en escenarios donde el bangla nativo convive con banglish y texto code-mixed, algo habitual en búsqueda web, RAG y atención al cliente en Bangladesh. Según el autor, es 5,3 veces más pequeño y 2,3 veces más rápido en GPU que `BAAI/bge-m3` (567M, 2,27 GB), y duplica el nDCG@10 de bge-m3 en bengalí romanizado (`belebele-bn-latn`).

El modelo se publica bajo licencia CC BY-SA 4.0, con pesos en safetensors y compatibilidad con sentence-transformers y text-embeddings-inference. Su relevancia actual radica en ofrecer una alternativa ligera y especializada para pipelines de búsqueda híbrida (denso + BM25 con filtrado por script) en un idioma con poca cobertura de modelos de embedding dedicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RoBERTa encoder (12 capas, 768 de dimensión oculta, 12 cabezas de atención) |
| Parámetros totales | 106.783.488 (106,8M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no indicadas) |
| Idiomas soportados | Bangla (bn), inglés (en), banglish / bengalí romanizado y texto code-mixed |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Safetensors (tamaño del repo: 0,4 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder RoBERTa de 12 capas con 768 dimensiones ocultas y 12 cabezas de atención, orientado a la extracción de features y a la similitud semántica entre frases. La decisión arquitectónica más destacada es el uso del tokenizador `bn-bpe-28k` (27.760 tokens) procedente de banglatok en lugar de un vocabulario multilingüe grande tipo XLM-R (250k). Esta elección reduce drásticamente la matriz de embeddings (de 256M a 21,3M de parámetros) y permite un modelo total de 106,8M parámetros y 427 MB en disco, con una velocidad en GPU 2,3 veces superior a la de `BAAI/bge-m3`.

El entrenamiento combina conocimiento destilado (knowledge distillation) con datos de múltiples conjuntos de recuperación y QA: MIRACL, Mr. TyDi, SWIM-IR monolingüe, TyDiQA, Dakshina, Belebele e IndicQA. El checkpoint publicado se identifica como `hc07-r2-soup-3way`, lo que sugiere un model soup de tres checkpoints. El autor reporta que el modelo está pensado para funcionar en configuración híbrida con BM25 con filtrado por script (script-gated BM25), con un peso `w=0.10` en las evaluaciones híbridas. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición porcentual del dataset ni si se aplicaron técnicas de RLHF/DPO (poco habituales en modelos de embedding).

## Capacidades

- Generación de embeddings de frases y pasajes para similitud semántica y recuperación densa.
- Recuperación cross-script: consultas en banglish (bengalí romanizado) recuperan pasajes en bangla nativo y viceversa.
- Manejo de texto code-mixed bangla-inglés, frecuente en redes sociales y comercio electrónico.
- Búsqueda semántica y búsqueda híbrida (denso + BM25) con filtrado por script.
- Soporte de RAG (retrieval-augmented generation) como componente de recuperación.
- Extracción de features (feature-extraction) para tareas posteriores de clasificación o clustering.
- Multilingüe limitado a bangla e inglés, con énfasis en el par bangla/banglish.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni modo thinking.
- Compatible con text-embeddings-inference y con la librería sentence-transformers.

## Casos de uso

- Búsqueda web y de documentos en bangla con consultas en banglish: usuarios que escriben "dhaka theke sylhet train er time koto" recuperan pasajes en bangla nativo sobre horarios de tren. El modelo está entrenado específicamente para este cruce de scripts, con nDCG@10 de 99,21 en BanglaTLit y 99,71 en Dakshina.
- RAG sobre corpus en bangla: indexar artículos, FAQ o documentación en bangla y recuperar fragmentos relevantes para un LLM generador. Los 106,8M de parámetros permiten desplegar el retriever en la misma GPU que el generador sin agotar VRAM.
- Atención al cliente en comercio electrónico bangladesí: los clientes escriben mezclando bangla, banglish e inglés; el modelo genera embeddings robustos a esa mezcla y permite enrutar consultas a la sección correcta del catálogo o a la FAQ correspondiente.
- Búsqueda híbrida en producción: combinar los embeddings densos con BM25 y filtrado por script. El autor reporta mejoras consistentes al añadir BM25 con peso 0,10 (por ejemplo, nDCG@10 de 83,91 a 90,10 en IndicQA-bn y de 88,20 a 90,06 en Belebele-bn).
- Deduplicación y clustering de contenido en bangla: generar embeddings de noticias, reseñas o publicaciones y agrupar por similitud semántica para detectar duplicados o temas emergentes.
- Clasificación y moderación de contenido code-mixed: usar los embeddings como entrada de un clasificador ligero para detectar spam, toxicidad o categorizar publicaciones en redes sociales bangladesíes.
- Recuperación zero-shot en inglés: aunque el foco es bangla, el modelo mantiene capacidades en inglés (nDCG@10 de 64,84 denso y 69,85 híbrido en WANDS-en), lo que permite usarlo en corpus bilingües.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Dataset | Configuración | Métrica | Denso | Híbrido BM25 (w=0.10) |
|---|---|---|---|---|
| BanglaTLit-bn-test (Banglish a Bangla) | test | nDCG@10 | 99,21 | no disponible |
| BanglaTLit-bn-test (Banglish a Bangla) | test | Recall@10 | 99,56 | no disponible |
| BanglaTLit-bn-test (Banglish a Bangla) | test | MRR@10 | 99,09 | no disponible |
| Dakshina-bn-test (Banglish a Bangla) | test | nDCG@10 | 99,71 | no disponible |
| Dakshina-bn-test (Banglish a Bangla) | test | Recall@10 | 99,88 | no disponible |
| Dakshina-bn-test (Banglish a Bangla) | test | MRR@10 | 99,66 | no disponible |
| Belebele-bn-Latn (romanizado a Bangla) | ben_Latn, test | nDCG@10 | 77,35 | no disponible |
| Belebele-bn-Latn (romanizado a Bangla) | ben_Latn, test | Recall@10 | 88,44 | no disponible |
| Belebele-bn-Latn (romanizado a Bangla) | ben_Latn, test | MRR@10 | 73,80 | no disponible |
| Belebele-bn (bangla nativo) | ben_Beng, test | nDCG@10 | 88,20 | 90,06 |
| IndicQA-bn-eval (bangla nativo) | indicqa.bn, test | nDCG@10 | 83,91 | 90,10 |
| MIRACL-bn-dev (bangla nativo, 297k docs) | bn, dev | nDCG@10 | 77,80 | 78,70 |
| WANDS-en (e-commerce inglés zero-shot, 43k docs) | full | nDCG@10 | 64,84 | 69,85 |

El autor afirma además que el modelo duplica el nDCG@10 de `BAAI/bge-m3` en `belebele-bn-latn` y supera a bge-m3 en los tres pilares de recuperación cuando se combina con BM25 con filtrado por script. No se han publicado en la información disponible resultados comparativos numéricos completos frente a bge-m3, multilingual-e5-base o multilingual-e5-large más allá de esas afirmaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa 427 MB en FP32 (106,8M parámetros). En FP16 ocupa aproximadamente 214 MB y en INT8 unos 107 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente (RTX 3060, RTX 4090, A100, H100). Para indexación de corpus grandes (cientos de miles de documentos, como los 297k de MIRACL-bn) se recomienda una GPU con mayor throughput como A100 o H100 para reducir el tiempo de encoding.
- Cabe en GPU consumer: sí, en todas las GPU NVIDIA modernas, incluidas las de gama de entrada, y también en CPU para cargas pequeñas.
- Opciones de despliegue: sentence-transformers (librería nativa), text-embeddings-inference (soporte indicado en los tags), y cualquier servidor compatible con la API de sentence-transformers. No se indica soporte explícito de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput estimados: el autor indica que es 2,3 veces más rápido en GPU que `BAAI/bge-m3` (567M, 2,27 GB), pero no se proporcionan cifras absolutas de latencia ni de documentos por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño en disco | Contexto | Idiomas foco | Licencia | nDCG@10 Belebele-bn-Latn |
|---|---|---|---|---|---|---|
| iamaber/bangla-embed-base | 106,8M | 427 MB | no disponible | bn, en, banglish | CC BY-SA 4.0 | 77,35 (denso) |
| BAAI/bge-m3 | 567M | 2,27 GB | no disponible | multilingüe (100+) | MIT | aproximadamente la mitad según el autor |
| multilingual-e5-base | no disponible en la información | no disponible | no disponible | multilingüe | MIT | no disponible |
| multilingual-e5-large | no disponible en la información | no disponible | no disponible | multilingüe | MIT | no disponible |

El autor sitúa a bangla-embed-base como 5,3 veces más pequeño y 2,3 veces más rápido que bge-m3, con el doble de nDCG@10 en bengalí romanizado. No se dispone de cifras concretas de multilingual-e5-base ni multilingual-e5-large en la información proporcionada; el gráfico de comparación del repositorio las incluye, pero los valores no están en el texto disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`) en el model-index; conviene reproducirlos en el dominio propio antes de adoptar el modelo en producción.
- El modelo está especializado en bangla, banglish e inglés; su rendimiento en otros idiomas no está documentado y probablemente sea pobre.
- La longitud máxima de contexto no se especifica en la información disponible, lo que impide planificar el troceado (chunking) de documentos largos con precisión.
- El rendimiento en inglés zero-shot es moderado (nDCG@10 de 64,84 en WANDS-en), inferior al de modelos multilingües grandes; no es adecuado como retriever principal en inglés.
- La licencia CC BY-SA 4.0 exige atribución y compartir bajo la misma licencia las obras derivadas, lo que puede ser restrictivo para uso comercial propietario; revisar la compatibilidad con el producto antes de integrarlo.
- El modelo es un encoder de embeddings: no genera texto, no soporta tool calling ni razonamiento multi-paso, y no debe usarse como LLM.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que la comunidad de usuarios y el soporte son muy limitados; el mantenimiento depende de un único autor.
- El autor recomienda explícitamente el uso híbrido con BM25 con filtrado por script; el rendimiento en modo puramente denso es inferior en varios conjuntos (por ejemplo, IndicQA-bn: 83,91 denso frente a 90,10 híbrido).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamaber/bangla-embed-base
- Repositorio GitHub: https://github.com/iamaber/bangla-embeddings
- Tokenizador banglatok bn-bpe-28k: https://huggingface.co/iamaber/banglatok-bn-bpe-28k
- Repositorio banglatok: https://github.com/iamaber/banglatok
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Dataset BanglaTLit: https://huggingface.co/datasets/farhanishmam/BanglaTLit
- Dataset Dakshina: https://huggingface.co/datasets/google-research-datasets/dakshina
- Dataset Belebele: https://huggingface.co/datasets/facebook/belebele
- Dataset IndicQA: https://huggingface.co/datasets/ai4bharat/IndicQA
- Dataset MIRACL: https://huggingface.co/datasets/miracl/miracl
- Dataset Mr. TyDi: https://huggingface.co/datasets/castorini/mr-tydi
- Dataset SWIM-IR monolingüe: https://huggingface.co/datasets/nthakur/swim-ir-monolingual
- Dataset TyDiQA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- Dataset WANDS: https://huggingface.co/datasets/wayfair/WANDS
