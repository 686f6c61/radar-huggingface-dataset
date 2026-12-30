# ggufvault/UI-Venus-2-9B-i1-GGUF

## Resumen

UI-Venus-2-9B-i1-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal UI-Venus-2-9B, desarrollado por inclusionAI y orientado a la interaccion con interfaces graficas (GUI) mediante agentes que combinan comprension de imagen y texto. Esta version concreta la publica ggufvault, que aplica cuantizacion no lineal de tipo IQ (perfil `IQ4_XS`) con proteccion de tensores de salida y de embeddings en `Q8_0`, generada con llama.cpp e iMatrix sobre un corpus de calibracion hibrido de chat, tool calling, codigo y razonamiento.

El modelo tiene 8.953.803.264 parametros (unos 9B) y hereda la arquitectura `Qwen3_5ForConditionalGeneration`, por lo que su linaje tecnico se remonta a Qwen3.5-9B. Su proposito es actuar como agente GUI capaz de interpretar capturas de pantalla y decidir acciones sobre movil, navegador y escritorio, lo que lo hace relevante para automatizacion de flujos de trabajo en entornos donde no existe API.

La aportacion practica de esta ficha es el empaquetado GGUF: reduce el peso del repositorio a 6,1 GB y permite ejecutar el modelo en local con Ollama, llama.cpp, LM Studio, Jan u Open WebUI, manteniendo la plantilla de chat ChatML con soporte de tool calling y etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer multimodal, linaje Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `IQ4_XS` (iMatrix, perfil `kaggle_27b_q8`, con `Q8_0` en tensores de salida y embeddings); variantes estaticas `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` en el repositorio `ggufvault/UI-Venus-2-9B-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (con `tokenizer.chat_template` Jinja2 embebida) |

## Arquitectura y entrenamiento

La arquitectura es `Qwen3_5ForConditionalGeneration`, un transformer multimodal de la familia Qwen3.5 que admite entradas de texto, imagen y video: la plantilla Jinja2 incluida en el GGUF define tokens especiales `<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`, `<|video_pad|>` y contadores de imagenes y videos, e impide incluir imagenes o videos en mensajes de sistema. El modelo base, UI-Venus-2-9B, se presenta como un agente GUI entrenado sobre un pipeline de generacion de tareas y recoleccion de trayectorias en entornos movil, navegador y escritorio, segun las figuras de la model card original. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La innovacion de este repositorio es la cuantizacion: ggufvault aplica cuantizacion no lineal `IQ4_XS` optimizada con iMatrix y un perfil de proteccion de tensores (`kaggle_27b_q8`). El corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool calling, codigo y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La plantilla de chat ChatML procede del modelo base, mide 7.740 caracteres y es compatible con `--jinja`; los tokens de parada son `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Comprension de entradas de imagen y video junto con texto, con marcadores de vision integrados en la plantilla de chat.
- Generacion de texto conversacional multi-turno con formato ChatML.
- Tool calling y function calling mediante bloques `<tool_call>` con nombre y argumentos en JSON, definidos en una seccion `# Tools`.
- Comportamiento de agente GUI: interpretacion de capturas de interfaz y planificacion de acciones en movil, navegador y escritorio.
- Modo de razonamiento con etiquetas think, heredado de la plantilla Qwen "Thinking-Ready".
- Capacidad de codigo y matematicas, respaldada por el corpus de calibracion (GSM8K y Python Code Instructions).
- Despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con `endpoints_compatible` en los metadatos del Hub.

## Casos de uso

- Automatizacion de pruebas de interfaz en movil: el modelo analiza capturas de pantalla y emite acciones sobre la app; al ejecutarse en local con llama.cpp, permite repetir las pruebas sin enviar imagenes de la interfaz a servicios externos.
- Agente de navegacion web para tareas repetitivas: combinado con un cliente de tool calling, decide clics y relleno de formularios a partir de la captura del navegador, lo que resulta adecuado por su entrenamiento especifico en trayectorias de entorno navegador.
- Asistencia a usuarios de escritorio: un agente que observa la pantalla y propone los siguientes pasos en una aplicacion de escritorio, aprovechando la capacidad de vision y la conversacion multi-turno.
- Orquestacion de agentes en pipelines con tools: las llamadas JSON en `<tool_call>` permiten integrar el modelo en un orquestador que exponga APIs de automatizacion, usando la version cuantizada para reducir el coste de servir el agente.
- Soporte en entornos sin conectividad o con requisitos de privacidad: al ocupar el repositorio 6,1 GB, el modelo cabe en un portatil y puede atendere conversaciones e interpretar imagenes sin salida a red externa.
- Prototipado de investigacion sobre agentes GUI: el GGUF con la plantilla Jinja2 embebida permite reproducir el formateo exacto (marcadores de vision, contadores de imagen y video, seccion de herramientas) en experimentos reproducibles sin reconstruir la tokenizacion.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card original de inclusionAI/UI-Venus-2-9B incluye dos imagenes de referencia (una vision general de rendimiento en benchmarks de agentes GUI y otra del pipeline de generacion de tareas y recoleccion de trayectorias), pero sin cifras en texto.

## Requisitos de hardware

- VRAM estimada: con pesos `IQ4_XS` y un repositorio de 6,1 GB, el modelo cabe aproximadamente en 6 a 7 GB de VRAM para los pesos, mas la memoria del contexto y la cache de vision; el valor exacto de la ventana de contexto no esta disponible.
- GPU de datacenter recomendadas: A100 (40/80 GB), H100 o L40S, con holgura amplia para batching y contextos largos.
- GPU de consumo: cabe en una RTX 4090 (24 GB), en una RTX 4080 o 4070 Ti (12-16 GB) y en tarjetas de 8 GB con cuantizacion `IQ4_XS` y contexto reducido; las variantes `Q8_0` y `Q6_K` requieren mas memoria.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun los tags del repositorio; tambien es compatible con la libreria transformers en su forma no cuantizada del modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Contexto de vision | Licencia | Formato disponible |
|---|---|---|---|---|---|
| ggufvault/UI-Venus-2-9B-i1-GGUF (este) | 8,95B | no disponible | imagen y video | other | GGUF `IQ4_XS` |
| inclusionAI/UI-Venus-2-9B | 8,95B | no disponible | imagen y video | other | pesos originales en transformers |
| ggufvault/UI-Venus-2-9B-GGUF | 8,95B | no disponible | imagen y video | other | GGUF `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` |
| Qwen/Qwen3.5-9B | aproximadamente 9B | no disponible | no disponible | no disponible | no disponible |

La alternativa mas directa es el modelo base sin cuantizar, que mantiene mayor fidelidad numerica pero exige mas memoria y no se ejecuta en llama.cpp sin conversion. Frente a la variante estatica del mismo autor, `IQ4_XS` con iMatrix produce un archivo mas pequeno (repositorio de 6,1 GB) a cambio de una posible perdida muy pequena de calidad en tareas sensibles. Qwen3.5-9B comparte linaje pero no esta especializado en agentes GUI. No se dispone de datos de rendimiento para comparar numericamente.

## Limitaciones y advertencias

- La licencia es `other`: no se detallan en la informacion disponible las condiciones para uso comercial, por lo que debe revisarse la licencia del modelo base antes de desplegarlo en produccion.
- No hay informacion sobre sesgos conocidos, idiomas soportados ni cobertura linguistica; la model card no los declara.
- No se especifica la longitud de contexto, lo que impide garantizar trayectorias GUI largas o conversaciones extensas; debe validarse empiricamente.
- La cuantizacion `IQ4_XS` introduce perdida de precision respecto a los pesos originales, especialmente en tareas de percepcion visual y tool calling con JSON estricto; conviene comparar con las variantes `Q5_K_M` o `Q6_K`.
- El riesgo de alucinacion en capturas ambiguas de interfaz y en la generacion de acciones no es cuantificable con los datos disponibles.
- La plantilla de chat rechaza imagenes y videos en mensajes de sistema; los clientes que no respeten el formato ChatML o los marcadores de vision pueden producir resultados degradados.
- El repositorio tiene 512 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es limitada.
- El campo "Parameters" del badge de la model card indica `1M`, en contradiccion con los metadatos del Hub (8.953.803.264); debe tomarse como referencia el dato del Hub.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/UI-Venus-2-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio de cuantizaciones estaticas: https://huggingface.co/ggufvault/UI-Venus-2-9B-GGUF
- Modelo base: https://huggingface.co/inclusionAI/UI-Venus-2-9B
- Linaje declarado: https://huggingface.co/Qwen/Qwen3.5-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de rendimiento del modelo base: https://huggingface.co/inclusionAI/UI-Venus-2-9B/resolve/main/assets/performance_overview.png
- Imagen de vision general del sistema: https://huggingface.co/inclusionAI/UI-Venus-2-9B/resolve/main/assets/system_overview.png
