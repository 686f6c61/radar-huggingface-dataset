# LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v14-GGUF

## Resumen

GeoField-Qwen4-35B-A3B-v14-GGUF es una cuantizacion y ajuste fino de Qwen/Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos, publicado por LuminaryAnalytics bajo licencia Apache 2.0. El ajuste se centra en razonamiento matematico, generacion de codigo agentico y flujos de trabajo con multiples herramientas, mediante entrenamiento con RLVR (Reinforcement Learning with Verifiable Rewards) en tres rondas sobre 190 proyecciones densas del backbone.

La relevancia de esta publicacion reside en su enfoque de despliegue en hardware de consumo: incluye variantes cuantizadas en formato GGUF (Q4_K_M, Q2_K y las compresiones propietarias GeoTier E8G2 y E8RM13) que reducen el peso en disco hasta 21-23 GB y el uso de VRAM activa a 10-11,5 GB, manteniendo intactos los 256 expertos MoE y el encoder de vision del modelo base. Ademas, incorpora una cabeza MTP (Multi-Token Prediction) para decodificacion especulativa y un proyector multimodal Q8_0 para tareas de vision.

El modelo esta orientado a desarrolladores que quieren ejecutar un modelo de razonamiento y codigo de gama alta en GPUs de 12-16 GB, con soporte para tool calling paralelo, modo de razonamiento con etiquetas think y contexto de hasta 65.536 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), 41 capas (blk.0..39 + blk.40 MTP), 256 expertos enrutados |
| Parametros totales | 56.376.690.560 (56,38 B) |
| Parametros activos | Aproximadamente 3 B (segun la model card) |
| Longitud de contexto | Hasta 65.536 tokens (ejemplo de llama-server con -c 65536); 32.768 en configuracion GeoTier |
| Tipos de cuantizacion | Q4_K_M (imatrix, con per_layer_token_embd=q4_0 y dense spine q8_0), Q2_K, E8G2 (2,0625 bpw), E8RM13 (1,6875 bpw) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (splits de 2-3 ficheros), mmproj Q8_0 para vision, MTP en Q4_0/Q8_0/BF16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con 256 expertos enrutados por capa y un backbone denso. El ajuste GeoField v14 (version v1.8.0) se realizo mediante tres rondas de entrenamiento con RLVR (Reinforcement Learning with Verifiable Rewards) con ventana de 6.144 tokens, combinando tres componentes: DAPO-RLVR sobre tareas de codigo y matematicas sin recorte (Unclipped Hard-Coding & Math), RLVR agentico multi-fichero y poliglota, y un ciclo de datos propio denominado "Lumi Dogfood Flywheel".

El ajuste afecta unicamente a 190 proyecciones densas del backbone (22,6 M de parametros, el 0,06 % de los pesos totales); los 256 expertos MoE enrutados, el encoder de vision y la cabeza MTP permanecen sin modificar respecto al modelo base. Las compresiones GeoTier E8G2 y E8RM13 aplican una reticulacion E8 sobre los expertos MoE con streaming directo desde BF16 sin doble cuantizacion (cos_sim = 0,99983 frente a v14-Q4_K_M), preservando el spine denso v14 en Q8_0, el PLE (per-layer embedding) en Q4_0 con carga diferida en CPU y la cabeza MTP en Q4_0.

## Capacidades

- Generacion de texto y razonamiento en modo extendido con etiquetas think (hasta 16.000 tokens de razonamiento en las evaluaciones).
- Razonamiento matematico de competicion (AIME 2024 y 2025).
- Generacion de codigo en Python, JavaScript y Rust, incluidos proyectos multi-fichero.
- Razonamiento cientifico (GPQA-Diamond).
- Tool calling paralelo (hasta 3 llamadas en paralelo con precision MTP del 100 % en la variante E8G2).
- Flujos agenticos multi-paso y ejecucion de codigo.
- Capacidades multimodales de vision: OCR, conteo y lectura de graficos, mediante el proyector mmproj Q8_0.
- Decodificacion especulativa nativa mediante la cabeza MTP (Multi-Token Prediction).
- Modo no-think rapido para tareas de baja latencia (usado en las evaluaciones de GSM8K y HumanEval).

## Casos de uso

- Asistente de programacion en IDE: el modelo puede resolver tareas multi-fichero en Python, JavaScript y Rust (93,75 % en el conjunto Held-Out Polyglot-16) integrándose en extensiones de editor con tool calling para leer y escribir ficheros.
- Automatizacion de pipelines de CI/CD: con tool calling paralelo y ejecucion de codigo, puede revisar pull requests, generar parches y ejecutar pruebas dentro de un flujo agentico.
- Resolucion de problemas matematicos y cientificos: su rendimiento del 90 % en AIME 2024/2025 y 78,79 % en GPQA-Diamond lo hace adecuado para tutoria o generacion de problemas con verificacion.
- Agentes de analisis documental con vision: el proyector Q8_0 permite extraer texto de imagenes (OCR), contar elementos y leer graficos en documentos escaneados.
- Despliegue local en estaciones de trabajo de 12-16 GB: las variantes E8G2 (11,56 GB de VRAM activa) y E8RM13 (10,01 GB) permiten ejecutar un modelo de razonamiento de 35B en GPUs de consumo con 147-137 tok/s de decodificacion MTP en M3 Ultra.
- Servidor de inferencia de baja latencia: con llama-server, contexto de 65.536 tokens y decodificacion especulativa MTP (hasta 253,5 tok/s en Q4_K_M), puede servir como backend compatible con la API de OpenAI (tag endpoints_compatible).
- Generacion de codigo en produccion con modo no-think: 93,29 % en HumanEval y 99 % en GSM8K-100 en modo rapido permiten completar tareas de autocompletado y transformacion de codigo con baja latencia.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (variante Q4_K_M, 3B activos, Pass@1 sin harness):

| Benchmark | GeoField v13 | GeoField v14 | Delta |
|---|---:|---:|---:|
| AIME 2024 (30, 16K think) | 83,33 % (25/30) | 90,00 % (27/30) | +6,67 pp |
| AIME 2025 (30, 16K think) | 83,33 % (25/30) | 90,00 % (27/30) | +6,67 pp |
| AIME 24+25 combinado (60) | 83,33 % (50/60) | 90,00 % (54/60) | +6,67 pp |
| GPQA-Diamond (198, 16K think) | 79,29 % (157/198) | 78,79 % (156/198) | -0,50 pp |
| LiveCodeBench-v6 (80) Pass@1 | 80,00 % (64/80) | 76,25 % (61/80) | -3,75 pp |
| LiveCodeBench-v6 (80) 2-turn | 85,00 % (68/80) | 82,50 % (66/80) | +8,4 pp en Hard |
| Media macro Tier-1 (AIME-60 + GPQA + LCB-P1) | 80,87 % | 81,68 % | +0,81 pp |
| Held-Out Polyglot-16 (Py/JS/Rust multi-fichero) | 68,75 % (11/16) | 93,75 % (15/16) | +25,00 pp |
| GSM8K-100 (no-think, Q4_K_M / Q2_K) | 96,0 % / 98,0 % | 99,0 % / 99,0 % | +3,0 / +1,0 pp |
| HumanEval (164, no-think, Q4_K_M) | 93,90 % | 93,29 % | -0,61 pp |
| Vision (OCR + conteo + grafico) | 3/3 PASS | 3/3 PASS (226-271 tok/s) | Retenido |
| Velocidad C++/CUDA + MTP (Q4_K_M / Q2_K) | 215,4 / 187,0 tok/s | 243,1 (pico 253,5) / 184,9 tok/s | +27,7 tok/s |

Rendimiento de las variantes GeoTier (M3 Ultra, Metal puro):

| Variante | Disco total | VRAM activa en GPU | pp512 / tg128 | Decodificacion MTP | Matematicas (10) | Codigo ejecutable (8) | Herramientas paralelas | Vision |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| E8G2 (2,0625 bpw) | 23,09 GB | 11,56 GB (+11,5 GB PLE en CPU) | 792,6 / 64,1 tok/s | 147,0 (pico 171,3) tok/s | 10/10 | 8/8 | 3/3 paralelo | PASS |
| E8RM13 (1,6875 bpw) | 21,54 GB | 10,01 GB (+11,5 GB PLE en CPU) | 1.176,8 / 66,3 tok/s | 137,4 (pico 161,4) tok/s | 9/10 | 8/8 | 1/3 secuencial | PASS |

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa aproximadamente 32,5 GiB en disco; Q2_K, unos 24,6 GiB; E8G2, 23,09 GB con 11,56 GB de VRAM activa en GPU; E8RM13, 21,54 GB con 10,01 GB de VRAM activa. En las variantes GeoTier se suman unos 11,5 GB de PLE cargados en CPU.
- GPU recomendadas: el autor indica GPUs de consumo de 16 GB para E8G2 y de 12 GB para E8RM13; las pruebas de rendimiento se realizaron en un Apple M3 Ultra con Metal.
- Cabe en GPU de consumo: si, en GPUs de 12-16 GB mediante las variantes GeoTier, y en 16 GB con Q2_K.
- Opciones de despliegue: llama-server (llama.cpp) con soporte de mmproj, MTP especulativo, -fa on y -ot per_layer_token_embd=CPU; GeoTier v12.13+ mediante el comando lumi geotier start; el tag endpoints_compatible sugiere compatibilidad con endpoints estilo OpenAI.
- Latencia y throughput: 243,1 tok/s (pico 253,5) en Q4_K_M y 184,9 tok/s en Q2_K con C++/CUDA y MTP; 147,0 tok/s (pico 171,3) en E8G2 y 137,4 tok/s en E8RM13 sobre M3 Ultra; pp512 de 792,6 y 1.176,8 tok/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GeoField-Qwen4-35B-A3B-v14 | 56,38 B totales / ~3 B activos | Hasta 65.536 tokens | Apache 2.0 | GGUF (Q4_K_M, Q2_K, E8G2, E8RM13) | Ajuste RLVR en matematicas, codigo agentico y vision |
| Qwen/Qwen4-35B-A3B (base) | 35 B / ~3 B activos | No disponible en la informacion | Apache 2.0 | BF16 y cuantizaciones derivadas | Modelo base sin el ajuste GeoField |
| GeoField-Qwen4-35B-A3B-v13 | No disponible | No disponible | Apache 2.0 | GGUF | Version anterior; v14 mejora +6,67 pp en AIME y +25 pp en Polyglot-16 |

No se dispone de datos de otros modelos comparables (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son resultados publicados por el autor en la model card; no se dispone de evaluaciones independientes.
- LiveCodeBench-v6 Pass@1 retrocede 3,75 pp respecto a v13 (80,00 % a 76,25 %) y GPQA-Diamond baja 0,50 pp, por lo que la mejora no es uniforme en todas las tareas.
- La model card no especifica los idiomas soportados; las evaluaciones publicadas son en ingles.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de factualidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Las variantes GeoTier E8G2 y E8RM13 dependen de la herramienta propietaria GeoTier (v12.13+) y de la carga del PLE en CPU; E8RM13 reduce el tool calling paralelo a 1/3 secuencial.
- La cuantizacion Q2_K y las compresiones E8 de baja precision pueden degradar tareas fuera de las evaluadas (matematicas, codigo ejecutable, vision).
- El modelo base Qwen4-35B-A3B y el ajuste se distribuyen bajo Apache 2.0, lo que permite uso comercial, pero deben revisarse las condiciones del modelo base y de las herramientas GeoTier.
- El repositorio ocupa 113,2 GB y las descargas registradas son 49, con 0 likes, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v14-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GeoTier-E8G2: https://github.com/Luminary-Analytics/GeoTier-E8G2
- Paper (DOI): https://doi.org/10.5281/zenodo.25259531
