# AntResearch/Human-Venus

## Resumen

Human-Venus es un modelo de vision-lenguaje de 27 000 millones de parametros desarrollado por Ant Group (AntResearch) sobre la base de Qwen3.5-27B. Su proposito es el entendimiento de personas en imagenes y video bajo el marco que el autor denomina "Identity-Aware Human Understanding": enlaza la identidad persistente de una persona entre distintas observaciones con su estado instantaneo, comportamiento temporal, interacciones persona-objeto y persona-persona, e intenciones en contexto, tanto en imagen unica como en multi-imagen y video.

Tecnicamente es un transformer multimodal de tipo image-text-to-text con codigo personalizado (`ICQwen3_5ForConditionalGeneration`) que introduce adaptacion low-rank compartida fusionada y 54 capas feed-forward enrutadas (capas 10-63), cada una con 4 expertos de rango 8 y enrutamiento dinamico Top-2 a nivel de token. El checkpoint BF16 ocupa unos 51,4 GiB repartidos en 12 shards safetensors; existe tambien una variante FP8 con cuantizacion por bloques.

Es relevante porque ataca un nicho poco cubierto por los VLM generalistas: la comprension centrada en humanos con consciencia de identidad a lo largo del tiempo. Segun la model card, lidera el benchmark Individua (66,51) y siete de ocho benchmarks publicos human-centric, con una media de 71,37 en un conjunto de 12 benchmarks y 80 591 preguntas. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text basado en Qwen3.5-27B, con adaptacion low-rank compartida fusionada y 54 capas FFN enrutadas (capas 10-63) con 4 expertos de rango 8 y enrutamiento Top-2 a nivel de token (`ICQwen3_5ForConditionalGeneration`) |
| Parametros totales | 27 474 619 632 (27,47 B) |
| Parametros activos | No disponible de forma explicita; el enrutamiento Top-2 sobre 4 expertos de rango 8 en 54 capas implica activacion parcial de los parametros de experto, pero el autor no publica el conteo activo |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal, ~51,4 GiB, 12 shards) y FP8 con cuantizacion por bloques (checkpoint `Human-Venus-FP8`) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con codigo de modelado personalizado (`configuration_ic.py`, `modeling_ic.py`, `ffn_layers.py`, `routed_runtime.py`) |

## Arquitectura y entrenamiento

Human-Venus parte de Qwen3.5-27B y le superpone una modificacion de mezcla de expertos de baja capacidad: adaptacion low-rank compartida fusionada mas 54 capas feed-forward enrutadas situadas entre las capas 10 y 63. Cada una de esas capas dispone de 4 expertos de rango 8 y aplica un enrutamiento dinamico Top-2 a nivel de token, de modo que cada token activa dos de los cuatro expertos. La implementacion vive en codigo personalizado (`ICQwen3_5ForConditionalGeneration`) y requiere `trust_remote_code=True` al cargar con `transformers`, ademas de una version de la libreria con soporte para Qwen3.5. El pipeline declarado es `image-text-to-text` y el modelo acepta entradas de imagen unica, multiples imagenes y video.

La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si se emplearon tecnicas de alineacion como RLHF o DPO; esos datos deben consultarse en el paper (arXiv 2612.32047). Lo que si se documenta es el marco de evaluacion: el benchmark propietario Individua (5 000 preguntas, cinco dimensiones) y una suite reproducible de 12 benchmarks con scripts alojados en el repositorio de GitHub. El checkpoint se publica en BF16 y en FP8 con cuantizacion por bloques, esta ultima orientada a reducir la huella de memoria en despliegue.

## Capacidades

- Generacion de texto y respuesta conversacional multimodal (pipeline `image-text-to-text`).
- Comprension de imagen unica, multi-imagen y video.
- Entendimiento centrado en humanos con consciencia de identidad: seguimiento de la misma persona entre observaciones y vinculacion con su estado, comportamiento e intenciones.
- Razonamiento temporal sobre video: analisis de acciones, movimiento, interacciones persona-objeto y persona-persona.
- Respuesta a preguntas sobre video (NExT-QA, MVBench, Perception Test, Video-Holmes) y sobre imagenes human-centric (Human-MME, HumanSense, FAVOR).
- Razonamiento de intenciones en contexto (evaluado en IntentBench).
- Capacidad multilingue limitada a ingles y chino.
- Plantilla de chat con opcion de modo de razonamiento desactivable mediante el parametro `enable_thinking` en `apply_chat_template`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible; el modelo es exclusivamente vision-lenguaje.

## Casos de uso

- Analisis de video de vigilancia o seguridad: el modelo puede describir la postura, accion e interacciones de las personas presentes y mantener la identidad de un mismo individuo entre fotogramas, algo que los VLM genericos no garantizan.
- Deportes y analisis de movimiento: evaluacion de tecnicas y posturas a partir de video, apoyandose en los resultados en MotionBench (69,11) y Perception Test (83,78).
- Revision de contenido generado por usuarios: deteccion de comportamientos o interacciones relevantes en imagenes y videos subidos por usuarios, con salida en ingles o chino.
- Sistemas de asistencia para personas con discapacidad visual: descripcion verbal de escenas con personas, sus acciones e intenciones en contexto, usando la ventana de video del modelo.
- Analisis de interaccion en entornos retail o de atencion presencial: interpretacion de gestos, posturas e interacciones persona-objeto para estudios de experiencia de cliente.
- Moderacion y cumplimiento en plataformas de video: clasificacion de clips segun categorias human-centric evaluadas por el propio benchmark Individua.
- Investigacion en ciencias sociales y conducta: anotacion semiautomatica de datos de video con etiquetas de identidad, estado e intencion, reduciendo el coste de etiquetado manual.
- Integracion en pipelines de analitica de video con el checkpoint FP8: la variante cuantizada por bloques reduce la huella de memoria respecto a los ~51,4 GiB del BF16, facilitando el despliegue en infraestructura con VRAM limitada.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (checkpoint BF16), sobre un total de 80 591 preguntas:

| Benchmark | Preguntas | Human-Venus (BF16) |
|---|---:|---:|
| Individua | 5 000 | 66,51 |
| HumanVBench | 1 923 | 66,51 |
| HumanSense | 3 291 | 68,64 |
| MotionBench | 4 018 | 69,11 |
| FAVOR | 8 184 | 66,20 |
| HAICBench | 2 000 | 73,50 |
| NExT-QA | 8 564 | 87,21 |
| IntentBench | 2 689 | 66,60 |
| MVBench | 4 000 | 76,88 |
| Perception Test | 19 140 | 83,78 |
| Video-Holmes | 1 837 | 52,75 |
| Human-MME | 19 945 | 78,69 |
| Media 12 benchmarks | — | 71,37 |

La model card afirma que Human-Venus ocupa el primer puesto global en Individua y en siete de los ocho benchmarks publicos human-centric, y que supera a su modelo base Qwen3.5-27B en los tres benchmarks generales de video. No se publican en la informacion disponible los valores numericos de los modelos comparados en esas tablas, por lo que no se incluye una comparativa cifra a cifra.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 pesa ~51,4 GiB (12 shards), por lo que requiere al menos ~52 GiB de VRAM solo para pesos, mas memoria para el procesador multimodal y la cache KV. No se dispone de cifras de VRAM para la variante FP8 en la informacion proporcionada.
- GPU recomendadas: no disponibles de forma explicita. Por tamano de pesos, el BF16 encaja en H100 80 GB, A100 80 GB o H200; no se ha publicado configuracion validada para GPUs de 48 GB o menos.
- GPU de consumo: no cabe en GPUs de consumo habituales (RTX 4090 24 GB, RTX 5090) en BF16; para la variante FP8 no hay datos publicados de consumo de VRAM.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `trust_remote_code=True`, soporte de `attn_implementation="sdpa"` y `device_map="auto"`. El autor no documenta integracion con vLLM, llama.cpp, Ollama ni TGI; dado que el modelado es codigo personalizado, la compatibilidad con esos motores no esta garantizada.
- Latencia y throughput: no disponibles. El repositorio incluye un CLI de inferencia (`infer.py`) pero no se publican metricas de rendimiento.
- Descarga: `huggingface-cli download AntResearch/Human-Venus` o `modelscope download --model AntResearch/Human-Venus`; el repositorio ocupa 55,2 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Human-Venus | 27,47 B | No disponible | VLM human-centric con consciencia de identidad, imagen y video | Apache 2.0 | Hugging Face y ModelScope (BF16 y FP8) |
| Qwen3.5-27B (modelo base) | 27 B (segun nombre) | No disponible | LLM/VLM generalista de Qwen | No disponible en la informacion proporcionada | Hugging Face |
| Qwen3.5-27B-based VLM genericos | No disponible | No disponible | Vision-lenguaje generalista sin modulo de identidad | No disponible | No disponible |

La model card situa a Human-Venus por delante de Qwen3.5-27B en los tres benchmarks generales de video y en el conjunto human-centric, pero no aporta las cifras de los competidores. No se han identificado en la informacion proporcionada otros VLM de tamano similar especializados en entendimiento humano con consciencia de identidad, por lo que la comparativa cuantitativa detallada no esta disponible.

## Limitaciones y advertencias

- Idiomas: solo ingles y chino; no hay soporte declarado para castellano ni otros idiomas.
- Longitud de contexto: no publicada, lo que impide planificar tareas de video largo o conversaciones multi-turno extensas con garantias.
- Riesgo de alucinacion: como todo VLM, puede generar descripciones plausibles pero incorrectas de personas, acciones o intenciones; el rendimiento en Video-Holmes (52,75) sugiere margen de mejora en razonamiento de video complejo.
- Sesgos: no se documentan analisis de sesgo demografico en la informacion disponible; un modelo centrado en humanos y con consciencia de identidad es sensible a sesgos de genero, edad y etnia, y requiere evaluacion propia antes de produccion.
- Privacidad: el enfoque de identidad persistente entre observaciones puede implicar tratamiento de datos biometricos; debe revisarse el cumplimiento normativo (RGPD) antes de desplegarlo sobre video real.
- Codigo personalizado: requiere `trust_remote_code=True` y una version de `transformers` con soporte para Qwen3.5; esto implica ejecutar codigo del autor y limita la compatibilidad con motores de inferencia estandar.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-27B puede tener condiciones adicionales que deben verificarse antes de distribuirlo.
- Huella de memoria: el checkpoint BF16 (~51,4 GiB) exige GPUs de 80 GB; la variante FP8 reduce el peso pero no hay datos publicados de su calidad tras cuantizacion.
- Madurez: el repositorio se creo el 2026-12-24 y registra 0 descargas y 1 like en el momento de la consulta; se trata de un lanzamiento reciente sin validacion independiente conocida.

## Enlaces

- Hugging Face (BF16): https://huggingface.co/AntResearch/Human-Venus
- Hugging Face (FP8): https://huggingface.co/AntResearch/Human-Venus-FP8
- ModelScope (BF16): https://www.modelscope.cn/models/AntResearch/Human-Venus
- ModelScope (FP8): https://www.modelscope.cn/models/AntResearch/Human-Venus-FP8
- Paper: https://arxiv.org/abs/2612.32047
- Repositorio GitHub: https://github.com/ant-research/Human-Venus
- Benchmark Individua: https://github.com/ant-research/Human-Venus/tree/main/Individua
- Suite de evaluacion (12 benchmarks): https://github.com/ant-research/Human-Venus/tree/main/evaluation
