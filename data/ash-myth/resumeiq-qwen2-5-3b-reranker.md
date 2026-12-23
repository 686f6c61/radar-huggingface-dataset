# ash-myth/resumeiq-qwen2.5-3b-reranker

## Resumen

ResumeIQ Qwen2.5-3B Reranker es un adaptador LoRA (entrenado con QLoRA en 4 bits NF4) sobre el modelo base Qwen/Qwen2.5-3B-Instruct, desarrollado por el usuario ash-myth. Su proposito es actuar como reranker de clasificacion de secuencias para emparejar curriculos con descripciones de puesto (resume–JD fit), dentro de un motor de ranking de curriculos denominado ResumeIQ v4.1. El problema que aborda es el de la recuperacion de informacion aplicada a seleccion de personal: ordenar candidatos segun su adecuacion a una oferta concreta.

El adaptador se entrena con una combinacion de perdida BCE graduada con suavizado de etiquetas (0,05) y perdida pairwise RankNet (0,25), sobre pares curriculo–puesto deduplicados mediante SHA-256 para evitar fugas de datos. El modelo base aporta una ventana de 1024 tokens, elegida tras una auditoria de truncamiento que detecto una longitud mediana de documento de 2032 tokens (p90 de 3170), lo que provocaba que el 99,9 % de los pares se truncaran con ventanas de 512 tokens. El adaptador ocupa aproximadamente 0,1 GB en el repositorio y entrena 29,9 millones de parametros (1,73 % del total).

Es relevante porque demuestra que un ajuste fino parametrizado eficiente sobre un backbone causal de 3B puede superar de forma clara a rerankers encoder pequenos especializados en la misma tarea, con una mejora de ROC-AUC de 0,7437 a 0,8189 en el conjunto de prueba sin fugas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2.5-3B-Instruct) con adaptador LoRA para clasificacion de secuencias |
| Parametros totales | 3B en el modelo base; 29,9M entrenables en el adaptador (1,73 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; cuantizaciones del modelo base no especificadas |
| Idiomas soportados | No disponible (el modelo base Qwen2.5 soporta multiples idiomas, pero el adaptador no declara idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango r=16, alpha=32 y dropout 0,05 montado sobre Qwen/Qwen2.5-3B-Instruct, un transformer causal de 3B parametros. La tarea se reformula como clasificacion de secuencias: el par curriculo–puesto se introduce como entrada y el adaptador produce una puntuacion de adecuacion. El entrenamiento se realizo en 4 bits NF4 con QLoRA, con una funcion de perdida compuesta: BCE graduada con suavizado de etiquetas de 0,05 mas RankNet pairwise con peso 0,25.

Los datos se dividieron con semilla 42 en train_fit (5421), val_fit (813), test_3class (1759), test_binary (1315), netsol_train (623) y netsol_val (153), sin solapamiento de descripciones de puesto entre train y val, sin solapamiento de pares entre train y test, y con 243 duplicados exactos SHA-256 eliminados de netsol_train. Se anadieron 484 negativos duros generados con BM25+ solo en entrenamiento, con peso 0,5. La optimizacion uso PagedAdamW8bit, tasa de aprendizaje 1,5e-4, schedule coseno con warmup del 10 %, batch 2 con acumulacion de gradiente 8 (efectivo 16) y 3 epocas, con un coste total de 42 981 segundos (11 h 56 min) en una GPU Kaggle T4. La calibracion se realizo con Platt scaling sobre val_fit, con temperatura 0,9344 y sesgo 0,4663.

## Capacidades

- Clasificacion y puntuacion de pares curriculo–descripcion de puesto como tarea de reranking en recuperacion de informacion.
- Salida de puntuacion calibrada (mediante Platt scaling) apta para ordenar candidatos.
- Clasificacion ternaria implicita (Good Fit, Potential Fit, No Fit) segun la evaluacion del autor.
- Manejo de documentos de hasta 1024 tokens, lo que cubre la mayor parte de curriculos y descripciones de puesto reales.
- Aprendizaje pairwise (RankNet) que favorece el orden relativo frente a la puntuacion absoluta.
- No se declara soporte de tool calling, function calling, agentes ni capacidades multimodales.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el backbone Qwen2.5 es multilingue, pero el adaptador se entrena sobre datos en ingles presumiblemente; no se especifica).

## Casos de uso

- Reranking de candidatos en un ATS: el modelo recibe el par curriculo–puesto y devuelve una puntuacion calibrada que reordena la lista recuperada por un sistema de busqueda previo (BM25 o embeddings), reduciendo falsos positivos en la fase de cribado.
- Seleccion de personal en agencias: con documentos de hasta 1024 tokens, el adaptador cubre la mediana de 2032 tokens tras truncamiento controlado y permite priorizar manualmente solo los candidatos con puntuacion alta.
- Integracion en pipelines de reclutamiento con ensamblado: el autor reporta un blend neural_simplex que combina este reranker con un modelo bi-encoder (Bi-v2) y un cross-encoder CE-v1, alcanzando ROC-AUC 0,8214, por lo que se usaria como componente de un ensemble.
- Filtrado de candidaturas en portales de empleo: el modelo puede puntuar en lote pares curriculo–oferta y descartar los de baja adecuacion antes de la revision humana, dado que la licencia Apache-2.0 permite uso comercial.
- Evaluacion de adecuacion de perfiles internos: aplicable a movilidad interna, comparando curriculos de empleados con vacantes internas y ordenando por afinidad.
- Investigacion en recuperacion de informacion: el adaptador sirve como referencia reproducible de ajuste QLoRA con perdida combinada BCE + RankNet sobre un backbone causal de 3B, util para experimentos de reranking en dominios especificos.
- Despliegue en CPU o GPU modesta: al ser un adaptador LoRA pequeno sobre un modelo de 3B, puede servirse con llama.cpp u Ollama en cuantizacion 4-bit para prototipos y demos, como el propio autor hace en su demo de Streamlit.

## Benchmarks y rendimiento

| Modelo | ROC-AUC (1315) | PR-AUC | ECE (↓) | 3-Class ρ (1759) | Pairwise Acc | Netsol ρ (153) |
|---|---|---|---|---|---|---|
| ms-marco-MiniLM-L-6-v2 (base CPU) | 0,4944 | 0,3434 | 0,0539 | 0,0118 | — | 0,0218 |
| BAAI/bge-small-en-v1.5 (base) | 0,5384 | 0,3714 | 0,1368 | 0,0945 | — | -0,1334 |
| ash-myth/resumeiq-bge-small-v1 (v3.0) | 0,7047 | 0,5173 | 0,1047 | 0,3242 | — | -0,0143 |
| ash-myth/resumeiq-bge-small-v2 (v4.0) | 0,7137 | 0,5498 | 0,0612 | 0,3374 | — | -0,0111 |
| ash-myth/resumeiq-reranker-v1 (v4.0, 278M CE) | 0,7437 | 0,5944 | 0,0440 | 0,3863 | 0,6278 | +0,5335 |
| ash-myth/resumeiq-qwen2.5-3b-reranker (v4.1) | 0,8189 | 0,6801 | 0,0527 | 0,5057 | 0,7425 | +0,7570 |
| v4.1 neural_simplex_blend (Qwen + Bi-v2 + CE-v1) | 0,8214 | 0,6837 | 0,0631 | 0,5089 | — | +0,7657 |

Desglose ordinal pairwise en el test de 3 clases (1759 pares): Good Fit > No Fit 84,25 %; Potential Fit > No Fit 79,45 %; Good Fit > Potential Fit 59,06 %.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone Qwen2.5-3B-Instruct en FP16 requiere aproximadamente 6-7 GB; en cuantizacion 4-bit (NF4/GGUF Q4) baja a unos 2-3 GB. El adaptador LoRA anade unos 0,1 GB.
- GPU recomendadas: A100, H100, L4 o RTX 4090 para inferencia en FP16 sin cuantizar; T4 (usada en el entrenamiento) o RTX 3090 son suficientes en 4-bit.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en 4-bit (RTX 3060 8 GB, RTX 4060 Ti 16 GB, RTX 4090) y en 6-8 GB en FP16 con GPU dedicada de 8 GB o superior.
- Opciones de despliegue: PEFT con transformers para cargar el adaptador; llama.cpp u Ollama para inferencia cuantizada del backbone fusionado; vLLM y TGI para serving de alto rendimiento; el autor publica una demo en Streamlit con una pila destilada para CPU.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento consumio 42 981 s en una T4 con batch efectivo 16 y 3 epocas; no se reportan metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROC-AUC (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ash-myth/resumeiq-qwen2.5-3b-reranker | 3B + 29,9M LoRA | 1024 | 0,8189 | Apache-2.0 | Hugging Face (0 descargas) |
| ash-myth/resumeiq-reranker-v1 | 278M (cross-encoder) | no disponible | 0,7437 | Apache-2.0 | Hugging Face |
| BAAI/bge-small-en-v1.5 | ~33M (encoder) | 512 | 0,5384 | MIT (segun el modelo base) | Hugging Face |
| ms-marco-MiniLM-L-6-v2 | ~22M (cross-encoder) | 512 | 0,4944 | Apache-2.0 | Hugging Face |

La comparativa procede de los propios datos del autor en el mismo conjunto de prueba sin fugas. El reranker de 3B supera al cross-encoder de 278M en ROC-AUC (+0,0752), PR-AUC (+0,0857) y correlacion de 3 clases (+0,1194), a cambio de un coste computacional notablemente mayor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero el modelo se entrena sobre un corpus de curriculos y ofertas de empleo; puede heredar sesgos de genero, edad, origen o institucion presentes en esos datos.
- Riesgo de alucinacion: al ser un modelo de clasificacion de secuencias, no genera texto libre, por lo que la alucinacion en sentido clasico no aplica; el riesgo es de puntuaciones mal calibradas fuera de la distribucion de entrenamiento.
- Limitaciones de contexto: la ventana es de 1024 tokens, mientras que la mediana de documento auditada es de 2032 tokens; aunque el entrenamiento se hizo con 1024, los documentos mas largos siguen truncandose.
- Idiomas: no se declara soporte multilingue del adaptador; el backbone Qwen2.5 es multilingue, pero el ajuste se realizo presumiblemente sobre datos en ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen2.5-3B-Instruct (tambien Apache-2.0 en la informacion disponible).
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, lo que indica que es un modelo recien publicado sin validacion externa; las metricas provienen exclusivamente del autor. La calibracion Platt depende de val_fit y puede degradarse en dominios distintos. El entrenamiento se realizo en una unica GPU T4 con 3 epocas, sin busqueda exhaustiva de hiperparametros documentada.

## Enlaces

- Hugging Face: https://huggingface.co/ash-myth/resumeiq-qwen2.5-3b-reranker
- GitHub del proyecto: https://github.com/ash-myth/AI_Resume_Ranker
- Demo en vivo (pila CPU destilada): https://resume-ranker-ashmitchatterjee.streamlit.app/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
