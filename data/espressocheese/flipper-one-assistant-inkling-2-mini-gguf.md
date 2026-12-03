# espressocheese/flipper-one-assistant-inkling-2-mini-gguf

## Resumen

Flipper One Assistant: Inkling 2 Mini (GGUF) es una distribución de pesos cuantizados del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario espressocheese como parte de un proyecto comunitario de asistentes locales para el dispositivo Flipper One (placa Rockchip RK3576 con Kali Linux). El repositorio no contiene un fine-tune propio en su versión v0.1: aloja el archivo `Inkling-2-Mini-UD-IQ3_XXS.gguf` de Unsloth, replicado sin modificaciones, para que el dispositivo pueda descargar todo su conjunto de modelos desde un único proyecto.

El modelo cumple el papel de "modelo de escalado" dentro de una arquitectura de dos niveles: un modelo pequeño por defecto (Gemma 4 E2B/E4B o similar) permanece cargado y, cuando invoca la herramienta `escalate`, el runtime descarga ese modelo y carga Inkling 2 Mini en CPU mediante llama.cpp para responder directamente al usuario. Con 26.070.390.272 parámetros (~26 B) y una cuantización IQ3_XXS de 11,66 GB, encaja en el presupuesto de 16 GB de RAM del dispositivo con una ventana de contexto de 64K tokens.

La relevancia actual del proyecto reside en su enfoque de ingeniería de cuantización para hardware de borde: el autor comparó tres recetas propias guiadas por importance matrix frente al archivo de Unsloth y eligió este último por obtener la menor divergencia KL (0,0362 de media) y el menor tamaño. Es un proyecto en estado work-in-progress, sin fine-tune propio todavía (previsto para v0.2) y sin el dispositivo físico disponible para validar el comportamiento de las herramientas de hardware.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base thinkingmachines/Inkling-2-Mini; el repositorio no documenta la arquitectura) |
| Parámetros totales | 26.070.390.272 (~26 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 65.536 tokens (64K, según la configuración de llama-server del autor) |
| Tipos de cuantización | IQ3_XXS (UD-IQ3_XXS de Unsloth, 11,66 GB); el autor menciona además Q8_K_XL como referencia efectivamente sin pérdidas y candidatos IQ4_XS, IQ3_S, IQ2_S, Q5_K, Q6_K en sus recetas descartadas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base thinkingmachines/Inkling-2-Mini; la información disponible se limita al proceso de cuantización. El autor indica que Unsloth conserva las proyecciones down de los expertos en su formato NVFP4 original, mientras que sus propias recetas las recuantizaban, y atribuye a esa decisión la ventaja de precisión del archivo de Unsloth. La mención a "expertos" y a "loop blocks" en las recetas alternativas sugiere una arquitectura con componentes tipo mezcla de expertos, pero no se confirma en la documentación.

En cuanto al entrenamiento del modelo base, no se proporcionan datos sobre número de tokens, composición del dataset ni si hubo RLHF o DPO. El fine-tune específico para Flipper One (v0.2) aún no se ha publicado: la v0.1 son pesos stock. El proyecto sí describe el entrenamiento de los modelos por defecto del ecosistema, con un conjunto de 23 herramientas en formato de definiciones de función estilo OpenAI, y advierte que el comportamiento de las herramientas de hardware, módulos y Flipper Zero se entrenó sobre salidas simuladas, mientras que shell, base de conocimiento y web usan salidas reales.

## Capacidades

- Generación de texto conversacional multi-turno, con ventana de 64K tokens.
- Tool calling / function calling: el modelo solo emite llamadas a herramientas; el runtime del Flipper One las ejecuta y devuelve resultados en JSON. El conjunto compartido incluye 23 herramientas (shell y utilidades de Kali Linux, escaneos Wi-Fi/BLE, GPIO/UART/I2C/SPI/CAN, módulos M.2, un Flipper Zero por USB, búsqueda web, base de conocimiento local y una herramienta genérica `escalate`).
- Integración en un flujo de escalado: actúa como modelo de respaldo cuando el modelo por defecto invoca `escalate`.
- Ejecución en CPU mediante llama.cpp, con soporte de atención rápida (`-fa on`) y caché de KV cuantizada (K en q8_0, V en q4_0).
- Confirmación de acciones peligrosas por parte del usuario en el runtime (no en el modelo).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de operaciones de seguridad en campo: el modelo recibe la petición escalada desde el modelo pequeño y puede encadenar llamadas a herramientas de escaneo Wi-Fi/BLE o utilidades de Kali Linux, devolviendo JSON que el runtime ejecuta; su ventana de 64K permite mantener el contexto de una sesión de auditoría prolongada.
- Automatización de tareas de shell en el dispositivo: gracias al tool calling con esquemas OpenAI, se integra en el runtime para traducir instrucciones en lenguaje natural a comandos de shell, con confirmación del usuario ante acciones peligrosas.
- Interacción con hardware embebido: las herramientas GPIO/UART/I2C/SPI/CAN permiten al modelo proponer operaciones sobre pines y buses, útil en prototipado y depuración de periféricos sobre la placa RK3576.
- Gestión de módulos M.2 y periféricos USB: el modelo puede orquestar la inicialización y el diagnóstico de módulos a través de las herramientas del runtime, con la salvedad de que ese comportamiento se entrenó sobre salidas simuladas en v0.1.
- Consulta aumentada con base de conocimiento local y búsqueda web: combinación adecuada para responder preguntas técnicas sin conexión permanente, usando la base de conocimiento a bordo y la herramienta de búsqueda cuando hay red.
- Despliegue de un asistente local sin nube en hardware de 16 GB: al ocupar 13,22 GB de pico medidos con contexto de 64K, permite un asistente de 26 B parámetros íntegramente en CPU y en local, sin dependencia de servicios externos.
- Laboratorio de cuantización para borde: el repositorio documenta metodología de comparación (KLD media, percentil 99, coincidencia de top token, perplejidad) reutilizable para evaluar otras cuantizaciones en hardware con restricciones de RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de cuantización frente a Q8_K_XL sobre texto del dominio (20 fragmentos de 2.048 tokens):

| Candidato | Tamaño | KLD media ↓ | KLD percentil 99 ↓ | Mismo top token ↑ | PPL |
|---|---|---|---|---|---|
| Unsloth UD-IQ3_XXS (publicado) | 11,66 GB | 0,0362 | 0,477 | 94,9 % | 2,287 |
| Propia D3: IQ3_XXS gate/up, IQ4_XS down, Q6_K atención | 12,09 GB | 0,0415 | 0,551 | 94,7 % | 2,306 |
| Propia D1b: loop blocks IQ3_S, IQ4_XS down, Q5_K atención | 12,26 GB | 0,0407 | 0,528 | 94,6 % | 2,315 |
| Propia D2: loop blocks IQ3_S, bloques externos IQ2_S | 11,96 GB | 0,0420 | 0,548 | 94,5 % | 2,312 |
| Asignación automática de llama.cpp a 12,3 GB | 12,29 GB | 0,0471 | 0,616 | 94,2 % | 2,333 |

## Requisitos de hardware

- VRAM/RAM estimada: 11,66 GB de pesos; pico medido de 13,22 GB con contexto de 64K, caché K en q8_0 y V en q4_0, y atención rápida activada.
- Hardware objetivo: Flipper One con Rockchip RK3576 y 16 GB de RAM, ejecución en CPU. El autor menciona compilaciones RKLLM para RK3576 y RK3588 en el ecosistema del proyecto, pero este archivo concreto es GGUF para CPU.
- GPU: no se documentan requisitos de GPU; el caso de uso es CPU. Cabe en GPUs de consumo con 16 GB o más de VRAM (por ejemplo, RTX 4090, RTX 4080) si se traslada a llama.cpp con offload, aunque no hay mediciones publicadas.
- Despliegue: llama.cpp (`llama-server`) con `--jinja`, `-c 65536`, `--cache-type-k q8_0`, `--cache-type-v q4_0` y `-fa on`. No se mencionan vLLM, TGI ni Ollama en la documentación.
- Gestión de memoria: solo se carga un modelo grande a la vez; el runtime descarga Gemma antes de cargar Inkling.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La información proporcionada no incluye benchmarks de tareas que permitan comparar rendimiento con alternativas. La comparación disponible es dentro del propio ecosistema Flipper One y frente a otras cuantizaciones del mismo modelo base:

| Modelo / variante | Parámetros | Contexto | Tamaño | Papel | Licencia |
|---|---|---|---|---|---|
| Inkling 2 Mini UD-IQ3_XXS (este repo) | ~26 B | 64K | 11,66 GB | Escalado en 16 GB | Apache-2.0 |
| Gemma 4 E2B | no disponible | no disponible | no disponible | Por defecto en 4/8/16 GB | no disponible |
| Gemma 4 E4B | no disponible | no disponible | no disponible | Por defecto o escalado en 8/16 GB | no disponible |
| Dory 1.0 4B | 4 B | no disponible | no disponible | Escalado en 4/8 GB | no disponible |
| LFM3-1.7B / LFM2.5-1.2B / Granite 4.1 3B | 1,2–3 B | no disponible | no disponible | Por defecto en 4/8 GB | no disponible |

## Limitaciones y advertencias

- Estado work-in-progress: la v0.1 se publica por partes y el fine-tune específico para Flipper One no llega hasta la v0.2; los pesos actuales son stock.
- El dispositivo no ha salido al mercado: el comportamiento de las herramientas de hardware, módulos y Flipper Zero se entrenó sobre salidas simuladas, no reales.
- El modelo solo emite llamadas a herramientas; requiere el runtime del Flipper One para ejecutarlas y devolver resultados. Los esquemas `tools.json` y el system prompt se publicarán con los archivos del runtime v0.1.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; no hay benchmarks de fiabilidad publicados.
- Idiomas soportados: no disponibles; no se puede garantizar calidad fuera del idioma de entrenamiento del modelo base.
- Licencia Apache-2.0, que permite uso comercial, pero el proyecto se declara independiente y no afiliado ni respaldado por Flipper Devices; "Flipper" y "Flipper One" se usan solo para describir el hardware objetivo.
- La ventaja de precisión del archivo de Unsloth depende de conservar las proyecciones down en NVFP4; recuantizarlas degrada la fidelidad según las mediciones del autor.
- El pico de 13,22 GB deja poco margen sobre los 16 GB del dispositivo; cambios en la longitud de contexto o en los tipos de caché KV pueden exceder el presupuesto de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/espressocheese/flipper-one-assistant-inkling-2-mini-gguf
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantización de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Código fuente del proyecto: https://huggingface.co/espressocheese/flipper-one-llm
- Guía para fine-tunear otros modelos base: https://huggingface.co/espressocheese/flipper-one-llm/blob/main/docs/CUSTOM_MODELS.md
- Fuentes y licencias de los datos de entrenamiento: https://huggingface.co/espressocheese/flipper-one-llm/blob/main/docs/DATA_SOURCES.md
- Flipper One (hardware objetivo): https://flipper.net/pages/flipper-one
- Modelos relacionados del proyecto: https://huggingface.co/espressocheese/flipper-one-assistant-lfm3-1.7b, https://huggingface.co/espressocheese/flipper-one-assistant-gemma-4-e2b, https://huggingface.co/espressocheese/flipper-one-assistant-dory-1.0-4b, https://huggingface.co/espressocheese/flipper-one-assistant-lfm2.5-1.2b, https://huggingface.co/espressocheese/flipper-one-assistant-granite-4.1-3b, https://huggingface.co/espressocheese/flipper-one-assistant-gemma-4-e4b
