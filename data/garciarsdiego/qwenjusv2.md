# garciarsdiego/qwenjusv2

## Resumen

JurisModel-BR v2, publicado como `garciarsdiego/qwenjusv2`, es un ajuste fino del modelo base Qwen/Qwen3.8-27B (27.320.697.856 parametros segun los safetensors del repositorio) orientado al dominio del derecho brasileno. Lo desarrolla el autor independiente garciarsdiego dentro de un proyecto abierto de aprendizaje ("build in public") que documenta un pipeline de tres etapas: preentrenamiento continuo normativo (CPT), ajuste supervisado con razonamiento y anclaje (SFT + RAFT) y alineacion por preferencias (DPO), complementado con un sistema de RAG hibrido sobre un corpus local de documentos oficiales.

El modelo resuelve el problema de la respuesta juridica en portugues de Brasil con anclaje normativo: en lugar de generar citas de memoria, el autor lo combina con un indice de 54.173 documentos oficiales y 55.714 embeddings, con reranking neural y un umbral de confianza que devuelve una lista vacia cuando la consulta cae fuera del dominio. La model card lo presenta explicitamente como herramienta educativa y experimental, no como producto juridico certificado, y advierte de que no sustituye a un abogado habilitado.

Es relevante ahora porque publica una evaluacion reproducible sobre el artefacto GGUF Q4_K_M (15,84 GiB) con cifras concretas en el examen oficial de la OAB y una auditoria de contaminacion declarada del 0% frente a OAB 2024-2025, `maritaca-ai/oab-bench` y `celsowm/legalbench.br`. La licencia es Apache-2.0 y el unico idioma declarado es el portugues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.8-27B); el autor no detalla la configuracion interna |
| Parametros totales | 27.320.697.856 (safetensors) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los ejemplos SFT llegan a 3.790 tokens y el filtro descarta ejemplos de mas de 4.096 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M publicado (15,84 GiB); otras cuantizaciones no disponibles |
| Idiomas soportados | Portugues (pt / pt-BR) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 17,0 GB) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer decoder-only de 27.300 millones de parametros, y se entrena en tres etapas secuenciales sobre una NVIDIA RTX PRO 6000 Blackwell (96 GiB). La etapa 1 es un preentrenamiento continuo normativo con 3.782 bloques limpios (unos 2,91 millones de tokens estimados) que cubren las 62 leyes vigentes del Planalto (11.848 articulos sustantivos), 1.356 temas repetitivos y precedentes cualificados del STJ no cancelados, y 2.236 sumulas y orientaciones jurisprudenciales vigentes de los cinco tribunales superiores, incluida una recoleccion de 302 sumulas y 395 OJs vigentes del TST. La etapa 2 es un SFT multiarea con 5.073 ejemplos auditados (4.668 de entrenamiento y 405 de validacion estratificada 92/8, sin solapamiento), que incorpora RAFT, un bloque de 900 ejemplos de razonamiento juridico estructurado con etiquetas think (entre 133 y 280 palabras, mediana 185) para modo dual con `enable_thinking=True` y `False`, y 120 ejemplos de piezas practico-profesionales y cuestiones discursivas de la segunda fase de la OAB.

La etapa 3 es un alineamiento DPO con 461 pares conversacionales (424 de entrenamiento y 37 de validacion) que contrastan precision normativa, rechazo de casos CNJ/OAB, descarte de distractores RAFT y abstencion integra frente a citas fabricadas, leyes derogadas y errores de articulo; el autor reporta `eval_rewards/accuracies = 1.0000`. Sobre el modelo se apoya un RAG hibrido semantico con BM25 y fusion RRF, indice de 54.173 documentos oficiales (`juris_rag.sqlite`) y 55.714 embeddings multichunk (`juris_embeddings.npz`), con reranking neural y umbral minimo de confianza. La auditoria previa al entrenamiento declara cero errores de esquema ChatML/TRL, cero duplicados, cero solapamiento entre entrenamiento y validacion, cero citas de procesos no ancladas en SFT y DPO, cero caracteres CJK o cirilicos, cero PII real y cero contaminacion exacta y por 8-grams frente a los benchmarks citados.

## Capacidades

- Generacion de texto juridico en portugues de Brasil con anclaje normativo sobre legislacion federal vigente, jurisprudencia del STJ y sumulas de tribunales superiores.
- Razonamiento juridico estructurado en modo dual: el autor entrena un bloque especifico con etiquetas think activables mediante `enable_thinking`, con extension controlada de 133 a 280 palabras.
- Recuperacion aumentada (RAG) hibrida semantica y lexica con BM25, fusion RRF, reranking neural y umbral de confianza que devuelve una lista vacia ante consultas fuera de dominio.
- Redaccion de piezas practico-profesionales y respuestas a cuestiones discursivas del estilo de la segunda fase de la OAB (60 piezas y 60 cuestiones en el conjunto de entrenamiento).
- Abstención calibrada: el alineamiento DPO penaliza citas fabricadas, leyes derogadas y errores de articulo, y premia la abstencion integra.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso mas alla del modo think: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al portugues segun el campo `language: pt`; no se declaran otros idiomas.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Consulta normativa con recuperacion documental: desplegar el modelo junto al indice `juris_rag.sqlite` para responder preguntas sobre legislacion federal vigente citando articulos concretos, aprovechando el umbral de confianza para no responder fuera de dominio.
- Preparacion del examen de la OAB: usar el modo `thinking=False` con RAG para simulacros de primera fase, escenario en el que el autor mide 62/80 (77,50%) sobre las pruebas oficiales de 2024-01, 2024-02 y 2025-01.
- Redaccion de borradores de piezas juridicas: generar estructuras de petitorios y cuestiones discursivas en las siete areas de la segunda fase de la OAB como punto de partida para revision humana.
- Analisis de derecho laboral post-reforma: el bloque de refuerzo cubre CLT reformada, derecho administrativo (Lei 14.133/21, LIA 14.230/21, Lei 8.112/90), reforma tributaria (LC 214/2025) y derecho electoral.
- Formacion y docencia juridica: servir como tutor experimental que explica instituciones y cita sumulas del STJ y del TST, con la advertencia explicita de que es material educativo y no asesoramiento legal.
- Filtrado y triaje documental: clasificar consultas entrantes y descartar las que caen fuera del dominio juridico brasileno gracias al gate de confianza del RAG, antes de derivarlas a un profesional.
- Evaluacion de sistemas juridicos: emplear el pipeline y los conjuntos auditados como referencia reproducible para comparar estrategias de RAG, CPT o DPO en dominio legal.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre el artefacto GGUF Q4_K_M (15,84 GiB, 103,5 tokens/s en RTX PRO 6000 Blackwell via `llama-server`), con 80 preguntas oficiales de la OAB (2024-01, 2024-02 y 2025-01):

| Benchmark | v1 (Q4_K_M) | v2 (Q4_K_M) | Delta |
|---|---|---|---|
| OAB 1ª fase oficial, `thinking=False`, sin RAG | 57/80 (71,25%) | 60/80 (75,00%) | +3,75 pp |
| OAB 1ª fase oficial, `thinking=False` + RAG hibrido | 58/80 (72,50%) | 62/80 (77,50%) | +5,00 pp |
| OAB 1ª fase oficial, `thinking=True`, sin RAG | no aplicable (think no entrenado en v1) | 51/80 (63,75%) | -7,50 pp frente a v2 sin think |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de la variante `thinking=True` con RAG.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M pesa 15,84 GiB, por lo que la inferencia requiere del orden de 16 a 20 GiB de VRAM segun el contexto y el backend; los pesos en safetensors ocupan 17,0 GB y en precision completa exigen bastante mas.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GiB) es la plataforma usada por el autor; para Q4_K_M son viables tarjetas de 24 GiB como RTX 4090 o A10G, y para mayor contexto conviene A100 40/80 GB o H100.
- Cabe en GPU de consumo: si, en modelos con 24 GiB o mas para Q4_K_M; en tarjetas de 16 GiB solo con cuantizaciones mas agresivas no publicadas.
- Opciones de despliegue: `llama-server` (llama.cpp) es el backend con el que se midieron los resultados; tambien son plausibles Ollama y vLLM con los pesos safetensors.
- Latencia y throughput: 103,5 tokens/s medidos en RTX PRO 6000 Blackwell con Q4_K_M; no hay datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JurisModel-BR v2 (`garciarsdiego/qwenjusv2`) | 27,3 B | no disponible | Derecho brasileno, CPT + SFT/RAFT + DPO + RAG | Apache-2.0 | Hugging Face, GGUF Q4_K_M |
| Qwen/Qwen3.8-27B (base) | 27,3 B | no disponible | Proposito general | Apache-2.0 | Hugging Face |
| JurisModel-BR v1 (`garciarsdiego/qwenjusv1`) | no disponible | no disponible | Derecho brasileno, version anterior | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos de terceros en la informacion proporcionada para establecer una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- El propio autor lo declara herramienta educativa y experimental: no es un producto juridico certificado y no sustituye a un abogado habilitado.
- Riesgo de alucinacion normativa: aunque el DPO y el RAG lo mitigan, el modelo puede citar articulos, sumulas o procesos de forma incorrecta si se usa sin recuperacion documental.
- El modo `thinking=True` rinde peor que `thinking=False` en la evaluacion publicada (51/80 frente a 60/80 sin RAG), por lo que no conviene activarlo por defecto.
- Cobertura limitada al portugues de Brasil y al ordenamiento juridico brasileno; las consultas fuera de dominio deben devolver una lista vacia mediante el gate de confianza, pero ese comportamiento depende de desplegar el RAG correctamente.
- El corpus de entrenamiento es modesto (unos 2,91 millones de tokens en CPT y 8,01 millones en SFT), lo que limita la profundidad frente a modelos con preentrenamiento masivo en dominio legal.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni asume responsabilidad por el uso juridico de las salidas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que implica escasa validacion externa independiente.
- El modelo base declarado, Qwen/Qwen3.8-27B, no ha podido verificarse en la informacion proporcionada; conviene comprobar su disponibilidad antes de reproducir el pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/garciarsdiego/qwenjusv2
- Version anterior: https://huggingface.co/garciarsdiego/qwenjusv1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Benchmark OAB de referencia: `maritaca-ai/oab-bench` (referenciado en la model card)
- Benchmark legal en portugues: `celsowm/legalbench.br` (referenciado en la model card)
- Planalto (legislacion brasilena): no disponible como enlace directo en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
