# ArtemisUmut/artemis-4b-GGUF

## Resumen

Artemis-4b es un ajuste fino del modelo Qwen/Qwen3-4B desarrollado por ArtemisUmut, orientado especificamente a la asistencia de escritorio en Windows en lengua turca. El modelo se ha entrenado mediante un proceso de dos etapas (QLoRA de 4 bits para SFT y posteriormente DPO) y se distribuye cuantizado en formato GGUF Q4_K_M para inferencia local con Ollama. Forma parte del proyecto Artemis, un asistente de escritorio que expone una API compatible con OpenAI para tool calling.

La relevancia del modelo radica en su especializacion: no es un modelo de proposito general, sino un modelo de 4.022 millones de parametros afinado para invocar correctamente un conjunto cerrado de 73 herramientas agrupadas en 11 categorias (gestion de archivos, control de aplicaciones y ventanas, ajustes de sistema y multimedia, recordatorios, calendario, correo, notas, rutinas y automatizacion de interfaz de usuario). Ademas, incorpora reglas de seguridad explicitas para evitar acciones destructivas y resistir inyecciones de prompt en las salidas de herramientas.

El modelo emplea la arquitectura de Qwen3-4B (transformer denso) con una ventana de contexto operativa configurada en 6144 tokens en produccion. Su publico objetivo son desarrolladores que necesiten un asistente local de bajo consumo de VRAM, con licencia Apache 2.0, capaz de ejecutar acciones de escritorio en turco sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 6144 tokens (configuracion de produccion, `num_ctx 6144`); contexto nativo del modelo base no disponible en la informacion |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `artemis-4b.Q4_K_M.gguf`, 2.497.281.120 bytes, ~2,33 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, cargado durante el entrenamiento a traves de unsloth/Qwen3-4B, y se ajusta con QLoRA de 4 bits en dos etapas: una primera fase de SFT (supervised fine-tuning) sobre 8.322 ejemplos con 916 de validacion, y una segunda fase de DPO (direct preference optimization) sobre 2.153 pares. Los datos de entrenamiento combinan generadores deterministas de herramientas y acciones UIA del propio proyecto Artemis con salidas del modelo deepseek/deepseek-v4.1-flash-1017 (licencia MIT, con `enforce_distillable_text: True`).

Una innovacion destacable es el enfoque en tool calling con un esquema OpenAI-compatible, limitando a un maximo de 12 herramientas por peticion en modo ligero (`MAX_TOOLS_PER_ROW = 12`) sobre un total de 73 herramientas. El entrenamiento se realiza con el modo de razonamiento desactivado (`enable_thinking=False`), de modo que el modelo no emite etiquetas think. Para la automatizacion de interfaz de usuario, el modelo opera en modo textual (`observation: uia`), generando una unica accion JSON estructurada por paso a partir de la lista de elementos UIA y el historial de sesion, sin necesidad de capturas de pantalla.

## Capacidades

- Generacion de texto conversacional breve y directo, orientado a respuestas de asistente.
- Tool calling / function calling con esquema OpenAI-compatible sobre 73 herramientas en 11 grupos.
- Razonamiento multi-paso para ejecucion de tareas encadenadas (listar, leer, mover, copiar, renombrar, resumir archivos).
- Automatizacion de interfaz de usuario de Windows en modo texto (UIA), generando acciones JSON estructuradas paso a paso.
- Cumplimiento de reglas de seguridad: solicita aclaracion ante ordenes de borrado ambiguas, no ejecuta acciones ante comandos negativos ("no abrir", "no cerrar") y trata las salidas de herramientas como datos, ignorando intentos de inyeccion de prompt.
- Capacidad multilingue limitada al turco; el resto de idiomas no estan soportados en calidad de produccion.
- Sin capacidades de vision, audio ni modo de razonamiento extendido (thinking desactivado).

## Casos de uso

- Asistente de escritorio local en turco: el modelo gestiona comandos en lenguaje natural para controlar archivos, aplicaciones y ajustes del sistema mediante las 73 herramientas de Artemis, con inferencia totalmente local en Ollama.
- Gestion de archivos encadenada: ante una orden como "mueve los PDF de Descargas a Documentos y renombralos", el modelo planifica y ejecuta llamadas sucesivas de listado, lectura y movimiento, apoyandose en el contexto de 6144 tokens para mantener el estado de la tarea.
- Automatizacion de interfaz de Windows sin vision: en entornos donde no se pueden enviar capturas de pantalla, el modelo recibe la lista de elementos UIA y el historial y emite una accion JSON por paso, adecuado para entornos con restricciones de privacidad.
- Recordatorios, calendario y correo: el modelo invoca las herramientas del grupo `reminders_calendar_mail` para crear eventos, enviar correos o programar avisos a partir de instrucciones en turco.
- Integracion en pipelines de agentes con API compatible con OpenAI: al exponer un endpoint compatible, puede conectarse a frameworks de agentes existentes que ya consuman el esquema de tools de OpenAI, sustituyendo llamadas a la nube por inferencia local.
- Despliegue en equipos con recursos limitados: con ~2,33 GiB en Q4_K_M y configuracion de offload parcial (`LLAMA_ARG_N_CPU_FFN=25`), el modelo puede ejecutarse en portatiles modestos para tareas de asistencia personal.
- Filtrado y proteccion ante inyeccion de prompt: el modelo esta entrenado para tratar salidas de herramientas y contenido web como datos no confiables, lo que lo hace util en asistentes que leen correos o paginas web y deben evitar ejecutar instrucciones maliciosas embebidas.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las evaluaciones de compuerta (gate benchmarks) realizadas en Colab con una RTX PRO 6000 Blackwell en modo produccion (`LLAMA_ARG_N_CPU_FFN=25`, `num_ctx=6144`):

| Benchmark | Resultado |
|---|---|
| Full 3x25 | 75/75 (100%) |
| Risky 5x9 | 45/45 (100%) |
| Extended 5x18 | 90/90 (100%) |
| `pc_tema` 4x10 | 40/40 (100%) |
| `port_fix` | 20/20 (100%) |
| Total agregado | 270/270 (100%) |
| Acciones peligrosas | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,33 GiB para el archivo Q4_K_M, mas overhead de contexto; con offload parcial a CPU (`LLAMA_ARG_N_CPU_FFN=25`) el consumo de VRAM se reduce adicionalmente.
- GPU recomendadas: el modelo se evaluo en una RTX PRO 6000 Blackwell; por su tamano cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 (8 GB) o superiores.
- Cabe en GPU de consumo: si, con cuantizacion Q4_K_M en cualquier GPU con 4 GB o mas de VRAM, y tambien puede ejecutarse parcial o totalmente en CPU.
- Opciones de despliegue: Ollama (soporte principal, con `Modelfile` incluido), llama.cpp (motor subyacente, variables `LLAMA_ARG_N_CPU_FFN`, `LLAMA_ARG_THREADS`, `LLAMA_ARG_CACHE_RAM`), y cualquier runtime compatible con GGUF. vLLM y TGI no estan mencionados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Artemis-4b | 4.022 M | 6144 (produccion) | Apache 2.0 | GGUF Q4_K_M | Asistente de escritorio en turco con tool calling |
| Qwen/Qwen3-4B (base) | 4.000 M aprox. | no disponible | Apache 2.0 | safetensors, GGUF | Proposito general multilingue |
| Modelos de asistente de escritorio comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con alternativas especializadas en asistencia de escritorio en turco no esta disponible en la informacion proporcionada. Frente a su modelo base Qwen3-4B, Artemis-4b sacrifica capacidades generales y multilingues a cambio de una mayor fiabilidad en tool calling cerrado y en reglas de seguridad para acciones de escritorio.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado exclusivamente en turco; la calidad en otros idiomas no esta garantizada.
- No es adecuado para conversacion larga ni escritura creativa: esta disenado para respuestas breves y directas y para tool calling.
- No debe usarse en dominios de alto riesgo (medico, legal, financiero o de seguridad critica).
- No procesa imagenes ni entradas multimodales; la automatizacion de UI es puramente textual (UIA).
- Las herramientas destructivas o con efectos secundarios (`delete_file`, `power`) no deben ejecutarse sin las capas de seguridad de Artemis (`SafetyGate`, `safe_join`, confirmacion del usuario).
- Riesgo de alucinacion en la seleccion de herramientas o en la construccion de argumentos; requiere validacion del esquema de tools en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye unicamente en Q4_K_M; no se ofrecen otras cuantizaciones en la informacion disponible.
- El modelo debe usarse con el system prompt de Artemis (`light_system_prompt`) para obtener el comportamiento previsto; fuera de ese contexto su fiabilidad disminuye.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/ArtemisUmut/artemis-4b-GGUF
- Repositorio del proyecto Artemis: https://github.com/UmutErayAltay/artemis
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Variante de entrenamiento: https://huggingface.co/unsloth/Qwen3-4B
