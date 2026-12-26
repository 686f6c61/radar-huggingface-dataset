# litert-community/Jan-nano

## Resumen

Jan-nano es un modelo de lenguaje de 4.000 millones de parametros desarrollado por Menlo, afinado a partir de Qwen3-4B (arquitectura `Qwen3ForCausalLM`) mediante un recetario de RLVR (reinforcement learning with verifiable rewards) en varias etapas. Su proposito principal es actuar como agente de investigacion profunda (deep-research) optimizado para el uso de herramientas a traves del Model Context Protocol (MCP), emitiendo cadenas de razonamiento antes de la respuesta final.

La version recogida en esta ficha, publicada por `litert-community`, es una conversion del modelo original al formato LiteRT-LM (`.litertlm`) cuantizado a int4 en bloques, disenado para inferencia en dispositivo (on-device) y en el borde (edge) con el runtime LiteRT-LM de Google, sucesor de TensorFlow Lite. El archivo principal `model.litertlm` ocupa 2,48 GB y esta pensado para GPU de Mac o telefono, o para CPU.

La relevancia de esta ficha radica en que demuestra que un modelo de razonamiento de 4B con soporte de tool calling puede ejecutarse en hardware movil y de placa unica: en pruebas publicadas por el repositorio, alcanza 69 tok/s de decodificacion en un Mac Studio M4 Max y 9,3 tok/s en la GPU de un Galaxy S26, con delegacion completa de operadores (1.674 ops). El repositorio tiene 1.294 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3ForCausalLM), con modo de razonamiento mediante etiquetas think |
| Parametros totales | 4B (según indica la model card: "Jan-nano es un 4B deep-research agent fine-tuned from Qwen3-4B") |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; la model card advierte de posibles fallos de copy/repeticion con prompts de mas de ~2.048 tokens en GPU con la configuracion por defecto |
| Tipos de cuantizacion | int4 por bloques (blockwise int4) en formato LiteRT-LM; variantes `model.litertlm` y `model_block32.litertlm` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM, runtime de Google); no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

Jan-nano parte de Qwen3-4B con arquitectura transformer causal (`Qwen3ForCausalLM`). El entrenamiento original, segun la model card, emplea un recetario multi-etapa de RLVR (reinforcement learning con recompensas verificables) orientado a un comportamiento de agente de investigacion profunda y al uso de herramientas via Model Context Protocol. El modelo es de tipo "reasoning": genera una cadena de razonamiento delimitada por etiquetas think antes de emitir la respuesta final. No se aportan datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas adicionales de alineamiento como DPO o RLHF clasico.

La innovacion tecnica de esta version concreta no reside en el entrenamiento sino en el despliegue. La conversion a LiteRT-LM se realiza con `litert_torch.convert` (antiguo `ai-edge-torch`), un conversor de PyTorch. La model card indica que una conversion sin modificar de un modelo PyTorch con esta herramienta coincidio con el original con un error de 4e-7 en un Galaxy S26 (LiteRT 2.2.0, Android 16, 2026-09-05). Los archivos `model.litertlm` y `model_block32.litertlm` fueron reemplazados el 2026-11-16 por versiones cuyo grafo de prefill/decode se reescribio para GPU sin modificar ningun peso. El conversor y el runtime de Qwen3 se reutilizan directamente porque Jan-nano comparte arquitectura con Qwen3.

## Capacidades

- Generacion de texto con modo de razonamiento: emite cadena de pensamiento (etiquetas think) antes de la respuesta; en el CLI de litert-lm el pensamiento se imprime entre `[thought]` y `[/thought]`.
- Uso de herramientas via Model Context Protocol (MCP) y function calling, segun la model card.
- Comportamiento de agente de investigacion profunda (deep-research) con planificacion en multiples pasos; el ejemplo de la model card muestra el modelo produciendo un plan numerado para localizar donde se configuran los reintentos HTTP en un repositorio Python.
- Razonamiento multi-paso y descomposicion de tareas, orientado a workflows de agente.
- Inferencia on-device en formato LiteRT-LM para GPU de Mac, GPU y CPU de movil, y CPU de placa unica.
- Demo web con WebGPU (carga `model.litertlm` desde la rama `web` del repositorio, descarga de 2,47 GB).
- Capacidades multilingues: no disponible.

## Casos de uso

- **Agente de investigacion de codigo en local:** para tareas como localizar donde se configura algo en un repositorio, el modelo planifica en pasos numerados y puede encadenar llamadas a herramientas MCP, ejecutandose integramente en el portatil sin dependencia de la nube (69 tok/s de decodificacion en Mac Studio M4 Max).
- **Asistente de desarrollo en movil:** en un Galaxy S26 con GPU y delegacion completa de operadores (1.674 ops), el modelo genera 9,3 tok/s de decodificacion, suficiente para tareas interactivas de planificacion o respuesta a consultas sobre codigo sin conexion.
- **Automatizacion de flujos MCP en el borde:** el modelo esta especificamente afinado con RLVR para tool calling via MCP, por lo que encaja en pipelines de agentes que invocan herramientas y APIs con esquemas MCP, con la latencia controlada por prefill de 102-171 tok/s segun dispositivo.
- **Procesamiento en placa unica (Raspberry Pi 5):** en CPU con 4 hilos rinde 1,5 tok/s de decodificacion y TTFT de 25,51 s; es adecuado para ejecuciones por lotes o asincronas de bajo coste (resumenes, clasificacion o generacion de planes) donde la latencia no sea critica.
- **Demo interactivo en navegador con WebGPU:** la estandarizacion en `.litertlm` permite cargar el modelo directamente en una pagina web mediante WebGPU, util para prototipos y evaluacion rapida sin instalar dependencias (con una compilacion inicial lenta: ~13 minutos en un M4 Max).
- **Aplicaciones de escritorio con privacidad de datos:** al ser Apache 2.0 y ejecutarse en local, puede integrarse en herramientas de desarrollador que procesan codigo o documentacion sensible sin enviarla a servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se han medido cifras de inferencia en dispositivo:

| Plataforma | Runtime | Dispositivo | Decode (tok/s) | Prefill (tok/s) | TTFT |
|---|---|---|---|---|---|
| Mac Studio M4 Max | LiteRT-LM 0.14.0, GPU | `model.litertlm` (version 2026-07-23) | 69,0 | 970 | 278 ms |
| Raspberry Pi 5 | LiteRT-LM 0.16.1, CPU 4 hilos | `model.litertlm` | 1,5 | 11 | 25,51 s |
| Galaxy S26 | LiteRT-LM 0.16.0, GPU | `model_block32.litertlm` | 9,3 | 102 | 2,08 s |
| Galaxy S26 | LiteRT-LM 0.16.0, CPU | `model_block32.litertlm` | 5,9 | 29 | 7,14 s |
| Raspberry Pi 5 | LiteRT-LM 0.16.1, CPU 4 hilos | `model_block32.litertlm` | 1,4 | 10 | 28,00 s |
| Galaxy S26 | LiteRT-LM 0.19.0, GPU | `model.litertlm` | 20,4 | 171 (1.024 tokens) | no disponible |

## Requisitos de hardware

- VRAM/tamano en disco: el archivo principal `model.litertlm` ocupa 2,48 GB (2,3 GiB segun el CLI); el repositorio completo ocupa 20,6 GB.
- GPU recomendadas: segun las mediciones publicadas, funciona en GPU de Mac (Apple Silicon), GPU de movil (Galaxy S26) y CPU de placa unica (Raspberry Pi 5). No se aportan datos sobre A100, H100 ni RTX 4090.
- Cabe en hardware de consumo: si, en telefonos de gama alta con GPU, Mac con Apple Silicon y Raspberry Pi 5 (este ultimo solo en CPU y a baja velocidad).
- Opciones de despliegue: runtime LiteRT-LM (`pip install litert-lm`), CLI `litert-lm run --from-huggingface-repo litert-community/Jan-nano model.litertlm`, y demo web con WebGPU. La version 0.21.0 de LiteRT-LM exige Python 3.11 o superior; el backend GPU en PyPI para Mac ejecuta sobre WebGPU.
- Latencia y throughput: ver tabla de benchmarks. En el Galaxy S26 GPU con LiteRT-LM 0.19.0, decode 20,4 tok/s y prefill de 1.024 tokens a 171 tok/s (mediana de las iteraciones 2-3 sobre dos ejecuciones). La compilacion inicial del modelo en la demo web tardo 13 minutos en un M4 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/Disponibilidad | Notas |
|---|---|---|---|---|---|
| **Jan-nano (LiteRT-LM)** | 4B | No disponible en la informacion proporcionada | Apache 2.0 | `.litertlm`, on-device | Conversion de Menlo/Jan-nano, optimizada para LiteRT-LM y edge |
| Menlo/Jan-nano | 4B | No disponible en la informacion proporcionada | Apache 2.0 | Original en Hugging Face | Modelo base sin converir; mismo entrenamiento de deep-research |
| Qwen3-4B | 4B | No disponible en la informacion proporcionada | Apache 2.0 | Safetensors y formatos de ecosistema | Modelo base del que deriva Jan-nano; sin el afinado especifico de RLVR/MCP |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de fallo silencioso en GPU: la model card advierte de que, con la configuracion por defecto en GPU, `model.litertlm` y `model_block32.litertlm` pueden copiar mal numeros largos o entrar en repeticiones sin error cuando el prompt supera ~2.048 tokens (contando el texto de sistema y los turnos previos). Recomienda usar CPU si los prompts pueden alcanzar esa longitud.
- Es un modelo de razonamiento: con litert-lm 0.19.2, `--thinking false` no desactiva el pensamiento, por lo que hay que asignar un limite alto de tokens.
- El CLI de litert-lm (0.14.0 a 0.19.2) reutiliza un `model.litertlm` ya descargado sin comprobarlo contra el repositorio; copias antiguas o descargas incompletas siguen en uso. La model card indica que hay que borrar el archivo y volver a ejecutar.
- Compatibilidad de runtime: en Android la ruta GPU requiere LiteRT-LM 0.19.0 o superior; LiteRT-LM 0.21.0 requiere Python 3.11 o superior.
- Los archivos publicados el 2026-11-16 no se probaron en iPhone (version anteriores si); no se garantiza compatibilidad iOS.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de idioma: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permisiva, sin restricciones de uso comercial conocidas; la model card no anade restricciones adicionales.
- Transferencia de estados de conversacion y soporte de vision o audio: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/Jan-nano
- Modelo base: https://huggingface.co/Menlo/Jan-nano
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web LiteRT-LM (WebGPU): https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Jan-nano
- Pagina edge-compat de jan-nano: https://github.com/john-rocky/edge-compat/blob/main/cards/jan-nano/CARD.md
- Pagina edge-compat de jan-nano-model-block32: https://github.com/john-rocky/edge-compat/blob/main/cards/jan-nano-model-block32/CARD.md
- Medicion de conversion LiteRT (resultados Android): https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
