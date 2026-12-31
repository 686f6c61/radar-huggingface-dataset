# Med-Fernine/MedIR-RAG-Milestone1

## Resumen

MedIR-RAG-Milestone1 es el repositorio del proyecto MedIR-RAG, desarrollado por el usuario Med-Fernine en el marco de la asignatura "Information Retrieval in Text Databases". No es un modelo generativo con pesos entrenados, sino un paquete de codigo de investigacion que implementa un pipeline completo de recuperacion de informacion biomedica y generacion aumentada por recuperacion (RAG) sobre el subconjunto PQA-L de PubMedQA: 1.000 documentos de evidencia y 500 consultas de test.

El repositorio cubre tres hitos: recuperacion lexica con BM25 (k1=1.2, b=0.75) y TF-IDF (hito 1); recuperacion multietapa con BM25, bi-encoder denso sobre FAISS, fusion Reciprocal Rank Fusion y re-ranking con cross-encoder (hito 2); y generacion de respuestas con Qwen2.5-3B sobre el primer documento reordenado, evaluada con RAGAS en un piloto de nueve preguntas (hito 3).

Su relevancia es academica y metodologica: documenta un pipeline RAG reproducible de extremo a extremo sobre dominio biomedico con resultados preliminares publicados (el documento de referencia aparece primero tras el re-ranking en 485 de 500 casos), pero sin pesos de generador entrenados ni validacion clinica, y con entrenamiento en CUDA y comparativas GPU pendientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de recuperacion (BM25, TF-IDF, bi-encoder denso con FAISS, RRF, cross-encoder) mas generador Qwen2.5-3B |
| Parametros totales | No disponible (no se distribuyen pesos; el generador referenciado es Qwen2.5-3B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (repositorio de codigo y resultados; no contiene pesos entrenados) |

## Arquitectura y entrenamiento

El sistema es un pipeline RAG modular. El hito 1 construye la coleccion a partir de PubMedQA (PQA-L): 1.000 documentos biomedicos identificados por PMID, 500 consultas de test tomadas del campo QUESTION y juicios de relevancia donde se asigna grado 1 al PMID asociado a cada pregunta. Sobre ese corpus se ejecutan dos recuperadores lexicos con el mismo preprocesado (minusculas, tokenizacion y eliminacion de stopwords): BM25 con indice invertido (k1=1.2, b=0.75) y TF-IDF con IDF suavizado y similitud coseno.

El hito 2 amplia el recuperador a varias etapas: BM25, recuperacion densa con bi-encoder sobre FAISS, fusion hibrida mediante Reciprocal Rank Fusion y re-ranking con cross-encoder. El modulo `finetune.py` sugiere ajuste fino del recuperador dense, aunque el contenido detallado de ese entrenamiento no esta disponible en la informacion proporcionada. El hito 3 conecta Qwen2.5-3B como generador, que produce la respuesta a partir del primer documento del ranking del hito 2, y se evalua con RAGAS. No se proporciona informacion sobre numero de tokens de entrenamiento, composicion del dataset de ajuste ni uso de RLHF o DPO.

## Capacidades

- Recuperacion lexica biomedica con BM25 y TF-IDF sobre corpus PubMedQA.
- Recuperacion densa con bi-encoder y busqueda vectorial en FAISS.
- Busqueda hibrida mediante Reciprocal Rank Fusion.
- Re-ranking de candidatos con cross-encoder.
- Generacion de respuestas condicionada al documento recuperado mediante Qwen2.5-3B.
- Evaluacion automatica de la generacion con RAGAS (faithfulness, answer relevancy, context precision).
- Evaluacion de recuperacion con `pytrec_eval`: NDCG@10, MAP y MRR.
- Ejecucion en CPU documentada; los experimentos en CUDA estan sin probar.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Prototipado de sistemas RAG biomedicos: el pipeline sirve como linea base reproducible para medir recuperacion lexica frente a hibrida y densa sobre PubMedQA antes de escalar a corpus mayores.
- Evaluacion comparativa de recuperadores: permite contrastar BM25, TF-IDF y dense retrieval sobre el mismo corpus y conjunto de consultas con metricas estandar (NDCG@10, MAP, MRR).
- Investigacion academica en recuperacion de informacion: el repositorio incluye todos los scripts, resultados en TREC y documentacion de reproduccion, adecuado para trabajos de asignatura o articulos metodologicos.
- Validacion de estrategias de re-ranking: el modulo de cross-encoder y los resultados `m2_*.trec` permiten medir el impacto del re-ranking sobre la recuperacion lexica y densa.
- Experimentos de evaluacion generativa con RAGAS: el piloto de nueve preguntas y los JSON de resultados aportan una plantilla para pilotos de evaluacion de fidelidad y relevancia de respuestas.
- Formacion y docencia: el proyecto esta estructurado por hitos, con guia de reproduccion y tests offline (`python -m unittest discover -s tests`), idoneo para enseñar pipelines de IR y RAG de extremo a extremo.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Alcance |
|---|---:|---|
| Documento de referencia recuperado en primer lugar tras re-ranking | 485/500 | Conjunto de test completo |
| Etiquetas de respuesta correctas | 4/9 | Piloto en CPU |
| Faithfulness | 0.667 | Piloto en CPU |
| Answer relevancy | 0.630 | Piloto en CPU |
| Context precision | 0.889 | Piloto en CPU |

El piloto muestrea tres preguntas por etiqueta con semilla 42 y el generador actua tambien como juez. Los propios autores advierten de que estos resultados preliminares no permiten establecer seguridad clinica ni precision sobre el test completo. No se han publicado resultados por separado de BM25 ni TF-IDF en la informacion disponible, aunque la model card indica que ambos se evaluan y almacenan en `results/`.

## Requisitos de hardware

- El repositorio no distribuye pesos, por lo que los requisitos de VRAM dependen del generador que se elija; la configuracion de referencia usa Qwen2.5-3B, cuyos requisitos concretos no estan detallados en la informacion.
- El hito 3 esta documentado como ejecutable en CPU; los experimentos en CUDA y las comparativas de GPU siguen sin probar.
- Requiere Python 3.9 o superior (la guia de reproduccion concreta Python 3.11 para los tests offline) y `pip install -r requirements.txt`.
- Componentes de despliegue previstos: FAISS para busqueda vectorial, `pytrec_eval` para evaluacion y RAGAS para evaluacion generativa.
- No se documentan opciones de servido como vLLM, llama.cpp, Ollama o TGI, ni cifras de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Corpus de referencia | Recuperacion | Generacion | Licencia |
|---|---|---|---|---|---|
| MedIR-RAG-Milestone1 | Repositorio de pipeline IR/RAG | PubMedQA PQA-L, 1.000 documentos | BM25 + TF-IDF + denso + RRF + re-ranking | Qwen2.5-3B | No disponible |
| BEIR (benchmark) | Suite de evaluacion IR | Multiples corpus | Pendiente de comparacion | No aplica | No disponible |
| ColBERTv2 | Rescue dot product multivectorial | MS MARCO y similares | Pendiente de comparacion | No aplica | No disponible |
| Qwen2.5-3B | Modelo generativo | No aplica | No aplica | Generacion de texto | Pendiente de consultar |

No se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada para realizar una comparativa numerica fiable.

## Limitaciones y advertencias

- Es un repositorio de codigo de investigacion: no contiene pesos del generador ni del recuperador ajustado, por lo que no puede usarse directamente como modelo desplegable.
- Los resultados de generacion provienen de un piloto de solo nueve preguntas, con el propio generador como juez, lo que introduce un sesgo de evaluacion.
- Los autores declaran explicitamente que los resultados preliminares no permiten establecer seguridad clinica ni precision sobre el test completo.
- El entrenamiento en CUDA y las comparativas de GPU no se han ejecutado; el rendimiento en aceleradores es desconocido.
- La licencia no esta especificada, lo que impide confirmar las condiciones de uso comercial.
- No se dispone de datos sobre sesgos, riesgo de alucinacion o limitaciones de idioma mas alla de lo indicado en la model card.
- El corpus se limita a 1.000 documentos de PubMedQA; los resultados no son extrapolables a colecciones biomedicas mayores sin reevaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/Med-Fernine/MedIR-RAG-Milestone1
- Informe en ingles: docs/milestone3_english.pdf (en el repositorio)
- Fuente LaTeX del informe: docs/milestone3_english.tex
- Guia de reproduccion: docs/MILESTONE3.md
- Respuestas del piloto: results/m3/pilot_9_balanced.json
- Puntuaciones RAGAS: results/m3/pilot_9_balanced_ragas.json
