# agentionai/ERNIE-5.5-Flash-Preview-Gyro-GGUF

## Resumen

ERNIE-5.5-Flash-Preview-Gyro-GGUF es una cuantizacion especializada del modelo ERNIE 5.5 Flash Preview de Baidu, publicada por AgentionAI bajo el identificador `agentionai/ERNIE-5.5-Flash-Preview-Gyro-GGUF`. El modelo base es un mixture-of-experts (MoE) de 280.000 millones de parametros totales con 14.000 millones activos por token y una ventana de contexto de 1 millon de tokens. La aportacion de AgentionAI es un formato de pesos propio, denominado Gyro-M, que comprime los expertos enrutados mediante un codec propietario ("rotor code") y los empaqueta en un unico archivo de 74,62 GiB (80,1 GB de repositorio).

La relevancia de esta publicacion radica en el objetivo de despliegue: ejecutar un modelo de 280B en una sola maquina AMD Ryzen AI Max (Strix Halo) con 128 GB de memoria unificada, algo inviable con los formatos GGUF convencionales. Para ello es necesario el motor propietario Gyro Engine (version 0.1.0-beta.19 o superior); ni llama.cpp upstream ni versiones anteriores de Gyro Engine pueden cargar el archivo.

Se trata de un checkpoint de preview, descrito por Baidu como un estado intermedio de post-entrenamiento, y el repositorio no incluye benchmarks de tareas publicados por el autor de la cuantizacion, solo metricas de divergencia respecto a los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; modelo base ERNIE 5.5 Flash Preview |
| Parametros totales | 279.591.615.959 (~280B) |
| Parametros activos | 14B por token |
| Longitud de contexto | 1.000.000 tokens en el modelo base; el runtime Gyro limita a 256K en la app |
| Tipos de cuantizacion | Formato propietario Gyro-M (un unico archivo de 74,62 GiB); no compatible con GGUF estandar |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF propietario (Gyro-M), cargable solo con Gyro Engine >= 0.1.0-beta.19 |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura mixture-of-experts: 280B parametros totales con 14B activos por token, lo que reduce el coste computacional por token a pesar del tamano total. La ventana de contexto declarada alcanza 1 millon de tokens. Baidu describe este checkpoint como un estado intermedio de post-entrenamiento (Preview), sin que la informacion disponible detalle la composicion del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta publicacion no esta en el modelo sino en el empaquetado: AgentionAI almacena los expertos enrutados con un codec propio ("rotor code") que permite comprimir el modelo completo en 80,1 GB, frente a los cientos de GB que requeriria una representacion BF16. La fidelidad respecto a los pesos originales (MXFP4/BF16) se midio sobre wikitext-2 con 16 ventanas de 2048 tokens: divergencia KL media de 0,53, mediana de 0,094 y 78,3% de coincidencia en el token top-1. El motor Gyro Engine soporta reutilizacion de prefijo (prefix reuse) y streaming.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo de pensamiento activado por defecto.
- Control del razonamiento por peticion mediante `reasoning_effort` (valores como `none`, `low`) y limite con `thinking_budget`.
- Tool calling / function calling: el autor verifico una llamada real a herramienta y respuesta a partir del resultado.
- Recuperacion de informacion en contextos muy largos: a 256K de contexto recupero dos hechos plantados en un prompt de 238.000 tokens.
- Capacidad multilingue limitada a ingles y chino.
- Reutilizacion de prefijo para prompts largos (probado con un prompt de 6.700 tokens).
- Salida en streaming.
- Solo texto: rechaza de forma limpia entradas de imagen.
- Rechazo controlado de prompts que exceden la ventana de contexto.

## Casos de uso

- Analisis de documentos extensos: con hasta 256K tokens en el runtime Gyro, el modelo puede procesar informes, contratos o expedientes completos en una sola pasada y responder preguntas cruzadas sobre el contenido, como demuestra la prueba de recuperacion de dos hechos en un prompt de 238.000 tokens.
- Asistentes de razonamiento local con tool calling: integrado en Gyro Engine, puede encadenar llamadas a herramientas y responder a partir de sus resultados, adecuado para agentes que operan sin conexion en hardware propio.
- Desarrollo de codigo asistido con contexto de repositorio: la ventana larga permite incluir varios ficheros y trazas en el prompt; el modo de pensamiento con `thinking_budget` acota el coste de razonamiento en tareas de refactorizacion.
- Despliegue en estaciones de trabajo con memoria unificada: pensado para una maquina Strix Halo de 128 GB, permite ejecutar un modelo de 280B MoE en local sin cluster de GPUs, util para entornos con requisitos de privacidad.
- Procesamiento de texto en ingles y chino: traduccion, resumen y extraccion de informacion en pares en-zh, el unico par de idiomas soportado.
- Generacion controlada con limites de razonamiento: en pipelines automatizados donde la latencia importa, `reasoning_effort: none` permite respuestas directas y `thinking_budget` acota los casos que requieren deliberacion.
- Evaluacion de cuantizaciones: el archivo y las metricas KL publicadas sirven para estudiar el impacto de la compresion de expertos MoE sobre la calidad, con una referencia medible frente a los pesos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo publica metricas de fidelidad de la cuantizacion respecto al modelo original:

| Metrica (wikitext-2, 16 x 2048 tokens) | Gyro-M (80,1 GB) |
|---|---:|
| Divergencia KL media | 0,53 |
| Divergencia KL mediana | 0,094 |
| Coincidencia en token top-1 con el original | 78,3% |

Pruebas funcionales reportadas por el autor en Gyro Engine 0.1.0-beta.19 sobre Strix Halo: carga correcta, respuestas correctas con pensamiento activado y desactivado, respeto de `reasoning_effort` y `thinking_budget`, tool calling real, prompt de 6.700 tokens con reutilizacion de prefijo, streaming, rechazo limpio de imagenes y de prompts fuera de contexto, y 30 de 30 ejecuciones de razonamiento largo finalizadas sin bucles.

## Requisitos de hardware

- Memoria GPU medida con el archivo de release: aproximadamente 80 GB a contexto corto, 90 GB a 128K y 101 GB a 256K.
- Hardware objetivo: AMD Ryzen AI Max (Strix Halo) con 128 GB de memoria unificada. Las maquinas de 64 GB y 96 GB son insuficientes segun el autor.
- No cabe en GPUs de consumo convencionales (RTX 4090, 24 GB) ni en configuraciones multi-GPU estandar sin memoria agregada suficiente.
- Despliegue exclusivamente mediante Gyro Engine (version 0.1.0-beta.19 o superior); llama.cpp upstream no puede cargar el archivo, y tampoco vLLM, TGI u Ollama.
- Arranque tipico: `gyro-server --models-dir ./models --port 8080 --backend gpu` y carga via `POST /engine/v0/models/load` con el parametro `ctx`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato y despliegue | Licencia |
|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-Gyro-GGUF | 280B / 14B | 1M (256K en runtime Gyro) | Gyro-M propietario, solo Gyro Engine | Apache-2.0 |
| baidu/ERNIE-5.5-Flash-Preview (original) | 280B / 14B | 1M | MXFP4/BF16, requiere hardware de gran memoria | Apache-2.0 |
| Cuantizaciones GGUF convencionales de MoE de ~280B | ~280B / variable | depende del modelo | GGUF estandar, llama.cpp / Ollama | segun modelo base |

No se dispone de datos de rendimiento comparativo en tareas entre estas alternativas en la informacion proporcionada; la unica comparacion publicada es la divergencia KL frente a los pesos originales de Baidu.

## Limitaciones y advertencias

- Checkpoint Preview: Baidu lo describe como un estado intermedio de post-entrenamiento; puede presentar comportamiento inestable en tareas de produccion.
- Dependencia de software propietario: requiere Gyro Engine >= 0.1.0-beta.19; en el momento de la publicacion esa version aun no estaba disponible y el autor indico que actualizaria la model card cuando saliera.
- Sin benchmarks de tareas: solo hay metricas de fidelidad de cuantizacion, no evaluaciones de MMLU, HumanEval u otras, por lo que el rendimiento real en tareas no esta verificado de forma independiente.
- Perdida de calidad medible: 78,3% de coincidencia en token top-1 y KL media de 0,53 implican divergencia no trivial respecto al modelo original.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- Solo texto: no procesa imagenes ni audio.
- Contexto efectivo limitado a 256K en la aplicacion Gyro, muy por debajo del 1M del modelo base.
- Requisito de hardware muy especifico (Strix Halo con 128 GB); no es portable a GPUs convencionales.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un preview de Baidu, hereda las limitaciones no publicadas del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el formato propietario y la dependencia de Gyro Engine condicionan la explotacion en produccion.
- Proyecto mantenido por una sola persona (AgentionAI); el soporte y la continuidad del motor dependen de financiacion via patrocinios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agentionai/ERNIE-5.5-Flash-Preview-Gyro-GGUF
- Modelo base en Hugging Face: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Motor Gyro Engine (GitHub): https://github.com/agentionai/gyro-engine
- Sitio web de AgentionAI: https://www.agention.ai/
- Patrocinio en GitHub: https://github.com/sponsors/agentionai
- Perfil en X del autor: https://x.com/laurent_zw
- Buy Me a Coffee: https://buymeacoffee.com/agentionai
- Contacto comercial: hello@agention.ai
