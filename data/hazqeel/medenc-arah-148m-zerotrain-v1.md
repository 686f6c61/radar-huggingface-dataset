# Hazqeel/MedEnc-Arah-148M-ZeroTrain-v1

## Resumen

MedEnc-Arah-148M-ZeroTrain-v1 es un encoder denso de recuperación (dense retrieval) orientado a dominios biomédico y científico, publicado por el autor independiente Hazqeel. El modelo tiene 147,99 millones de parámetros, una ventana de contexto de 32K tokens y está construido sin ningún tipo de entrenamiento por gradiente: el autor certifica `backward_calls = 0` y `optimizer_steps = 0`, es decir, no hay retropropagación, Adam ni fine-tuning. El modelo se genera en espacio de pesos a partir de cinco donantes heterogéneos (UltraBERT-Embed-150M, MedGemma-2-E4B-it, Qwen3-Embedding-4B, MedEmbed-large-v0.1 y MedCPT) mediante las primitivas de la herramienta Arah v1.2.0.

El problema que aborda es la recuperación de evidencia biomédica: dado un query clínico o científico, devolver los documentos relevantes de un corpus. La propuesta es conseguir un encoder especializado y más pequeño que sus donantes sin pagar el coste de un pipeline de entrenamiento supervisado, usando técnicas de álgebra lineal cerrada (carving de subcapas, MLA con SVD-LLM, transferencia de trayectorias vía Procrustes en espacio nulo, proyección a la variedad de Stiefel y un bloque residual no lineal resuelto en forma cerrada).

Es relevante ahora por dos motivos: primero, porque demuestra una vía alternativa a la compresión/entrenamiento clásica para producir encoders de dominio; segundo, porque reporta mejoras notables frente a MedCPT y UltraBERT en benchmarks OOD (TREC-COVID, CUREv1 Clinical Genetics). La licencia es `apache-2.0-with-hai-def-donor-notice`, una variante que añade un aviso sobre los donantes y que conviene revisar antes de uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder con MLA (multi-head latent attention) sobre 13 capas locales, subcapas de atención recortadas, backbone con bloques MLP modificados por imprinting de trayectorias y bloque residual no lineal añadido |
| Parámetros totales | 147.985.408 (147,99M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (32K) |
| Tipos de cuantización | no disponible (el repo solo publica safetensors; no se documentan GGUF ni cuantizaciones alternativas) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0-with-hai-def-donor-notice |
| Formato de pesos | safetensors (con `custom_code`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura transformer encoder y aplica seis primitivas de Arah en espacio de pesos, sin ningún paso de gradiente. En primer lugar, un carving iterativo de subcapas SLEB elimina dos subcapas de atención redundantes manteniendo el 0,000% de OOV sobre el vocabulario completo de 49.152 tokens. Después, se convierte la atención multi-cabeza en MLA (multi-head latent attention) mediante SVD-LLM con blanqueado de Cholesky (`d_c = 384` en 13 capas locales) y se "cura" la proyección de salida `o_proj` en forma cerrada, lo que reduce el error de activación MLA de 0,2736 a 0,1293 y deja el coste en 92,6% de FLOPs/token respecto a UltraBERT-150M.

Sobre esa base, se imprime una trayectoria de cinco capas de MedGemma-2-E4B-it (capas L28, L32, L36, L40, L42) en las capas `down_proj` del backbone superior (19 a 23) mediante mapas de Procrustes en espacio nulo, con `null_drift = 0.00000`, sin parámetros ni FLOPs extra. A continuación se aplica un pooling de saliencia multicapa sin colapso (`[cls_last, salience_mean_last, cls_L-3]`) y un proyector de cinco donantes ecualizado espectralmente por SVD, alineado sobre 8.000 anclas PubMed dual-view con consistencia cíclica 64/64 y defecto máximo de 1,97e-13. Finalmente, se resuelve en forma cerrada un bloque residual no lineal (`h = 1024`, SiLU, blanqueado SVD) con `looR2 = +0,0760` y se pliega permanentemente la dirección semántica del super-teacher en `L23.mlp.down_proj` (fracción aditiva 0,999). El ajuste SCMC final se aplica con `beta_dom = 0.0` y `center_domain = False`, preservando la geometría original y OOD.

No consta información sobre número de tokens de entrenamiento en el sentido clásico (no hay entrenamiento por gradiente); los datos usados son los conjuntos de anclas y pares de consenso descritos, más los datasets de evaluación BeIR/nfcorpus, BeIR/scifact, PubMedQA, BeIR/trec-covid, BeIR/scidocs y mteb/CUREv1.

## Capacidades

- Generación de embeddings densos para similitud semántica y recuperación (pipeline `sentence-similarity`).
- Recuperación biomédica y científica: artículos, abstracts, notas clínicas y documentación científica en inglés.
- Manejo de contexto largo (hasta 32K tokens) para documentos extensos o concatenaciones de fragmentos.
- Discriminación de hard negatives reforzada por el ajuste SCMC con pares de consenso entre donantes.
- Pooling multi-capa con señal `[CLS]` y media de saliencia, más una tercera vista de la capa L-3.
- Compatible con `sentence-transformers` y con endpoints (tag `endpoints_compatible`).
- No soporta tool calling, function calling ni razonamiento agéntico: es un encoder, no un modelo generativo.
- Capacidad multilingüe: no, solo inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda de evidencia clínica: indexar una base de guías de práctica clínica y abstracts PubMed y recuperar los fragmentos relevantes para una consulta formulada en lenguaje natural, aprovechando la ventana de 32K para documentos largos.
- Asistente de revisión sistemática: dado un criterio de inclusión PICO, recuperar candidatos de un corpus científico y reducir el cribado manual; el modelo está afinado implícitamente sobre SciFact y SciDOCS.
- RAG sobre literatura biomédica: usar el encoder como retriever en un pipeline de generación aumentada, alimentando a un LLM generativo con pasajes recuperados de un corpus tipo TREC-COVID o CUREv1.
- Deduplicación y clustering de registros clínicos: agrupar notas, diagnósticos o artículos por similitud semántica en pipelines de limpieza de datos sanitarios.
- Motor de búsqueda interno para equipos de investigación: indexar repositorios de papers y notas de laboratorio con un encoder pequeño (148M) que cabe en una sola GPU consumer.
- Filtrado de alertas en farmacovigilancia: comparar descripciones de eventos adversos con bases de casos y priorizar coincidencias semánticas.
- Enrutamiento de consultas en atención al paciente: clasificar consultas entrantes contra una taxonomía de especialidades o protocolos mediante similitud de embeddings.

## Benchmarks y rendimiento

Resultados publicados por el autor (nDCG@10, artefacto recargado de forma independiente). Se indica el estado de exposición honesta declarado por el autor.

| Benchmark | BM25 | MedCPT (219M) | UltraBERT-150M | MedEnc-Arah-148M (0 SGD) |
|---|---|---|---|---|
| BEIR NFCorpus (323q × 3,6K) | 0,3073 | 0,3550 | 0,3839 | 0,3878 |
| BEIR SciFact (300q × 5,2K) | 0,6523 | 0,7341 | 0,7452 | 0,7457 |
| PubMedQA (321q × 5K) | 0,9626 | 0,9813 | 0,9915 | 0,9911 |
| BEIR TREC-COVID (50q × 171K, OOD) | 0,5547 | 0,5827 | 0,7176 | 0,7880 |
| BEIR SciDOCS (1.000q × 25,7K, OOD) | 0,1495 | 0,1064 | 0,2233 | 0,2215 |
| CUREv1 Clinical Genetics (200q × 27K, OOD) | 0,3397 | 0,4051 | 0,5796 | 0,5848 |
| Media macro 5 benchmarks médicos | 0,5633 | 0,6116 | 0,6836 | 0,6995 |
| Media macro 2 benchmarks fresh zero-touch | 0,2446 | 0,2557 | 0,4015 | 0,4031 |
| Media macro de los 6 benchmarks | 0,4944 | 0,5274 | 0,6069 | 0,6198 |
| Media micro agrupada 1.200q fresh | 0,1812 | 0,1562 | 0,2827 | 0,2820 |
| Media micro agrupada 2.194q (6 benchmarks) | 0,3870 | 0,3949 | 0,4745 | 0,4763 |

Perfil de eficiencia declarado (RTX 3090, bf16, batch_size=8): frente a MedCPT (218.964.480 parámetros, 145,0%) y UltraBERT-Embed-150M (151M), el modelo tiene 147,99M de parámetros y un coste de 92,6% de FLOPs/token respecto a UltraBERT-150M. La información de latencia y throughput más allá de estos datos no está disponible en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: en bf16, aproximadamente 0,3 GB de pesos (148M × 2 bytes) más activaciones; en la práctica, cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: RTX 3090 (el autor reporta medidas en esta tarjeta), RTX 4090, A100, H100; también válida cualquier GPU consumer moderna (RTX 3060 en adelante).
- Cabe en GPU consumer: sí, sin cuantización, gracias a su tamaño de 148M.
- Opciones de despliegue: `sentence-transformers` (librería declarada), `transformers` con `trust_remote_code=True`, endpoints compatibles de Hugging Face. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada (solo se indica el coste relativo de 92,6% FLOPs/token frente a UltraBERT-150M).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento (macro 6 benchmarks) | Disponibilidad |
|---|---|---|---|---|---|
| MedEnc-Arah-148M-ZeroTrain-v1 | 147,99M | 32K | apache-2.0-with-hai-def-donor-notice | 0,6198 | Hugging Face, `custom_code` |
| UltraBERT-Embed-150M | ~151M | no disponible | no disponible | 0,6069 | Hugging Face |
| MedCPT (pair) | 218,96M | no disponible | no disponible | 0,5274 | Hugging Face |
| BM25 (baseline léxico) | n/a | n/a | n/a | 0,4944 | n/a |

El modelo supera a UltraBERT-150M en media macro de los 6 benchmarks (+0,0130) y a MedCPT (+0,0924), con la mayor ventaja en escenarios OOD (TREC-COVID +0,0704 frente a UltraBERT). En SciDOCS y PubMedQA queda ligeramente por debajo de UltraBERT (-0,0018 y -0,0004 respectivamente), diferencia que el autor califica de no significativa.

## Limitaciones y advertencias

- Solo inglés: no soporta consultas ni documentos en castellano ni en otros idiomas.
- Es un encoder de recuperación, no un modelo generativo: no produce texto, no razona de forma multi-paso y no soporta tool calling.
- Licencia no estándar (`apache-2.0-with-hai-def-donor-notice`): incluye un aviso adicional sobre los modelos donantes que debe revisarse antes de uso comercial o redistribución.
- Requiere `trust_remote_code=True` por el `custom_code` del repo, lo que implica ejecutar código del autor; conviene auditar el código antes de desplegarlo en producción.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de recuperar pasajes semánticamente próximos pero clínicamente irrelevantes; los benchmarks OOD muestran nDCG@10 en torno a 0,58 en genética clínica, lejos de una precisión de producción sin verificación.
- El modelo se ha construido sin entrenamiento supervisado; el autor declara exposición parcial en cuatro benchmarks (1 prior touch) y cero contacto en dos (SciDOCS y CUREv1), pero no hay validación independiente por terceros.
- Sesgos conocidos: no documentados en la información disponible; al derivar de donantes biomédicos, es esperable heredar sus sesgos de representación (poblaciones, terminología y sesgo de publicación en literatura científica).
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ): el despliegue en CPU o en entornos con `llama.cpp` no está soportado de forma nativa.
- Contexto de 32K: aunque amplio, el pooling y el ajuste se han validado sobre documentos de tamaño típico de los benchmarks; el comportamiento con documentos de decenas de miles de tokens no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hazqeel/MedEnc-Arah-148M-ZeroTrain-v1
- Repositorio de Arah: https://github.com/Hazqeel09/arah
- UltraBERT-Embed-150M: https://huggingface.co/dmis-lab/UltraBERT-Embed-150M
- MedGemma-2-E4B-it: https://huggingface.co/google/medgemma-2-E4B-it
- Qwen3-Embedding-4B: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- MedEmbed-large-v0.1: https://huggingface.co/abhinand/MedEmbed-large-v0.1
- MedCPT Article Encoder: https://huggingface.co/NCBI/MedCPT-Article-Encoder
- Dataset BeIR/nfcorpus: https://huggingface.co/datasets/BeIR/nfcorpus
- Dataset BeIR/scifact: https://huggingface.co/datasets/BeIR/scifact
- Dataset PubMedQA: https://huggingface.co/datasets/qiaojin/PubMedQA
- Dataset BeIR/trec-covid: https://huggingface.co/datasets/BeIR/trec-covid
- Dataset BeIR/scidocs: https://huggingface.co/datasets/BeIR/scidocs
- Dataset mteb/CUREv1: https://huggingface.co/datasets/mteb/CUREv1
