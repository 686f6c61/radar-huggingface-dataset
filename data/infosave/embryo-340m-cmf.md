# infosave/Embryo-340M-cmf

## Resumen

Embryo-340M-cmf es un modelo de lenguaje pequeno (340M de parametros) disenado por Oleg Kirichenko (usuario infosave) y entrenado desde cero sobre 38,1B de tokens. Su arquitectura es un transformer con un esquema de atencion propietario denominado "o1-attention" y un mecanismo de enrutado por resonancia ("resonance-routing") que activa aproximadamente 170M de parametros por token, lo que lo situa como un modelo de tipo MoE o de activacion dispersa. El modelo se distribuye en un formato propietario llamado CMF y se ejecuta mediante el runtime Cortiq, escrito en Rust.

Su proposito principal no es la conversacion factual ni el razonamiento abierto, sino la generacion de salida estructurada y la seleccion de herramientas (function calling) en un dominio acotado. Incluye un cabezal opcional FCD (function call decision) y un router de tareas, y puede empaquetarse en un unico archivo de 676 MB que contiene pesos Q8, tokenizador, router, tarjetas de referencia y esquemas de herramientas, sin dependencias de Python ni acceso a red en tiempo de ejecucion.

Es relevante ahora porque propone un enfoque alternativo al de los LLM generalistas: modelos muy pequenos, con memoria constante y ejecucion local en CPU o GPU de consumo, orientados a agentes verificables donde el runtime ejecuta las llamadas propuestas y el usuario puede inspeccionarlas antes de confiar en el resultado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con "o1-attention" y enrutado por resonancia (activacion dispersa) |
| Parametros totales | 340M |
| Parametros activos | ~170M por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8 (formato CMF, archivos q8_2f de ~672-676 MB) |
| Idiomas soportados | Ingles y ruso (segun tags y model card; el campo `language` de HF solo lista `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (formato propietario del runtime Cortiq) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con dos innovaciones declaradas por el autor: "o1-attention" y "resonance-routing", un mecanismo de enrutado que selecciona que subconjunto de parametros se activa en cada token (de ahi los ~170M activos sobre 340M totales). Se entreno desde cero sobre 38,1B de tokens. Ademas del nucleo generativo, los archivos de la variante Tools incluyen una ruta entrenada por separado para llamadas a funciones, y existe un cabezal FCD opcional para decidir que cantidad o funcion requiere una pregunta dada.

El runtime Cortiq anade capacidades que no residen en los pesos: ejecucion de calculos locales, busqueda en tarjetas de referencia, un router de tareas y un modo agente que propone pasos sobre datos suministrados. El autor indica que el agente solo puede ejecutar calculos locales y consultas de referencia, nunca comandos de shell. No se dispone de informacion sobre la composicion del dataset de entrenamiento, el uso de RLHF/DPO ni detalles de la decodificacion especulativa.

## Capacidades

- Generacion de texto en ingles y ruso, orientada a salida estructurada.
- Seleccion de herramientas y function calling en un dominio acotado, con argumentos JSON inspeccionables.
- Modo agente: propone pasos sobre datos proporcionados; el runtime ejecuta solo calculos locales y consultas de referencia.
- Router de tareas y 22 tarjetas de referencia incluidas en el paquete ONE.
- Cabezal FCD opcional para identificar la cantidad o funcion que pide una pregunta (reproduccion offline con 64/80 aciertos sobre entradas de prueba).
- Memoria personal mediante alias exactos de pregunta-respuesta (no aprendizaje semantico).
- Ejecucion local sin Python ni red en tiempo de ejecucion; aceleracion por Metal, Vulkan y CUDA.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Automatizacion de llamadas a funciones en pipelines internos: el modelo propone la funcion y sus argumentos JSON, y el runtime Cortiq los ejecuta tras inspeccion, lo que encaja en flujos donde la verificabilidad importa mas que la amplitud del modelo.
- Agentes locales de bajo coste: con 340M de parametros y 776 tok/s en una RTX 3060, puede desplegarse en estaciones de trabajo para proponer pasos sobre tablas o ficheros suministrados sin salida a red.
- Asistentes de consulta sobre datos tabulares: la demo en vivo muestra al modelo eligiendo filas y operaciones (por ejemplo, sumar dos ficheros) mientras el runtime realiza la aritmetica, evitando errores de calculo del propio modelo.
- Clasificacion y enrutado de tareas: el router integrado y el cabezal FCD permiten decidir que accion o cantidad requiere una pregunta en un dominio fijo.
- Despliegue en entornos sin Python: el binario Rust y el archivo ONE autocontenido facilitan la integracion en sistemas embebidos o servidores restringidos donde no se permite instalar dependencias.
- Memoria de preguntas frecuentes: mediante `cortiq memory` se pueden almacenar pares exactos pregunta-respuesta (por ejemplo, fechas de copias de seguridad) para consultas repetidas, aunque sin generalizacion semantica.
- Servidor compatible con Chat Completions: `cortiq serve` expone un endpoint `/v1` para integrarse con clientes tipo Hermes, con herramientas desactivadas inicialmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones propias de decodificacion y pruebas acotadas:

| Prueba | Resultado | Contexto |
|---|---|---|
| Decodificacion CUDA (RTX 3060) | 776 tok/s | Mediana de 5 flujos de 80 tokens |
| Decodificacion Vulkan (RTX 3060) | 445 tok/s | Misma metodologia |
| Decodificacion Metal (M4) | 312 tok/s | Misma metodologia |
| Decodificacion CPU (M4) | 240 tok/s | Misma metodologia |
| Decodificacion CPU (i9-11900K, 7 hilos) | 149 tok/s | Misma metodologia |
| Variaciones numericas en 3 preguntas fijas | 23/24 correctas | CPU macOS local, checkpoint del Space |
| Seleccion con cabezal FCD | 64/80 correctas | Reproduccion offline con Python |
| Agente de laboratorio R97 (experimento separado) | 151 llamadas frente a 221; 47/80 resueltas | 80 tablas nuevas, sistema Hermes |

## Requisitos de hardware

- VRAM estimada: el archivo Q8 ocupa ~672-676 MB, por lo que la inferencia cabe en menos de 2 GB de memoria en GPU o en RAM de CPU.
- GPU recomendadas: cualquier GPU de consumo reciente; el autor reporta 776 tok/s en una RTX 3060 con CUDA y 445 tok/s con Vulkan.
- Cabe en GPU de consumo: si, incluidas RTX 3060 y Apple M4 (312 tok/s con Metal).
- Opciones de despliegue: runtime Cortiq (CLI `cortiq run`, `cortiq agent`, `cortiq serve`), con backend CPU, Metal, Vulkan o CUDA; el servidor expone una API compatible con Chat Completions en `/v1`. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 149 tok/s en CPU i9-11900K con 7 hilos y 240 tok/s en CPU M4; las cifras son medianas de decodificacion de 80 tokens, no tiempo hasta el primer token.

## Comparativa con modelos similares

No se dispone de comparativas publicadas por el autor frente a otros modelos. A modo de referencia por tamano y categoria (modelos pequenos para function calling y ejecucion local), la informacion disponible no permite establecer comparaciones numericas fiables con alternativas como Qwen2.5-0.5B, SmolLM2-360M o Phi-3-mini, ya que no hay benchmarks comunes publicados en la documentacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Formato | Datos comparativos |
|---|---|---|---|---|---|
| Embryo-340M-cmf | 340M (~170M activos) | no disponible | Apache 2.0 | CMF (Cortiq) | 776 tok/s en RTX 3060; 23/24 en prueba numerica acotada |
| Alternativas de ~300-500M | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor lo describe como un modelo alfa con fortalezas en salida estructurada y seleccion de herramientas en un entorno acotado, no en chat factual ni operacion autonoma.
- Riesgo de alucinacion en preguntas abiertas: no esta disenado para conocimiento factual general.
- La memoria personal usa alias exactos de pregunta, sin aprendizaje semantico; no generaliza a reformulaciones.
- Los archivos personales y la linea de comandos contienen texto en claro; deben mantenerse privados.
- El formato CMF y el runtime Cortiq son propietarios: la version estable 0.9.39 no soporta los comandos ONE y se requiere un build fijado del repositorio.
- El agente solo ejecuta calculos locales y consultas de referencia; las propuestas de comandos de terminal son texto y no permiso de ejecucion.
- El experimento R97 (151 frente a 221 llamadas) es un sistema Hermes separado y no una caracteristica del checkpoint alojado.
- La prueba de 23/24 variaciones numericas no constituye una estimacion de precision sobre preguntas nuevas.
- El campo `language` de Hugging Face solo lista ingles, aunque la model card declara soporte de ingles y ruso.
- La licencia Apache 2.0 permite uso comercial, pero el ecosistema de ejecucion (Cortiq) y el formato CMF condicionan la portabilidad fuera de ese runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Embryo-340M-cmf
- Demo en vivo (Space): https://huggingface.co/spaces/infosave/embryo-340m
- Benchmarks publicados: https://huggingface.co/infosave/Embryo-340M-cmf/blob/main/benchmarks/BENCHMARKS.md
- Documentacion del paquete ONE: https://github.com/infosave2007/cmf/blob/48a1ad8f9639540fbf254bcf177cacd5ffa752ef/docs/hf/embryo-340m/ONE.md
- Repositorio Cortiq/CMF: https://github.com/infosave2007/cmf
- Documentacion del cabezal FCD: https://huggingface.co/infosave/Embryo-340M-cmf/blob/main/roles/README.md
- Panel de benchmarks: https://infosave-embryo-340m.hf.space/?lang=en#measured
- Referencia arXiv citada en tags: arxiv:2612.17348
