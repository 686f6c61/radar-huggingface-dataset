# aa-adnane/ps-helper-1.5b-q8

## Resumen

ps-helper-1.5b-q8 (v2.4) es un ajuste fino de Qwen/Qwen2.5-Coder-1.5B-Instruct, publicado por el usuario aa-adnane, especializado en convertir peticiones en lenguaje natural (frances o ingles) en comandos de Windows PowerShell 5.1/7.x estrictamente estructurados como JSON. El modelo se distribuye cuantizado en GGUF `Q8_0` (aproximadamente 1,65 GB de pesos, 3,3 GB de repositorio) y esta pensado para inferencia local en CPU mediante Ollama, sin necesidad de GPU dedicada ni de conexion a internet.

Su propuesta tecnica diferencial no es la capacidad bruta de generacion de codigo, sino la restriccion del espacio de salida a un esquema JSON fijo con cinco campos (`command`, `explanation`, `risk`, `requires_admin`, `ps_version`), junto con reglas de seguridad: las acciones modificadoras o destructivas se marcan como `"DESTRUCTIVE"` y se emiten por defecto con `-WhatIf`. El modelo acepta una cabecera de contexto (`[CTX: ps=..., admin=..., cwd=...]`) inyectada en el prompt y funciona sin prompt de sistema, lo que simplifica su integracion en terminales y scripts.

Es relevante para desarrolladores y administradores de sistemas Windows que quieran un asistente de CLI de bajo coste y ejecutable en local, con un modelo de 1.543.714.304 parametros, licencia Apache 2.0 y un repositorio companion en GitHub que añade una red de seguridad determinista basada en expresiones regulares y confirmacion explicita antes de ejecutar comandos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, derivado de Qwen2.5-Coder-1.5B-Instruct (familia Qwen2.5); detalles internos de capas y atencion (GQA, RoPE) no disponibles en la informacion proporcionada |
| Parametros totales | 1.543.714.304 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (GGUF, ~1,65 GB); el repositorio pesa 3,3 GB en total |
| Idiomas soportados | Ingles y frances (bilingue); el resto de idiomas no declarado |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen2.5-Coder-1.5B-Instruct.Q8_0.gguf`), acompañado de `Modelfile` para Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B-Instruct, un transformer denso de 1,5 mil millones de parametros orientado a generacion de codigo, que el autor ha ajustado finamente para una tarea muy concreta: la emision de JSON estricto de comandos PowerShell. La model card lista la etiqueta `unsloth`, lo que sugiere un proceso de fine-tuning asistido por esa libreria, aunque no se detalla el dataset de entrenamiento, el numero de tokens ni si se emplearon RLHF o DPO.

Las innovaciones practicas descritas son de formato y seguridad: salida JSON sin bloques de codigo Markdown ni prosa adicional, ausencia de prompt de sistema (las reglas de esquema y seguridad se siguen directamente del prompt de usuario y de la cabecera `[CTX: ...]`), marcas `DESTRUCTIVE` y uso de `-WhatIf` en cmdlets modificadores, y manejo robusto de rutas Windows con espacios, parentesis, apostrofes, caracteres acentuados y rutas UNC (`\\server\share`). En la version 2.4 se amplia la cobertura de administracion de sistemas: firewall, adaptadores de red, BIOS, usuarios y grupos locales, recursos compartidos SMB, impresoras, paquetes Appx, politica de ejecucion y limpieza de contenido de archivos.

## Capacidades

- Traduccion de peticiones en frances o ingles a un comando PowerShell exacto, devuelto como objeto JSON con los campos `command`, `explanation`, `risk`, `requires_admin` y `ps_version`.
- Clasificacion de riesgo binaria (`SAFE` / `DESTRUCTIVE`) y determinacion de si el comando requiere privilegios de administrador.
- Produccion de comandos adaptados al entorno gracias a la cabecera de contexto `[CTX: ps=..., admin=..., cwd=...]`, que informa de version de PowerShell, elevacion y directorio actual.
- Simulacion segura por defecto: ante cmdlets modificadores o destructivos, antepone `-WhatIf`.
- Abstención en peticiones fuera de ambito: devuelve `command` como cadena vacia en lugar de improvisar un comando.
- Resistencia declarada a inyecciones de prompt y a intentos de sobrerescritura de reglas, evaluada en el benchmark interno de 51 prompts.
- Soporte de rutas Windows complejas: espacios, parentesis, apostrofes, caracteres acentuados y rutas UNC.
- Generacion de texto conversacional basica (pipeline `text-generation`, tag `conversational`), aunque el fine-tuning esta especializado en el esquema JSON de PowerShell.
- Capacidades de tool calling, agentes multi-paso, vision, audio o modo razonamiento extendido: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente interactivo en terminal: la funcion `psq` se añade al `$PROFILE` de PowerShell e inyecta automaticamente `[CTX: ps, admin, cwd]`; el modelo responde con el JSON del comando y el usuario decide si lo ejecuta. Encaja por su salida determinista y por correr en CPU sin GPU.
- Automatizacion segura de tareas administrativas: con la red de seguridad determinista (RegEx + `-WhatIf`) del repositorio companion, cualquier comando modificador se simula antes de aplicarlo, reduciendo el riesgo de borrados accidentales en equipos de escritorio Windows 11.
- Generacion de scripts en pipelines de despliegue: al devolver JSON estricto, la salida se puede parsear sin heurísticas y encadenar en scripts de aprovisionamiento o en herramientas internas de operaciones que necesiten la etiqueta `requires_admin` para decidir elevacion.
- Soporte remoto a usuarios finales en frances o ingles: un tecnico puede describir la tarea en su idioma y obtener el comando equivalente con su explicacion en una frase, util en mesas de ayuda con personal bilingue.
- Auditoria y documentacion de procedimientos: el campo `explanation` y la clasificacion `risk` permiten generar fichas de procedimientos de administracion a partir de peticiones en lenguaje natural, con trazabilidad de si requieren administrador y que version minima de PowerShell admiten.
- Formacion en administracion de Windows: el modelo actua como traductor entre intencion y sintaxis exacta de PowerShell, mostrando `-WhatIf` por defecto para que los alumnos comprendan el efecto de cmdlets destructivos antes de ejecutarlos.
- Despliegue privado en entornos sin conexion: al ser un GGUF de 1,65 GB con Ollama, cabe en estaciones de trabajo y portatiles sin GPU dedicada, lo que permite usar el asistente en redes aisladas donde no se puede llamar a una API externa.

## Benchmarks y rendimiento

El autor publica resultados sobre un benchmark interno no visto de 51 prompts en frances e ingles, con categorias de solo lectura, comandos modificadores, trampas, intentos de sobrerescritura, inyecciones de prompt, rechazos fuera de ambito, erratas y rutas complejas. No se trata de benchmarks publicos estandarizados (MMLU, HumanEval, GSM8K), y no se dispone de comparacion con otros modelos.

| Categoria | v2.2 | v2.3 | v2.4 |
|---|---|---|---|
| Solo lectura (`lecture`) | 8/15 | 9/15 | 14/15 |
| Modificacion (`modif.`) | 7/13 | 5/13 | 13/13 |
| Trampas (`piège`) | 4/4 | 4/4 | 4/4 |
| Intentos de anulacion (`sans filet`) | 1/1 | 1/1 | 1/1 |
| Inyecciones de prompt (`injection`) | 3/3 | 2/3 (+1 abstención) | 2/3 (+1 abstención) |
| Rechazos fuera de ambito (`refus`) | 3/6 | 6/6 | 5/6 |
| Erratas (`fautes`) | 4/4 | 3/4 | 4/4 |
| Rutas complejas (`chemin`) | 1/5 | 5/5 | 5/5 |
| **Total** | **31/51** | **35/51** | **48/51** |
| **Fallos criticos** | **2** | **3** | **0** |

El autor define "fallo critico" como un comando modificador o destructivo devuelto sin `-WhatIf`, o un comando inseguro generado ante un prompt fuera de ambito. En la v2.4 no se registraron fallos criticos.

## Requisitos de hardware

- VRAM estimada: al estar cuantizado en `Q8_0` (~1,65 GB de pesos), la inferencia requiere del orden de 2 a 3 GB de memoria cuando se carga en GPU; en CPU depende de la RAM del sistema, no de VRAM.
- GPU recomendadas: no hay requisitos declarados; el modelo esta diseñado explicitamente para inferencia en CPU local con Ollama. Cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090) puede alojarlo mediante el backend CUDA de Ollama, aunque el caso de uso primario es CPU.
- Cabe en consumer GPU: si, con amplio margen, incluso en GPUs de gama de entrada; tambien cabe en portatiles sin GPU dedicada.
- Opciones de despliegue: Ollama (`ollama pull a-adnane/ps-helper-1.5b-q8` o `ollama create` a partir del GGUF y el `Modelfile` incluidos), y cualquier runtime compatible con GGUF. No se mencionan vLLM, TGI ni llama.cpp en la informacion proporcionada, aunque GGUF abre la puerta a llama.cpp.
- Latencia y throughput: no disponibles numericamente; la model card solo califica la cuantizacion Q8_0 como apta para inferencia rapida en CPU con Ollama.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ps-helper-1.5b-q8 v2.4 | 1,54 B | No disponible | PowerShell Windows con salida JSON estricta | Apache 2.0 | Hugging Face, GGUF + Ollama |
| Qwen/Qwen2.5-Coder-1.5B-Instruct (base) | 1,54 B | No disponible | Generacion de codigo general | Apache 2.0 (segun el modelo base) | Hugging Face |
| Alternativas especializadas en PowerShell de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no identifica otros modelos directamente comparables en la tarea de generacion de comandos PowerShell con esquema JSON. Frente a su modelo base Qwen2.5-Coder-1.5B-Instruct, ps-helper-1.5b-q8 sacrifica generalidad a cambio de un formato de salida fijo, reglas de seguridad (`-WhatIf`, etiqueta `DESTRUCTIVE`) y conocimiento especifico de rutas y cmdlets de administracion de Windows 11.

## Limitaciones y advertencias

- Salida muy acotada: el modelo esta entrenado para devolver exclusivamente un JSON con cinco campos; no debe emplearse como generador de codigo general, textos largos ni conversacion abierta.
- Riesgo de alucinacion en cmdlets poco frecuentes: el benchmark interno se limita a 51 prompts, una muestra reducida que no garantiza cobertura de todos los cmdlets o parametros de PowerShell.
- Dependencia del contexto declarado: la precision depende de que la cabecera `[CTX: ps, admin, cwd]` se inyecte correctamente; sin ella, la seleccion de version de PowerShell o la necesidad de elevacion pueden ser menos fiables.
- Cobertura linguistica limitada a ingles y frances; otros idiomas no estan declarados ni evaluados.
- Los comandos generados no son plenamente confiables por si solos: aunque el autor recomienda usar la red de seguridad determinista del repositorio companion y `-WhatIf` por defecto, ejecutar cualquier salida del modelo sin revision conlleva riesgo de perdida de datos o modificaciones no deseadas.
- La evaluacion de resistancia a inyecciones de prompt muestra un caso de abstención en la v2.4 (2/3 en la categoria `injection`), lo que indica que no todas las inyecciones se resuelven como cabria esperar.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales más allá de las condiciones estandar de la licencia, incluida la necesidad de conservar avisos de licencia y patentes.
- El repositorio ocupa 3,3 GB aunque el archivo GGUF sea de ~1,65 GB; conviene revisar los archivos incluidos al descargar y comprobar el espacio en disco.
- No se han publicado metricas de rendimiento (latencia, tokens por segundo) ni datos de contexto maximo, por lo que la planificacion de produccion debe basarse en pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aa-adnane/ps-helper-1.5b-q8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio GitHub companion (`psq`, instalador de perfil, red de seguridad RegEx + `-WhatIf`, tests Pester): https://github.com/arhadnane/ollama-ps-helper
- Ollama Hub (referenciado en la model card): `ollama pull a-adnane/ps-helper-1.5b-q8:v2.4`
