# minishlab/shimmer-multilingual

## Resumen

shimmer-multilingual es un modelo de recuperación dispersa (sparse retrieval) desarrollado por Minishlab, construido a partir de los embeddings estáticos de blink-multilingual-64M. Su objetivo es sustituir a BM25 en más de 100 idiomas sin necesidad de estadísticas de corpus externas: cada documento se representa mediante una búsqueda dispersa sobre un vocabulario de 250.000 tokens, y las consultas se ponderan con una constante por token, lo que permite consultar sin codificación previa.

El modelo tiene aproximadamente 3,0 millones de parámetros (6.290.565 pesos en los metadatos del Hub) y ocupa unos 26 MB en disco, con el repositorio completo en torno a 34 MB. No es un modelo generativo: es un modelo de embeddings estáticos orientado a recuperación de información, con una arquitectura de bolsa de palabras ponderada derivada de Model2Vec. Su relevancia actual radica en que ofrece un reemplazo directo de BM25 que supera al baseline en la mayoría de benchmarks multilingües sin depender de la distribución del corpus, lo que lo hace útil cuando el dominio cambia con frecuencia o cuando importa más la superposición semántica que la coincidencia exacta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estáticos dispersos (Model2Vec / SparseStaticModel) |
| Parametros totales | 6.290.565 (aproximadamente 3,0M según la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de bolsa de palabras sin ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Más de 100 idiomas (af, am, ar, as, ast, az, be, bg, bn, br, ca, ceb, ckb, co, cs, cy, da, de, el, en, eo, es, et, eu, fa, fi, fil, fo, fr, fy, ga, gd, gl, gu, ha, haw, he, hi, hmn, hr, ht, hu, hy, id, ig, ilo, is, it, ja, jv, ka, kk, km, kn, ko, ku, ky, la, lb, lo, lt, lv, mg, mi, min, mk, ml, mn, mr, ms, mt, my, ne, nl, no, ny, oc, or, pa, pap, pl, ps, pt, ro, ru, rw, sd, si, sk, sl, sm, sn, so, sq, sr, ss, st, su, sv, sw, ta, te, tg, th, tn, tr, tt, uk, ur, uz, vi, xh, yi, yo, zh, zu) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | minishlab/blink-multilingual-64M |
| Libreria | model2vec |
| Tamano en disco | 26 MB (repositorio completo: aproximadamente 34 MB) |
| Vocabulario | 250.000 tokens |

## Arquitectura y entrenamiento

shimmer-multilingual no es un transformer generativo, sino un modelo de recuperación dispersa derivado de los embeddings estáticos de blink-multilingual-64M. La representación de documentos se obtiene mediante un tokenizador y una búsqueda dispersa sobre el vocabulario de 250.000 tokens, con una velocidad de indexación del orden de cientos de miles de documentos por segundo. Las consultas se ponderan con una constante por token, de modo que la fase de consulta no requiere codificación: la representación de un documento depende únicamente del texto del documento, no del corpus ni del índice.

Los pesos están integrados en el propio vocabulario del modelo, por lo que pueden almacenarse como impactos en cualquier índice invertido sin necesitar estadísticas del corpus. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO, ya que no se trata de un modelo de lenguaje generativo. La innovación principal es precisamente la eliminación de las estadísticas de corpus externas que requiere BM25, manteniendo un rendimiento superior en la mayoría de benchmarks multilingües.

## Capacidades

- Recuperación de información dispersa multilingüe en más de 100 idiomas.
- Representación de documentos mediante búsqueda dispersa sobre un vocabulario de 250.000 tokens.
- Codificación de consultas sin coste de codificación (ponderación por constante por token).
- Compatibilidad con índices invertidos: los pesos pueden almacenarse como impactos.
- Sustitución directa de BM25 sin estadísticas de corpus externas.
- Integración con Model2Vec mediante `SparseStaticModel` y con Sentence Transformers mediante `SparseEncoder`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo de pensamiento, al no ser un modelo generativo.

## Casos de uso

- Búsqueda documental multilingüe: el modelo indexa documentos en más de 100 idiomas y devuelve puntuaciones de similitud dispersa, lo que permite construir motores de búsqueda que funcionan igual de bien en español, árabe o tailandés sin ajustar estadísticas del corpus.
- Sustitución de BM25 en pipelines existentes: al ser un reemplazo directo, se puede integrar en un sistema de recuperación ya basado en índices invertidos almacenando los pesos del modelo como impactos, sin cambiar la infraestructura de indexación.
- Recuperación en dominios cambiantes: cuando la distribución del corpus varía con frecuencia (por ejemplo, noticias o catálogos que se renuevan), el modelo mantiene el rendimiento porque no depende de estadísticas del corpus para puntuar.
- Búsqueda semántica ligera en producción: con 26 MB en disco y cientos de miles de documentos indexados por segundo, es adecuado para servicios de búsqueda con requisitos de latencia estrictos y recursos limitados.
- Filtrado y deduplicación de documentos a gran escala: la representación dispersa permite comparar documentos mediante producto de matrices dispersas, útil para detectar duplicados o agrupar contenidos similares en corpus multilingües.
- Recuperación previa en pipelines RAG: puede actuar como primera etapa de recuperación (retriever) antes de un reranker o de un modelo generativo, aprovechando su velocidad y su cobertura multilingüe.
- Búsqueda en catálogos y bases de conocimiento internas: al no requerir un corpus de entrenamiento específico, se puede desplegar sobre colecciones privadas en varios idiomas sin reentrenamiento.

## Benchmarks y rendimiento

Los resultados publicados en la model card (todas las puntuaciones multiplicadas por 100) comparan shimmer-multilingual con BM25 y con blink-multilingual-64M:

| Dataset | Metrica | blink-multilingual-64M | BM25 | shimmer-multilingual |
|---|---|---:|---:|---:|
| MIRACL | nDCG@10 | 29,37 | 23,64 | 39,41 |
| NanoMIRACL | nDCG@10 | 65,41 | 52,32 | 66,21 |
| MNanoBEIR | nDCG@10 | 41,18 | 43,92 | 48,05 |
| MMTEB (Multilingual, v2.1) retrieval | nDCG@10 | 48,78 | 44,16 | 51,91 |
| RTEB (beta) | nDCG@10 | 27,62 | 36,80 | 38,63 |

Notas de evaluación de la model card: MIRACL se evalúa sobre el conjunto de desarrollo con todos los corpus completos en 18 idiomas; NanoMIRACL y MNanoBEIR provienen de HAKARI-Bench; MMTEB (Multilingual, v2.1) retrieval cubre 14 tareas y excluye LEMBPasskeyRetrieval por ser sintética; RTEB corresponde al conjunto principal. La model card advierte de que el tokenizador BM25 de MTEB no trata igual de bien todos los alfabetos, en particular hindi, telugu y tailandés.

Resultados por idioma en MIRACL (nDCG@10, subconjunto disponible en la información proporcionada):

| Idioma | blink-multilingual-64M | BM25 | shimmer-multilingual |
|---|---:|---:|---:|
| ar | 30,08 | 36,37 | 43,03 |
| bn | 43,44 | 21,01 | 52,23 |
| de | 16,77 | 15,50 | 22,65 |
| en | 19,14 | 24,83 | 35,19 |
| es | 20,92 | 22,08 | 31,05 |
| fa | 23,29 | 26,46 | 33,87 |
| fi | 39,85 | 45,62 | 53,48 |
| fr | 15,23 | 12,50 | 18,59 |
| hi | 26,69 | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo ocupa 26 MB en disco y aproximadamente 3,0M de parámetros, por lo que cabe holgadamente en CPU y en cualquier GPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 4090) es sobrada y no aporta ventajas significativas frente a CPU para este tipo de modelo.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: `model2vec[sparse]>=0.12.1` con `SparseStaticModel`, o Sentence Transformers con `SparseEncoder` (requiere `model2vec[sparse]`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: la model card indica que la indexación de documentos se ejecuta a cientos de miles de documentos por segundo; no se proporcionan cifras de latencia de consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shimmer-multilingual | 6.290.565 (aproximadamente 3,0M según model card) | no disponible | Recuperación dispersa multilingüe | MIT | Hugging Face (minishlab) |
| blink-multilingual-64M | no disponible | no disponible | Embeddings estáticos densos (modelo base) | no disponible | Hugging Face (minishlab) |
| BM25 (baseline MTEB) | no aplica | no aplica | Recuperación léxica con estadísticas de corpus | no disponible | Implementación de referencia en MTEB |
| shimmer | no disponible | no disponible | Recuperación dispersa (versión monolingüe) | no disponible | Hugging Face (minishlab) |

En los benchmarks publicados, shimmer-multilingual supera a BM25 y a blink-multilingual-64M en MIRACL, NanoMIRACL, MNanoBEIR, MMTEB retrieval y RTEB. La comparativa con otros modelos de recuperación multilingüe (por ejemplo, dense retrievers basados en transformers) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no aplica en el sentido generativo, pero al ser un modelo de recuperación dispersa puede devolver coincidencias léxicas o semánticas poco relevantes si el vocabulario no cubre el dominio.
- Limitaciones de contexto o idioma: no es un modelo generativo y no tiene ventana de contexto; la calidad depende de la cobertura del vocabulario de 250.000 tokens. La model card señala que el tokenizador BM25 de MTEB no trata igual de bien todos los alfabetos (hindi, telugu, tailandés), lo que afecta a la comparación con el baseline.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución y sin restricciones relevantes.
- Caveats para producción: la evaluación MIRACL de la model card no es directamente comparable con la del leaderboard de MTEB, que usa corpus reducidos; además, la model card indica que se corrigió un error de evaluación anterior que trataba juicios de relevancia cero como relevantes. Los resultados de MMTEB excluyen LEMBPasskeyRetrieval por ser una tarea sintética que mide longitud de contexto y no calidad de recuperación.

## Enlaces

- Hugging Face: https://huggingface.co/minishlab/shimmer-multilingual
- Modelo base: https://huggingface.co/minishlab/blink-multilingual-64M
- Versión monolingüe: https://huggingface.co/minishlab/shimmer
- HAKARI-Bench: https://github.com/hakari-bench/hakari-bench
- Sentence Transformers: https://github.com/huggingface/sentence-transformers
