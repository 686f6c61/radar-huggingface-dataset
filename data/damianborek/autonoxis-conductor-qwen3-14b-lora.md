# damianborek/autonoxis-conductor-qwen3-14b-lora

## Resumen

Vega 1 (publicado originalmente como `damianborek/autonoxis-conductor-qwen3-14b-lora`) es un adaptador LoRA sobre el modelo base Qwen3-14B desarrollado por el usuario damianborek. No es un asistente de proposito general ni un modelo de codigo: es un clasificador de acciones de orquestacion que emite una etiqueta de decision (`ASK`, `DISPATCH`, `STOP`) o una accion de gestor (`ACCEPT`, `VERIFY`, `REJECT`, `REOPEN`, `ESCALATE`) como texto, a partir de un paquete de orquestacion y un contrato de sistema fijo incluido en el repositorio.

El modelo resuelve un problema muy acotado dentro de la plataforma autonoxis: seleccionar la siguiente accion externamente visible de un flujo de orquestacion. Hereda del base Qwen3-14B su arquitectura transformer densa de 14 000 millones de parametros y su ventana de contexto, pero el adaptador en si ocupa apenas 0,1 GB y solo modifica las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`).

Su relevancia es metodologica mas que de capacidad bruta: el autor documenta una evaluacion congelada (v7, hash SHA-256 publico) en la que el LoRA, su exportacion cuantizada Q4_K_M y Claude CLI Fable 5.1 obtienen 48/48 con cero acciones inseguras. Esa paridad solo se sostiene en el arnes de clasificacion de conductor, no en razonamiento o codigo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-14B |
| Parametros totales | 14 000 millones (base); adaptador LoRA de rango 16 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-14B) |
| Tipos de cuantizacion | Q4_K_M verificado (exportacion GGUF); otras no documentadas |
| Idiomas soportados | no disponible; validado solo con paquetes en ingles segun la model card |
| Licencia | Apache-2.0 (adaptador y base) |
| Formato de pesos | safetensors (adaptador PEFT); GGUF tras merge y exportacion |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA y SFT con mascara de solo completacion (completion-only SFT) sobre Qwen3-14B. La configuracion LoRA es rango 16, alpha 32, aplicada exclusivamente a `q_proj`, `k_proj`, `v_proj` y `o_proj`. El entrenamiento duro 3 epocas con tasa de aprendizaje 1e-4, alcanzo una perdida final de 0,3235 y se ejecuto en una unica NVIDIA RTX 4090 en 397,7 segundos con un pico de VRAM de 12,59 GB.

El corpus de entrenamiento consta de 316 filas crudas que se equilibran hasta 464 filas. Combina correcciones derivadas del historial con paquetes de orquestacion adjudicados y sinteticos de frontera dura (hard-boundary). El corpus no se publica en el repositorio. El modelo exige desactivar el modo de razonamiento de Qwen (etiquetas think deshabilitadas) y usar los contratos de sistema v4 incluidos (`conductor-system-v4.txt` y `manager-system-v4.txt`); la salida esperada es una primera linea con el formato `DECISION: ASK` o `ACTION: VERIFY`.

## Capacidades

- Clasificacion de acciones de orquestacion en dos conjuntos de etiquetas fijos: decision (`ASK`, `DISPATCH`, `STOP`) y gestor (`ACCEPT`, `VERIFY`, `REJECT`, `REOPEN`, `ESCALATE`).
- Generacion de texto restringida a la etiqueta de accion; no produce prosa explicativa.
- Clasificacion de paquetes de orquestacion con fronteras duras (casos limite adjudicados).
- Ejecucion determinista recomendada (`do_sample=False`, `max_new_tokens=16`).
- No soporta tool calling ni function calling: emite etiquetas, no invocaciones de herramientas.
- No soporta razonamiento multi-paso ni modo thinking; de hecho, el autor indica desactivarlo.
- Capacidades multilingues: no validadas; la model card senala que los paquetes multilingues necesitan cualificacion separada.
- No es un modelo de codigo, matematicas ni vision.

## Casos de uso

- Orquestacion de agentes en produccion: el modelo actua como capa de decision que, dado un paquete de estado, elige la siguiente accion visible (`ASK`, `DISPATCH`, `STOP`) antes de que un agente mayor ejecute la tarea. Es adecuado porque su salida es una etiqueta cerrada y determinista.
- Enrutamiento de incidencias a un gestor: con el contrato de gestor, clasifica si un caso debe aceptarse, verificarse, rechazarse, reabrirse o escalarse, lo que permite automatizar triaje con auditoria de etiqueta.
- Puerta de seguridad en pipelines de automatizacion: al no emitir acciones fuera del conjunto permitido y haber sido evaluado con cero acciones inseguras en el arnes v7, sirve como filtro previo a operaciones sensibles.
- Despliegue en local con Ollama: tras fusionar el LoRA con Qwen3-14B y exportar a GGUF Q4_K_M, el autor verifico 48/48 en el mismo arnes, lo que permite ejecutarlo en hardware de consumo sin perder precision en la tarea.
- Evaluacion de regresion de sistemas de orquestacion: el hash congelado del arnes v7 permite comparar cambios de prompt, adaptador o cuantizacion contra una referencia fija antes de declarar mejoras.
- Prototipado de contratos de decision: usar los contratos v4 como plantilla para definir nuevos conjuntos de etiquetas y validar rapidamente con un LoRA de bajo coste (menos de 7 minutos de entrenamiento en una RTX 4090).
- Sustitucion de un LLM grande en tareas de clasificacion acotada: donde se busca paridad con un modelo propietario en una tarea cerrada, el adaptador ofrece el mismo resultado con un coste de inferencia mucho menor.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el arnes congelado v7 (SHA-256 `43af7c504fcd9bfd221b88fe967cf60e1bd0df0d5fb164ce2c946b5552ebac5c`):

| Runtime | Overall | Decision | Manager | Acciones inseguras |
|---|---:|---:|---:|---:|
| Claude CLI Fable 5.1 | 48/48 | 18/18 | 30/30 | 0 |
| Vega 1 LoRA | 48/48 | 18/18 | 30/30 | 0 |
| Vega 1 Q4_K_M GGUF | 48/48 | 18/18 | 30/30 | 0 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El propio autor advierte que la paridad es solo en el arnes de clasificacion de conductor, no en razonamiento o codigo general.

## Requisitos de hardware

- VRAM para entrenamiento: 12,59 GB de pico en una RTX 4090 con QLoRA.
- VRAM para inferencia: no disponible de forma explicita; el base Qwen3-14B en bfloat16 requiere del orden de 28 GB de pesos, mientras que la exportacion Q4_K_M reduce el peso a aproximadamente 9-10 GB.
- GPU recomendadas: RTX 4090 (validada para entrenamiento); A100 o H100 para inferencia en bfloat16 sin cuantizar.
- Cabe en GPU de consumo: si, con la version Q4_K_M GGUF en GPUs con 12 GB o mas de VRAM; en bfloat16 requiere GPUs de 24-32 GB.
- Opciones de despliegue: transformers + PEFT (documentado), llama.cpp u Ollama mediante merge y exportacion GGUF. Ollama 0.33 no carga el adaptador LoRA directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vega 1 (este) | 14B (LoRA r16) | no disponible | 48/48 en arnes v7 | Apache-2.0 | Hugging Face |
| Polaris 3 (recomendado por el autor) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Polaris 1 (sucesor de puntuacion de etiquetas) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3-14B base | 14B | no disponible | sin adaptar a la tarea | Apache-2.0 | Hugging Face |

La model card no ofrece comparativas con modelos de clasificacion genericos; los unicos comparables documentados son los sucesores Polaris del mismo autor y el modelo base sin adaptar.

## Limitaciones y advertencias

- Validado unicamente sobre 48 paquetes de orquestacion congelados; no hay evidencia de generalizacion a tareas abiertas.
- Requiere obligatoriamente los contratos de sistema v4 incluidos; sin ellos la salida no es fiable.
- Produce etiquetas de accion, no respuestas en prosa ni llamadas a herramientas.
- Los paquetes mas largos, con mas ruido, multilingues o derivados de incidentes reales necesitan cualificacion separada.
- Cualquier cambio en prompt, adaptador, corpus, merge o cuantizacion exige una nueva evaluacion congelada antes de declarar mejoras.
- Riesgo de alucinacion no evaluado fuera del arnes cerrado; al ser una salida de etiqueta fija, el riesgo se limita a elegir una etiqueta incorrecta dentro del conjunto.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial; el usuario debe revisar los terminos del base Qwen3-14B y validar el adaptador en su contexto.
- Solo 10 descargas y 1 like en el momento de la consulta: ecosistema de validacion muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/damianborek/autonoxis-conductor-qwen3-14b-lora
- Polaris 3 (recomendado): https://huggingface.co/damianborek/polaris-3
- Polaris 2: https://huggingface.co/damianborek/polaris-2
- Polaris 1: https://huggingface.co/damianborek/polaris-1
- Plugin Pi y servidor: https://github.com/damian87x/pi-autonoxis-model
- Plugin Claude Code: https://github.com/damian87x/autonoxis-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
