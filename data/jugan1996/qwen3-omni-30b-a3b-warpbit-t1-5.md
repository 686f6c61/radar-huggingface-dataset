# Jugan1996/Qwen3-Omni-30B-A3B-WarpBit-T1.5

## Resumen

Qwen3-Omni-30B-A3B-WarpBit-T1.5 es una cuantizacion agresiva del modelo multimodal Qwen/Qwen3-Omni-30B-A3B-Instruct, publicada por el usuario Jugan1996. El objetivo es ejecutar la pila omni completa (AudioTower para ASR, Thinker como nucleo MoE de razonamiento, Talker para sintesis de voz, CodePredictor y Code2Wav) en una unica GPU de consumo de 12 GB, concretamente una RTX 3060, sin offload a CPU.

El modelo base es un MoE omni de Qwen con 35,26 B de parametros totales (Thinker de 48 capas y 128 expertos enrutados, Talker de 20 capas y 128 expertos de voz) y una ventana de contexto no especificada en la informacion disponible. La cuantizacion WarpBit v0.6 aplica una politica heterogenea de 4 niveles (1,5 b/w en los expertos del Thinker, 2,0 b/w en los del Talker y 4,125 b/w en atencion, embeddings y codificadores) para preservar la calidad acustica, reduciendo el checkpoint de 65,69 GiB en BF16 a 9,203 GiB (factor 7,14x).

Es relevante porque demuestra que un modelo omni de 35 B con entrada y salida de voz puede caber y ejecutarse en hardware de consumo, algo que normalmente exige GPUs de datacenter. El autor reporta 12,9925 de perplejidad en WikiText-2, 23,04 tok/s en decodificacion B=1 y 0,00 % CER en verificacion ASR de ida y vuelta en chino, todo medido en una RTX 3060.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE omni multimodal (Thinker 48L x 128 expertos, Talker 20L x 128 expertos, AudioTower, Visual, CodePredictor, Code2Wav) |
| Parametros totales | 35,26 B (pila omni completa); 30 B nominales en el nombre del modelo |
| Parametros activos | 3 B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | WarpBit v0.6 heterogeneo de 4 niveles: 1,50 b/w (expertos Thinker), 2,00 b/w (expertos Talker), 4,125 b/w (atencion, embeddings, LM head, AudioTower, Visual); 100 % data-free, sin calibracion ni destilacion |
| Idiomas soportados | en, zh (etiquetados); el modelo base declara texto en 119 idiomas, comprension de voz en 19 y generacion de voz en 10 |
| Licencia | apache-2.0 en Hugging Face; la model card enlaza una licencia AGPL 3.0 / comercial de WarpBit |
| Formato de pesos | safetensors (3 shards, 9,203 GiB en disco) |

## Arquitectura y entrenamiento

La arquitectura es un MoE multimodal de extremo a extremo con cinco etapas: AudioTower (codificador de audio para ASR), Thinker (48 capas con 128 expertos enrutados, nucleo de razonamiento y multimodal), Talker (20 capas con 128 expertos de voz), CodePredictor y Code2Wav (vocoder de 24 kHz). El modelo base Qwen3-Omni-30B-A3B-Instruct fue entrenado con un codificador AuT sobre 20 millones de horas de audio y genera voz con multi-codebook a 12,5 Hz. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

La innovacion principal de esta version es la cuantizacion WarpBit v0.6, una politica heterogenea "acoustic-safe" que asigna a cada modulo la precision minima segura sin datos de calibracion. Los expertos del Thinker se cuantizan a 1,50 b/w con F2-FastReg (F2-Chirp + 384B-Keyed 1024S, SQNR de 8,86 dB), los del Talker a 2,00 b/w (SQNR de 11,82 dB) para proteger la fidelidad de los expertos de voz y la terminacion limpia EOS, y atencion, embeddings, LM head, AudioTower y Visual a 4,125 b/w H4-Chirp (F2-Chirp + INT4 optimo en MSE, SQNR de 19,84 dB). El runtime incluye un kernel CUDA de MoE 3D en SMEM de un solo lanzamiento.

## Capacidades

- Generacion de texto y razonamiento multimodal en el nucleo Thinker (MoE de 48 capas).
- Entrada de audio y reconocimiento automatico del habla mediante AudioTower.
- Salida de voz sintetica a 24 kHz con las voces Chelsie, Ethan y Aiden.
- Interaccion speech-to-speech de extremo a extremo (any-to-any: texto y audio como entrada, texto y voz como salida).
- Capacidades heredadas del base: texto en 119 idiomas, comprension de voz en 19 idiomas y generacion de voz en 10 idiomas.
- Ejecucion en GPU de consumo de 12 GB sin offload a CPU, orientada a despliegue en el borde.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modo thinking.

## Casos de uso

- Asistentes de voz locales en el borde: el modelo gestiona entrada de voz, razonamiento y salida de voz en una unica RTX 3060 de 12 GB, lo que permite desplegar un asistente conversacional completo en un PC de escritorio o estacion de trabajo sin depender de la nube.
- Transcripcion y respuesta hablada en tiempo real: AudioTower realiza ASR y el Talker sintetiza la respuesta a 24 kHz; con un RTF de extremo a extremo de 1,40 medido en el autor, es adecuado para aplicaciones de dictado y respuesta por voz en local.
- Prototipado de pipelines any-to-any: al soportar texto y audio en ambos sentidos, sirve para experimentar con flujos de entrada de voz y salida mixta en entornos de investigacion con presupuesto de VRAM limitado.
- Evaluacion de cuantizacion extrema: el checkpoint permite estudiar el impacto de 1,5 b/w en modelos MoE omni y comparar perplejidad (12,9925 en WikiText-2) y calidad acustica (0,00 % CER en chino) frente al modelo base en BF16.
- Despliegue en estaciones de trabajo con GPU consumer: con 9,36 GiB residentes y 9,69-9,77 GiB de pico, deja mas de 2,2 GiB de margen en una GPU de 12 GB, lo que facilita ejecutar el modelo junto a otros procesos ligeros.
- Investigacion en sintesis de voz multilingue: las voces Chelsie, Ethan y Aiden y el soporte de generacion de voz en 10 idiomas del base permiten experimentar con TTS local sin infraestructura dedicada.
- Demostraciones offline y entornos sin conectividad: al no requerir servicios externos ni calibracion, el modelo puede empaquetarse en imagenes de contenedor para demos en ferias o entornos aislados.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Perplejidad WikiText-2 (test) | 12,9925 | Thinker, 16.352 tokens, RTX 3060 12 GB |
| Velocidad de decodificacion | 23,04 tok/s | B=1, RTX 3060 12 GB |
| CER en verificacion ASR de ida y vuelta (chino) | 0,00 % | 40/40 caracteres exactos, terminacion EOS limpia |
| RTF de extremo a extremo | 1,40 | Sintesis de voz a 24 kHz |
| SQNR expertos Thinker (1,50 b/w) | 8,86 dB | WarpBit v0.6 F2-FastReg |
| SQNR expertos Talker (2,00 b/w) | 11,82 dB | WarpBit v0.6 F2-FastReg |
| SQNR atencion/embeddings/codificadores (4,125 b/w) | 19,84 dB | WarpBit v0.6 H4-Chirp |
| Tamano en disco | 9,203 GiB | 3 shards, frente a 65,69 GiB en BF16 (7,14x) |
| VRAM residente | 9,356 GiB | Pila omni completa de 5 etapas; solo Thinker texto: 6,79 GiB |
| VRAM pico en sintesis de voz | 9,692-9,774 GiB | Sin offload a CPU |
| Tiempo de carga | 16,67 s | RTX 3060 12 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,356 GiB residentes para la pila omni completa y 9,692-9,774 GiB de pico durante sintesis de voz; 6,79 GiB si solo se ejecuta el Thinker en modo texto.
- GPU verificada: NVIDIA GeForce RTX 3060 de 12 GB, con mas de 2,2 GiB de margen y sin offload a CPU.
- GPU recomendadas: cualquier GPU con al menos 10 GB de VRAM para la pila completa; para el modo texto, GPUs de 8 GB podrian ser suficientes segun el dato de 6,79 GiB del Thinker.
- Cabe en GPU consumer: si, verificado en RTX 3060 12 GB; no hay datos para GPUs de 8 GB en modo omni completo.
- Opciones de despliegue: el autor enlaza un runtime propio en GitHub (Lishu-Technologies/WarpBit) con kernel CUDA de MoE 3D; la libreria declarada en Hugging Face es "trellis". No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 23,04 tok/s en decodificacion B=1, carga en 16,67 s y RTF de extremo a extremo de 1,40 en sintesis de voz a 24 kHz sobre RTX 3060.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-Omni-30B-A3B-WarpBit-T1.5 | 35,26 B totales, 3 B activos | no disponible | apache-2.0 en HF; AGPL 3.0 / comercial en WarpBit | Hugging Face, ModelScope | Cuantizado a 1,5-4,125 b/w, 9,2 GiB en disco, 9,36 GiB VRAM |
| Qwen/Qwen3-Omni-30B-A3B-Instruct | 35,26 B totales, 3 B activos | no disponible | Apache-2.0 | Hugging Face | Modelo base en BF16, 65,69 GiB en disco; requiere mucha mas VRAM |
| Alternativas omni de 30 B de otros fabricantes | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

La comparativa directa mas relevante es con el modelo base sin cuantizar: el checkpoint WarpBit reduce el espacio en disco 7,14x y permite ejecucion en 12 GB de VRAM, a cambio de una cuantizacion de 1,5 b/w en los expertos del Thinker con un SQNR de 8,86 dB. No se han encontrado en la informacion disponible otros modelos omni cuantizados de tamano comparable para comparar.

## Limitaciones y advertencias

- La cuantizacion a 1,50 b/w en los expertos del Thinker tiene un SQNR de 8,86 dB, lo que implica una perdida de fidelidad numerica significativa frente al BF16; el impacto en tareas de razonamiento complejo no esta medido en la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion para esta version cuantizada.
- Cobertura de idiomas: aunque el base declara texto en 119 idiomas, esta build solo ha sido verificada de extremo a extremo en ingles y chino (perplejidad, velocidad y ASR/TTS en chino); el rendimiento en castellano no esta verificado.
- Longitud de contexto: no disponible en la informacion proporcionada, lo que impide evaluar su idoneidad para conversaciones o documentos largos.
- Restricciones de licencia: la metadata de Hugging Face indica apache-2.0, pero la model card enlaza una licencia AGPL 3.0 / comercial de WarpBit; esta discrepancia debe resolverse antes de un uso comercial en produccion.
- Dependencia de runtime propio: el despliegue se apoya en el runtime WarpBit y sus kernels CUDA; no se documenta soporte en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- El modelo tiene 80 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de una publicacion reciente con validacion comunitaria limitada.
- No se documenta soporte de tool calling ni de modo thinking en la informacion disponible, lo que puede limitar su uso en pipelines de agentes.
- El rendimiento de sintesis de voz se ha verificado con un unico conjunto de 40 caracteres en chino; la generalizacion a otras voces, idiomas o condiciones acusticas no esta medida.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Qwen3-Omni-30B-A3B-WarpBit-T1.5
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Repositorio GitHub de WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Documentacion de arquitectura v6: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/ARCHITECTURE_V6.md
- Licencia comercial: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Espejo en ModelScope: https://modelscope.cn/models/jugan96/Qwen3-Omni-30B-A3B-WarpBit-T1.5
- Paper referenciado en tags: arxiv:2509.17765
