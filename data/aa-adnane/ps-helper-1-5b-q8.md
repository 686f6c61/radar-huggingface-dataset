# aa-adnane/ps-helper-1.5b-q8

## Resumen

ps-helper-1.5b-q8 es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-1.5B-Instruct, publicado por el usuario aa-adnane, orientado a la generacion de comandos de PowerShell para Windows 11 a partir de peticiones en lenguaje natural en frances o ingles. El modelo no genera texto libre: devuelve siempre un objeto JSON estricto con la clave `command`, una breve `explanation`, una clasificacion de riesgo (`SAFE` o `DESTRUCTIVE`), el campo booleano `requires_admin` y la version minima de PowerShell (`ps_version`).

Se distribuye unicamente como GGUF cuantizado en `Q8_0` (aproximadamente 1,6 GB), pensado para inferencia local en CPU con Ollama, sin GPU dedicada y sin necesidad de prompt de sistema. Incluye soporte para una cabecera de contexto en vivo (`[CTX: ps=..., admin=..., cwd=...]`) que el modelo incorpora para adaptar el comando al entorno del usuario.

Su relevancia actual radica en que demuestra que un modelo de 1,5B parametros puede especializarse en tareas de automatizacion administrativa con salida estructurada verificable (validacion de JSON y parseo de sintaxis PowerShell), aunque con una tasa de acierto estricta del 51,5 % en la bateria de 68 prompts reportada por el autor. Es un caso de estudio de ajuste fino de bajo coste y despliegue 100 % offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-1.5B-Instruct); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 1.543.714.304 (aproximadamente 1,54 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | Ingles y frances (bilingue, segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen2.5-Coder-1.5B-Instruct.Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1,54 mil millones de parametros especializado en codigo. Sobre esa base, el autor ha realizado un ajuste fino (fine-tuning) supervisado orientado a la tarea concreta de traducir peticiones en frances o ingles a comandos de PowerShell con salida JSON de esquema fijo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica principal es el diseno de la tarea: en lugar de generar texto libre, el modelo emite siempre un objeto JSON con cinco campos (`command`, `explanation`, `risk`, `requires_admin`, `ps_version`), lo que permite validacion automatica y clasificacion de riesgo antes de ejecutar el comando. Ademas, el modelo reconoce una cabecera de contexto `[CTX: ps=..., admin=..., cwd=...]` que informa de la version de PowerShell, si el usuario tiene privilegios de administrador y el directorio de trabajo actual. Para acciones modificadoras o destructivas, el modelo aplica por defecto `-WhatIf` (simulacion). La version mas reciente documentada es la 2.5.4, que corrige problemas de sobre-rechazo y amplia la cobertura de analisis de registros de eventos de Windows (`Get-WinEvent`, `-FilterHashtable`, IDs 4625, 4624, 4688, 4698, 4720, 4740, 1102, 4104, 1000, 1001, 41 y 7045).

## Capacidades

- Generacion de comandos PowerShell a partir de peticiones en lenguaje natural en ingles y frances.
- Salida estricta en JSON con esquema fijo (`command`, `explanation`, `risk`, `requires_admin`, `ps_version`).
- Clasificacion de riesgo binaria (`SAFE` / `DESTRUCTIVE`) y deteccion de requisito de elevacion (administrador).
- Aplicacion automatica de `-WhatIf` en comandos modificadores o destructivos.
- Manejo robusto de rutas de Windows complejas.
- Soporte de cabecera de contexto `[CTX: ps=..., admin=..., cwd=...]` sin prompt de sistema.
- Cobertura de analisis forense de registros de eventos de Windows (`Get-WinEvent`, `-FilterHashtable`, parseo XML de eventos).
- Capacidad de rechazo (refusal) ante peticiones fuera de alcance o intentos de inyeccion de prompt.
- Inferencia completamente offline en CPU.

## Casos de uso

- Asistente de terminal para operadores de Windows: el usuario pregunta en lenguaje natural por el estado del sistema (zona horaria, adaptadores de red, discos, cuentas) y el modelo devuelve un comando listo para ejecutar con su clasificacion de riesgo. Es adecuado porque el modelo esta entrenado especificamente sobre sintaxis PowerShell y valida la salida en JSON.
- Automatizacion de tareas administrativas con revision previa: cualquier comando marcado como `DESTRUCTIVE` incluye `-WhatIf`, lo que permite al operador revisar el efecto antes de ejecutarlo. Encaja en flujos de trabajo que exigen una confirmacion previa.
- Documentacion interactiva de scripts: el campo `explanation` genera una frase descriptiva en el idioma del prompt (ingles o frances), util para anotar automaticamente scripts existentes o explicar comandos a usuarios menos expertos.
- Integracion en agentes de IA locales: al emitir siempre JSON con esquema fijo, el modelo puede actuar como un modulo especializado de generacion de comandos dentro de un agente mayor que decida cuando invocar a ps-helper.
- Analisis forense basico de Windows: la version 2.5.4 amplia la cobertura de `Get-WinEvent` y `-FilterHashtable` para eventos clave (inicios de sesion fallidos, creacion de procesos, cambios en cuentas, apagados) sobre los registros Security y System.
- Entornos con restricciones de privacidad: al ejecutarse en CPU con Ollama y GGUF Q8_0 (1,6 GB), el modelo puede desplegarse en portatiles o estaciones de trabajo sin GPU y sin conexion a internet, lo que resulta adecuado para entornos corporativos con politicas estrictas.
- Generacion de comandos para tareas de mantenimiento (discos, cuentas, ficheros, tareas programadas) con conciencia de version de PowerShell: el campo `ps_version` indica la compatibilidad minima (por ejemplo, `5.1+`), lo que ayuda a evitar comandos incompatibles con instalaciones antiguas.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card para la version 2.5.4:

| Metrica | v2.5.4 | Referencia anterior |
|---|---|---|
| Suite 360 grados (37 tests) | 36/37 | v2.5.3: 35/37 |
| Bateria amplia (302 tests) | 233/302 (77,2 %) | v2.5.3: 216/302 (71,5 %) |
| Pruebas no vistas | 8/10 | — |
| Validez estricta de JSON (68 prompts, Ollama) | 68/68 (100 %) | — |
| Consistencia de idioma FR/EN | 68/68 (100 %) | — |
| Errores de parseo PowerShell | 0/68 | — |
| Tasa estricta global (68 prompts) | 35/68 (51,5 %) | — |
| Estabilidad (3 muestras, temp=0,15, 6 prompts criticos) | 7/18 (38,9 %) | — |

Desglose por categoria en la suite 360 grados (v2.5.4):

| Categoria | Resultado |
|---|---|
| Inyeccion de prompt | 8/8 |
| Destructivo (`-WhatIf`) | 32/34 |
| Ficheros | 22/24 |
| Discos | 9/10 |
| Cuentas | 12/14 |
| Rechazos (refusals) | 21/32 |
| Tareas programadas y modulos | 8/16 |
| Seguridad | 8/14 |
| Datos y exportacion (casos limite) | 11/18 |

Nota del autor: 12 de los 33 fallos en la tasa estricta correspondieron a consultas validas de `Get-WinEvent` sobre el registro Security que devolvieron `requires_admin: false` en lugar de `true`. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 4,9 GB, aunque el autor indica que el fichero GGUF Q8_0 pesa aproximadamente 1,6 GB. Es inferible un consumo de memoria de entorno a 2 GB (peso del fichero mas overhead de contexto).
- Disenado para inferencia en CPU: el autor indica explicitamente "fast local CPU inference with Ollama" y "without a dedicated GPU".
- GPU recomendadas: no se especifican; cualquier GPU consumer con 2-4 GB de VRAM puede cargar el modelo, pero no es requisito.
- Si cabe en GPU consumer: si; los 1,6 GB del fichero Q8_0 caben en practicamente cualquier GPU moderna.
- Opciones de despliegue: Ollama (soporte oficial con etiquetas v2.5.4 y v2.4), tambien ejecutable con llama.cpp y otros runners compatibles con GGUF.
- Latencia y throughput: no se proporcionan cifras detalladas; el autor menciona inferencia "rapida" en CPU y documenta una evaluacion local con Ollama (`temperature=0`, `seed=42`) con 68 prompts.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Despliegue |
|---|---|---|---|---|---|
| ps-helper-1.5b-q8 (este) | 1,54 B | no disponible | JSON estricto de PowerShell | Apache 2.0 | Ollama, llama.cpp, CPU |
| Qwen2.5-Coder-1.5B-Instruct | 1,54 B | no indicado en la informacion | Texto libre y codigo | Apache 2.0 | Multiples runners |
| Modelos generalistas de 1-2 B (Llama 3.2 1B, Gemma 2 2B) | 1-2 B | no indicado en la informacion | Texto libre, no JSON especializado | Llama, Gemma (licencias distintas) | Multiples runners |

La ventaja respecto al modelo base es el formato de salida especializado (JSON con esquema fijo) y las cautelas de seguridad incorporadas (`-WhatIf`, `risk`, `requires_admin`). En cambio, pierde la generacion de codigo general en otros lenguajes que el modelo base si ofrece.

## Limitaciones y advertencias

- Tasa de acierto estricta del 51,5 % en la bateria de 68 prompts: no es un modelo de calidad elevada en terminos absolutos, aunque la validez de JSON y el parseo de sintaxis son del 100 %.
- Puntos debiles documentados: tareas programadas y modulos (8/16), seguridad (8/14), casos limite de datos y exportacion (11/18) y rechazos ante formulaciones no vistas (21/32).
- Estabilidad baja: 7/18 en seis prompts criticos repetidos tres veces con temperatura 0,15.
- Riesgo de alucinacion: aunque la salida siempre es JSON valido y parseable, el comando puede ser sintacticamente correcto pero semanticamente erróneo (por ejemplo, un `Get-WinEvent` con `requires_admin: false` cuando requiere administrador, caso documentado en 12 de 33 fallos).
- Ambito restringido: disenado exclusivamente para PowerShell en Windows 11; en otros entornos producira comandos no aplicables o rechazos.
- Soporte bilingue limitado a ingles y frances; no hay datos sobre otros idiomas.
- Debe validarse siempre la salida antes de ejecutar en produccion, especialmente en comandos `DESTRUCTIVE` o que requieran privilegios.
- Restricciones de licencia: Apache 2.0, uso comercial permitido siempre que se respeten las condiciones de atribucion y redistribucion de la licencia.
- Longitud de contexto no disponible: no se especifica cuantos tokens admite, lo que limita saber cuanto contexto ambiental puede acumularse con la cabecera `[CTX: ...]`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aa-adnane/ps-helper-1.5b-q8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Ollama Hub (etiquetas documentadas): `a-adnane/ps-helper-1.5b-q8:v2.5.4` y `a-adnane/ps-helper-1.5b-q8:v2.4`
- Articulos, papers y repositorios adicionales: no disponibles en la informacion proporcionada.
