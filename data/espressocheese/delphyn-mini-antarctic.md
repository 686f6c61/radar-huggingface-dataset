# espressocheese/delphyn-mini-antarctic

## Resumen

Delphyn Mini Antarctic es un modelo de lenguaje empaquetado y ajustado por el desarrollador independiente espressocheese para su uso como opción de escalado en el dispositivo Flipper One (placa Rockchip RK3576 con Debian 13). Se construye sobre el modelo base thinkingmachines/Inkling-2-Mini, que cuenta con 26.070.390.272 parametros totales, y se distribuye en formato GGUF para ejecucion en CPU mediante llama.cpp. Su funcion dentro del proyecto es responder cuando el modelo por defecto del dispositivo invoca la herramienta `escalate`, sustituyendolo temporalmente en memoria.

El modelo se enmarca en una familia de asistentes locales organizada por tramos de RAM (4, 8 y 16 GB), donde cada dispositivo carga un modelo por defecto y puede intercambiarlo por uno de mayor capacidad cuando la tarea lo requiere. Para el tramo de 16 GB, la alternativa de escalado es Delphyn Mini Arctic (Gemma 4 26B A4B), mientras que Antarctic aporta el Inkling 2 Mini. La version v0.1 es el ajuste fino especifico de Flipper One; el repositorio conserva ademas el archivo de previsualizacion previo, correspondiente a la cuantizacion UD-IQ3_XXS de Unsloth espejada sin modificar.

La relevancia actual del modelo reside en su enfoque de despliegue: un modelo de 26.000 millones de parametros cuantizado a 11,66 GB que cabe en un dispositivo de 16 GB con contexto de 64K, con un pico medido de 13,22 GB. La licencia Apache 2.0 y el formato GGUF facilitan su reutilizacion e integracion en pipelines basados en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: thinkingmachines/Inkling-2-Mini) |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (64K, configurable en llama-server) |
| Tipos de cuantizacion | GGUF UD-IQ3_XXS (11,66 GB, archivo distribuido); pesos de expertos en NVFP4 en el ajuste v0.1 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 11,7 GB |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Inkling-2-Mini en la documentacion proporcionada. El modelo se distribuye como cuantizacion GGUF del base, con el archivo UD-IQ3_XXS de Unsloth espejado sin modificaciones (revision 8078d14) y un ajuste fino propio para Flipper One (v0.1). En el proceso de cuantizacion del ajuste v0.1 se mantuvieron los pesos de los expertos en su formato NVFP4 original, decision derivada del analisis comparativo de cuantizaciones descrito en la model card.

El autor documento un estudio de cuantizacion con tres recetas propias bajo un presupuesto de 12,3 GB, guiadas por una importance matrix derivada de conversaciones de herramientas de Flipper One y evaluadas mediante divergencia KL frente a Q8_K_XL en texto en dominio (20 x 2.048 tokens). El archivo de Unsloth resulto el mas pequeno y preciso del conjunto, con KLD medio de 0,0362, KLD en percentil 99 de 0,477, 94,9% de coincidencia en el token superior y perplejidad de 2,287, frente a las recetas propias (KLD entre 0,0407 y 0,0420) y la asignacion automatica de llama.cpp (KLD 0,0471). No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en un contexto de hasta 64K tokens.
- Tool calling: el modelo esta ajustado para invocar un conjunto compartido de herramientas, incluyendo shell y utilidades de seguridad, escaneos Wi-Fi/BLE, control de GPIO/UART/I2C/SPI/CAN, modulos M.2, un Flipper Zero por USB, busqueda web, una base de conocimiento local y la herramienta generica `escalate`.
- Razonamiento multi-paso orientado a agentes: la invocacion de `escalate` permite delegar en un modelo mayor cuando la tarea excede la capacidad del modelo por defecto.
- Ejecucion local en CPU sobre Debian 13 en el dispositivo Flipper One (RK3576), con builds NPU alternativos (rkllm) para RK3576 y RK3588.
- Confirmacion de acciones peligrosas por parte del usuario en el runtime.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de escalado en dispositivo Flipper One: cuando el modelo por defecto (Delphyn Mini Pacific o Atlantic) invoca `escalate`, el runtime descarga ese modelo y carga Antarctic para responder directamente al usuario con mayor capacidad, todo dentro de los 16 GB de RAM del dispositivo.
- Automatizacion de tareas de shell en campo: el modelo puede construir y ejecutar comandos de shell y utilidades de seguridad en un entorno Debian, con confirmacion del usuario para acciones peligrosas.
- Diagnostico y control de hardware embebido: invocacion de herramientas de GPIO, UART, I2C, SPI y CAN para interactuar con perifericos y modulos M.2 desde el propio dispositivo.
- Auditoria de redes inalambricas: uso de las herramientas de escaneo Wi-Fi y BLE integradas para tareas de reconocimiento y analisis en despliegues locales.
- Interaccion con Flipper Zero: control de un dispositivo Flipper Zero conectado por USB como parte de flujos de trabajo de seguridad fisica.
- Consulta asistida con busqueda web y base de conocimiento: combinacion de busqueda en linea con una base de conocimiento en el dispositivo para responder preguntas tecnicas sin depender de servicios en la nube.
- Despliegue en CPU mediante llama.cpp: integracion en pipelines locales que requieran un modelo de 26.000 millones de parametros cuantizado a 11,66 GB, con contexto de 64K y cache KV en q8_0/q4_0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card unicamente aporta metricas de calidad de cuantizacion:

| Metrica | Unsloth UD-IQ3_XXS (distribuido) | D3 (propia) | D1b (propia) | D2 (propia) | Asignacion automatica llama.cpp |
|---|---|---|---|---|---|
| Tamano | 11,66 GB | 12,09 GB | 12,26 GB | 11,96 GB | 12,29 GB |
| KLD medio | 0,0362 | 0,0415 | 0,0407 | 0,0420 | 0,0471 |
| KLD percentil 99 | 0,477 | 0,551 | 0,528 | 0,548 | 0,616 |
| Coincidencia token superior | 94,9% | 94,7% | 94,6% | 94,5% | 94,2% |
| Perplejidad | 2,287 | 2,306 | 2,315 | 2,312 | 2,333 |

Medicion de memoria: pico de 13,22 GB con contexto de 64K, cache K en q8_0 y cache V en q4_0, con flash attention activada.

## Requisitos de hardware

- VRAM/RAM estimada: 13,22 GB de pico medido con contexto de 64K y cache KV q8_0/q4_0, dentro de un dispositivo de 16 GB.
- GPU recomendadas: no aplica para el objetivo principal (ejecucion en CPU); no se proporcionan recomendaciones de GPU.
- Cabe en hardware de consumo: si, en un dispositivo con 16 GB de RAM (Flipper One, RK3576). No se especifican requisitos para GPU de consumo.
- Despliegue: llama.cpp mediante `llama-server` con `--jinja`, `-c 65536`, `--cache-type-k q8_0`, `--cache-type-v q4_0` y `-fa on`. El runtime solo mantiene un modelo grande cargado a la vez.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Delphyn Mini Antarctic (Inkling 2 Mini) | 26.070.390.272 | 64K | Apache 2.0 | GGUF | Opcion de escalado en CPU para Flipper One 16 GB |
| Delphyn Mini Arctic (Gemma 4 26B A4B) | no disponible | no disponible | no disponible | GGUF / rkllm | Alternativa de escalado para el mismo tramo de 16 GB |
| Delphyn Mini Pacific (Gemma 4 E2B) | no disponible | no disponible | no disponible | GGUF / rkllm | Modelo por defecto del tramo de 16 GB (mas rapido) |
| Delphyn Mini Atlantic (Gemma 4 E4B) | no disponible | no disponible | no disponible | GGUF / rkllm | Modelo por defecto del tramo de 16 GB (mas capaz) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Estado work in progress: la version v0.1 se publica modelo a modelo y se esperan actualizaciones frecuentes; el repositorio puede contener archivos incompletos.
- Limitacion conocida de v0.1: el dispositivo no se ha comercializado, por lo que el comportamiento de las herramientas de hardware, modulos y Flipper Zero se entrena con salidas simuladas; solo shell, base de conocimiento y web usan salidas reales.
- Riesgo de alucinacion: no documentado explicitamente, pero inherente a un modelo de lenguaje; las acciones peligrosas requieren confirmacion del usuario en el runtime.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada ni respaldada por Flipper Devices; los nombres "Flipper" y "Flipper One" se usan solo para describir el hardware objetivo.
- Solo se carga un modelo grande a la vez: el intercambio por `escalate` implica descargar el modelo por defecto antes de cargar este, con la latencia asociada.
- El archivo de previsualizacion (UD-IQ3_XXS de Unsloth) contiene pesos stock de Inkling 2 Mini, no el ajuste fino de Flipper One.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/espressocheese/delphyn-mini-antarctic
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizacion de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Delphyn Mini Arctic: https://huggingface.co/espressocheese/delphyn-mini-arctic
- Delphyn Mini Pacific: https://huggingface.co/espressocheese/delphyn-mini-pacific
- Delphyn Mini Atlantic: https://huggingface.co/espressocheese/delphyn-mini-atlantic
- Delphyn Nano Pacific: https://huggingface.co/espressocheese/delphyn-nano-pacific
- Delphyn Nano Atlantic: https://huggingface.co/espressocheese/delphyn-nano-atlantic
- Delphyn Nano Arctic: https://huggingface.co/espressocheese/delphyn-nano-arctic
- Delphyn Nano Antarctic: https://huggingface.co/espressocheese/delphyn-nano-antarctic
- Delphyn Micro Pacific: https://huggingface.co/espressocheese/delphyn-micro-pacific
- Delphyn Micro Atlantic: https://huggingface.co/espressocheese/delphyn-micro-atlantic
- Delphyn Micro Arctic: https://huggingface.co/espressocheese/delphyn-micro-arctic
- Delphyn Micro Antarctic: https://huggingface.co/espressocheese/delphyn-micro-antarctic
- Hardware Flipper One: https://flipper.net/pages/flipper-one
