# nanoMuse/MemGUI-8B-RL

## Resumen

MemGUI-8B-RL es un modelo de vision-lenguaje (VLM) especializado en actuar como politica para agentes GUI moviles de largo horizonte en Android. Lo desarrolla nanoMuse, y se inicializa a partir de MemGUI-8B-SFT (a su vez un Qwen3-VL-8B-Instruct afinado), aplicando despues un entrenamiento de refuerzo con el algoritmo FARPO (*Folding-Aware Reward-Decoupled Policy Optimization*). El modelo sigue la interfaz Context-as-Action (ConAct) de MemGUI-Agent: en cada paso elige entre ejecutar una accion GUI o una operacion de memoria (plegar o resumir historial de pasos), y decide tambien que pasos consolidar en un resumen.

El problema que aborda es la gestion proactiva del contexto en tareas largas: sin mecanismos de memoria, los agentes GUI pierden informacion relevante cuando la ventana de contexto se satura de capturas de pantalla y acciones. MemGUI-8B-RL aprende a decidir cuando plegar historial y que consolidar, mejorando la retencion de informacion y la tasa de exito en tareas de multiples pasos.

Segun la model card, sobre MemGUI-Bench alcanza 30,5 % Pass@1 y 48,4 % Pass@3 (frente a 23,4 % y 35,9 % del baseline SFT), y resuelve 62 de 128 tareas en tres intentos. En MobileWorld (GUI-only, fuera de distribucion) logra 19,7 % de exito en un intento, frente al 17,9 % del baseline. Es relevante ahora porque propone un metodo concreto de RL para entorno y memoria en agentes moviles, un area con pocos checkpoints abiertos y con licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3-VL (Qwen3VLForConditionalGeneration), transformer con encoder visual y decodificador de lenguaje; interfaz ConAct |
| Parametros totales | 8.767.123.696 (aprox. 8,77 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el repo ocupa 17,5 GB en 4 shards Safetensors) |
| Idiomas soportados | no disponible (los idiomas no estan declarados en los metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), 4 shards |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-VL en configuracion `Qwen3VLForConditionalGeneration`, con entrada de imagen y texto, utilizada como politica de agente. La model card indica que el modelo procesa en cada paso: captura de pantalla actual, tarea, historial plegado, memoria de interfaz y pasos recientes; y devuelve o bien una accion GUI (tipo de accion y parametros) o bien una operacion de memoria, ademas de decidir que pasos plegar en un resumen. Esta interfaz es la Context-as-Action (ConAct) definida por MemGUI-Agent.

El punto de partida es MemGUI-8B-SFT, un Qwen3-VL-8B-Instruct afinado sobre el dataset MemGUI-3K. Sobre ese checkpoint se aplica RL con FARPO (Folding-Aware Reward-Decoupled Policy Optimization): se muestrean cinco respuestas por prompt y se estandarizan por separado, dentro de cada grupo, las recompensas de formato, tipo de accion, parametro de accion y plegado; despues se ponderan con pesos 0,1, 0,4, 0,4 y 0,1. El muestreador de entrenamiento conserva todos los plegados de span validos y muestrea plegados de un solo paso con una proporcion span:paso de 9:1. El checkpoint publicado corresponde al paso 100 del optimizador. Los datos de entrenamiento citados son `nanoMuse/MemGUI-3K-Verl` (el dataset aparece tambien como `lgy0404/MemGUI-3K` para la fase SFT); no se da el numero de tokens ni la composicion detallada.

## Capacidades

- Inferencia de tipo image-text-to-text: interpreta capturas de pantalla de Android junto con texto de tarea e historial.
- Politica de agente GUI: emite acciones de interfaz (tipo de accion y parametros) para ejecutar sobre la pantalla.
- Gestion de memoria como accion: puede emitir operaciones de memoria y plegado de historial, ademas de decidir que pasos consolidar en un resumen.
- Razonamiento multi-paso en tareas largas mediante su interfaz ConAct y el plegado selectivo de contexto.
- Soporte de tool calling / function calling: no disponible explicitamente en la documentacion; la accion GUI y las operaciones de memoria actuan como salidas estructuradas.
- Capacidades agenticas: si, el modelo esta disenado para bucles de agente con ejecucion iterativa de acciones y reconstruccion del contexto entre pasos.
- Capacidades multilingues: no disponible; los idiomas no estan declarados.
- Capacidades especiales: modo de pensamiento explicito no documentado; si hay interfaz de memoria y plegado de contexto. No se mencionan audio ni video.

## Casos de uso

- Automatizacion de tareas largas en Android: el modelo planifica y ejecuta secuencias de pasos que exceden la ventana de contexto gestionando activamente que historial se conserva en memoria y que se resume, por lo que resulta adecuado para flujos de decenas de acciones (configuracion, compras, formularios).
- Agentes moviles de pruebas QA: integrado en un runtime como MemGUI-Agent, puede ejecutar casos de prueba sobre builds de Android, tomando capturas en cada paso y emitiendo acciones para verificar regresiones.
- Asistentes de accesibilidad: traducir instrucciones en lenguaje natural a acciones de pantalla y mantener un resumen acumulado de la tarea para usuarios con dificultades motoras.
- Investigacion en agentes GUI y memoria: como checkpoint de referencia con licencia Apache 2.0 para comparar estrategias de RL y plegado de contexto sobre MemGUI-Bench y MobileWorld.
- Orquestacion con memoria externa: al concienciar la emision de operaciones de memoria, puede combinarse con el runtime ConAct para almacenar resumenes de estado y reanudar tareas interrumpidas.
- Entrenamiento y ajuste posterior: los datos y el pipeline (MemGUI-3K-Verl, FARPO) son publicos, por lo que sirve de punto de partida para afinar politicas de agente en dominios concretos (banca, salud, comercio) con recompensas propias.
- Evaluacion de retencion de informacion: sus metricas IRR permiten medir y estudiar la perdida de informacion en tareas intensivas en memoria.

## Benchmarks y rendimiento

| Politica | MemGUI-Bench Pass@1 | MemGUI-Bench Pass@3 | IRR | MobileWorld GUI-only (OOD) |
|---|---:|---:|---:|---:|
| MemGUI-8B-SFT | 23,4 % | 35,9 % | 30,2 % | 17,9 % |
| MemGUI-8B-RL | 30,5 % | 48,4 % | 39,0 % | 19,7 % |

La card precisa que la politica RL resuelve 62 de 128 tareas de MemGUI-Bench en tres intentos y 23 de 117 tareas GUI-only de MobileWorld en un intento. No se publican resultados en benchmarks generales como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar publicado en BF16 (17,5 GB en 4 shards), la inferencia en BF16 requiere aproximadamente 18-20 GB de VRAM, mas memoria para la captura de pantalla y el KV cache. Con cuantizacion a 8 bits o 4 bits se reduciria a rangos aproximados de 9-10 GB y 5-7 GB respectivamente, aunque la cuantizacion no esta documentada por el autor.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para ejecucion en BF16 con batching; para un solo agente, GPU de 24 GB como RTX 4090 funciona en BF16 con carga ajustada (modelo de ~17,5 GB de pesos), o A6000/L4.
- Cabe en GPU de consumo: si, en RTX 3090 o 4090 (24 GB) en BF16 y con holgura; en tarjetas de 16 GB o menos solo con cuantizacion, no publicada por el autor.
- Opciones de despliegue: `transformers` con PyTorch y Accelerate (indicado por el autor, usando una version de Transformers con soporte para Qwen3-VL); vLLM, TGI, llama.cpp u Ollama no estan confirmados en la documentacion disponible, aunque el runtime debe soportar el formato multimodal y el bucle ConAct.
- Latencia y throughput: no disponibles. La ejecucion es de un paso por turno (captura de pantalla y accion), por lo que el rendimiento dependera del hardware y del bucle de agente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MemGUI-Bench Pass@1 / Pass@3 | MobileWorld OOD | Licencia | Notas |
|---|---|---|---|---|---|---|
| MemGUI-8B-RL | 8,77 B | no disponible | 30,5 % / 48,4 % | 19,7 % | Apache 2.0 | Politica RL con memoria y plegado de contexto; paso 100 del optimizador |
| MemGUI-8B-SFT | 8,77 B (base Qwen3-VL-8B) | no disponible | 23,4 % / 35,9 % | 17,9 % | no disponible en esta informacion | Baseline supervisado sobre MemGUI-3K |
| Qwen3-VL-8B-Instruct | 8 B (aprox.) | no disponible | no disponible | no disponible | no disponible en esta informacion | Base generalista multilingue y multimodal, sin entrenamiento especifico para memoria de agente |

## Limitaciones y advertencias

- FARPO puntua fronteras de plegado, no la veracidad de los resumenes: el agente puede emitir resumenes plausibles pero imprecisos y perder el hilo de un procedimiento.
- En las 38 tareas mas dificiles de MemGUI-Bench resuelve 11 en tres intentos frente a 13 del baseline SFT, es decir, peor que el modelo base en los casos mas complejos.
- Las evaluaciones se han realizado en entornos de prueba Android; no hay evidencia publicada de generalizacion a otras plataformas ni a entornos moviles en produccion.
- No hay datos de idiomas: el comportamiento en idiomas distintos del ingles no esta documentado.
- No se han publicado tasas de alucinacion ni evaluacion de sesgos; al ser un modelo de accion visual, errores en la deteccion de UI pueden derivar en acciones incorrectas e irreversibles reparables parcialmente con confirmaciones del runtime.
- Licencia Apache 2.0 permite uso comercial y modificacion, pero el modelo base y los terminos de Qwen3-VL subyacentes deberian verificarse por separado antes de produccion.
- Es un checkpoint de paso 100, no el maximo de entrenamiento; el rendimiento podria variar si se reproduce el entrenamiento con otro paso o semilla.
- Requiere un runtime de agente compatible con ConAct y plantillas de prompt especificas; sin ellas, las salidas de memoria y plegado no son validas.

## Enlaces

- Hugging Face: https://huggingface.co/nanoMuse/MemGUI-8B-RL
- Modelo base SFT: https://huggingface.co/lgy0404/MemGUI-8B-SFT
- Paper: https://nano-muse.github.io/MemGUI-RL/paper.pdf
- Proyecto: https://nano-muse.github.io/MemGUI-RL/
- Codigo: https://github.com/nano-muse/MemGUI-RL
- Plantillas y ejemplos de prompt: https://github.com/nano-muse/MemGUI-RL/tree/main/examples/format_prompt
- Dataset de entrenamiento: https://huggingface.co/datasets/nanoMuse/MemGUI-3K-Verl
- Logs de evaluacion: https://huggingface.co/datasets/nanoMuse/MemGUI-RL-Eval
- Baseline MemGUI-Agent (ConAct): https://github.com/kwai/MemGUI-Agent
- Dataset base SFT: https://huggingface.co/datasets/lgy0404/MemGUI-3K
