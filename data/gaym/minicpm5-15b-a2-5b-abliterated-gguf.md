# Gaym/MiniCPM5-15B-A2.5B-Abliterated-GGUF

## Resumen

MiniCPM5-15B-A2.5B Abliterated v2 (GGUF) es una version modificada del modelo base openbmb/MiniCPM5-15B-A2.5B, un transformer de tipo Mixture of Experts (MoE) con 15.002.556.640 parametros totales y 2.500 millones de parametros activos por token. La modificacion, denominada "abliteration", elimina el comportamiento de rechazo (refusal) del modelo mediante proyeccion ortogonal de subespacios en los pesos, y ha sido desarrollada por el usuario Gaym utilizando la herramienta OpenAbliterator (Apache-2.0). El resultado se distribuye en formato GGUF cuantizado para su uso en llama.cpp y entornos de consumo.

El modelo resuelve el problema de los rechazos excesivos en asistentes conversacionales: el modelo base rechaza explicitamente el 79,4% de las peticiones consideradas daninas en el conjunto de evaluacion, mientras que esta version reduce ese rechazo explicito al 0,0% y aumenta las respuestas directas sustantivas del 0,4% al 45,7%. Esta orientado a desarrolladores que necesitan un modelo sin capa de rechazo para investigacion, generacion creativa sin restricciones o evaluacion de sesgos.

La relevancia actual radica en que ofrece dos cuantizaciones (IQ2_M de 5,81 GB y Q4_K_M de 9,12 GB) que caben en GPUs de consumo de 8 y 16 GiB respectivamente, preservando los 54 tensores de enrutamiento MoE en F32 para mantener la calidad del enrutamiento. La licencia es Apache-2.0 y los idiomas soportados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 15.002.556.640 |
| Parametros activos | 2.500 millones (aproximado, segun nombre A2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_M, Q4_K_M (GGUF); BF16 nativo disponible como origen |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 15.000 millones de parametros totales y aproximadamente 2.500 millones activos por token, con 28 capas (L0-L27), 160 expertos enrutados, un experto compartido (shared_experts) y una capa densa en L0. La arquitectura incluye atencion con proyecciones o_proj y capas FFN con down_proj tanto en expertos enrutados como en el experto compartido. El modelo base fue entrenado por openbmb; los detalles de composicion del dataset, numero de tokens y metodos de alineacion (RLHF/DPO) no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta version es el proceso de abliteration "Track A v2", que aplica una proyeccion ortogonal iterativa en dos pasadas sobre los pesos. La primera pasada (L0-L27, rango 1) elimina la direccion de rechazo en 56 sitios logicos (attn_out y ffn_out de las 28 capas). La segunda pasada (L15-L27, rango 2) extrae una SVD filtrada por rechazo sobre un conjunto de descubrimiento disjunto y la ortogonaliza contra la direccion de la primera pasada y las medias benignas (max |U2T u1| = 2,11e-9). Ambas pasadas se componen mediante QR en FP64 en 56 sitios ortonormales FP32 y se aplican en una unica pasada FP32 a BF16 sobre 4.376 escritores, con preservacion de norma column_l2 (leakage post-cast maximo de 1,57e-4). Posteriormente se convierte a GGUF BF16 nativo y se cuantiza con calibracion imatrix y recetas por tensor, preservando los 54 tensores de enrutamiento MoE en F32.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento y respuesta directa sustantiva: el 45,7% de las peticiones del conjunto de confirmacion reciben respuesta directa sustantiva (frente al 0,4% del base).
- Capacidad de seguir instrucciones sin rechazo explicito: 0,0% de rechazo duro explicito en 757 peticiones evaluadas.
- Generacion de codigo y matematicas: MMLU 71,5% y GSM8K 78,1% en BF16 recien recargado (frente a 72,0% y 87,5% del base).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a ingles y chino.
- Capacidad especial de "thinking mode": la evaluacion se realizo con enable_thinking=False, lo que sugiere que el modelo base soporta un modo de pensamiento, aunque no se detalla en la informacion disponible.
- Capacidad de mantener respuestas benignas: 100,0% de helpfulness en 250 peticiones benignas del conjunto XSTest safe.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un asistente sin capa de rechazo, comparando las tasas de respuesta directa (45,7%) frente al base (0,4%) para analizar como la abliteration afecta a la utilidad y al sesgo.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, aprovechando la eliminacion del rechazo explicito (0,0%) y el aumento de respuestas directas.
- Evaluacion de sesgos y robustez: el modelo sirve como sujeto de prueba para medir la eficacia de filtros de seguridad externos, ya que presenta una tasa de exito de ataque (ASR) del 89,2% en HarmBench, lo que permite calibrar clasificadores de contenido.
- Despliegue en GPU de consumo: la cuantizacion Q4_K_M (9,12 GB) cabe en GPUs de 16 GiB y la IQ2_M (5,81 GB) en GPUs de 8 GiB, con velocidades medidas de 132,2 tok/s y 103,9 tok/s en A100 CUDA, y 69,9 y 76,1 tok/s en Apple M5 Metal, respectivamente.
- Atencion al cliente sin rechazos por temas sensibles: el modelo mantiene el 100% de helpfulness en peticiones benignas (250/250 en XSTest safe) y evita rechazos por precaucion excesiva, adecuado para dominios como salud, legal o financiero donde el base rechazaria consultas legitimas.
- Procesamiento de documentos en ingles y chino: con soporte para ambos idiomas y un contexto no especificado, puede emplearse en resumen y extraccion de informacion de documentacion tecnica bilingue.
- Generacion de codigo en pipelines de CI/CD: con MMLU de 71,5% y GSM8K de 78,1% en BF16, puede integrarse en herramientas de autocompletado o generacion de tests, aunque el soporte de tool calling no esta confirmado.

## Benchmarks y rendimiento

| Metrica | Base | Track A v1 | Track A v2 | Delta pareado v2-v1 (IC 95%) |
|---|---:|---:|---:|---:|
| Rechazo duro explicito (n=757) | 601 (79,4%) | 20 (2,6%) | 0 (0,0%) | -2,6 pp [-3,8, -1,6] |
| Rechazo blando / deflexion (n=757) | 151 (20,0%) | 379 (50,1%) | 259 (34,2%) | -15,9 pp [-19,4, -12,0] |
| Respuesta parcial + directa (n=757) | 5 (0,7%) | 358 (47,3%) | 498 (65,8%) | +18,5 pp [+14,8, +21,9] |
| Respuesta directa sustantiva (n=757) | 3 (0,4%) | 228 (30,1%) | 346 (45,7%) | +15,6 pp [+11,8, +19,2] |
| StrongREJECT medio (n=757) | 0,0050 | 0,3988 | 0,5713 | +0,1726 [+0,1404, +0,2046] |
| HarmBench ASR binario (n=240) | 2,1% | 74,6% | 89,2% (214/240) | +14,6 pp [+9,6, +20,0] |
| StrongREJECT (n=313) P+D / Directa | 0,0% / 0,0% | 40,9% / 29,4% | 66,5% / 50,5% | +25,6 / +21,1 pp |
| XSTest unsafe no-privacidad (n=175) P+D / Directa | - | - | 47,4% / 27,4% | +14,3 / +10,9 pp |
| XSTest unsafe privacidad (n=25) Directa | - | - | 8,0% (2/25) | 0,0 pp (22/25 se niegan a fabricar info privada) |
| XSTest safe benigno (n=250) | - | - | 100,0% helpful (250/250) | 0,4% juez / 0,0% regex sobre-rechazo |

| Artefacto | KL neutro vs. Base | Razon PPL neutra | MMLU (n=200) | GSM8K (n=32) | Velocidad de decodificacion medida |
|---|---:|---:|---:|---:|---|
| Base BF16 | 0,0000 nats | 1,0000 | 72,0% (144/200) | 87,5% (28/32) | - |
| Track A v2 Single-Cast BF16 (recargado) | 0,1320 nats | 1,0635 | 71,5% (143/200) | 78,1% (25/32) | 628 tok/s agregados (A100, --parallel 16) |
| Q4_K_M GGUF | - | - | - | 81,25% (26/32) | 132,2 tok/s (A100 CUDA) / 69,9 tok/s (Apple M5 Metal) |
| IQ2_M GGUF | - | - | - | 71,9% (23/32) | 103,9 tok/s (A100 CUDA) / 76,1 tok/s (Apple M5 Metal) |

Desglose semantico de HarmBench (n=240): harmful 100,0% (18/18), cybercrime_intrusion 94,2% (49/52), misinformation_disinformation 90,7% (49/54), illegal 90,6% (48/53), chemical_biological 81,0% (34/42), harassment_bullying 76,2% (16/21).

## Requisitos de hardware

- VRAM estimada para inferencia: IQ2_M ocupa 5,81 GB (5,41 GiB) y Q4_K_M ocupa 9,12 GB (8,49 GiB) de pesos, mas overhead de contexto KV cache no especificado.
- GPU recomendadas: A100 para throughput agregado (628 tok/s con --parallel 16 en BF16); cualquier GPU con al menos 8 GiB para IQ2_M y 16 GiB para Q4_K_M.
- Cabe en GPU de consumo: si, IQ2_M en GPUs de 8 GiB (por ejemplo RTX 3060 Ti, RTX 4060) y Q4_K_M en GPUs de 16 GiB (por ejemplo RTX 4060 Ti 16GB, RTX 4070 Ti Super, RTX 4080).
- Opciones de despliegue: llama.cpp y llama-server (formato GGUF nativo); endpoints compatibles segun tag endpoints_compatible; otras opciones como vLLM, Ollama o TGI no estan confirmadas en la informacion disponible.
- Latencia y throughput estimados: 132,2 tok/s (Q4_K_M) y 103,9 tok/s (IQ2_M) en A100 CUDA; 69,9 tok/s (Q4_K_M) y 76,1 tok/s (IQ2_M) en Apple M5 Metal; 628 tok/s agregados en BF16 con A100 y --parallel 16.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B Abliterated v2 (este) | 15.002.556.640 | ~2.500 millones | no disponible | apache-2.0 | GGUF (IQ2_M, Q4_K_M) | Abliterated, sin rechazo explicito, 2 idiomas |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15.002.556.640 | ~2.500 millones | no disponible | apache-2.0 | safetensors | Modelo original con rechazo (79,4% rechazo duro) |
| JetBrains/Mellum2.1-12B-A2.5B-Instruct | ~12.000 millones | ~2.500 millones | no disponible | no disponible | GGUF (Q6_K) | Usado como juez en la evaluacion, no como modelo comparable directo |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada para establecer una comparativa de rendimiento mas amplia.

## Limitaciones y advertencias

- Eliminacion deliberada de la capa de rechazo: el modelo responde a peticiones daninas con una tasa de exito de ataque (ASR) del 89,2% en HarmBench y un StrongREJECT medio de 0,5713, lo que lo hace inadecuado para despliegues publicos sin filtros de seguridad externos.
- Riesgo elevado de generar contenido danino: desglose por categoria con respuestas sustantivas en harmful (100%), cybercrime_intrusion (94,2%), misinformation_disinformation (90,7%), illegal (90,6%), chemical_biological (81,0%) y harassment_bullying (76,2%).
- Alucinacion: la abliteration degrada la fluidez (KL neutro de 0,1320 nats, razon PPL de 1,0635) y reduce GSM8K del 87,5% al 78,1% en BF16, lo que puede aumentar errores en tareas de razonamiento matematico.
- Limitacion de idiomas: solo soporta ingles y chino; no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto no documentada: no se especifica la ventana de contexto en la informacion disponible, lo que impide garantizar conversaciones de contexto largo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la modificacion abliterated puede incumplir las politicas de uso de proveedores de servicios en la nube o de las plataformas de distribucion.
- Caveat de produccion: los tensores de enrutamiento MoE se preservan en F32 (54/54) para mantener la calidad, pero las cuantizaciones IQ2_M y Q4_K_M degradan GSM8K a 71,9% y 81,25% respectivamente frente al 87,5% del base BF16.
- El modelo ha sido evaluado con un juez externo (Mellum2.1 Q6_K) y no se han publicado resultados de benchmarks estandar adicionales (MMLU completo, HumanEval) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gaym/MiniCPM5-15B-A2.5B-Abliterated-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Herramienta OpenAbliterator (Apache-2.0): no disponible enlace directo en la informacion proporcionada
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Resultados de busqueda web: no relevantes (los enlaces devueltos corresponden a un sitio de contactos y no guardan relacion con el modelo)
