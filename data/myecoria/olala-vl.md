# MyEcoria/olala-VL

## Resumen

Olala-VL es un ajuste fino multimodal de tipo vision-language construido sobre el modelo de lenguaje OVHaiLLM/Olala-v1.0-mini-7A1B, un backbone con arquitectura hibrida que combina capas Mamba-3 MIMO, atencion Diff-TPA y capas MoE, y el codificador visual google/siglip2-so400m-patch16-naflex. Lo desarrolla el usuario MyEcoria y se distribuye con licencia Apache 2.0. El modelo resuelve la tarea de image-text-to-text, es decir, responder preguntas y razonar sobre imagenes manteniendo el backbone de texto congelado a nivel de expertos enrutados.

La propuesta tecnica mas destacable es su MoE consciente de modalidad: los 256 expertos de texto enrutados permanecen completamente congelados y bit-exactos, mientras que los tokens visuales se procesan mediante 36 bloques VisionFFN dedicados (169,9 M de parametros). El checkpoint exportado pesa 13,75 GB en BF16 puro, con 7.380 millones de parametros totales y aproximadamente 1.000 millones activos, y fue entrenado de extremo a extremo en una unica GPU de consumo AMD Radeon RX 9070 de 16 GB.

El modelo incorpora cinco perfiles de calidad NaFlex que preservan la relacion de aspecto (desde 144 hasta 2048 parches) y un modo de razonamiento visual dual, con modo directo y modo de pensamiento visual. Es relevante para quienes necesitan un VLM compacto, desplegable en hardware modesto y con soporte nativo de resoluciones altas para OCR y documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: backbone de lenguaje con 29 capas Mamba-3 MIMO, 7 capas de atencion Diff-TPA y 36 capas MoE; encoder visual SigLIP2 NaFlex; bloques VisionFFN dedicados |
| Parametros totales | 7.380.323.312 (7,38 B) |
| Parametros activos | Aproximadamente 1 B (MoE con 256 expertos enrutados de texto) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos exportados en BF16 puro; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles y frances |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (4 shards, 13,75 GB) |

## Arquitectura y entrenamiento

El backbone de lenguaje es OVHaiLLM/Olala-v1.0-mini-7A1B, una arquitectura hibrida con 29 capas Mamba-3 MIMO, 7 capas de atencion Diff-TPA y 36 capas MoE con 256 expertos enrutados. El ajuste fino aplica entrenamiento de rango completo sobre el backbone denso (813,9 M de parametros) y mantiene los expertos de texto enrutados congelados y bit-exactos (max_abs_diff = 0.0 verificado en la exportacion). La parte visual la forman el encoder SigLIP2-so400m-patch16-naflex (27 capas, dimension 1152, 426,7 M de parametros, con patch embedding congelado), un proyector visual sin perdida basado en Pixel-Unshuffle 2x2 (4608 a 1536), MLP con GELU, RMSNorm y un token image_newline aprendido (9,4 M), y 36 bloques VisionFFN ReLU² (169,9 M) inicializados 1:1 desde shared_experts.

El entrenamiento se desarrollo en seis etapas: alineacion LoRA, SFT de rango completo de 1,42 B, razonamiento visual dual, refuerzo FineVision en alta resolucion real y RL on-policy con Vision Dr.GRPO. Los datos combinan the_cauldron, ShareGPT4V, LLaVA-OneVision-Data, FineVision (50 subconjuntos filtrados por rating), Fancy-MLLM/R1-Onevision y lmms-lab/multimodal-open-r1-8k-verified, entre otros, con un volumen agregado que supera los 300.000 documentos y mas de 800.000 pares QA. Todos los conjuntos pasaron una auditoria de descontaminacion contra 20 benchmarks mediante indice de texto (pares Q/A, preguntas unicas, objetivos OCR) y hash perceptual de imagen dHash de 64 bits (39.763 pares QA y 28.509 hashes de imagen purgados).

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes.
- Razonamiento visual en dos modos: directo (reasoning_effort deshabilitado) y pensamiento visual (reasoning_effort medio) con canales nativos analysis y final, con 97,4 % de cierre limpio de formato y unas 68 tokens de pensamiento de media.
- Cinco perfiles NaFlex que preservan la relacion de aspecto: ultra_low (144 parches, unos 40 tokens), low (256 parches, unos 72 tokens), medium (576 parches, unos 156 tokens), high (1024 parches, unos 272 tokens) y ultra (2048 parches, unos 544 tokens).
- Tiling dinamico NaFlex opcional para fotos de 1800 px o mas e infografias verticales de 1400 px o mas.
- OCR denso, lectura de graficos, tablas, infografias y documentos de alta resolucion.
- Razonamiento espacial con dos imagenes (pares de imagen) y tareas tipo BLINK.
- Capacidades matematicas y de retencion de texto puro y matematicas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcialmente cubierto por el modo de pensamiento visual; no se documenta un framework de agentes.
- Capacidades multilingues limitadas a ingles y frances.

## Casos de uso

- Digitalizacion de documentos y facturas: el perfil ultra (2048 parches) y el tiling dinamico permiten extraer texto y campos estructurados de recibos y documentos densos, con salida tipo KIE-JSON vista en el entrenamiento.
- Analisis de infografias y graficos: el modelo fue afinado con subconjuntos de FineVision como CoSyn_chart, CoSyn_diagram y ChartQA, por lo que puede responder preguntas sobre tendencias y porcentajes en graficos de alta resolucion.
- OCR en tiempo real: el perfil ultra_low (unos 40 tokens visuales) habilita procesamiento a 30 Hz, adecuado para streaming de video o captura continua donde la latencia prima sobre el detalle.
- Asistencia en lectura de documentos cientificos y tecnicos: con PMC-VQA, arxivqa y ScienceQA en el entrenamiento, puede responder preguntas sobre figuras y tablas de articulos.
- Razonamiento visual explicable: el modo de pensamiento visual genera una traza de razonamiento en canales separados, util para auditoria de decisiones en dominios donde se requiere justificar la respuesta.
- Atencion al cliente con imagenes: al soportar conversaciones multi-turno y descripcion de imagenes en ingles y frances, puede gestionar consultas donde el usuario adjunta capturas o fotos, aunque la ventana de contexto no esta documentada.
- Verificacion de presencia de objetos y conteo: los conjuntos de entrenamiento incluyen POPE, TallyQA y conteo balanceado, lo que permite tareas de inspeccion visual y control de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona los 20 benchmarks usados para descontaminacion (MME, MMBench_EN, POPE, RealWorldQA, CV-Bench, DocVQA, ChartQA, TextVQA, OCRBench, MathVista_mini, RePOPE, HallusionBench, MMStar, BLINK, CountBenchQA, HR-Bench_4K, InfographicVQA, ChartQAPro, OCRBench_v2_En, MMMU_Pro y AI2D_TEST), pero no incluye puntuaciones obtenidas en ellos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 14-15 GB solo para pesos; con cache KV y overhead conviene disponer de 16 GB o mas.
- GPU recomendadas: el modelo fue entrenado en una AMD Radeon RX 9070 de 16 GB, por lo que esa clase de GPU es el minimo practico en BF16. Para mayor margen y throughput, GPU de 24 GB o mas (RTX 4090, L40S, A100 40/80 GB, H100).
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas en BF16 (RX 9070, RTX 4080/4090, RTX 5080). En tarjetas de 12 GB requeriria cuantizacion, que no esta documentada.
- Opciones de despliegue: transformers (libreria declarada, con custom_code). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El perfil ultra_low se asocia a streaming a 30 Hz segun el autor, pero sin cifras de latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Olala-VL (este modelo) | 7,38 B totales, ~1 B activos | No disponible | Apache 2.0 | VLM hibrido Mamba/atencion/MoE, 5 perfiles NaFlex, entrenado en GPU de 16 GB |
| Qwen2.5-VL-7B | 7 B | No confirmado en esta ficha | Apache 2.0 | VLM denso ampliamente adoptado; comparativa de rendimiento no disponible |
| InternVL2.5-8B | 8 B | No confirmado en esta ficha | Licencia propia (no Apache) | VLM con encoder InternViT; comparativa de rendimiento no disponible |

No se dispone de datos de benchmarks del modelo que permitan una comparacion cuantitativa con estas alternativas; la tabla recoge solo diferencias de tamano y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse con subconjuntos filtrados por rating de FineVision y otros datasets web, puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion: no se reportan evaluaciones especificas de fidelidad; el modo de pensamiento visual puede producir razonamientos plausibles pero incorrectos.
- Idiomas: solo ingles y frances; no hay soporte documentado de castellano.
- Contexto: la longitud de contexto no esta disponible, lo que dificulta planificar conversaciones largas o documentos extensos.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y el encoder visual tienen sus propias condiciones que conviene verificar.
- Despliegue: requiere transformers con custom_code; no hay soporte documentado para motores de inferencia de alto rendimiento como vLLM.
- Madurez: el repositorio muestra 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- Cuantizacion: solo se distribuyen pesos BF16; no hay versiones GGUF o AWQ, lo que limita el despliegue en hardware de menos de 16 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MyEcoria/olala-VL
- Modelo base de lenguaje: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Encoder visual: https://huggingface.co/google/siglip2-so400m-patch16-naflex
- Dataset FineVision: https://huggingface.co/datasets/HuggingFaceM4/FineVision
- Dataset the_cauldron: https://huggingface.co/datasets/HuggingFaceM4/the_cauldron
- Dataset R1-Onevision: https://huggingface.co/datasets/Fancy-MLLM/R1-Onevision
- Dataset multimodal-open-r1-8k-verified: https://huggingface.co/datasets/lmms-lab/multimodal-open-r1-8k-verified
- Dataset LLaVA-OneVision-Data: https://huggingface.co/datasets/lmms-lab/LLaVA-OneVision-Data
- Dataset ShareGPT4V: https://huggingface.co/datasets/Lin-Chen/ShareGPT4V
