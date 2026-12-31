# jke-kang/showme-1.5b-v3-gguf

## Resumen

ShowMe-1.5B-v3 GGUF es la version cuantizada en formato GGUF (Q8_0) de ShowMe-1.5B-v3, un modelo de 1.541 millones de parametros derivado de Qwen2.5-Coder-1.5B-Instruct. Lo publica el usuario jke-kang a partir del modelo original de Null Labs, y esta pensado para ejecutarse en CPU mediante llama.cpp sin necesidad de GPU. Su proposito no es responder directamente a preguntas sobre hojas de calculo, sino proponer interpretaciones alternativas de una pregunta ambigua y devolver programas o expresiones en JSON que la aplicacion ShowMe puede contrastar con datos de ejemplo.

El modelo resuelve un problema muy concreto de la analitica de hojas de calculo: la ambiguedad semantica de las preguntas en lenguaje natural (por ejemplo, "ingresos medios por cliente" puede referirse a la media de transacciones o a la media de los totales por cliente). El modelo genera un array JSON con lecturas y programas candidatos, o una lista vacia cuando la peticion queda fuera de su alcance. La aplicacion ShowMe busca entonces un ejemplo minimo donde las interpretaciones discrepen, deja elegir al usuario y exporta una formula con tests.

Es relevante ahora porque demuestra un patron de uso de LLM pequenos como componente de desambiguacion dentro de una herramienta determinista, con despliegue local en CPU y licencia Apache 2.0. El modelo base tiene una longitud de contexto de 4096 tokens segun el ejemplo de despliegue, y el repo GGUF ocupa 1,6 GB con un unico fichero de pesos de 1.646.572.704 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, derivado de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (segun el comando de ejemplo de llama-server con -c 4096) |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado en este repo) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), fichero showme-1.5b-v3-q8_0.gguf de 1.646.572.704 bytes |

## Arquitectura y entrenamiento

El modelo es un transformer basado en Qwen2.5-Coder-1.5B-Instruct, ajustado por Null Labs sobre preguntas sinteticas de una sola tabla y ejemplos de cuando devolver cero propuestas. El repositorio GGUF es una cuantizacion de los pesos fusionados (merged), no un adaptador, y no incluye entrenamiento adicional. La conversion se realizo con el script `convert_hf_to_gguf.py` de llama.cpp (commit `6a1e889f728c662bff50916d71152465b059c69f`) en tipo q8_0.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card remite a la model card del modelo base upstream (`jke-kang/showme-1.5b-v3`) para los detalles de entrenamiento. No se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion estructurada en JSON: devuelve arrays de interpretaciones con campos como `{"op":"agg","fn":"avg","col":"Revenue"}`, es decir, operaciones de agregacion sobre columnas de una tabla.
- Desambiguacion de preguntas: propone varias lecturas posibles de una pregunta ambigua sobre una hoja de calculo.
- Deteccion de fuera de alcance: puede devolver una lista vacia cuando la pregunta no es soportada.
- Razonamiento acotado sobre tablas de una sola hoja: el alcance declarado es una agregacion escalar o una expresion aritmetica sobre una tabla.
- Soporte conversacional a traves de la API de chat de llama-server (`/v1/chat/completions`).
- Capacidad multilinguistica: no disponible en la informacion proporcionada.
- Tool calling y agentes multi-paso: no disponible; el modelo esta especializado en un formato JSON concreto definido por la aplicacion ShowMe.

## Casos de uso

- Clarificacion de preguntas sobre hojas de calculo en local: el modelo recibe la pregunta y un ejemplo de tabla, devuelve varias interpretaciones en JSON y la aplicacion ShowMe elige el ejemplo donde discrepan. Es adecuado porque la carga se ejecuta en CPU con llama-server (`--n-gpu-layers 0`) y no requiere GPU.
- Exportacion de formulas a Excel con tests: el flujo `python -m showme clarify sales.csv "Average revenue per customer" --llama-port 8788 --out result.xlsx` usa las propuestas del modelo para generar una formula y pruebas en el libro. Adecuado porque el modelo esta entrenado especificamente para emitir programas evaluables.
- Asistente de analisis de ventas en entornos sin GPU: para equipos que analizan CSV pequenos con una sola tabla, la version Q8_0 permite desplegar el modelo con `llama-server -c 4096 -t 4 --n-gpu-layers 0` en una maquina de escritorio.
- Integracion en pipelines de analitica con veracidad controlada: el modelo no devuelve una respuesta final, sino candidatos que el sistema verifica con tests; adecuado cuando se requiere trazabilidad de la interpretacion elegida.
- Filtrado de preguntas fuera de ambito: al poder devolver una lista vacia, sirve como primera etapa para detectar consultas no soportadas por la herramienta antes de invocar modulos de calculo.
- Prototipado de interfaces de preguntas y respuestas sobre tablas: la UI web de ShowMe (`python -m showme.web --llama-port 8788`, servida en http://127.0.0.1:8765/) usa el modelo para recibir tablas pegadas por el usuario y lanzar ejemplos guiados con semillas fijas.

## Benchmarks y rendimiento

La model card reporta una evaluacion post-hoc en CPU (llama.cpp b13747, decodificacion greedy, `job_054`) comparada con Transformers fp16 greedy (`job_040`), con respuestas simuladas perfectas al pedir aclaracion. Los datos son los siguientes:

| Conjunto | Primera opcion | Con <=1 vista previa | Con <=3 vistas previas |
|---|---|---|---|
| WTQ-50 (CPU, Q8_0) | 18/50 | 27/50 | 28/50 |
| WTQ-50 (fp16) | 18/50 | no disponible | 28/50 |
| Twins (CPU, Q8_0) | 10/48 | 22/48 | 28/48 |
| Twins (fp16, <=3) | no disponible | no disponible | 25/48 |

Notas de la evaluacion: WTQ-50 esta derivado de WikiTableQuestions (Pasupat y Liang, CC BY-SA 4.0). Twins es un conjunto sintetico de 24 pares de preguntas (48 tareas dependientes, con el acierto en primera opcion limitado por diseno a 24/48). Con <=3 vistas previas, el pipeline en CPU siguio devolviendo calculos incorrectos en 11 tareas de WTQ y 8 de Twins. Preguntar por la respuesta exacta de hoy resolvio 23/48 en CPU. El autor aclara que estos resultados no demuestran equivalencia ni mejora por la cuantizacion.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para la configuracion prevista; el fichero Q8_0 pesa 1,6 GB y la ejecucion de referencia usa `--n-gpu-layers 0` sobre CPU con 4 hilos.
- GPU recomendadas: no disponible; el autor no publica requisitos ni mediciones en GPU.
- Cabe en GPU consumer: si, el fichero de 1,6 GB cabe en cualquier GPU con mas de 2 GB de VRAM (por ejemplo, RTX 3060, RTX 4060 o superiores), aunque el repo no reporta pruebas en GPU.
- Opciones de despliegue: llama-server / llama.cpp (b13747 recomendado en la model card); el tag `endpoints_compatible` indica compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles; la model card solo reporta aciertos y configuracion de ejecucion (greedy, 4 hilos, contexto 4096).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ShowMe-1.5B-v3 (upstream, jke-kang) | 1.543.714.304 | no disponible | Apache 2.0 | safetensors (no confirmado en la informacion) | Modelo base sin cuantizar; entrenado para desambiguacion de hojas de calculo |
| Qwen2.5-Coder-1.5B-Instruct | 1.500 millones (aprox.) | no disponible en la informacion | no disponible en la informacion | safetensors | Modelo origen; proposito general de codigo, sin especializacion en desambiguacion |
| ShowMe-1.5B-v3 GGUF Q8_0 (este) | 1.543.714.304 | 4096 segun ejemplo de despliegue | Apache 2.0 | GGUF | Cuantizacion Q8_0 sin reentrenamiento; pensado para CPU |

No hay datos de rendimiento de Qwen2.5-Coder-1.5B-Instruct ni del modelo upstream en la informacion disponible para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- El modelo no devuelve una respuesta final: solo propone interpretaciones y programas en JSON; la validacion y ejecucion corresponden a la aplicacion ShowMe.
- Alcance restringido a una agregacion escalar o una expresion aritmetica sobre una tabla; no es automatizacion general de hojas de calculo.
- La cuantizacion Q8_0 y el runtime de llama.cpp cambian las respuestas; los numeros de precision del modelo sin cuantizar no son directamente aplicables.
- Incluso con <=3 vistas previas, se registraron calculos incorrectos en 11 de 50 tareas de WTQ y en 8 de 48 de Twins, por lo que es imprescindible verificar el resultado de forma independiente.
- Las evaluaciones son de conjuntos pequenos y las respuestas de aclaracion fueron simuladas (no hay estudio con usuarios humanos), por lo que no acreditan equivalencia ni mejora frente a fp16.
- No se dispone de informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni datos de composicion del entrenamiento.
- Advertencia de privacidad: el servidor local recibe la pregunta y la muestra de datos y puede registrarla o cachearla; debe usarse solo en un entorno de confianza y detener los procesos tras el uso.
- Licencia Apache 2.0 con atribucion en LICENSE y NOTICE; no se indican restricciones adicionales para uso comercial en la informacion disponible.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/jke-kang/showme-1.5b-v3-gguf
- Modelo base upstream ShowMe-1.5B-v3: https://huggingface.co/jke-kang/showme-1.5b-v3
- Modelo origen Qwen2.5-Coder-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Release de llama.cpp b13747: https://github.com/ggml-org/llama.cpp/releases/tag/b13747
- Repositorio fuente de ShowMe (referenciado en la model card, sin URL explicita): no disponible
- Creditos de WikiTableQuestions (eval/wtq/README.md): no disponible
