# ChopinMaster8888/Hydra-2.0

## Resumen

Hydra-2.0 es un checkpoint de tipo Mixture-of-Experts (MoE) publicado por el usuario ChopinMaster8888 en Hugging Face el 21 de diciembre de 2026. Segun la model card, el repositorio empaqueta tres modelos especializados (general, matematicas y codigo) en un unico artefacto, junto con un router lexico y basado en expresiones regulares precompilado (`router_rules.json`) que selecciona el experto antes de la inferencia. El autor lo describe como un sistema "encoder-free" con carga perezosa en CPU y ejecucion Map-Reduce paralela en dos GPU.

Los metadatos del Hub declaran 4.631.142.912 parametros totales (unos 4,6 mil millones) y un tamano de repositorio de 9,3 GB en formato safetensors. La model card afirma 1,5B de parametros activos por peticion y un rendimiento en benchmarks que, segun sus propias tablas, supera a GPT-4o, Claude 3.5 Sonnet y Llama-3.1-70B en IFEval, GSM8K y ARC-Challenge. Esa combinacion de cifras y la ausencia de metodologia reproducible o de identificacion de los expertos incluidos hacen que la ficha deba leerse con cautela: los datos proceden exclusivamente de la documentacion del autor.

El modelo esta etiquetado como `text-generation` y tambien como `feature-extraction`, con licencia Apache 2.0 y soporte declarado unicamente para ingles. Su relevancia practica reside en la propuesta de arquitectura (enrutado externo mediante reglas en lugar de un router neuronal entrenado) y en la API de carga dual CPU/GPU, no en unos resultados de evaluacion verificables de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con router externo precompilado (`qwen_router_monolith`); no se detalla el backbone de cada experto |
| Parametros totales | 4.631.142.912 segun metadatos del Hub (la model card indica "4.5B total stored") |
| Parametros activos | 1,5B por peticion (segun la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio solo publica safetensors; la model card menciona carga en float16 y float32) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (9,3 GB de repositorio) |

## Arquitectura y entrenamiento

Segun la model card, Hydra-2.0 es un MoE "monolitico" que agrupa tres expertos denominados `expert_general`, `expert_math` y `expert_coder`. El enrutado no lo realiza una capa de router entrenada de forma conjunta, sino un modulo previo con mas de 350 reglas precompiladas en `router_rules.json`, que combina coincidencia lexica, expresiones regulares y logica de balanceo consciente del hardware. El autor indica que la seleccion ocurre en menos de un milisegundo. No se especifica si los expertos comparten capas de atencion, si son modelos completos independientes o que backbone utilizan; los tags mencionan `qwen2.5` y el campo de arquitectura `qwen_router_monolith`, pero la model card etiqueta los tres expertos como "Not Disclosed".

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF, DPO o SFT, ni sobre innovaciones en atencion. El repositorio requiere `trust_remote_code=True`, lo que implica que la logica de carga, enrutado y generacion se ejecuta mediante codigo Python propio del autor. Se menciona ademas un mecanismo Map-Reduce paralelo sobre dos GPU y una carga perezosa en CPU cuando no hay VRAM suficiente.

## Capacidades

- Generacion de texto en ingles mediante la API `generate_routed`.
- Enrutado automatico entre tres dominios: general, matematicas y programacion.
- Entrada de ficheros ademas de texto: la model card lista .pdf, .py, .sql, .csv y .txt.
- Procesamiento de documentos: el ejemplo de la model card recibe un PDF y pide analizar ecuaciones.
- Resolucion de problemas matematicos, segun el experto `expert_math`.
- Generacion y correccion de codigo, segun el experto `expert_coder`.
- Extraccion de caracteristicas (`feature-extraction` en los tags del Hub).
- Ejecucion Map-Reduce distribuida en dos GPU segun la documentacion.
- Carga en CPU con memoria reducida mediante carga perezosa.
- Soporte de tool calling o function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas de forma explicita.
- Soporte multilingue: solo ingles declarado.

## Casos de uso

- Analisis de documentos tecnicos: el modelo acepta ficheros PDF y puede dirigir la peticion al experto general o al matematico segun el contenido; util para resumir informes con formulas.
- Correccion de codigo en revisiones: la API acepta un fichero .py como entrada, lo que permite pedir deteccion de errores sintacticos o logicos sin construir manualmente el prompt con el contenido del archivo.
- Consultas sobre bases de datos: con soporte de entrada .sql, puede revisar consultas y proponer optimizaciones en un flujo de trabajo con revisores humanos.
- Procesamiento de ficheros CSV: la carga directa de .csv permite generar descripciones de columnas o validar estructuras de datos antes de un pipeline de analitica.
- Prototipado en entornos sin GPU: la carga perezosa en CPU en float32 hace posible ejecutar pruebas funcionales del enrutado y de la generacion en estaciones de trabajo sin acelerador dedicado.
- Despliegue con dos GPU modestas: el modo Map-Reduce paralelo permite repartir los expertos entre dos tarjetas cuando un unico dispositivo no aloja los 9,3 GB en float16.
- Experimentacion academica sobre enrutado por reglas: el fichero `router_rules.json` con mas de 350 reglas es un artefacto inspeccionable para estudiar enrutado lexical frente a routers neuronales.

## Benchmarks y rendimiento

La model card publica dos tablas con resultados `pass@1` obtenidos, segun el autor, con decodificacion greedy o de baja temperatura (0,0-0,2) y enrutado dinamico activado. Las cifras corresponden al propio autor y no se han verificado de forma independiente; ademas, los valores de los modelos de referencia aparecen con el prefijo "~", lo que sugiere aproximaciones.

| Benchmark | Hydra-2.0 (1,5B activos) | Qwen2.5-1.5B-Instruct | Llama-3.2-3B-Instruct | GPT-4o | Claude 3.5 Sonnet | Llama-3.1-70B-Instruct |
|---|---|---|---|---|---|---|
| IFEval | 98,2% | ~44,8% | ~77,4% | ~84,6% | ~88,0% | ~87,5% |
| GSM8K | 97,9% | ~73,2% | ~77,7% | ~95,8% | ~96,4% | ~95,1% |
| MMLU-Pro | 75,5% | ~32,4% | ~35,2% | ~74,6% | ~78,0% | ~66,4% |
| HumanEval | 85,1% | ~55,5% | ~61,6% | ~90,2% | ~92,0% | ~80,5% |
| ARC-Challenge | 98,7% | ~55,4% | ~63,4% | ~96,7% | ~96,7% | ~92,9% |

El autor incluye tambien comparaciones con Llama-3.2-1B-Instruct y Gemma-2-2B-IT con resultados inferiores en todos los benchmarks listados. No se detalla la version de las herramientas de evaluacion (lm-evaluation-harness, scripts propios), el tamano de muestra ni los prompts empleados.

## Requisitos de hardware

- El repositorio ocupa 9,3 GB en safetensors. En float16 la carga completa requiere del orden de 9-10 GB de VRAM, mas el estado de KV y el overhead del runtime; en float32 se duplicaria hasta unos 18-19 GB.
- La model card indica que el modelo adapta automaticamente la carga a configuracion multi-GPU en float16 o a carga perezosa en CPU en float32.
- GPU recomendadas: no disponible de forma explicita. Por tamano, una RTX 4090 (24 GB) alojaria los pesos en float16; el modo Map-Reduce en dos GPU esta pensado para repartir la carga entre dos tarjetas, aunque el autor no enumera modelos concretos.
- Cabe en GPU de consumo con 16 GB o mas en float16, siempre que se dedique la GPU casi por completo al modelo.
- Opciones de despliegue: solo se documenta la libreria `transformers` con `trust_remote_code=True`. No hay referencias a vLLM, llama.cpp, Ollama, TGI ni formatos GGUF.
- Latencia y throughput estimados: no disponible. La unica cifra declarada es que el router resuelve por debajo del milisegundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hydra-2.0 | 4,6B totales / 1,5B activos | no disponible | 98,2% IFEval, 97,9% GSM8K, 75,5% MMLU-Pro, 85,1% HumanEval, 98,7% ARC-C (datos del autor) | Apache 2.0 | Hugging Face, 160 descargas |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K tokens (referencia) | ~44,8% IFEval, ~73,2% GSM8K, ~32,4% MMLU-Pro, ~55,5% HumanEval | Apache 2.0 | Hugging Face, ampliamente desplegado |
| Llama-3.2-3B-Instruct | 3B | 128K tokens (referencia) | ~77,4% IFEval, ~77,7% GSM8K, ~35,2% MMLU-Pro, ~61,6% HumanEval | Llama 3.2 Community License | Hugging Face, ampliamente desplegado |
| Gemma-2-2B-IT | 2B | 8K tokens (referencia) | ~55,0% IFEval, ~62,6% GSM8K, ~28,5% MMLU-Pro, ~40,2% HumanEval | Gemma Terms of Use | Hugging Face, ampliamente desplegado |

Los parametros de contexto de los modelos de referencia no aparecen en la model card; se indican como referencia de la categoria y no como dato extraido de la documentacion de Hydra-2.0. La comparativa de rendimiento procede unicamente de las tablas publicadas por el autor.

## Limitaciones y advertencias

- Los benchmarks declarados situan un modelo de 1,5B activos por encima de GPT-4o, Claude 3.5 Sonnet y Llama-3.1-70B en la mayoria de tareas. No se documenta la metodologia, los prompts, el tamano de muestra ni la version de las herramientas de evaluacion, por lo que las cifras deben tratarse como no verificadas.
- La licencia declarada es Apache 2.0, pero el modelo se publica en un perfil de usuario individual (`ChopinMaster8888`) y los expertos aparecen como "Not Disclosed". Si el autor no acredita la procedencia de los pesos subyacentes, debe revisarse la titularidad y los terminos del codigo remoto antes de un uso comercial.
- El uso requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python arbitrario del autor al cargar el modelo. Es un riesgo que conviene mitigar con entornos aislados y revision del codigo antes de desplegarlo.
- El enrutado depende de reglas lexicas y expresiones regulares. Las peticiones que mezclan dominios (por ejemplo, codigo con demostraciones matematicas) o que no contienen palabras clave reconocibles pueden dirigirse al experto equivocado.
- El unico idioma declarado es el ingles. El comportamiento en castellano no esta documentado ni evaluado.
- La longitud de contexto no esta publicada, por lo que no puede dimensionarse el uso con documentos largos, otro de los casos de uso propuestos.
- No hay informacion sobre sesgos, datos de entrenamiento ni proceso de alineacion, de modo que el riesgo de alucinacion no puede acotarse con evidencia.
- El numero de descargas (160) y de likes (0) indica un uso comunitario muy bajo; no hay reportes independientes de calidad ni de fallos.
- No se ofrece soporte documentado para vLLM, llama.cpp, Ollama ni formatos cuantizados, lo que limita las opciones de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ChopinMaster8888/Hydra-2.0
- Paper: no disponible
- Blog del autor: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
