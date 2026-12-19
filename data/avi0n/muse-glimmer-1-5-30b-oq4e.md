# avi0n/Muse-Glimmer-1.5-30B-oQ4e

## Resumen

Muse-Glimmer-1.5-30B-oQ4e es una cuantizacion mixta del modelo Muse-Glimmer-1.5-30B, publicada por el usuario avi0n en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un checkpoint cuantizado mediante oQ (oMLX v0.8.7), una herramienta de cuantizacion de precision mixta orientada al ecosistema MLX de Apple. El resultado es un artefacto de aproximadamente 20,6 GB de tamano de repositorio, con un peso efectivo medio de 5,523 bits por parametro y 29.777B parametros logicos.

El modelo base combina un modulo de lenguaje de 27.855B parametros con un modulo de vision de 1.922B parametros, lo que indica una arquitectura multimodal con capacidad de procesamiento de imagenes. La cuantizacion reparte los pesos en cuatro niveles: 4 bits para el 70,019% de los pesos, 5 bits para el 18,983%, 6 bits para el 4,539% y BF16 completo para el 6,459% restante, concentrando la mayor precision en las capas mas sensibles.

Su relevancia practica radica en que permite ejecutar un modelo multimodal de casi 30.000 millones de parametros en hardware Apple Silicon mediante MLX, reduciendo el espacio de almacenamiento de pesos a 19,147 GiB frente a los aproximadamente 59,5 GiB que ocuparia en BF16. La informacion publicada es muy limitada: no constan datos de entrenamiento, benchmarks ni licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no detalla la arquitectura del modelo base; se infiere un transformer multimodal por la presencia de modulos de lenguaje y vision) |
| Parametros totales | 29.777B (27.855B en el modelo de lenguaje y 1.922B en el modulo de vision) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizacion mixta oQ: affine 4-bit group 64, affine 5-bit group 64, affine 6-bit group 64 y BF16; peso efectivo medio de 5,523 bits |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`); requiere el asistente DFlash separado para decodificacion especulativa |

Desglose de la cuantizacion:

| Formato de almacenamiento | Pesos logicos | Porcentaje | Almacenamiento | Bits efectivos por peso |
|---|---|---|---|---|
| Affine 4-bit, grupo 64 | 20.849B | 70,019% | 10,922 GiB | 4,50 |
| Affine 5-bit, grupo 64 | 5.652B | 18,983% | 3,619 GiB | 5,50 |
| Affine 6-bit, grupo 64 | 1.352B | 4,539% | 1,023 GiB | 6,50 |
| BF16 | 1.923B | 6,459% | 3,582 GiB | 16,00 |
| **Total** | **29.777B** | **100%** | **19,147 GiB** | **5,523** |

Desglose por componente:

| Componente | Pesos logicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 27.855B | 16,715 GB / 15,567 GiB |
| Vision | 1.922B | 3,844 GB / 3,580 GiB |
| **Total** | **29.777B** | **20,558 GB / 19,147 GiB** |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base Muse-Glimmer-1.5-30B. Los datos del checkpoint permiten afirmar que se compone de dos modulos diferenciados: un modelo de lenguaje de 27.855B parametros y un modulo de vision de 1.922B parametros, lo que confirma un diseno multimodal. No consta si el modelo base emplea un transformer denso, una mezcla de expertos u otra variante, ni el numero de capas, dimensiones de atencion o mecanismos de atencion utilizados.

Tampoco se dispone de informacion sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO, ni si hubo entrenamiento especifico para capacidades de agente o razonamiento. La unica innovacion tecnica documentada es el propio proceso de cuantizacion: oQ (oMLX v0.8.7) aplica precision mixta asignando 4 bits a la mayoria de pesos, 5 y 6 bits a subconjuntos intermedios y manteniendo en BF16 un 6,459% de los pesos, lo que sugiere que esas capas fueron identificadas como sensibles a la cuantizacion. El repositorio menciona ademas DFlash, un asistente de decodificacion especulativa que debe descargarse por separado desde `meta-models/Muse-Glimmer-1.5-30B-INT4-assistant`, aunque no se detallan sus caracteristicas.

## Capacidades

- Generacion de texto y procesamiento de lenguaje natural: el modulo de lenguaje de 27.855B parametros sustenta las capacidades generativas del modelo.
- Procesamiento de vision: el modulo de vision de 1.922B parametros indica soporte de entrada de imagenes, aunque no se documentan tareas concretas (VQA, OCR, grounding, etc.).
- Decodificacion especulativa: compatible con el asistente DFlash publicado por separado, que puede acelerar la inferencia.
- Ejecucion en Apple Silicon mediante MLX: el formato de pesos esta pensado para el framework MLX.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think), audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint ocupa 19,147 GiB en disco y esta serializado en MLX, por lo que puede cargarse en equipos con memoria unificada de 32 GB o superior (dejando margen para el contexto KV y el asistente DFlash) usando la libreria `mlx` y las herramientas de oMLX. Es el escenario para el que se publico este artefacto.
- Prototipado de aplicaciones multimodales en local: el modulo de vision de 1.922B parametros permite experimentar con entradas de imagen sin depender de APIs externas, util para pruebas de concepto de clasificacion o descripcion de imagenes en un portatil Apple.
- Evaluacion de tecnicas de cuantizacion mixta: el repositorio documenta con precision la distribucion de bits por capa, lo que lo convierte en un caso de estudio para investigar el impacto de oQ en calidad frente a cuantizaciones uniformes de 4 bits.
- Aceleracion mediante decodificacion especulativa: combinando el checkpoint con el asistente DFlash se puede medir la ganancia de throughput de la decodificacion especulativa en MLX sobre un modelo de ~30B, un experimento reproducible en hardware de consumo.
- Servicio de generacion de texto en estacion de trabajo Mac: para equipos con 64 GB o mas de memoria unificada, el modelo puede servir peticiones concurrentes de texto mediante MLX, aunque el throughput real no esta documentado.
- Comparacion de calidad tras cuantizacion: al mantener un 6,459% de pesos en BF16, el checkpoint es adecuado para estudios de ablacion que comparen la salida del modelo cuantizado con el modelo base en BF16 en tareas de generacion y vision.
- Integracion en pipelines de investigacion sobre modelos abiertos: util como checkpoint de referencia para reproducir experimentos de cuantizacion o para servir como base de pruebas en entornos sin GPU NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: los pesos ocupan 19,147 GiB en disco; en memoria unificada se necesita al menos esa cantidad mas el espacio para las cachés KV y el asistente DFlash. Con 32 GB de memoria unificada el modelo cabe con margen limitado para contexto; 48-64 GB dan holgura para contextos largos y concurrencia.
- GPU recomendadas: el formato MLX esta orientado a Apple Silicon (series M1, M2, M3 y M4, con especial ventaja en variantes Pro, Max y Ultra por su mayor ancho de banda de memoria y capacidad de memoria unificada). No es un formato pensado para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en Mac con Apple Silicon de 32 GB o mas de memoria unificada. No aplica a GPUs de consumo NVIDIA/AMD en su formato actual.
- Opciones de despliegue: libreria `mlx` y el ecosistema oMLX (v0.8.7 o superior) para cargar el checkpoint cuantizado; DFlash para decodificacion especulativa. No consta soporte de vLLM, llama.cpp, Ollama o TGI, ya que los pesos estan en formato MLX y no en GGUF ni safetensors estandar de transformers.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones de tokens por segundo ni de latencia para este checkpoint.

## Comparativa con modelos similares

No se dispone de informacion sobre el modelo base Muse-Glimmer-1.5-30B ni de checkpoints comparables en la misma categoria (multimodales de ~30B en formato MLX cuantizado), por lo que no es posible construir una comparativa con datos verificables.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQ4e | 29.777B (27.855B LM + 1.922B vision) | No disponible | No disponible | MLX safetensors, cuantizacion mixta oQ (5,523 bits medios) | Checkpoint cuantizado por avi0n; asistente DFlash separado |
| Muse-Glimmer-1.5-30B (base) | No disponible | No disponible | No disponible | No disponible | Modelo original del que deriva esta cuantizacion; sin datos publicados en la informacion disponible |
| Alternativas de ~30B multimodales | No disponible | No disponible | No disponible | No disponible | No se identifican modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del checkpoint ni la del modelo base, por lo que no se puede confirmar si el uso comercial esta permitido. Es imprescindible verificar la licencia del modelo original antes de cualquier despliegue en produccion.
- Modelo base sin documentar: no hay informacion sobre datos de entrenamiento, sesgos, idiomas soportados ni evaluaciones de calidad, lo que impide estimar el riesgo de alucinacion o los sesgos conocidos.
- Cuantizacion agresiva: con un peso efectivo medio de 5,523 bits y un 70% de pesos a 4 bits, es esperable cierta degradacion de calidad frente al modelo en BF16, especialmente en tareas sensibles a precision como matematicas o generacion de codigo; no se han publicado mediciones que cuantifiquen esa perdida.
- Dependencia de MLX: los pesos solo son utilizables en el ecosistema MLX (Apple Silicon); no hay versiones GGUF ni safetensors estandar para vLLM, llama.cpp o TGI, lo que limita el despliegue a hardware Apple.
- Asistente DFlash externo: la decodificacion especulativa requiere descargar un checkpoint adicional desde un repositorio distinto, lo que anade complejidad y almacenamiento al despliegue.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validacion comunitaria.
- Parametros sin verificar: el recuento de parametros del repositorio no esta verificado por la plataforma; los datos de 29.777B provienen de la model card del autor.
- Sin benchmarks: no existen resultados publicados que permitan comparar el rendimiento con otros modelos de tamano similar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/avi0n/Muse-Glimmer-1.5-30B-oQ4e
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- Asistente DFlash para decodificacion especulativa: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Modelo base Muse-Glimmer-1.5-30B: no disponible (no se proporciona enlace en la informacion disponible)
