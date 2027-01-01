# BrinkIntelligence/Arc-5.8-1B

## Resumen

Arc 5.8 1B es un modelo de lenguaje de 1.235 millones de parametros desarrollado por Brink Intelligence, resultado de un proceso de ajuste fino y post-entrenamiento sobre `saidutta69/Llama-3.2-1B-Instruct-heretic`, un derivado "heretic" (sin alineacion) de Llama 3.2 1B Instruct de Meta. Se distribuye unicamente en formato GGUF cuantizado en Q4_K_M (0,81 GB), pensado para equipos con poca RAM, entornos sin GPU y flujos de trabajo locales basados en terminal.

El modelo esta orientado a generacion de codigo, scripting, redes, ciencia, pruebas de seguridad autorizadas y llamadas estructuradas a herramientas. Su propuesta principal es la concision: el post-entrenamiento elimina muletillas, avisos legales y texto repetitivo, entregando respuestas directas. Incluye niveles de esfuerzo configurables ("effort levels") que controlan el presupuesto de razonamiento desde 0 hasta 16.384 tokens.

Es relevante ahora por su huella minima (aproximadamente 2 GB de RAM en total) y su soporte de tool calling estructurado con bloques cercados (`tool:bash`, `tool:list`, `tool:read`, `tool:write`, `tool:search`), lo que permite construir agentes locales sencillos sin infraestructura de servidor. Su licencia es la Meta Llama 3.2 Community License y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso |
| Parametros totales | 1.235.814.432 (aproximadamente 1B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (valor usado en el ejemplo de `llama-server`; no se especifica en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M (0,81 GB / 0,75 GiB) |
| Idiomas soportados | Ingles |
| Licencia | Meta Llama 3.2 Community License (`llama3.2`) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Arc 5.8 1B es un transformer causal denso de 1B parametros, heredado directamente de la arquitectura Llama 3.2 1B. Brink Intelligence realiza un ajuste fino y post-entrenamiento sobre la variante `heretic` de `saidutta69/Llama-3.2-1B-Instruct-heretic`, que elimina parcialmente la alineacion del modelo original de Meta. La model card describe un "refinamiento quirurgico anti-verbosidad" aplicado en el post-entrenamiento.

No se publican detalles sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO. Tampoco se documenta ninguna innovacion arquitectonica propia: la contribucion de Brink Intelligence se limita al ajuste fino y la exportacion a GGUF. El modelo reside en un unico archivo Q4_K_M de 0,81 GB.

## Capacidades

- Generacion de texto en ingles con estilo directo y conciso, sin muletillas ni avisos legales.
- Generacion y edicion de codigo y scripts (la card menciona coding y scripting como areas de foco).
- Redaccion de comandos de terminal y tareas de redes (por ejemplo, comprobar puertos en localhost).
- Llamadas estructuradas a herramientas mediante bloques cercados: `tool:bash`, `tool:list`, `tool:read`, `tool:write`, `tool:search`.
- Niveles de esfuerzo configurables en la CLI de Brink Intelligence y en `llama.cpp`: `auto` (sin limite), `none` (0 tokens), `low` (512), `medium` (2048), `high` (4096), `extra` (8192) y `max` (16384).
- Capacidades basicas de razonamiento y matemáticas derivadas del modelo base, sin benchmarks publicados.
- Solo entrada y salida de texto; no soporta imagenes, audio ni video.
- No se documenta soporte de streaming de pensamiento ni modo de "thinking" estructurado; los niveles de esfuerzo actuan como presupuesto de razonamiento.

## Casos de uso

- Automatizacion de terminal en local: ejecutar el modelo via `llama-cli` o `llama-server` con el bloque `tool:bash` para que genere comandos de shell concretos (escaneo de puertos, gestion de ficheros), adecuado porque el modelo cabe en sistemas con 2 GB de RAM y emite bloques directamente interpretables.
- Asistente de programacion en equipos antiguos: uso con `llama.cpp` o Ollama en portatiles sin GPU para generar, completar y depurar scripts Python o Bash, limitando el esfuerzo a `low` o `medium` para mantener baja la latencia.
- Agente local de gestion de ficheros: combinacion de `tool:list`, `tool:read` y `tool:write` para crear o sobrescribir ficheros con el formato `path`, `<<<CONTENT>>>`, `content`, util en tareas de refactorizacion o limpieza de directorios.
- Pruebas de seguridad autorizadas en laboratorio: la card menciona explicitamente "authorized security testing" como area de foco, por lo que puede usarse para generar payloads de prueba y comandos de reconocimiento en entornos controlados, con base "heretic" sin alineacion.
- Pipelines de automatizacion con API local OpenAI-compatible: usar `llama-server --port 8080 -c 8192` como endpoint local para llamadas programaticas (tags `endpoints_compatible`), adecuado cuando no hay acceso a APIs en la nube.
- Busqueda y recuperacion de informacion en flujos de agente: mediante `tool:search` para lanzar consultas y combinar respuestas concretas, con el nivel `extra` o `max` si la tarea requiere trazas de verificacion largas.
- Generacion de documentacion y explicaciones tecnicas concisas: el ajuste anti-verbosidad reduce el token output, util para resumenes en terminales o asistentes de chat integrados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M (0,81 GB de pesos): aproximadamente 1,2-1,5 GB considerando overhead; la card recomienda unos 2 GB de RAM totales como margen.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) ejecuta el modelo con margen amplio; tambien cabe en iGPUs y en aceleradores modestos. No se aportan datos de throughput en A100 o H100, pero el modelo esta disenado para entornos CPU-only.
- Cabe en GPU consumer (RTX 3050, RTX 4060, GTX 1060 y superiores) y en sistemas con CPU y 2 GB de RAM libre.
- Opciones de despliegue documentadas: `llama.cpp` (`llama-cli`, `llama-server` con API OpenAI-compatible en el puerto 8080), Ollama (`Modelfile` con `FROM` el GGUF) y la CLI de Brink Intelligence. No se documenta vLLM ni TGI, aunque al ser un GGUF de 1B tambien podria ejecutarse en frameworks compatibles con Llama 3.2.
- Latencia y throughput estimados: no disponibles; la card no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| Arc 5.8 1B | 1B (denso) | 8.192 (segun ejemplo de la card) | Llama 3.2 Community | GGUF Q4_K_M (0,81 GB) | Post-entrenado por Brink Intelligence, base "heretic" |
| Arc 5.8 9B | 9B (denso) | No disponible | Apache 2.0 | GGUF Q4_K_M (5,68 GB) | Misma familia, mayor capacidad, misma modalidad texto |
| Llama 3.2 1B Instruct (Meta) | 1B (denso) | 128K en la arquitectura original; no confirmado para esta variante | Llama 3.2 Community | SAFETENSORS, GGUF, varios | Modelo oficial con alineacion; el Arc 5.8 parte de una variante heretic |
| saidutta69/Llama-3.2-1B-Instruct-heretic | 1B | No disponible | Licencia del modelo base (Llama 3.2) | No disponible | Modelo base directo de Arc 5.8 |

Los benchmarks comparativos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Base "heretic" sin alineacion: la card advierte explicitamente de que el modelo parte de un peso abierto "unaligned" y esta pensado para investigacion local y pruebas autorizadas; puede producir contenido no filtrado, algo critico en produccion.
- Idioma: solo ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion: un modelo de 1B presenta alta probabilidad de errores facticos; las respuestas concisas no son verificacion de correccion.
- Sesgos: al derivar de Llama 3.2 y eliminar la alineacion, los sesgos del modelo original pueden amplificarse.
- Licencia: Meta Llama 3.2 Community License. No es licencia abierta tipo Apache o MIT; pueden existir restricciones para uso comercial (revision de la licencia de Meta). Se debe confirmar con el texto legal antes de desplegar en producto.
- Contexto: la card no declara la longitud de contexto oficial; el ejemplo de `llama-server` usa `-c 8192`, pero no se garantiza como maximo.
- Cuantizacion unica: solo se distribuye Q4_K_M, por lo que no se puede evaluar la variacion de calidad por cuantizacion.
- Los niveles de esfuerzo dependen de implementaciones que respeten los presupuestos de razonamiento en `llama.cpp`; en otros motores como vLLM o TGI el comportamiento puede diferir y no esta documentado.
- Sin benchmarks: no existen datos publicados de MMLU, HumanEval, GSM8K ni similares, lo que dificulta evaluar rendimiento frente a modelos de 1B de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/BrinkIntelligence/Arc-5.8-1B
- Modelo base: https://huggingface.co/saidutta69/Llama-3.2-1B-Instruct-heretic
- Arc 5.8 9B: https://huggingface.co/BrinkIntelligence/Arc-5.8-9B
- Arc 5.8 26B-A4B: https://huggingface.co/BrinkIntelligence/Arc-5.8-26B-A4B
- Arc 5.8 Ultra 30B: https://huggingface.co/BrinkIntelligence/Arc-5.8-Ultra-30B
