# HARAM9/univus-f9-gguf

## Resumen

Univ-Us F9 (f9-r1) es un modelo de lenguaje especializado en *function calling* en coreano, desarrollado por HARAM9 para la aplicación de escritorio Univ-Us (proyecto WE-Meet). No es un modelo conversacional de propósito general: recibe una frase en coreano y devuelve una llamada a una de 11 herramientas de gestión de horarios académicos (alta, modificación, borrado y consulta de eventos, consulta de requisitos de graduación, asistencia, tareas, exámenes, ejecución de recolección, navegación de pantalla y colocación de huecos libres) o bien una negativa explícita si la petición queda fuera de alcance.

Técnicamente es un *fine-tuning* del modelo base Qwen/Qwen3-4B (4.022.468.096 parámetros) mediante QLoRA con r=16 y alpha=32, seguido de fusión del adaptador sobre los pesos base en float16 y posterior conversión a GGUF y cuantización. El repositorio distribuido contiene únicamente el fichero `f9-r1-Q5_K_M.gguf` (2,69 GiB), pensado para inferencia en CPU con llama.cpp y exposición mediante una API compatible con OpenAI.

Su relevancia práctica es acotada pero clara: demuestra un patrón de despliegue de un modelo de 4B cuantizado a Q5_K_M que resuelve una tarea de enrutamiento estructurado con una precisión medida del 97,8% en un conjunto sintético de 358 turnos y del 94,7% en 189 turnos escritos por personas, todo ello ejecutándose en CPU sin GPU. La licencia Apache-2.0, heredada del modelo base, facilita su reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B); no se detalla en la model card más allá del modelo base |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens en la invocación recomendada de llama-server (`-c 8192`); la longitud nativa del modelo base no se indica |
| Tipos de cuantizacion | Q5_K_M (único fichero publicado); la model card reporta evaluaciones también en Q8_0 y Q4_K_M |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer decoder-only de 4.022 millones de parámetros, y se ajusta con QLoRA de rango 16 y alpha 32 sobre la base cuantizada a 4 bits. Posteriormente el adaptador se fusiona sobre los pesos base sin reducir a 4 bits, en float16, y el resultado se convierte a GGUF y se cuantiza a Q5_K_M. El entrenamiento usa 11.185 filas de frases sintéticas en coreano (12.868 pares de entrenamiento) generadas combinando plantillas de estilo con ranuras de fecha, hora y título, calculando la fecha correcta por código. Se realizó 1 época con LR 0,0002, tamaño de paso 8, longitud máxima de 2.560 tokens y pérdida calculada solo sobre la parte de respuesta, alcanzando 1.609 pasos y un train loss de 0,0269.

La innovación destacable no está en la arquitectura sino en el diseño del prompt y del formato de salida: durante el entrenamiento se antepone al final del prompt un bloque de pensamiento vacío (etiquetas think vacías), de modo que el despliegue debe usar `--reasoning off` en llama-server para reproducir exactamente el mismo prompt. La salida se emite como una línea `<tool_call>{"name": ..., "arguments": {...}}</tool_call>` dentro de `message.content`, no como `tool_calls` estructurado, porque llama-server no transforma ese formato. El system prompt incluye la fecha, día de la semana y hora actuales, y las definiciones de las 11 herramientas ocupan aproximadamente 2.000 de los 2.063 tokens de mediana de entrada.

## Capacidades

- Enrutamiento a herramientas: selecciona una de 11 herramientas de calendario y académicas y rellena sus argumentos a partir de una frase en coreano.
- Generación de llamadas en formato textual `<tool_call>...</tool_call>` con nombre y argumentos en JSON con claves ordenadas.
- Negativa controlada: responde con una frase de rechazo cuando la petición no corresponde a ninguna herramienta disponible.
- Conversaciones de dos turnos para modificación y borrado: primero `list_events`, luego `update_event` o `delete_event` con el resultado del turno anterior inyectado como mensaje `tool`.
- Soporte de *function calling* y *tool calling* declarado en las etiquetas del repositorio, orientado a un servidor compatible con OpenAI (`POST /v1/chat/completions`).
- Modo de razonamiento desactivado por diseño: el prompt de entrenamiento fija un bloque think vacío, por lo que no se espera razonamiento explícito en la salida.
- Capacidad multilingüe: no disponible; el modelo está entrenado y evaluado únicamente en coreano.
- No se declaran capacidades de visión, audio, código general, matemáticas ni agentes multi-paso fuera del flujo de dos turnos descrito.

## Casos de uso

- Asistente de agenda dentro de una aplicación de escritorio: el modelo convierte una frase como la petición de crear un evento de estudio de dos horas al día siguiente a las 15:00 en una llamada `create_event` con `start`, `end`, `title` y `category`, que la app muestra como tarjeta de previsualización antes de ejecutar.
- Modificación y borrado con confirmación: ante una petición de cambio, el modelo emite primero `list_events`, recibe el resultado como mensaje `tool` y después emite `update_event` o `delete_event`, encajando con un flujo de confirmación en dos pasos del servidor.
- Consulta de información académica: resuelve preguntas sobre requisitos de graduación, asistencia, tareas y exámenes delegando en las herramientas correspondientes en lugar de generar la respuesta de memoria, lo que reduce el riesgo de cifras inventadas.
- Enrutamiento de navegación de interfaz: traduce instrucciones en lenguaje natural a llamadas de cambio de pantalla, útil para asistentes embebidos en aplicaciones de escritorio con múltiples vistas.
- Despliegue en CPU sin GPU: al ocupar 2,69 GiB en Q5_K_M y ejecutarse con llama.cpp, es viable en equipos de usuario final o en servidores sin acelerador, con la salvedad de la latencia en la primera petición.
- Filtro de alcance y rechazo: actúa como primera capa que descarta peticiones fuera de dominio con una negativa, evitando que el backend reciba llamadas no válidas.
- Base para *fine-tuning* de enrutadores similares: el pipeline QLoRA más fusión más GGUF y el generador de datos sintéticos publicados en el repositorio de GitHub sirven como plantilla para otros dominios con conjuntos de herramientas acotados.

## Benchmarks y rendimiento

La model card reporta exactitud por turno (herramienta y argumentos correctos, más rechazos correctos) medida con llama-server en `chat/completions` con decodificación greedy, sobre 358 turnos sintéticos de evaluación y 189 turnos reales escritos por el equipo:

| Configuracion | Tamano | eval (358 turnos) | real_dev (189 turnos) |
|---|---:|---:|---:|
| LoRA (base 4 bits, transformers, GPU) | — | 351/358 (98,0%) | 178/189 (94,2%) |
| GGUF Q8_0 (llama.cpp, CPU) | 3,99 GiB | 351/358 (98,0%) | 180/189 (95,2%) |
| GGUF Q5_K_M (llama.cpp, CPU), fichero publicado | 2,69 GiB | 350/358 (97,8%) | 179/189 (94,7%) |
| GGUF Q4_K_M (llama.cpp, CPU) | 2,33 GiB | 345/358 (96,4%) | 172/189 (91,0%) |

Los errores del Q5_K_M se desglosan así: 8 turnos en eval (5 de argumentos de colocación de huecos libres, 3 de fecha y hora) y 10 en real_dev (4 de fecha y hora, 4 de clasificación, 1 de título, 1 de herramienta equivocada). La discrepancia en los argumentos de huecos libres se atribuye a una diferencia de formato entre el conjunto de evaluación y los datos de entrenamiento, sin efecto en el comportamiento de la aplicación. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no aplica para el fichero publicado, concebido para CPU; en Q5_K_M ocupa 2,69 GiB en disco y una cantidad de RAM del mismo orden para los pesos, más el espacio del contexto de 8.192 tokens.
- GPU recomendadas: no se especifican; el autor evalúa en CPU con llama.cpp (build `b12359-b1b770d90`, Windows x64). Cualquier GPU con al menos 4 GB de memoria libre podría alojar el modelo mediante offload, pero no hay datos publicados.
- Cabe en GPU de consumo: sí, por tamaño, aunque no hay mediciones publicadas al respecto.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `-m f9-r1-Q5_K_M.gguf --host 127.0.0.1 --port 8080 -c 8192 -np 1 --reasoning off`; la API es compatible con OpenAI. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: en CPU, la primera petición con una entrada nueva tarda decenas de segundos, ya que unos 2.000 de los ~2.063 tokens de entrada corresponden al system prompt y a las definiciones de herramientas; las peticiones siguientes dentro del mismo minuto reutilizan el prefijo y responden más rápido. No se publican cifras de tokens por segundo.
- Integridad del fichero: la aplicación verifica tamaño y sha256 (`2c483b33cae3e0687414419db970753670d73cc38972ff8e71cc2423254674bd`) antes de usarlo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Univ-Us F9 (f9-r1) | 4.022 M | 8.192 en despliegue recomendado | Function calling en coreano, 11 herramientas | Apache-2.0 | GGUF Q5_K_M en Hugging Face |
| Qwen/Qwen3-4B (base) | 4.022 M | no disponible en la informacion proporcionada | Modelo generalista multilingüe | Apache-2.0 | Pesos completos en Hugging Face |
| Alternativas de enrutamiento de herramientas del mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es con el modelo base: F9 sacrifica generalidad y multilingüismo a cambio de una precisión medida del 94,7% en el conjunto real para su dominio acotado, con un prompt fijo y un formato de salida textual específico. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo conversacional de propósito general: solo cubre las 11 herramientas y el formato de prompt descritos; fuera de ese dominio responde con negativas.
- Dependencia estricta del prompt: el system prompt, las definiciones de herramientas y el bloque think vacío deben coincidir carácter a carácter con los del entrenamiento; cualquier variación invalida las cifras de precisión publicadas.
- Cálculo de fechas y horas: se han observado errores, especialmente cuando la respuesta correcta cae en el último o el primer día del mes; la aplicación debe revalidar las fechas generadas.
- Clasificación de categorías: puede elegir `category` influido por palabras sueltas de la frase (por ejemplo, asignar categoría académica si aparece un término relacionado con departamentos).
- Alucinación: el diseño mitiga el riesgo al delegar los datos en herramientas y prohibir cálculos propios, pero el modelo puede emitir argumentos incorrectos o herramientas equivocadas (1 caso de herramienta errónea en 189 turnos reales).
- Latencia en CPU: decenas de segundos en la primera petición con entrada nueva, lo que condiciona su uso interactivo en equipos modestos.
- Cobertura lingüística: únicamente coreano; no hay evaluación en otros idiomas.
- Formato de salida no estándar: la llamada llega como texto dentro de `message.content`, no como `tool_calls` estructurado, por lo que el cliente debe parsearla.
- Sesgos: no se documentan sesgos específicos en la información disponible.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-4B y de los datos sintéticos generados por el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HARAM9/univus-f9-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio de código, generador de datos y evaluación (rama `gpu/qwen3-4b-v2`): https://github.com/AIM-Output/Univ-Us_AI
- Definición de las 11 herramientas: https://github.com/AIM-Output/Univ-Us_AI/blob/gpu/qwen3-4b-v2/tools/f9_tools.json
- Aplicación de escritorio (directorio `F9_Chat_agent/`): https://github.com/AIM-Output/26-WE-Meet-Project
