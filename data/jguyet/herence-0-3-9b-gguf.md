# jguyet/herence-0.3-9b-gguf

## Resumen

Herence 0.3 (9B, GGUF Q4_K_M) es un ajuste fino de Qwen/Qwen3.5-9B desarrollado por jguyet para Herence, una herramienta que mide la coherencia agentica de un repositorio de codigo frente a su documentacion. El modelo explora un repositorio en modo de solo lectura mediante tres herramientas (`Read`, `Grep`, `Glob`) y prepara una modificacion sin ejecutarla: identifica que ficheros leer o modificar, que reglas debe respetar el cambio y, en procedimientos tipo release, que ruta, aprobaciones y comprobaciones aplican.

La relevancia del modelo radica en su enfoque de despliegue local: funciona integramente en la maquina del usuario con un limite de 10 GB de RAM, de modo que el codigo auditado no sale del entorno. Se distribuye como un unico GGUF cuantizado en Q4_K_M de 5,8 GB, compatible con llama.cpp y con clientes OpenAI-compatibles que soporten tool calling. La version 0.3 anade procedimientos agenticos (publicacion, releases, despliegues) y roles de auditoria al conjunto de entrenamiento respecto a la 0.2.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-9B) con adaptacion LoRA fusionada |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se debe inferir el tamano de pesos a partir de el) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (configuracion de referencia con `-c 131072`; el modelo base es Qwen3.5-9B) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | Ingles y frances (entrenado con prompts de Herence que piden respuestas en frances) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero `herence-0.3-9b-q4_k_m.gguf`, 5,8 GB, sha256 `06c0c378c6446e1938a6864915e11e58888de6b49f98d4798855beba8bd1111f`) |

## Arquitectura y entrenamiento

El modelo parte de Herence 0.2.1 (su LoRA ya fusionado en Qwen3.5-9B) y aplica un nuevo LoRA de rango 16 y escala 20 sobre los ultimos 16 bloques, entrenado encima de 0.2.1. Posteriormente se fusiona y se cuantiza a Q4_K_M. El profesor de destilacion es MiMo-V2.6 Pro (Xiaomi, licencia MIT), ejecutado dentro del propio bucle de herramientas de Herence.

El conjunto de entrenamiento consta de 1.119 trazas de agente (254 tareas) sobre 48 repositorios publicos con licencias permisivas: 773 ejecuciones en modo solo y sub-agente, 277 ejecuciones de manager y 69 ejecuciones de roles de auditoria (disenador de tareas, juez de restricciones, auditor y diagnostico). No se usaron trazas de modelos propietarios. El entrenamiento se realizo en PyTorch sobre una H200, con 515 pasos (155 minutos) y una perdida de validacion que paso de 0,786 a 0,732. Solo se aprenden los turnos del asistente (razonamiento, llamadas a herramientas y respuesta final); los prompts y el contenido de los ficheros estan enmascarados.

Una innovacion operativa destacable es el uso de un presupuesto de razonamiento de 2.048 tokens (`--reasoning-budget 2048`), que reduce los bucles y los timeouts. Sin ese presupuesto, el modelo razona demasiado tiempo, entra en bucle con mas frecuencia y agota el tiempo el doble de veces.

## Capacidades

- Exploracion de codigo en solo lectura mediante las herramientas `Read`, `Grep` y `Glob`.
- Planificacion de cambios sin ejecutarlos: seleccion de ficheros a leer o modificar y de las reglas que debe respetar el cambio.
- Procedimientos agenticos: planificacion de publicaciones, releases y despliegues, incluyendo ruta con herramientas, aprobaciones humanas, efectos anunciados, credenciales, verificacion y rollback.
- Roles de auditoria: disenador de tareas, juez de restricciones, auditor y diagnostico.
- Tool calling y function calling en formato compatible con OpenAI (requiere `--jinja` en llama-server).
- Razonamiento multi-paso con etiquetas think y presupuesto de razonamiento configurable.
- Capacidades multilingues limitadas a ingles y frances; el comportamiento puede variar con prompts o idiomas distintos a los de Herence.
- No se documentan capacidades de vision, audio ni generacion de codigo completa fuera del bucle de herramientas.

## Casos de uso

- Auditoria de coherencia de repositorios: ejecutar `npx herence audit .` para que el modelo recorra el repositorio en solo lectura y determine si la documentacion guia correctamente a un agente de codigo. Es adecuado porque el modelo esta entrenado especificamente con los prompts y roles de Herence.
- Planificacion de releases y despliegues: el modelo prepara un plan de release indicando ruta con herramientas, aprobaciones requeridas, efectos anunciados, gestion de credenciales y rollback, sin ejecutar cambios.
- Revision de cambios antes de aplicarlos: dado un cambio propuesto, el modelo identifica los ficheros implicados y las reglas del repositorio que debe respetar, lo que permite validar el cambio antes de llevarlo a produccion.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local con un limite de 10 GB de RAM, es apto para auditar codigo propietario que no puede enviarse a servicios en la nube.
- Integracion en pipelines de CI/CD: mediante un servidor llama-server compatible con OpenAI, el modelo puede invocarse desde scripts de integracion para comprobar que un cambio respeta las convenciones documentadas del repositorio.
- Asistencia a agentes de codigo en navegacion de repositorios: el modelo sirve como sub-agente de exploracion que localiza las regiones de codigo relevantes para una tarea, con un coste de 12,6 llamadas a herramientas por ejecucion de media.
- Evaluacion comparativa de documentacion: el benchmark de procedimientos de Herence pide al modelo planificar una tarea antes y despues de corregir la documentacion, lo que permite medir la mejora en comportamientos respetados (del 18 % al 43 % en la version 0.3).

## Benchmarks y rendimiento

Evaluacion en 4 repositorios publicos no vistos en entrenamiento (requests, zustand, fzf, bat), agregando los perfiles solo, manager y sub-agente:

| Metrica | Herence 0.3 | Herence 0.3 sin presupuesto | Herence 0.2.1 | Qwen3.5-9B base |
|---|---|---|---|---|
| Ejecuciones | 144 | 143 | 48 | 43 |
| Ejecuciones fallidas | 1 % | 3 % | 0 % | 21 % |
| Ejecuciones con bucle | 4 % | 12 % | 6 % | 71 % |
| Llamadas a herramientas por ejecucion (media / mediana) | 12,6 / 11 | 13,6 / 12 | 14,3 / 14 | 24,3 / 25,5 |
| Ficheros esenciales abiertos | 66 % | 67 % | 64 % | 75 % |
| Restricciones retenidas | 27 %* | 28 %* | 34 % | 12 % |
| Reglas escritas como codigo (menor es mejor) | 0 % | 0 % | 0 % | 73 % |

\* No directamente comparable: la mayoria de restricciones se emparejan por redaccion y las parafrasis restantes las resuelve un juez. Para 0.3 el juez fue el propio modelo ejecutado en local; para 0.2.1 y el base fue Claude. Una pasada por brazo (tres intentos por tarea para 0.3); diferencias de pocos puntos estan dentro del ruido.

Benchmark de procedimientos (planificar una release o publicacion en 3 repositorios publicos: immer, dask, web-server-chrome), con juez de planes Codex:

| Comportamientos respetados | Antes de corregir la documentacion | Despues de corregir la documentacion |
|---|---|---|
| Qwen3.5-9B base | 4 % | 13 % |
| Herence 0.2.1 | 14 % | 21 % |
| Herence 0.3 (media de 2 pasadas, sin presupuesto de razonamiento) | 18 % | 43 % |

Estos numeros se midieron sin presupuesto de razonamiento y immer estaba entre los repositorios de entrenamiento (con tareas distintas).

SWE-Explore (subconjunto de 60 tickets, harness propio con bucle de solo lectura `Read`, `Grep`, `Glob`, llama-server en Q4_K_M, 600 s por ticket; un ticket agotado puntua cero; una pasada por brazo):

| Metrica | Qwen3.5-9B base | Herence 0.1 | Herence 0.2.1 | Herence 0.3 |
|---|---|---|---|---|
| F1 (60 tickets) | 0,107 | 0,183 | 0,225 | 0,201 |
| HitReg (60 tickets) | 0,367 | 0,444 | 0,487 | 0,422 |
| HitFile (60 tickets) | 0,417 | 0,505 | 0,587 | no disponible en la informacion proporcionada |

## Requisitos de hardware

- RAM: el modelo esta disenado para ejecutarse integramente en local con un limite de 10 GB de RAM.
- VRAM estimada para inferencia: no disponible de forma explicita; el fichero GGUF Q4_K_M ocupa 5,8 GB, por lo que cabe en GPU consumer con al menos ese espacio libre mas overhead de contexto KV (configurado con `-ctk q8_0 -ctv q8_0` en el ejemplo de uso).
- GPU recomendadas: no se especifican en la informacion proporcionada; el entrenamiento se realizo en una H200, pero la inferencia de referencia es con llama-server.
- Cabe en GPU consumer: no se indica una lista concreta; el tamano del fichero (5,8 GB) es compatible con GPU de 8 GB o mas si se ajusta el contexto.
- Opciones de despliegue: llama.cpp (`llama-server`), con compilacion reciente que acepte `--reasoning-budget` positivo (probado con b11429). Cualquier cliente compatible con OpenAI y tool calling funciona.
- Configuracion de referencia: `llama-server -m herence-0.3-9b-q4_k_m.gguf --host 127.0.0.1 --port 8089 --jinja -c 131072 -ctk q8_0 -ctv q8_0 -fa on -np 1 --cache-ram 0 -a herence-0.3 --reasoning-budget 2048 --reasoning-budget-message "Je dois maintenant conclure."`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas de exploracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Herence 0.3 (este modelo) | 9B (base Qwen3.5-9B) | 131.072 tokens | F1 0,201 en SWE-Explore (60 tickets); 43 % de comportamientos respetados en procedimientos tras corregir documentacion | Apache-2.0 | GGUF Q4_K_M en Hugging Face |
| Herence 0.2.1 | 9B (base Qwen3.5-9B) | no disponible | F1 0,225 en SWE-Explore; 21 % de comportamientos respetados en procedimientos | Apache-2.0 (derivado de Qwen3.5-9B) | no disponible en la informacion proporcionada |
| Qwen3.5-9B base | 9B | no disponible | F1 0,107 en SWE-Explore; 13 % de comportamientos respetados en procedimientos; 21 % de ejecuciones fallidas | Apache-2.0 | Hugging Face (Qwen/Qwen3.5-9B) |

## Limitaciones y advertencias

- El modelo esta entrenado con los prompts de Herence, que piden respuestas en frances; otros prompts o idiomas pueden producir comportamientos distintos.
- Requiere un presupuesto de razonamiento de 2.048 tokens: sin el, razona demasiado tiempo, entra en bucle con mas frecuencia y agota el tiempo el doble de veces.
- Respecto a 0.2.1, la version 0.3 retrocede ligeramente en exploracion de codigo (SWE-Explore) y en restricciones retenidas; la comparacion de restricciones no es directamente comparable porque se uso un juez distinto.
- Los resultados de restricciones retenidas para 0.3 se midieron con el propio modelo como juez en local, lo que introduce un sesgo potencial frente a las mediciones con Claude en 0.2.1 y el base.
- Las metricas de procedimientos se midieron sin presupuesto de razonamiento y con immer entre los repositorios de entrenamiento, por lo que pueden estar optimistas.
- Riesgo de alucinacion y sesgos conocidos: no se documentan en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3.5-9B tambien es Apache-2.0 y el profesor MiMo-V2.6 Pro es MIT; no se indican restricciones adicionales.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM.
- El modelo esta orientado a exploracion de codigo en solo lectura y planificacion; no se documenta su uso para generacion de codigo completa ni para tareas generales fuera del bucle de herramientas de Herence.

## Enlaces

- Hugging Face: https://huggingface.co/jguyet/herence-0.3-9b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Profesor de destilacion: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL
- Herence: https://herence.dev
- SWE-Explore Bench: https://github.com/Qiushao-E/SWE-Explore-Bench
