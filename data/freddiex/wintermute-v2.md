# Freddiex/wintermute-v2

## Resumen

Wintermute v2.5 es un controlador neuronal para agentes de IA que utilizan herramientas, desarrollado por el usuario Freddiex y afinado a partir del modelo base `percepta-ai/spotlight-vm`. A diferencia de un LLM convencional, Wintermute no genera lenguaje: actúa como la capa de control que decide y ejecuta procedimientos como `read`, `write`, `grep`, `edit` y `execute` dentro de un bucle de agente. Un transformer pequeno corre en un solo hilo de CPU, mientras que un modelo de lenguaje externo (via OpenRouter u OpenAI) decide las acciones de alto nivel.

El componente neuronal es extremadamente compacto: ocho capas, anchura 16 y ocho slots de cabeza Spotlight por capa, en FP32. Los pesos se empaquetan en el repositorio y se verifican en tiempo de compilacion mediante `build.rs`. El runtime esta escrito en Rust y conecta el controlador con el sistema de ficheros y procesos del usuario, gestionando I/O fisico, validacion de operaciones y memoria de sesion mutable.

La relevancia del modelo reside en su enfoque: separar el razonamiento linguistico (delegado a un LLM externo) de la ejecucion determinista de procedimientos (codificada en una red neuronal minima y reproducible). El autor reporta una reduccion del tiempo medio de ejecucion neuronal en 25 intentos de SWE-bench Verified de 30,63 segundos en la version v0 a 201 milisegundos en v2.5.0, es decir, una aceleracion de 152x. El modelo esta etiquetado como investigacion, en ingles y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Spotlight head slots (controlador neuronal) |
| Parametros totales | no disponible (red de 8 capas, anchura 16, 8 slots por capa) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (pesos del controlador) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados en el repositorio Rust) |

## Arquitectura y entrenamiento

Wintermute v2.5 se compone de cuatro piezas: un modelo trabajador (LLM externo que elige acciones y redacta respuestas), un controlador neuronal que ejecuta los procedimientos de `read`, `write`, `grep`, `edit` y `execute`, una memoria Spotlight que mantiene el estado mutable de la sesion, y un runtime en Rust que evalua la red, valida operaciones y realiza el I/O fisico. El controlador es un transformer de ocho capas con anchura 16 y ocho slots de cabeza Spotlight por capa, en FP32. Los coeficientes codifican un programa construido, no aprendido de forma convencional, segun describe el autor.

El repositorio incluye un ejecutor neuronal separado capaz de correr procedimientos instalados desde un subconjunto limitado de WebAssembly. La linea base de rendimiento congelada usa la feature `block-weights`; compilar sin ella selecciona los coeficientes originales de v0 sobre el mismo runtime Rust, lo que permite comparar por separado cambios de runtime y de programa. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El autor menciona que los cinco issues de SWE-bench usados en la comparativa se emplearon durante el desarrollo.

## Capacidades

- Control de bucle de agente: decide y ejecuta acciones de lectura, escritura, busqueda (`grep`), edicion y ejecucion de comandos.
- Integracion con LLMs externos via OpenRouter y OpenAI para la seleccion de acciones de alto nivel.
- Memoria de sesion mutable mediante Spotlight memory.
- Ejecucion de procedimientos instalados desde un subconjunto limitado de WebAssembly mediante un ejecutor neuronal separado.
- Replay offline de tareas registradas (por ejemplo, la tarea Fibonacci) sin GPU, clave de API ni LLM local.
- Modo chat interactivo al ejecutar el binario sin tarea.
- Opciones de workspace y recuperacion accesibles via `--help`.
- Interfaz de biblioteca compartida (`abi/`) para integracion externa.
- Idioma: unicamente ingles.

## Casos de uso

- Reparacion automatica de issues en repositorios: el controlador gestiona el ciclo leer-fichero, editar, ejecutar tests y comprobar codigo de salida, devolviendo el resultado al LLM externo para que decida el siguiente paso. Es adecuado por su bajo coste de ejecucion neuronal (201 ms de media por intento en SWE-bench Verified).
- Automatizacion de tareas de desarrollo con ejecucion real de comandos: el runtime escribe ficheros y lanza procesos con los permisos del usuario, como en el ejemplo de escribir y ejecutar `fib.py` obteniendo la salida `55`.
- Auditoria y reproduccion de trazas: el comando `wintermute-v2 all` verifica seis replays offline contra trazas de referencia, util para validar regresiones en pipelines de CI.
- Agente ligero en entornos sin GPU: al correr el controlador en un solo hilo de CPU y con pesos empaquetados, permite desplegar el bucle de agente en maquinas modestas delegando el razonamiento al LLM remoto.
- Investigacion sobre control de agentes: la separacion entre runtime y pesos (feature `block-weights`) permite comparar variantes de coeficientes y de implementacion de forma aislada.
- Integracion en herramientas de linea de comandos: el binario `wintermute` acepta tareas en lenguaje natural y puede envolverse en scripts para automatizar flujos de edicion y ejecucion sobre un workspace concreto.

## Benchmarks y rendimiento

| Metrica | v0 | Wintermute 2.5 |
|---|---:|---:|
| Tiempo medio de ejecucion neuronal por intento (25 intentos SWE-bench Verified) | 30,63 s | 201 ms |

| Tiempo medio transcurrido (6 ejecuciones) | Rust nativo | Wintermute 2.5 |
|---|---:|---:|
| Fibonacci | 203 ms | 216 ms |
| Fichero grande | 61 ms | 221 ms |
| Historial de conversacion rolling | 72 ms | 202 ms |

La aceleracion de 152x mide solo el trabajo del controlador y excluye arranque, tiempo de respuesta del modelo y ejecucion fisica de herramientas. Los datos completos estan en `assets/neural-time.csv`, `results/2.5.0-comparison.json` y `results/2.5.0-summary.json`. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para el controlador, que corre en CPU en FP32; el LLM externo requiere su propio hardware o servicio en la nube.
- GPU recomendadas: ninguna para el controlador; el LLM trabajador puede ejecutarse en A100, H100, RTX 4090 o via API remota.
- Cabe en cualquier CPU consumer: un solo hilo es suficiente para el controlador.
- Sistema operativo: Linux con toolchain Rust estable reciente (edition 2024), Cargo, toolchain de C, CMake y Python 3.
- Despliegue: binario Rust compilado con `cargo build --release --locked --features block-weights --bins`; integracion via CLI o biblioteca compartida (`abi/`). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia: 201 ms de media de ejecucion neuronal por intento en SWE-bench Verified; 216 ms en el flujo Fibonacci completo con escritura real de ficheros y ejecucion de Python.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wintermute v2.5 | Controlador neuronal de agente | 8 capas, anchura 16 | no disponible | Apache 2.0 | Hugging Face (repo Freddiex/wintermute-v2) |
| percepta-ai/spotlight-vm | Modelo base | no disponible | no disponible | no disponible | Hugging Face |
| LLM trabajador (OpenRouter/OpenAI) | Modelo de lenguaje | depende del proveedor | depende del proveedor | depende del proveedor | API |

No se dispone de informacion sobre modelos comparables directos de controladores neuronales de agente en la informacion proporcionada.

## Limitaciones y advertencias

- Los comandos se ejecutan con los permisos del usuario; elegir un workspace no aisla el proceso. Para tareas no confiables debe usarse un entorno aislado.
- El modelo solo soporta ingles.
- La comparativa de rendimiento usa cinco issues de SWE-bench que se emplearon durante el desarrollo, por lo que puede no generalizar a otros repositorios.
- La aceleracion de 152x mide solo el trabajo del controlador y excluye arranque, respuesta del modelo y ejecucion fisica de herramientas.
- El replay completo de SWE requiere un archivo separado no incluido en el repositorio.
- Las peticiones en vivo a OpenRouter u OpenAI pueden generar costes.
- No se detallan sesgos conocidos ni tasas de alucinacion en la informacion disponible; el riesgo de alucinacion recae principalmente en el LLM trabajador externo.
- El modelo esta etiquetado como investigacion; su madurez para produccion no esta documentada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Freddiex/wintermute-v2
- Modelo base: https://huggingface.co/percepta-ai/spotlight-vm
