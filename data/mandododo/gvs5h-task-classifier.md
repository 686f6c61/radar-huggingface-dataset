# mandododo/gvs5h-task-classifier

## Resumen

`gvs5h-task-classifier` es un clasificador de tareas de prompts basado en un encoder pequeno de 68 millones de parametros, derivado de `jhu-clsp/ettin-encoder-68m`. Lo publica el usuario `mandododo` y su proposito es leer un prompt de entrada y predecir que tipo de trabajo solicita (trivial, edicion pequena, tarea de codigo, necesidad de modelo potente, etc.) para que un router pueda decidir que modelo, herramientas o configuracion de resolucion usar sin invocar antes a un LLM grande.

El modelo se distribuye en formato ONNX y esta pensado para ejecutarse en CPU junto al modelo principal, con una huella muy reducida (276 MB en la version completa, 72 MB en INT8). Se creo para el gateway del proyecto `ha-jev-voice-pipeline`, aunque puede usarse de forma independiente. Su relevancia actual radica en que permite enrutar peticiones de forma barata y rapida (milisegundos por prompt corto) en pipelines de agentes, voice assistants y gateways multi-modelo.

La arquitectura es un encoder transformer de 68M de parametros, con licencia Apache-2.0, entrenado sobre 10.717 prompts y con soporte exclusivo para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (derivado de Ettin 68M) |
| Parametros totales | 68M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en tokens; el modelo solo ve los primeros 2.000 y los ultimos 1.000 caracteres del prompt |
| Tipos de cuantizacion | FP32/ONNX completo (276 MB) e INT8 (72 MB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, `model.json`) |
| Libreria | onnx |
| Pipeline | text-classification |
| Tamano del repo | 0,3 GB |
| Modelo base | `jhu-clsp/ettin-encoder-68m` (MIT) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 68M de parametros fine-tuneado a partir de Ettin 68M. La salida no es una unica etiqueta, sino un vector de logits correspondiente a multiples preguntas de clasificacion definidas en `model.json` (por ejemplo `is_trivial`, `tool_mode`, `direct_solve`, `hard_coding`, `needs_apex`, `needs_manager`, `ui_visual`, `work_type`, `tooling_domain`, `board_mode`). Cada pregunta se responde de forma independiente en la misma pasada, y el codigo del repositorio aplica temperaturas y umbrales de corte.

El entrenamiento se realizo sobre 10.717 prompts (906 de validacion). Las etiquetas provienen de Qwen4 35B-A3B y Muse Glimmer 1.5 (ambos Apache-2.0), de reglas y de algunos datasets. 2.356 prompts son plantillas generadas con Claude y 716 fueron escritos por Qwen4 35B-A3B. El resto proviene de datasets publicos con licencias ODC-BY, CC-BY-4.0, MIT y Apache-2.0 (WildChat, Arena, SWE-bench, GSM8K, OASST2, entre otros). Los prompts se filtraron para eliminar datos de contacto y claves, y algunos se acortaron o se combinaron con una instruccion. No se usaron chats privados. Claude genero la guia de etiquetado y algunas etiquetas de entrenamiento y de test.

## Capacidades

- Clasificacion de prompts en multiples preguntas simultaneas: trivialidad, modo de herramienta, resolucion directa, dificultad de codigo, necesidad de modelo potente, necesidad de manager, dominio de herramientas y modo de tablero.
- Enrutamiento de peticiones en gateways multi-modelo: decide si la peticion la puede resolver un modelo pequeno, si requiere una edicion estandar o si necesita un solver de codigo.
- Ejecucion en CPU junto al LLM principal, sin necesidad de GPU.
- Salida en formato ONNX compatible con `onnxruntime`.
- Soporte de prompts largos mediante truncado: solo considera los primeros 2.000 y los ultimos 1.000 caracteres.
- No dispone de tool calling, generacion de texto, vision, audio ni modo de razonamiento extendido: es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento de peticiones en un gateway LLM: el clasificador decide, en milisegundos, si un prompt debe ir a un modelo pequeno (por `is_trivial`) o a un modelo fuerte (por `needs_apex`), reduciendo el coste por peticion.
- Asistentes de voz y pipelines de voz a texto: integrado en `ha-jev-voice-pipeline`, permite clasificar la intencion del usuario antes de invocar el LLM principal, con latencia de ~16 ms en CPU.
- Seleccion de modo de herramienta en agentes: la pregunta `tool_mode` (`none`, `standard`, `python`) permite elegir entre responder directamente, hacer una edicion pequena o lanzar un solver de codigo.
- Orquestacion de agentes de codigo: `direct_solve` indica si una tarea de codigo puede iniciarse de inmediato en un solver, lo que permite encolar o descartar peticiones antes de gastar tokens.
- Filtrado previo en pipelines de datos: clasificar grandes volumenes de prompts de datasets publicos (WildChat, Arena, SWE-bench) para enrutar o etiquetar segun tipo de trabajo.
- Control de costes en entornos de produccion: al ejecutarse en CPU y ocupar 72 MB en INT8, puede desplegarse en el mismo nodo que el LLM sin consumir VRAM.
- Analisis de trafico de un asistente: las preguntas auxiliares (`work_type`, `tooling_domain`, `ui_visual`) permiten agregar estadisticas sobre los tipos de peticion recibidos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre prompts reales no usados en entrenamiento, comparando las respuestas del modelo INT8 con las etiquetas de Claude (que no vio las respuestas del clasificador):

| Pregunta | Aciertos | Linea base (respuesta mas comun) |
|---|---|---|
| `is_trivial` (es suficientemente pequeno para cualquier modelo) | 273 de 317 (86 %) | 256 (81 %) |
| `tool_mode` (`none`, `standard`, `python`) | 247 de 311 (79 %) | 159 (51 %) |
| `direct_solve` (tarea de codigo resoluble de inmediato) | 262 de 306 (86 %) | 153 (50 %) |

Preguntas desactivadas en `model.json` por su peor rendimiento: `hard_coding` (7 de 10 prompts dificiles), `needs_apex` (6 de 10), `needs_manager` (9 de 32). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

Latencia medida en CPU de Steam Deck con un modelo INT8 del mismo tamano: ~16 ms para prompt corto y ~0,9 s para 1.024 tokens.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo esta disenado para ejecutarse en CPU.
- Memoria en disco: 276 MB (version completa) o 72 MB (INT8).
- GPU recomendadas: no aplica; el despliegue es en CPU.
- Cabe en cualquier CPU moderna; el autor reporta latencias de ~16 ms (prompt corto) a ~0,9 s (1.024 tokens) en un Steam Deck.
- Opciones de despliegue: `onnxruntime` en Python (clase `Encoder` y `TaskClassifier` del repositorio `ha-jev-voice-pipeline`), o integracion directa con el gateway del mismo proyecto.
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mandododo/gvs5h-task-classifier` | 68M | primeros 2.000 + ultimos 1.000 caracteres | Clasificacion multi-pregunta de prompts | Apache-2.0 | ONNX, HF y GitHub |
| `jhu-clsp/ettin-encoder-68m` | 68M | no disponible | Encoder base (embedding/clasificacion general) | MIT | HF |
| Clasificadores de intencion tipo NLU (p. ej. Home Assistant intents) | variable | variable | Clasificacion de intenciones | variable | HF/GitHub |

No se dispone de datos de rendimiento comparativos con modelos similares en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ve los primeros 2.000 y los ultimos 1.000 caracteres del prompt, y no tiene en cuenta el historial de chat previo; un prompt como "ok, hazlo" se clasifica como trivial aunque forme parte de una tarea dificil.
- La mayoria de los prompts de entrenamiento son en ingles y sobre codigo; el rendimiento en otros idiomas o dominios no esta garantizado.
- Las etiquetas de referencia provienen de modelos (Claude, Qwen4, Muse Glimmer 1.5) y reglas, no de anotacion humana; los numeros miden acuerdo con esas etiquetas, no verdad objetiva.
- Las preguntas `hard_coding`, `needs_apex`, `needs_manager`, `ui_visual`, `work_type`, `tooling_domain` y `board_mode` estan desactivadas por defecto porque su precision es baja en casos dificiles o raros.
- El autor advierte explicitamente de que no debe usarse para nada que afecte a personas; solo ordena prompts.
- La version INT8 difiere de la completa en aproximadamente el 2 % de las respuestas.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Ettin 68M es MIT y el entrenamiento usa datasets con licencias variadas (ODC-BY, CC-BY-4.0, MIT, Apache-2.0) cuyas condiciones pueden afectar a usos derivados.
- Riesgo de alucinacion: no aplica como generador de texto, pero si como clasificador puede asignar etiquetas erroneas en prompts ambiguos o fuera de distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mandododo/gvs5h-task-classifier
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Repositorio del gateway: https://github.com/armandodollia/ha-jev-voice-pipeline
- Clasificador en el repositorio: https://github.com/armandodollia/ha-jev-voice-pipeline/tree/main/scripts/small_models
- Datasets citados en la model card: WildChat-1M (https://huggingface.co/datasets/allenai/WildChat-1M), WildChat-4.8M (https://huggingface.co/datasets/allenai/WildChat-4.8M), SWE-chat (https://huggingface.co/datasets/SALT-NLP/SWE-chat), ACT-2.5B (https://huggingface.co/datasets/submit2331/ACT-2.5B), Arena human preference 140k (https://huggingface.co/datasets/lmarena-ai/arena-human-preference-140k), Arena Expert 5k (https://huggingface.co/datasets/lmarena-ai/arena-expert-5k), Search Arena 24k (https://huggingface.co/datasets/lmarena-ai/search-arena-24k), RepoChat Arena 4k (https://huggingface.co/datasets/lmarena-ai/repochat-arena-preference-4k), WildBench (https://huggingface.co/datasets/allenai/WildBench), CodeContests (https://huggingface.co/datasets/deepmind/code_contests), SWE-rebench (https://huggingface.co/datasets/nebius/SWE-rebench), agent-traces (https://huggingface.co/datasets/trace-commons/agent-traces), pi-sessions (https://huggingface.co/datasets/julien-c/pi-sessions), NLU Evaluation Data (https://github.com/xliuhw/NLU-Evaluation-Data), Home Assistant intents (https://github.com/OHF-Voice/intents), CommitPackFT (https://huggingface.co/datasets/bigcode/commitpackft), SWE-Gym (https://huggingface.co/datasets/SWE-Gym/SWE-Gym), SWE-bench Multilingual (https://huggingface.co/datasets/SWE-bench/SWE-bench_Multilingual), NL2SH-ALFA (https://huggingface.co/datasets/westenfelder/NL2SH-ALFA), CanItEdit (https://huggingface.co/datasets/nuprl/CanItEdit), Spider 2.0-Lite (https://huggingface.co/datasets/xlangai/spider2-lite), GSM8K (https://huggingface.co/datasets/openai/gsm8k), Aya (https://huggingface.co/datasets/CohereLabs/aya_dataset), OASST2 (https://huggingface.co/datasets/OpenAssistant/oasst2), BigCodeBench (https://huggingface.co/datasets/bigcode/bigcodebench), Google CTF (https://github.com/google/google-ctf), DeepResearch Bench (https://github.com/Ayanami0730/deep_research_bench)
