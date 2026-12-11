# FINAL-Bench/Darwin-180B-RSI

## Resumen

Darwin-180B-RSI es un modelo de lenguaje multimodal de tipo mixture-of-experts (MoE) con 180.000 millones de parametros totales, desarrollado por FINAL-Bench (VIDRAFT) y publicado en Hugging Face con licencia qwen-community-1.0. Su propuesta central es el "recursive self-improvement" (RSI) a nivel de modelo: el autor lo presenta como un sistema entrenado para refinar sus propias cadenas de razonamiento, con un mecanismo propietario denominado ZTC (zero-token-confidence) orientado a la estimacion de confianza y la deteccion de alucinaciones. Se construye sobre la familia Qwen (etiquetada como qwen3.8 en los tags) y hereda su tokenizador y su interfaz conversacional.

El modelo combina atencion hibrida (hibrida entre atencion completa y atencion lineal) con una ventana de contexto declarada de 262.000 tokens, lo que lo situa en la categoria de modelos de contexto largo. Es multimodal: el pipeline oficial es image-text-to-text, por lo que acepta imagenes ademas de texto, y esta orientado a tareas de razonamiento cientifico, matematicas de competicion, razonamiento juridico, parsing de documentos y salida estructurada. Incluye un modo de razonamiento explicito (etiquetas think) con presupuestos de pensamiento configurables, que el autor evalua hasta 131.000 tokens en los benchmarks mas exigentes.

Su relevancia actual radica en dos factores. Primero, los resultados declarados en el model-index son muy altos para un modelo de pesos abiertos: 94,44 en GPQA Diamond con majority vote, 88,12 en MMLU-Pro y 100 en AIME 2026 (mayority vote sobre 16 muestras). Segundo, el autor lo posiciona como el unico modelo coreano en el ranking SuperCLUE de noviembre de 2026, donde figura como primer modelo de pesos abiertos en razonamiento matematico y cientifico. Conviene tratar estas cifras con cautela: todas estan marcadas como `verified: false` y proceden del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con atencion hibrida (completa + lineal) |
| Parametros totales | 179.999.981.459 (180B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.000 tokens (262K) |
| Tipos de cuantizacion | no disponible (repo en safetensors sin cuantizaciones publicadas; existe una build GGUF separada de otro modelo de la familia, no de este) |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | qwen-community-1.0 (license: other) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos dispersa (sparse MoE) con atencion hibrida: combina capas de atencion completa con capas de atencion lineal, un patron habitual para reducir el coste cuadratico en contextos muy largos y sostener la ventana de 262K tokens. El modelo es multimodal (image-text-to-text), con torre de vision integrada para tareas de MMMU-Pro, OCR y parsing de documentos. El tag `qwen4_exp` y la referencia a `qwen3.8` sugieren que el backbone deriva de la familia Qwen, aunque el autor no detalla en la informacion disponible la configuracion exacta de expertos, el numero de expertos activos por token ni la dimension oculta.

En cuanto al entrenamiento, la model card no publica el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. El elemento diferencial declarado es el RSI (recursive self-improvement) a nivel de modelo combinado con ZTC (zero-token-confidence), un mecanismo de estimacion de confianza que el autor vincula a la deteccion de alucinaciones. Tambien se menciona `vidraft` como tecnologia propia del desarrollador. No hay informacion disponible sobre decodificacion especulativa, presupuesto de computo de entrenamiento ni detalles del pipeline de datos.

## Capacidades

- Generacion de texto y razonamiento explicito con etiquetas think y presupuesto de pensamiento configurable (evaluado hasta 131K tokens).
- Razonamiento cientifico de nivel posgrado (GPQA Diamond) y conocimiento multidisciplinar (MMLU-Pro).
- Matematicas de competicion (AIME 2026, HMMT Feb 2026) con soporte de majority vote sobre multiples muestras.
- Vision y razonamiento multimodal experto (MMMU-Pro en configuracion vision).
- Razonamiento juridico, tanto en formato de opcion multiple (LEXam) como en respuesta abierta (LEXam-hard).
- Parsing de documentos multilingue y OCR (evaluado en MDPBench).
- Salida estructurada y cumplimiento de esquemas (IFStruct v1.0, con tasa de aprobacion declarada del 98,95%).
- Capacidades multilingues en ingles, coreano, chino, japones y otros idiomas.
- Estimacion de confianza y deteccion de alucinaciones mediante ZTC (segun el autor).
- Compatibilidad con vLLM y API compatible con OpenAI (tags `vllm`, `openai-compatible`, `endpoints_compatible`).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Razonamiento cientifico asistido: el modelo puede resolver preguntas de nivel posgrado en fisica, quimica y biologia con cadenas de pensamiento largas, adecuado para herramientas de investigacion que necesitan justificar cada paso y no solo dar la respuesta final.
- Tutoria y correccion de matematicas de competicion: con AIME y HMMT como referencia, sirve para generar soluciones paso a paso y para verificar razonamientos de estudiantes con presupuestos de pensamiento altos.
- Analisis de documentacion juridica: sus resultados en LEXam y LEXam-hard lo hacen util para clasificacion de casos, extraccion de clausulas y resumen de expedientes, siempre con revision humana dada la criticidad del dominio.
- Parsing y digitalizacion de documentos multilingues: con MDPBench y capacidades de vision, puede extraer tablas, formularios y texto de PDFs e imagenes en ingles, coreano, chino y japones dentro de un pipeline de ingestion de datos.
- Generacion de salida estructurada en produccion: la tasa declarada del 98,95% en IFStruct lo hace candidato para rellenar JSON, formularios y esquemas en flujos automatizados donde el fallo de formato rompe el pipeline.
- Asistente multimodal de soporte tecnico: al aceptar imagen y texto con 262K de contexto, puede procesar capturas de pantalla, diagramas y logs extensos en una sola conversacion multi-turno.
- Deteccion de alucinaciones en pipelines de verificacion: el mecanismo ZTC permite asociar una puntuacion de confianza a las respuestas y derivar a revision humana las de baja confianza.
- Despliegue en infraestructura de centro de datos: con soporte de vLLM y API compatible con OpenAI, se integra como backend de un servicio interno sin reescribir clientes existentes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index. Ninguno esta verificado de forma independiente (`verified: false`).

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| GPQA Diamond | Accuracy | 94,44 | Majority vote, hasta 16 muestras, 131K thinking |
| MMLU-Pro | Accuracy | 88,12 | Single sample, 131K thinking |
| MMMU-Pro (vision) | Accuracy | 79,48 | Majority vote, 3 muestras, 131K thinking |
| LEXam (MCQ, 4 opciones) | Accuracy | 68,94 | Majority vote, 4 muestras, 32K thinking |
| LEXam-hard | Judge score (DeepSeek-R1-0528) | 45,72 | Single sample |
| MDPBench (public) | Overall (scoring oficial) | 83,65 | Thinking on |
| IFStruct v1.0 | Pass rate | 98,95 | Harness oficial, temperatura 0, thinking on |
| AIME 2026 | Accuracy | 100,0 | Majority vote, 16 muestras, 131K thinking |
| AIME 2026 | Mean accuracy | 98,75 | Media sobre 16 muestras |
| HMMT Feb 2026 | Accuracy | 100,0 | Majority vote, 16 muestras, 131K thinking |
| HMMT Feb 2026 | Mean accuracy | 96,59 | Media sobre 16 muestras |

Resultados externos declarados en la model card (SuperCLUE, noviembre de 2026, conjunto de test privado):

| Modelo | Desarrollador | Pesos abiertos | Razonamiento matematico y cientifico |
|---|---|---|---|
| GPT-6.1-Sol | OpenAI | No | 76,32 |
| Darwin-180B-RSI-R3 | VIDRAFT | Si | 73,68 |
| Gemini-4-Argon | Google | No | 71,05 |
| DeepSeek-V4.1-Flash | DeepSeek | Si | 71,05 |
| Grok-4.7 | xAI | No | 68,42 |
| Qwen3.8-Max-0902 | Alibaba | No | 68,42 |
| GLM-5.3 | Zhipu AI | Si | 65,79 |
| Kimi-K3.1-Pro | Moonshot | Si | 63,16 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 360 GB solo para pesos (el repo ocupa 360 GB), mas cache KV para 262K de contexto, que en un MoE de este tamano es muy significativa. En la practica requiere nodos multi-GPU.
- Cuantizacion: no hay cuantizaciones publicadas para este modelo. En FP8 el peso rondaria los 180 GB; en 4 bits, unos 90 GB, pero son estimaciones teoricas, no artefactos disponibles.
- GPU recomendadas: B200 (el tag `b200` aparece en la model card), H100 80GB y A100 80GB en configuraciones multi-GPU. No cabe en una RTX 4090 ni en ninguna GPU de consumo individual.
- Despliegue: vLLM con backend compatible con OpenAI es la via soportada segun los tags. llama.cpp y Ollama no estan confirmados para este modelo concreto. TGI no aparece mencionado.
- Latencia y throughput: no disponibles. Con 131K tokens de thinking por muestra, la latencia por peticion en tareas de razonamiento sera alta independientemente del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Pesos | Notas |
|---|---|---|---|---|---|
| Darwin-180B-RSI | 180B (MoE) | 262K | qwen-community-1.0 | Abiertos | Multimodal, thinking, ZTC |
| Qwen3.8-Flash | no disponible | no disponible | no disponible | Abierto (segun la model card, es el modelo padre) | Referencia directa de la familia |
| DeepSeek-V4.1-Flash | no disponible | no disponible | no disponible | Abiertos | 71,05 en SuperCLUE math & science |
| GLM-5.3 | no disponible | no disponible | no disponible | Abiertos | 65,79 en SuperCLUE math & science |
| Kimi-K3.1-Pro | no disponible | no disponible | no disponible | Abiertos | 63,16 en SuperCLUE math & science |

La informacion disponible no permite comparar parametros, contexto ni licencia de las alternativas con rigor; solo se dispone de sus puntuaciones en SuperCLUE. El dato mas solido es que Darwin-180B-RSI-R3 queda por delante de DeepSeek-V4.1-Flash, GLM-5.3 y Kimi-K3.1-Pro en esa evaluacion, segun el propio autor.

## Limitaciones y advertencias

- Todos los benchmarks del model-index estan marcados como no verificados. Los resultados de SuperCLUE proceden de un conjunto de test privado y de una comunicacion del propio desarrollador.
- El contexto declarado es de 262K tokens, pero los benchmarks usan como maximo 131K de thinking; el rendimiento mas alla de ese presupuesto no esta documentado.
- No se publican detalles de entrenamiento: ni tokens, ni composicion del dataset, ni alineamiento (RLHF/DPO). Esto dificulta evaluar sesgos y calidad fuera de los benchmarks.
- Riesgo de alucinacion: aunque el modelo incorpora ZTC para estimar confianza, no hay evaluaciones independientes de su eficacia. En dominios juridicos y cientificos, cualquier salida debe revisarse por un experto.
- Cobertura idiomatica declarada limitada a en, ko, zh, ja y "multilingual" sin detalle. El castellano no figura entre los idiomas soportados explicitamente.
- Licencia qwen-community-1.0: es una licencia "other" con terminos propios. Antes de uso comercial hay que revisar el archivo LICENSE del repositorio; no se puede asumir equivalencia con Apache 2.0 o MIT.
- Requisitos de hardware muy elevados (360 GB de pesos en BF16); el despliegue en produccion exige infraestructura multi-GPU de centro de datos.
- El tag `qwen4_exp` sugiere un backbone experimental; la estabilidad a largo plazo del linaje no esta garantizada.
- El modelo se actualizo por ultima vez en diciembre de 2026; conviene comprobar si hay revisiones posteriores o avisos del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-180B-RSI
- Modelo relacionado de la familia (build GGUF, otro tamano): https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- Build POCKET del modelo de 35B: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight
- SuperCLUE (ranking citado en la model card): https://www.superclueai.com/homepage
- Paper referenciado (arXiv:2605.14386): https://arxiv.org/abs/2605.14386
- Paper referenciado (arXiv:2609.20269): https://arxiv.org/abs/2609.20269
