# galilai-group/platonic-reasoner-physics

## Resumen

Platonic-reasoner-physics es un sistema de razonamiento multimodal para simulaciones fisicas, publicado por el grupo galilai-group y descrito en el articulo *Platonic Reasoning: Open-World Multimodal Reasoning Without Training on Paired Data* (Balestriero y LeCun, 2026). No es un modelo de lenguaje entrenado de forma convencional: es una arquitectura compuesta que combina un modelo fundacional de fisica congelado (Walrus, 1.3B parametros), un encoder de texto de 33M parametros entrenado con LeJEPA sobre descripciones fisicas, un mapa ridge ajustado sobre solo 100 pares (ventana, descripcion) y un modelo de lenguaje generalista (gpt-oss-120b) que responde a partir de hipotesis recuperadas.

El sistema resuelve un problema concreto: responder preguntas en lenguaje natural sobre simulaciones fisicas 2D sin haber sido entrenado con pares simulacion-texto. Walrus lee ventanas de 4 snapshots consecutivos y produce 1.408 caracteristicas; el mapa ridge las proyecta al espacio del JEPA de texto; las 5 descripciones mas cercanas de un corpus de 1.266 descripciones no pareadas se convierten en hipotesis que el LLM usa para responder.

Es relevante porque demuestra que la alineacion multimodal de mundo abierto es posible con muy pocos pares supervisados (100) y sin fine-tuning del lector ni del razonador, superando en su evaluacion a modelos como Gemma-4-31B y Qwen3.8-27B ajustados con LoRA sobre imagenes de las mismas 100 ventanas (78,5 frente a 70,0 y 69,0). El repositorio pesa 0,1 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema compuesto: Walrus (modelo fundacional de fisica, congelado) + JEPA de texto (BERT-S, 33M) + mapa ridge + LLM generalista externo |
| Parametros totales | Walrus 1.3B + JEPA 33M (el LLM razonador es externo, gpt-oss-120b por defecto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la ventana de entrada son 4 snapshots consecutivos; el razonador usa hasta 2.048 tokens de salida) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El sistema tiene cuatro etapas. Primero, Walrus (congelado, 1.3B parametros, entrenado para pronosticar 19 sistemas fisicos y nunca sobre texto) lee una ventana de 4 snapshots consecutivos de una simulacion 2D en el formato de The Well y extrae 1.408 caracteristicas (ultima capa del procesador, ultimo paso temporal, promediadas espacialmente). Segundo, un mapa ridge ajustado sobre 100 pares (ventana, descripcion) proyecta esas caracteristicas al espacio de un JEPA de texto de 33M parametros (BERT-S). Tercero, se recuperan las 5 descripciones mas cercanas de un corpus de 1.266 descripciones no pareadas. Cuarto, un LLM generalista responde a partir de esas hipotesis.

El JEPA de texto se entreno desde cero con LeJEPA sobre descripciones de plantilla generadas a partir de los parametros almacenados de la mitad de las trayectorias de entrenamiento de The Well, cada una con cuatro reescrituras por Qwen2.5-7B-Instruct (familia de vistas elegida por Platonic View Search). El mapa se ajusta sobre las primeras 100 ventanas de la otra mitad tras un shuffle con semilla 0, cada una con una descripcion; ninguna ventana de test se usa en el ajuste. Los pasos 2 y 3 corren en CPU en milisegundos; Walrus requiere GPU.

## Capacidades

- Responder preguntas en lenguaje natural sobre simulaciones fisicas 2D (identificacion del sistema fisico, campos presentes, condiciones de contorno, comportamiento).
- Razonamiento multimodal sin entrenamiento sobre pares simulacion-texto: alineacion mediante recuperacion en un espacio latente compartido.
- Recuperacion de hipotesis: devuelve las 5 descripciones mas cercanas con su similitud coseno.
- Ampliacion del corpus: permite anadir descripciones propias cargando el JEPA con `jepa=True` y llamando a `add_texts`.
- Integracion con cualquier endpoint compatible con OpenAI para el razonador (por defecto gpt-oss-120b via router de Hugging Face).
- Soporte de distintos backends de razonamiento: cliente `openai.OpenAI` o cualquier funcion `messages -> str`.
- Capacidades multilingues: limitadas a ingles (`language: en`).
- No soporta tool calling, agentes multi-paso, vision generica, audio ni modo thinking explicito mas alla del mensaje de sistema "Reasoning: low".

## Casos de uso

- Analisis automatizado de simulaciones en investigacion: dado un lote de ventanas de simulacion de The Well, el sistema identifica el sistema fisico y sus parametros gobernantes, util para triaje y catalogacion de grandes volumenes de datos sin anotacion manual.
- Educacion y divulgacion cientifica: generar explicaciones en lenguaje natural de fenomenos simulados (por ejemplo, inestabilidad viscoelastica o capa turbulenta radiativa) a partir de las hipotesis recuperadas, con trazabilidad a descripciones del corpus.
- Curacion de datasets fisicos: usar las hipotesis y sus similitudes para detectar ventanas anomalas o mal etiquetadas comparando la descripcion recuperada con la metadatos reales.
- Asistencia a revision por pares y redaccion de informes: formular preguntas abiertas sobre una simulacion concreta y obtener respuestas fundamentadas en descripciones fisicas cercanas, acelerando la redaccion de secciones de resultados.
- Prototipado de sistemas de razonamiento multimodal sin pares: servir como plantilla reproducible para alinear otros dominios cientificos (clima, materiales, biologia) sustituyendo el ancla y el corpus.
- Despliegue ligero en pipelines de CPU: los pasos de mapeo y recuperacion corren en CPU en milisegundos, por lo que se puede integrar en servicios de bajo coste que solo invoquen la GPU para la extraccion de caracteristicas de Walrus.
- Busqueda semantica sobre simulaciones: indexar un archivo de simulaciones y recuperar las mas similares a una consulta textual mediante el espacio latente del JEPA.

## Benchmarks y rendimiento

Evaluacion sobre 595 ventanas de test de The Well (7 sistemas, 2.975 preguntas abiertas generadas por gpt-oss-120b desde la descripcion ground-truth). Cada respuesta se puntua de 0 a 10 por dos jueces (gpt-oss-120b y Qwen3.8-27B); la puntuacion es la media de ambos jueces multiplicada por 10, con intervalo bootstrap del 95 % sobre ventanas.

| Lector | Pares | Test |
|---|---|---|
| Este razonador (gpt-oss-120b + 5 hipotesis), mapa publicado | 100 | 78,5 [77,4; 79,7] |
| Mismo, media de tres extracciones de los 100 pares | 100 | 78,8 [77,9; 79,7] |
| Gemma-4-31B ajustado con LoRA sobre imagenes de las mismas 100 ventanas | 100 | 70,0 [69,0; 71,0] |
| Qwen3.8-27B ajustado con LoRA sobre imagenes de las mismas 100 ventanas | 100 | 69,0 [68,1; 69,9] |
| Qwen3.8-27B / Gemma-4-31B zero-shot sobre las imagenes | 0 | 35,8 / 36,6 |
| gpt-oss-120b sin entrada (solo la pregunta) | 0 | 37,1 |

## Requisitos de hardware

- VRAM estimada: Walrus (1.3B) requiere GPU; con pesos en fp16 se situa en torno a 3 GB, aunque la cifra exacta no esta disponible en la informacion proporcionada. El JEPA (33M) y el mapa ridge corren en CPU.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Walrus en fp16; A100 o H100 para lotes grandes. No se especifican requisitos oficiales.
- Cabe en GPU de consumo: si, en RTX 3060/4060 o superiores para Walrus; los pasos 2 y 3 no necesitan GPU.
- Opciones de despliegue: paquete `platonic-reasoning` (pip desde el repositorio de GitHub), con extra `[physics]` para Walrus; el razonador se invoca via cualquier endpoint compatible con OpenAI (por defecto el router de Hugging Face con gpt-oss-120b). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este sistema.
- Latencia y throughput: los pasos de mapeo y recuperacion tardan milisegundos en CPU; la extraccion de caracteristicas con Walrus depende de la GPU y no se publican cifras de latencia o throughput.

## Comparativa con modelos similares

| Sistema | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| platonic-reasoner-physics | Walrus 1.3B + JEPA 33M + LLM externo | no disponible | Razonamiento por recuperacion sin pares | MIT | Hugging Face |
| Gemma-4-31B (LoRA sobre imagenes) | 31B | no disponible | Fine-tuning supervisado sobre 100 pares | no disponible | no disponible |
| Qwen3.8-27B (LoRA sobre imagenes) | 27B | no disponible | Fine-tuning supervisado sobre 100 pares | no disponible | no disponible |
| Qwen3.8-27B / Gemma-4-31B zero-shot | 27B / 31B | no disponible | Prompt directo sobre imagenes | no disponible | no disponible |

En la evaluacion del autor, el sistema propuesto supera a los modelos ajustados con LoRA sobre las mismas 100 ventanas (78,5 frente a 70,0 y 69,0) y a los zero-shot (35,8 y 36,6). No se dispone de comparaciones con otros sistemas de razonamiento fisico sin pares.

## Limitaciones y advertencias

- Solo soporta simulaciones 2D en el formato de The Well y con nombres de campo de Walrus (`density`, `velocity`, `buoyancy`, `A`, `B`); no cubre simulaciones 3D ni dominios fuera de los 19 sistemas de Walrus.
- Idioma limitado al ingles; no se documenta soporte multilingue.
- El razonador por defecto es gpt-oss-120b via API externa, lo que introduce dependencia de un servicio de terceros, coste y latencia de red; el sistema no incluye el LLM en el repositorio.
- La calidad depende de la cobertura del corpus de 1.266 descripciones; ventanas alejadas de ese corpus produciran hipotesis pobres.
- Riesgo de alucinacion del LLM razonador: las respuestas se construyen a partir de hipotesis recuperadas, pero el modelo generalista puede introducir afirmaciones no respaldadas por ellas.
- El mapa ridge se ajusta sobre solo 100 pares; la varianza entre extracciones es pequena en la evaluacion publicada, pero no se han probado dominios fuera de The Well.
- Licencia MIT permite uso comercial, pero Walrus se descarga de su propio repositorio con revision fijada y no se redistribuye; conviene revisar la licencia de Walrus y de los datasets de The Well por separado.
- No se documentan sesgos especificos; al tratarse de un sistema cientifico, el principal riesgo es la sobreconfianza en respuestas fisicas incorrectas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/galilai-group/platonic-reasoner-physics
- Codigo: https://github.com/galilai-group/platonic-reasoning
- Demo: https://huggingface.co/spaces/galilai-group/platonic-reasoning
- Coleccion de modelos: https://huggingface.co/collections/galilai-group/platonic-reasoning-6b0b044858bd6cabd5247b07
- Paper principal (arXiv:2611.41696): https://arxiv.org/abs/2611.41696
- Paper secundario (arXiv:2511.15684): https://arxiv.org/abs/2511.15684
- Walrus: https://huggingface.co/polymathic-ai/walrus
- Codigo de Walrus: https://github.com/PolymathicAI/walrus
