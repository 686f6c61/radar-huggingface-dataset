# espressocheese/flipper-one-assistant-inkling-2-mini-gguf

## Resumen

Delphyn Mini Antarctic es la variante del asistente Flipper One basada en el modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario espressocheese. Se distribuye como cuantizacion GGUF para ejecucion en CPU con llama.cpp y esta pensada como opcion de "escalado" (escalation model) para dispositivos Flipper One con 16 GB de RAM: el modelo por defecto del dispositivo invoca la herramienta `escalate` y el runtime descarga el modelo por defecto para cargar este, de mayor tamano, que responde directamente al usuario.

El modelo base cuenta con 26.070.390.272 parametros (aproximadamente 26 B) y el repositorio ocupa 11,7 GB, lo que corresponde al archivo cuantizado `Inkling-2-Mini-UD-IQ3_XXS.gguf` de 11,66 GB. La version v0.1 es un fine-tune propio del proyecto Flipper One; el archivo IQ3_XXS incluido es la cuantizacion de Unsloth replicada sin modificaciones, con pesos del Inkling 2 Mini original.

La relevancia de esta ficha es doble: por un lado documenta un caso practico de despliegue de un modelo de ~26 B en hardware embebido (Rockchip RK3576, Debian 13) mediante cuantizacion agresiva a ~3 bits con matrices de importancia; por otro, ilustra un patron de arquitectura de agentes local basado en dos niveles (modelo por defecto pequeno y modelo de escalado grande) con un conjunto de herramientas compartido. El proyecto es de comunidad independiente y no esta afiliado a Flipper Devices.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Inkling-2-Mini; pesos en formato NVFP4 para los expertos de down-projection, segun la model card) |
| Parametros totales | 26.070.390.272 (~26 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (64K), segun la configuracion de llama-server documentada |
| Tipos de cuantizacion | GGUF IQ3_XXS (UD-IQ3_XXS de Unsloth); pesos de expertos mantenidos en NVFP4 en el fine-tune v0.1; cache KV q8_0/q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 11,7 GB |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Inkling-2-Mini en la informacion proporcionada. La model card menciona que los pesos de los expertos de down-projection se conservan en formato NVFP4, lo que sugiere una estructura con capas de expertos (posible arquitectura MoE), pero no se confirma el tipo de transformer ni el numero de parametros activos.

Respecto al entrenamiento, la version v0.1 es un fine-tune del Inkling 2 Mini realizado por el proyecto Flipper One sobre conversaciones de herramientas del dispositivo. La model card indica que el comportamiento de las herramientas de shell, base de conocimiento y web se entreno con salidas reales, mientras que las herramientas de hardware, modulos y Flipper Zero se entrenaron con salidas simuladas, ya que el dispositivo aun no se ha comercializado. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable es el proceso de cuantizacion: el autor construyo tres cuantizaciones propias bajo un presupuesto de 12,3 GB, guiadas por una matriz de importancia derivada de conversaciones de herramientas del Flipper One, y las comparo con el archivo de Unsloth midiendo divergencia KL respecto a Q8_K_XL sobre texto en dominio (20 x 2.048 tokens). El archivo de Unsloth resulto ser el mas pequeno y el mas preciso, por lo que se adopto como version distribuida.

## Capacidades

- Generacion de texto conversacional multi-turno en el contexto de un asistente local.
- Tool calling / function calling: conjunto compartido de herramientas que incluye shell, herramientas de seguridad, escaneos Wi-Fi/BLE, GPIO/UART/I2C/SPI/CAN, modulos M.2, un Flipper Zero por USB, busqueda web y una base de conocimiento en el dispositivo.
- Herramienta generica `escalate` para delegar en el modelo de mayor tamano.
- Razonamiento multi-paso orientado a agentes, con confirmacion del usuario en el runtime para acciones peligrosas.
- Ejecucion en CPU mediante llama.cpp, con soporte de plantilla Jinja (`--jinja`) para el formateo de herramientas.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponible.

## Casos de uso

- Asistente local en dispositivo Flipper One de 16 GB: el modelo actua como segunda linea de respuesta cuando el modelo por defecto invoca `escalate`, aprovechando sus 64K de contexto para consultas complejas que el modelo pequeno no resuelve.
- Automatizacion de tareas de shell en Debian 13: el modelo puede invocar herramientas de shell para ejecutar comandos, inspeccionar el sistema y encadenar pasos, con confirmacion del usuario para acciones peligrosas.
- Diagnostico de hardware y buses: uso de las herramientas GPIO/UART/I2C/SPI/CAN y de modulos M.2 para tareas de depuracion e interaccion con perifericos desde el propio dispositivo.
- Auditoria de seguridad inalambrica: escaneos Wi-Fi/BLE y gestion de un Flipper Zero por USB como parte de flujos de reconocimiento y pruebas autorizadas.
- Consulta aumentada con busqueda web y base de conocimiento local: el modelo combina la herramienta de busqueda y la base de conocimiento en el dispositivo para responder con contexto actualizado sin depender de la nube.
- Despliegue de referencia para modelos de ~26 B en hardware embebido: sirve como caso de estudio de cuantizacion IQ3_XXS con matriz de importancia y de gestion de memoria en un presupuesto de 16 GB (pico medido de 13,22 GB).
- Prototipado de agentes de dos niveles: util para disenar arquitecturas donde un modelo pequeno siempre cargado delega en un modelo grande cargado bajo demanda, con un unico conjunto de herramientas compartido.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Si incluye una comparacion de calidad de cuantizacion medida como divergencia KL frente a Q8_K_XL:

| Candidato | Tamano | KLD medio (menor mejor) | KLD percentil 99 | Mismo token top (mayor mejor) | PPL |
|---|---|---|---|---|---|
| Unsloth UD-IQ3_XXS (distribuido) | 11,66 GB | 0,0362 | 0,477 | 94,9% | 2,287 |
| Propia D3: IQ3_XXS gate/up, IQ4_XS down, Q6_K attention | 12,09 GB | 0,0415 | 0,551 | 94,7% | 2,306 |
| Propia D1b: bloques loop IQ3_S, IQ4_XS down, Q5_K attention | 12,26 GB | 0,0407 | 0,528 | 94,6% | 2,315 |
| Propia D2: bloques loop IQ3_S, bloques externos IQ2_S | 11,96 GB | 0,0420 | 0,548 | 94,5% | 2,312 |
| Asignacion automatica de llama.cpp a 12,3 GB | 12,29 GB | 0,0471 | 0,616 | 94,2% | 2,333 |

No se han publicado resultados de benchmarks de tareas (razonamiento, codigo, matematicas) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: pico medido de 13,22 GB con contexto de 64K, cache KV q8_0 (K) y q4_0 (V) y flash attention activado.
- Hardware objetivo: Flipper One con SoC Rockchip RK3576 y Debian 13, 16 GB de RAM; ejecucion en CPU.
- GPU: no aplica para el caso de uso documentado; no se proporcionan requisitos de GPU dedicada.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el modelo esta empaquetado para CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server`) con `--jinja`, `-c 65536`, `--cache-type-k q8_0`, `--cache-type-v q4_0` y `-fa on`. No se documentan vLLM, TGI ni Ollama.
- Gestion de memoria: solo se carga un modelo grande a la vez; el runtime descarga el modelo por defecto antes de cargar este.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La informacion proporcionada no incluye datos de rendimiento de tareas de modelos comparables. Se comparan a continuacion las alternativas de escalado del propio proyecto Flipper One para el nivel de 16 GB:

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Delphyn Mini Antarctic (este modelo) | ~26 B | 64K | GGUF, CPU | Apache 2.0 | Basado en Inkling-2-Mini; pico de 13,22 GB |
| Delphyn Mini Arctic | no disponible | no disponible | no disponible | no disponible | Basado en Gemma 4 26B A4B |
| Delphyn Mini Pacific (por defecto) | no disponible | no disponible | no disponible | no disponible | Basado en Gemma 4 E2B, NPU, mas rapido |
| Delphyn Mini Atlantic (por defecto) | no disponible | no disponible | no disponible | no disponible | Basado en Gemma 4 E4B, NPU, mas capaz |

No se dispone de comparativas con modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Estado "work in progress": la v0.1 se publica modelo a modelo y se esperan actualizaciones frecuentes; conviene revisar los archivos del repositorio antes de desplegar.
- Comportamiento de herramientas de hardware entrenado con salidas simuladas: las herramientas de hardware, modulos y Flipper Zero no se han validado en hardware real porque el dispositivo aun no se ha comercializado. Solo shell, base de conocimiento y web se entrenaron con salidas reales.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplicable como en cualquier modelo de lenguaje, especialmente en tool calling sobre salidas simuladas.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base thinkingmachines/Inkling-2-Mini y las atribuciones correspondientes a Unsloth por la cuantizacion.
- Dependencia de memoria: requiere un dispositivo con 16 GB de RAM y un runtime que gestione la descarga del modelo por defecto; no es apto para niveles de 4 GB u 8 GB.
- Proyecto de comunidad independiente: no esta afiliado ni respaldado por Flipper Devices; los nombres "Flipper" y "Flipper One" se usan solo para describir el hardware objetivo.
- Acciones peligrosas: el runtime exige confirmacion del usuario, pero el modelo en si no incorpora garantias de seguridad adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/espressocheese/flipper-one-assistant-inkling-2-mini-gguf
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
