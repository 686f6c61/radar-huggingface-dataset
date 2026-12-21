# Freddiex/wintermute-v2

## Resumen

Wintermute v2 es un controlador neuronal especializado, desarrollado por el usuario Freddiex, que gestiona el bucle de control de un agente basado en herramientas. En lugar de ser un modelo de lenguaje generativo, actúa como una red neuronal pequeña y construida que rastrea acciones pendientes, actualiza la conversación y decide cuándo devolver el control al modelo de lenguaje "trabajador" que propone las acciones. Está afinado a partir del modelo base `percepta-ai/spotlight-vm` y se distribuye junto con un arnés en Rust que conecta el controlador con el sistema operativo.

La relevancia del proyecto reside en su enfoque de "ejecución neuronal": la lógica del bucle de agente (gestión de estado, asociación de resultados de herramientas, transiciones) se ejecuta en una red neuronal en lugar de en código imperativo, lo que permite estudiar el rendimiento de controladores neuronales frente a referencias nativas. Según la model card, el controlador congelado v2.5.0 ejecutó 147,85 veces más rápido que la versión v0, con una media de 203 ms de cómputo por intento en 25 intentos de reparación de repositorios, frente a 0,055 ms de la referencia nativa en Rust.

El repositorio tiene un tamaño declarado de 0,0 GB, sin descargas ni "likes" registrados en el momento de la consulta, y se publica bajo licencia Apache 2.0 con idioma inglés. El proyecto incluye binarios Linux x86-64, código fuente, pesos del controlador y ejemplos con respuestas de modelo guionizadas para ejecución offline en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal especializada para control de agentes (controlador de bucle de herramientas); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del controlador incluidos en el release) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos del controlador incluidos en el release; binarios Linux x86-64 y código fuente Rust (safetensors como etiqueta del repo) |

## Arquitectura y entrenamiento

Wintermute v2 no es un modelo de lenguaje generativo, sino un controlador neuronal que ejecuta los procedimientos del bucle de un agente: `read`, `write`, `grep` y `edit`, según la tabla de componentes de la model card. Un modelo de lenguaje trabajador (externo, accesible vía OpenRouter u OpenAI) propone acciones y redacta respuestas; Wintermute registra el comando pendiente, solicita un proceso del host, asocia el resultado con el comando, actualiza su memoria y pide la siguiente respuesta del modelo. La conexión con el sistema operativo se realiza mediante un arnés en Rust.

El modelo está afinado a partir de `percepta-ai/spotlight-vm` (etiqueta `base_model:finetune:percepta-ai/spotlight-vm`). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO; estos datos figuran como no disponibles. La innovación técnica destacable es la propia ejecución neuronal del control: el estudio de rendimiento compara el controlador congelado v2.5.0 (203 ms medios por intento en 25 intentos de reparación de repositorios) con la versión v0 (30 s por intento) y con una referencia nativa en Rust (0,055 ms), excluyendo arranque, espera del modelo y ejecución física de herramientas. El release v2.5.0 incluye pesos del controlador y ejemplos guionizados reproducibles sin GPU, sin clave de API y sin modelo de lenguaje local.

## Capacidades

- Control del bucle de un agente basado en herramientas: gestión de acciones pendientes, actualización de memoria de conversación y decisión de devolver el control al modelo de lenguaje.
- Ejecución de procedimientos de herramienta: `read`, `write`, `grep` y `edit`.
- Integración con modelos de lenguaje trabajadores externos mediante OpenRouter y OpenAI (configuración de API, autenticación y selección de modelo por CLI).
- Ejecución offline con respuestas de modelo guionizadas (`--api-fixture`) para auditoría y pruebas reproducibles.
- Replay offline de tareas registradas mediante el ejecutable `wintermute-v2`, con verificación de la salida del controlador frente a una traza de referencia (el ejemplo Fibonacci reporta 34.769 pasos neuronales y 6 eventos).
- Ejecución de comandos y programas reales (por ejemplo, escribir y ejecutar `fib.py`) con los permisos del usuario.
- Modo interactivo de chat al invocar el CLI sin tarea.
- No se documentan capacidades de generación de texto, razonamiento general, visión, audio ni tool calling del propio controlador; esas funciones corresponden al modelo trabajador.

## Casos de uso

- Reparación de repositorios de código: el controlador gestiona el ciclo de lectura, edición, búsqueda y ejecución de pruebas mientras un modelo de lenguaje propone los cambios; los 25 intentos de reparación de repositorios registrados en la model card sirven como escenario de referencia.
- Investigación sobre controladores neuronales de agentes: el proyecto permite comparar el coste computacional de un controlador neuronal (203 ms por intento en v2.5.0) frente a una referencia nativa en Rust (0,055 ms) y frente a versiones anteriores (30 s en v0), con registros de tiempos publicados para reanálisis.
- Auditoría y pruebas reproducibles sin GPU: el replay offline (`wintermute-v2 fibonacci`) verifica la salida del controlador contra una traza de referencia y reporta el número de pasos neuronales y eventos, útil en pipelines de integración continua.
- Demostraciones y formación: los ejemplos guionizados (`--api-fixture tests/workers/fibonacci.json`) escriben y ejecutan un programa real sin realizar peticiones de API, lo que permite enseñar el funcionamiento de un agente de herramientas sin coste ni dependencias externas.
- Orquestación de agentes en producción con modelo trabajador conectado: mediante `api set openrouter` u `api set openai` y la selección de modelo por CLI, el controlador puede gestionar sesiones interactivas o tareas puntuales con un modelo de lenguaje remoto.
- Ejecución controlada de tareas de sistema: el arnés en Rust lanza procesos del host y devuelve estado y salida al controlador, lo que permite automatizar tareas de lectura, escritura y búsqueda en un espacio de trabajo definido (con la advertencia de que los comandos se ejecutan con permisos de usuario y no en sandbox).
- Estudio de rendimiento entre versiones: la model card publica el historial de rendimiento entre releases (v0, v2.5.0, v2.9.1) y un piloto público entre versiones, lo que permite reproducir y reanalizar los registros de tiempos SWE.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los tiempos del controlador en 25 intentos registrados de reparación de repositorios:

| Metrica | Valor |
|---|---|
| Controlador v2.5.0 (congelado) | 203 ms medios de cómputo por intento |
| Controlador v0 | 30 s por intento |
| Mejora v2.5.0 frente a v0 | 147,85× más rápido |
| Referencia nativa en Rust | 0,055 ms por intento |
| Replay Fibonacci (v2.5.0) | 34.769 pasos neuronales, 6 eventos |

Estos tiempos excluyen el arranque, la espera del modelo y la ejecución física de herramientas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: los ejemplos guionizados y el replay offline están diseñados para ejecutarse en CPU sin GPU, sin clave de API y sin modelo de lenguaje local.
- VRAM estimada: no disponible (el tamaño de los pesos del controlador no se detalla en la información proporcionada).
- GPU recomendadas: no disponible; el proyecto no documenta requisitos de GPU.
- Compatibilidad con GPU de consumo: no documentada; el flujo principal descrito es CPU.
- Sistema operativo y dependencias: Linux con glibc 2.39 o posterior para el binario v2.9.1; para compilar desde fuente, Rust estable reciente con edition 2024, Cargo, una cadena de herramientas de C, CMake y Python 3.
- Opciones de despliegue: binario Linux x86-64 precompilado (v2.9.1), compilación desde fuente con Cargo (`--features block-weights`), ejecutable `wintermute` como CLI de agente y `wintermute-v2` como runner de replay offline; integración con OpenRouter y OpenAI para el modelo trabajador.
- Latencia y throughput: 203 ms medios de cómputo por intento para el controlador v2.5.0 en 25 intentos de reparación de repositorios; 0,055 ms para la referencia nativa en Rust; el tiempo varía según la máquina.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Wintermute v2 (Freddiex) | Controlador neuronal de agentes | no disponible | no disponible | 203 ms/intento (v2.5.0); 147,85× frente a v0 | Apache 2.0 | Hugging Face, binario Linux y fuente |
| Wintermute v1 (Freddiex) | Versión anterior del controlador | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Wintermute v3 (Freddiex) | Versión posterior del controlador | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Neuromancer (Freddiex) | Proyecto relacionado del mismo autor | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Referencia nativa en Rust | Implementación imperativa del bucle | no aplica | no aplica | 0,055 ms/intento | no disponible | Incluida en el release |

No se dispone de datos suficientes para comparar con controladores de agentes de terceros; la comparativa se limita a las versiones y artefactos del mismo proyecto.

## Limitaciones y advertencias

- El controlador no es un modelo de lenguaje: no genera texto ni razona por sí mismo; depende de un modelo trabajador externo para proponer acciones y redactar respuestas.
- Los comandos se ejecutan con los permisos del usuario y el espacio de trabajo elegido no aísla el proceso; la model card recomienda un entorno aislado para tareas no confiables.
- El ejemplo offline escribe y ejecuta Python con permisos de usuario; las llamadas a modelos en vivo pueden generar costes.
- El binario v2.9.1 requiere glibc 2.39 o posterior; el proyecto está orientado a Linux x86-64.
- El idioma soportado declarado es únicamente inglés.
- La reproducibilidad exacta de las 25 trayectorias SWE requiere entradas privadas; solo los registros de tiempos publicados admiten reanálisis.
- No se documentan sesgos, tasas de alucinación, número de parámetros ni contexto; cualquier evaluación de producción debería medirlos directamente.
- El repositorio figura con 0 descargas y 0 "likes" en el momento de la consulta, y el tamaño declarado es de 0,0 GB, lo que sugiere un proyecto de investigación en fase temprana.
- La model card menciona que el híbrido ISA.11 archivado es una compilación distinta de v2.9.1; conviene verificar la versión con `--version` antes de usarla.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan condiciones adicionales ni garantías del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Freddiex/wintermute-v2
- Hub de investigación: https://huggingface.co/Freddiex/wintermute
- Wintermute v1: https://huggingface.co/Freddiex/wintermute-v1
- Wintermute v3: https://huggingface.co/Freddiex/wintermute-v3
- Neuromancer: https://huggingface.co/Freddiex/neuromancer
- Binario Linux x86-64 v2.9.1: https://huggingface.co/Freddiex/wintermute-v2/resolve/main/releases/2.9.1/wintermute-2.9.1-linux-x86_64.tar.gz
- Código fuente y pesos v2.9.1: https://huggingface.co/Freddiex/wintermute-v2/resolve/main/releases/2.9.1/wintermute-2.9.1-source.tar.gz
- Checksums: releases/2.9.1/SHA256SUMS
- Instrucciones de configuración y prueba offline: releases/2.9.1/README.md
- Piloto público entre versiones: https://huggingface.co/Freddiex/wintermute#reproduce-the-public-pilot
- Modelo base: percepta-ai/spotlight-vm
