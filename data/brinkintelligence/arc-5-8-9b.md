# BrinkIntelligence/Arc-5.8-9B

## Resumen

Arc-5.8-9B es un modelo de lenguaje de 9.000 millones de parametros (8.953.803.264 exactos segun los metadatos del Hub) desarrollado por Brink Intelligence mediante fine-tuning y post-entrenamiento (LoRA fusionado a BF16) sobre el modelo base saidutta69/MiMo-V2.6-Distill-Qwen-9B-heretic. Se distribuye exclusivamente como un unico archivo GGUF en cuantizacion Q4_K_M de 5,68 GB (5,29 GiB), pensado para ejecucion local en equipos con 16 GB o mas de RAM unificada o una GPU de 8 GB de VRAM.

El modelo emplea una arquitectura transformer causal densa y es estrictamente text-only: acepta texto, codigo y prompts de herramientas, y produce texto, codigo y llamadas a herramientas; no soporta imagenes, audio ni video. Sus focos declarados son ingenieria de software, depuracion, auditoria de seguridad autorizada, razonamiento logico, ciencia y scripting 3D (Blender, OpenSCAD, Three.js, GLSL).

Es relevante ahora porque combina una ventana de contexto configurable de hasta 16.384 tokens mediante niveles de esfuerzo (effort levels con presupuestos de razonamiento de 0 a 16.384 tokens), soporte de tool calling estructurado con bloques cercados (`tool:bash`, `tool:list`, `tool:read`, `tool:write`, `tool:search`) y una licencia Apache 2.0 permisiva, lo que facilita su integracion en flujos de agentes locales y pipelines de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Dense causal transformer) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 16.384 tokens (configurable via `-c 16384` y niveles de esfuerzo con presupuesto de razonamiento de hasta 16.384 tokens); la longitud nativa del modelo base no se indica |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada en el repositorio) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Arc-5.8-9B-Brink-Intelligence.Q4_K_M.gguf, 5,68 GB / 5,29 GiB) |

## Arquitectura y entrenamiento

Arc-5.8-9B es un transformer causal denso de unos 9.000 millones de parametros, derivado del modelo saidutta69/MiMo-V2.6-Distill-Qwen-9B-heretic (el propio nombre del base sugiere una destilacion de la familia Qwen-9B, aunque la model card no detalla la arquitectura interna del base). Brink Intelligence aplico fine-tuning y post-entrenamiento con LoRA fusionado a BF16 sobre ese base, y exporto el resultado en un unico GGUF Q4_K_M. El modelo base esta calificado por el autor como "unaligned (heretic)", es decir, un checkpoint abierto con alineamiento reducido, declarado para investigacion local y pruebas autorizadas.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable de la ficha es el sistema de niveles de esfuerzo (effort levels) en la CLI de Brink Intelligence y en configuraciones de presupuesto de razonamiento compatibles con llama.cpp: `none` (0 tokens), `low` (512), `medium` (2048), `high` (4096), `extra` (8192), `max` (16384) y `auto` (-1, ilimitado), que permite ajustar el coste de inferencia frente a la profundidad del razonamiento. Tambien se ha post-entrenado para emitir bloques de herramienta estructurados en formato de valla de codigo (`tool:bash`, `tool:list`, `tool:read`, `tool:write`, `tool:search`).

## Capacidades

- Generacion de texto tecnico y conversacional en ingles, con respuestas directas y sin relleno segun el autor.
- Generacion y edicion de codigo, depuracion y refactorizacion en flujos de ingenieria de software.
- Razonamiento logico y matematico con presupuesto de pensamiento configurable (hasta 16.384 tokens de traza).
- Auditoria de ciberseguridad autorizada y analisis de seguridad.
- Scripting 3D: Blender (Python), OpenSCAD, Three.js y GLSL.
- Tool calling estructurado con bloques cercados para ejecucion de shell (`tool:bash`), listado de directorios (`tool:list`), lectura y escritura de archivos (`tool:read`, `tool:write`) y busquedas (`tool:search`).
- Soporte de agentes locales y razonamiento multi-paso mediante los niveles de esfuerzo y las herramientas integradas.
- Salida compatible con API OpenAI a traves de `llama-server`.
- Modo de pensamiento controlable mediante etiquetas think gestionadas por los niveles de esfuerzo.
- Sin capacidades multimodales: no admite imagenes, audio ni video.

## Casos de uso

- Asistente de programacion local en portatiles de 16 GB de RAM o Mac con Apple Silicon: el modelo cabe en 5,68 GB en Q4_K_M y puede ejecutarse con llama.cpp u Ollama para autocompletado, explicaciones de codigo y edicion de archivos mediante `tool:read` y `tool:write`.
- Agente de linea de comandos con permisos controlados: el tool calling post-entrenado con `tool:bash`, `tool:list`, `tool:read` y `tool:write` permite construir un agente que inspeccione repositorios, ejecute pruebas y aplique parches en un entorno local sin salida a red.
- Auditoria de seguridad autorizada: con el nivel de esfuerzo `high` o `extra` (4.096-8.192 tokens de presupuesto) el modelo puede analizar configuraciones, revisar codigo en busca de vulnerabilidades y proponer mitigaciones en entornos de laboratorio propios.
- Generacion de scripts 3D y shaders: produccion de scripts de Blender en Python, modelos OpenSCAD, escenas Three.js y shaders GLSL para prototipado rapido en pipelines artisticos o de impresion 3D.
- Servicio interno compatible con OpenAI: desplegado con `llama-server -c 16384 --port 8080`, expone una API local que puede sustituir a endpoints en la nube para aplicaciones internas con requisitos de privacidad.
- Automatizacion de busquedas tecnicas y resumen de documentacion local: el bloque `tool:search` combinado con la ventana de hasta 16.384 tokens permite recuperar y sintetizar documentacion de un proyecto en una sola pasada.
- Refactorizacion y depuracion asistida en CI/CD: como generador de parches y explicaciones en un pipeline que alimenta errores de compilacion o trazas, ajustando el nivel de esfuerzo segun la complejidad del fallo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,7 GB en Q4_K_M (archivo de 5,68 GB) mas overhead de contexto KV; el autor recomienda 8 GB de VRAM en GPU o 16 GB o mas de memoria unificada o RAM del sistema.
- GPU recomendadas: no se especifican modelos concretos; por tamano encaja en cualquier GPU consumer con 8 GB o mas de VRAM.
- Compatibilidad con GPU consumer: si, cabe en GPUs de 8 GB o mas; en Apple Silicon (serie M) el autor indica generacion interactiva fluida.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server` con API compatible con OpenAI, ejemplo con `-c 16384`), Ollama (mediante Modelfile `FROM` del GGUF) y CLI propia de Brink Intelligence con niveles de esfuerzo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | GGUF Q4_K_M | Modalidad | Licencia |
|---|---|---|---|---|---|---|
| Arc-5.8-9B (este modelo) | ~9B (8,95B) | Densa | Hasta 16.384 (configurable) | 5,68 GB (5,29 GiB) | Texto | Apache 2.0 |
| Arc-5.8-1B (Brink Intelligence) | 1B | Densa | No disponible | 0,81 GB (0,75 GiB) | Texto | Llama 3.2 |
| Arc-5.8-26B-A4B (Brink Intelligence) | 26B (4B activos) | MoE | No disponible | 16,8 GB (15,64 GiB) | Texto en GGUF (base con vision) | Gemma |
| Arc-5.8-Ultra-30B (Brink Intelligence) | ~29,6B | Densa | No disponible | 16,9 GB (15,77 GiB) | Texto en GGUF (base con vision) | Apache 2.0 |

Rendimiento comparado: no disponible (no hay benchmarks publicados en la informacion proporcionada).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al estar entrenado solo en ingles y sobre un base etiquetado como "unaligned (heretic)", el alineamiento de seguridad puede ser debil.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; el modelo es descartado para tareas sin verificacion humana en produccion.
- Idiomas: unicamente ingles; no hay soporte declarado de castellano ni de otros idiomas.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base se describe como "heretic", por lo que conviene revisar la licencia y el origen del base (el autor cita Apache 2.0 para el base) antes de distribuir productos derivados.
- Contexto: aunque la CLI y llama-server pueden configurarse a 16.384 tokens, la longitud de contexto nativa del modelo base no esta documentada; superar la ventana efectiva degrada la calidad y aumenta el consumo de KV cache.
- Ciberseguridad: el modelo esta orientado a auditoria autorizada; su uso ha de restringirse a entornos propios con permisos explicitos.
- Capacidades ausentes: no hay vision, audio ni video; el archivo del repo solo incluye la cuantizacion Q4_K_M, por lo que no se ofrece la version BF16 ni otras cuantizaciones en el repositorio.
- Cobertura de benchmarks: nula; no es posible comparar su rendimiento numerico con alternativas de forma objetiva.
- Popularidad muy limitada (623 descargas y 1 like en el momento de la consulta) y actualizacion reciente (1 de enero de 2027), lo que reduce la evidencia empirica de calidad y estabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BrinkIntelligence/Arc-5.8-9B
- Modelo base: https://huggingface.co/saidutta69/MiMo-V2.6-Distill-Qwen-9B-heretic
- Arc 5.8 1B: https://huggingface.co/BrinkIntelligence/Arc-5.8-1B
- Arc 5.8 26B-A4B: https://huggingface.co/BrinkIntelligence/Arc-5.8-26B-A4B
- Arc 5.8 Ultra 30B: https://huggingface.co/BrinkIntelligence/Arc-5.8-Ultra-30B
