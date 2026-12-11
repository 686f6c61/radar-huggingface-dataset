# augen6/Qwen4-35B-A3B-LookAtMyQuant-11.8GB-FullTable

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por el equipo Qwen (Alibaba). El checkpoint que nos ocupa, `augen6/Qwen4-35B-A3B-LookAtMyQuant-11.8GB-FullTable`, no es el modelo original sino una cuantizacion agresiva realizada por el usuario augen6 mediante la herramienta `lookatmyquant` (del autor ShinMegamiBoson). El objetivo es comprimir los 69,06 GB de pesos transformer del modelo base hasta 11,85 GB de memoria GPU, manteniendo intactas en BF16 de 16 bits las dos tablas dispersas del modelo: el embedding de entrada (1,02 GB) y una tabla n-gram compartida de 40,96 GB.

La innovacion principal de esta cuantizacion es que la tabla n-gram (160 millones de filas) se mantiene en disco en 16 bits y se transmite por CPU/SSD, de modo que no consume VRAM adicional. El resultado es un checkpoint que ocupa 53,86 GB en disco (menos que el `IQ2_S` de ISTA-DASLab, con 54,35 GB) y que, segun la model card, retiene el 98,98% del rendimiento del modelo sin cuantizar en una bateria de tres tareas de razonamiento.

Es relevante ahora porque demuestra que es posible ejecutar un MoE de 35B parametros totales en GPUs de gama alta de consumo con perdida minima de calidad, superando en la comparativa publicada a otras cuantizaciones de 2 bits del mismo modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, con tabla n-gram dispersa de 160 millones de filas |
| Parametros totales | 35B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LookAtMyQuant v3 (11,8 GB GPU); tablas dispersas en BF16 16 bits sin tocar |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors / checkpoint propio de `lookatmyquant` (repo de 12,9 GB); tabla n-gram separada en BF16 |
| Tamano en disco | 53,86 GB total (11,85 GB GPU + embedding de entrada de 1,02 GB + tabla n-gram de 40,96 GB) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Libreria | trellis / lookatmyquant >= 0.6.2 |
| Backends | Apple Silicon (MLX) y NVIDIA CUDA |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts, aunque la informacion disponible no detalla el numero de expertos, el ratio de activacion ni la composicion del dataset de entrenamiento original. La model card del checkpoint cuantizado no documenta el proceso de preentrenamiento ni si hubo RLHF o DPO.

Lo que si documenta es el proceso de cuantizacion. La herramienta `lookatmyquant` comprime los pesos transformer de 69,06 GB a 11,85 GB en GPU, pero mantiene las dos tablas dispersas del modelo en BF16 de 16 bits: el embedding de entrada (1,02 GB, transmitido en streaming con 0 MB de RAM) y una tabla n-gram de capa 1 con 160 millones de filas (40,96 GB, compartida entre todos los tiers `-FullTable` y descargada una sola vez). Esta decision de diseno preserva la capacidad de recuperacion factual de cola larga, que es precisamente donde las cuantizaciones agresivas suelen degradarse. La cuantizacion requiere `lookatmyquant >= 0.6.2` y soporta decodificacion en streaming tanto en MLX como en CUDA, con un modo `thinking` para razonamiento extendido.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, `conversational`).
- Razonamiento matematico de nivel competicion: la model card reporta 96,33% en AIME 2025.
- Razonamiento cientifico de posgrado: 86,03% en GPQA Diamond.
- Generacion de codigo: 70,86% en LiveCodeBench v6.
- Modo de razonamiento extendido (`thinking=True` en la API MLX, `reasoning_effort="xhigh"` en la evaluacion) con hasta 128.000 tokens de generacion.
- Recuperacion factual de cola larga gracias a la tabla n-gram de 16 bits intacta (PopQA, SimpleQA).
- Capacidades multilingues: solo ingles declarado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no documentado explicitamente; el modo `thinking` y el contexto de generacion largo son compatibles con flujos multi-paso, pero no se detalla.

## Casos de uso

- Razonamiento matematico asistido: el modelo resuelve problemas de nivel AIME con un 96,33% de acierto, por lo que es adecuado para tutoria matematica avanzada, verificacion de demostraciones y generacion de problemas resueltos paso a paso.
- Generacion y revision de codigo: con 70,86% en LiveCodeBench v6, puede integrarse en asistentes de programacion o pipelines de revision de parches donde se requiera razonamiento sobre el codigo y no solo autocompletado.
- Investigacion cientifica asistida: el 86,03% en GPQA Diamond lo hace util para responder preguntas de nivel posgrado en fisica, quimica y biologia, con la cautela de verificar siempre las respuestas.
- Despliegue en hardware de consumo: al caber en 11,85 GB de VRAM, permite ejecutar un MoE de 35B en una unica GPU consumer de gama alta (por ejemplo, RTX 4090 de 24 GB) o en Apple Silicon, algo inviable con el modelo sin cuantizar.
- Recuperacion factual de entidades raras: la tabla n-gram intacta mejora el recall en PopQA de entidades poco frecuentes (25,56% frente a 23,33% de la version compacta), util para sistemas de pregunta-respuesta sobre dominios de nicho.
- Evaluacion comparativa de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible para investigadores que comparan metodos de compresion de MoE, ya que la model card publica el protocolo exacto de evaluacion.
- Prototipado local sin conexion: al ejecutarse con MLX en Apple Silicon y CUDA en NVIDIA, permite desarrollar y probar aplicaciones de razonamiento en estaciones de trabajo sin depender de APIs en la nube.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el protocolo `GSQ-RCO-eval` `xhigh` (1.419 completaciones por modelo; AIME 2025 `avg@10`, GPQA Diamond `pass@1` sobre n=3, LiveCodeBench v6 `pass@1` sobre n=3):

| Modelo | VRAM GPU (GB) | Disco total (GB) | AIME 2025 (%) | GPQA Diamond (%) | LiveCodeBench v6 (%) | Media 3 tareas (%) |
|---|---:|---:|---:|---:|---:|---:|
| BF16 sin tocar (eval propia) | 69,06 | 111,04 | 96,67 | 87,37 | 71,81 | 85,28 |
| BF16 sin tocar (card ISTA) | 69,06 | 111,04 | 95,33 | 88,72 | 70,86 | 84,97 |
| **LookAtMyQuant v3 FullTable (este repo)** | **11,85** | **53,86** | **96,33** | **86,03** | **70,86** | **84,41** |
| LookAtMyQuant v3 Compact | 11,85 | 19,77 | 95,33 | 86,03 | 69,14 | 83,50 |
| ISTA-DASLab GSQ-RCO Q2_K_XL | 12,96 | 55,42 | 92,67 | 87,54 | 68,95 | 83,05 |
| ISTA-DASLab GSQ-RCO IQ2_S | 11,88 | 54,35 | 92,33 | 86,03 | 68,38 | 82,25 |
| Unsloth Dynamic 2.0 UD-IQ2_XXS | 11,88 | 23,39 | 91,33 | 84,51 | 61,52 | 79,12 |

Recall factual de cola larga (300 items: 200 PopQA + 100 SimpleQA):

| Modelo | Tabla n-gram en disco | KL cola larga (nats/tok) | PopQA raras (90) | PopQA todas (200) | SimpleQA (100) | Global (300) |
|---|---|---:|---:|---:|---:|---:|
| BF16 sin tocar | 40,96 GB BF16 | 0,0000 | 26,67% | 41,50% | 6,00% | 29,67% |
| **FullTable (este repo)** | **40,96 GB BF16 (compartida)** | **0,7426** | **25,56%** | **41,00%** | 3,00% | 28,33% |
| Compact | 6,88 GB v2 (2,66 bits/peso) | 0,7870 | 23,33% | 41,00% | 4,00% | 28,67% |

La model card no incluye datos de velocidad de decodificacion completos; la tabla de memoria y velocidad queda truncada en el material disponible.

## Requisitos de hardware

- VRAM estimada: 11,85 GB de memoria GPU asignada en pico (sin contar el embedding de entrada de 1,02 GB, que se transmite por CPU/SSD, ni la tabla n-gram de 40,96 GB, que reside en disco).
- Almacenamiento: 53,86 GB en disco para el checkpoint completo con tabla n-gram en BF16.
- GPU recomendadas: NVIDIA H100 80 GB (medida oficialmente con backend CUDA); cualquier GPU con al menos 12 GB de VRAM libre deberia poder alojar los pesos transformer, aunque la model card solo valida H100.
- GPU de consumo: si, cabe en tarjetas con 16 GB o mas (RTX 4080, RTX 4090, RTX 5080/5090). En tarjetas de 12 GB el margen es muy ajustado y no esta validado oficialmente.
- Apple Silicon: soportado mediante MLX a traves de `lookatmyquant`.
- Opciones de despliegue: `lookatmyquant` (CLI `lamq generate` y API Python `runtime_cuda` / `runtime_mlx`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI; el formato propio de checkpoint hace improbable su uso directo con esos motores.
- Latencia y throughput: no disponibles en el material proporcionado (la tabla de velocidad de decodificacion esta truncada).

## Comparativa con modelos similares

| Criterio | LookAtMyQuant FullTable (este repo) | ISTA-DASLab IQ2_S | Unsloth UD-IQ2_XXS | BF16 sin cuantizar |
|---|---|---|---|---|
| Parametros | 35B (MoE) | 35B (MoE) | 35B (MoE) | 35B (MoE) |
| Contexto | no disponible | no disponible | no disponible | no disponible |
| VRAM GPU | 11,85 GB | 11,88 GB | 11,88 GB | 69,06 GB |
| Disco | 53,86 GB | 54,35 GB | 23,39 GB | 111,04 GB |
| Media 3 tareas | 84,41% | 82,25% | 79,12% | 85,28% |
| Licencia | no disponible | no disponible | no disponible | no disponible |
| Motor | lookatmyquant | no disponible | llama.cpp / compatibles | transformers |

La ventaja de este checkpoint es la retencion de calidad (+2,16 puntos sobre IQ2_S y +5,29 sobre UD-IQ2_XXS) a costa de un mayor uso de disco que Unsloth, ya que conserva la tabla n-gram completa en BF16.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; no se declaran capacidades multilingues.
- La licencia no esta disponible, por lo que no se puede confirmar si el uso comercial esta permitido. Verificar la licencia del modelo base Qwen4-35B-A3B antes de cualquier despliegue en produccion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la model card reporta solo un 3,00% en SimpleQA para este checkpoint, lo que indica una fiabilidad baja en preguntas factuales abiertas.
- La cuantizacion introduce una perdida medible: KL de cola larga de 0,7426 nats/token frente a 0,0000 del BF16, y una caida de SimpleQA del 6,00% al 3,00%.
- Requiere la libreria `lookatmyquant >= 0.6.2` y un formato de checkpoint propietario; no es directamente compatible con motores estandar como vLLM o llama.cpp.
- Depende de una tabla n-gram externa de 40,96 GB alojada en otro repositorio (`shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-ngram-bf16`); si ese repositorio desaparece, el checkpoint queda inutilizable en su modo FullTable.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay validacion independiente de los resultados reportados por el autor.
- La evaluacion se realizo unicamente en H100; el rendimiento en GPUs de consumo o Apple Silicon no esta cuantificado en la model card.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/augen6/Qwen4-35B-A3B-LookAtMyQuant-11.8GB-FullTable
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla n-gram compartida en BF16: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-ngram-bf16
- Version compacta del mismo autor: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.8GB
- Repositorio de la herramienta lookatmyquant: https://github.com/ShinMegamiBoson/lookatmyquant
