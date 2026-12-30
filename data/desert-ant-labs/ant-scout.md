# desert-ant-labs/ant-scout

## Resumen

Desert Ant Scout es un modelo de acompanamiento compacto de 2B parametros desarrollado por Desert Ant Labs, afinado a partir de Qwen/Qwen3.5-2B (Apache-2.0) y distribuido en un formato propio de 4 bits denominado NL4 con extension `.antk`. Su proposito no es la conversacion general ni el razonamiento primario, sino actuar como modelo auxiliar junto a un modelo local mayor dentro de la CLI Desert Ant: condensa salidas ruidosas de herramientas antes de que consuman la ventana de contexto principal, repara anclas de edicion cuando una modificacion de fichero se desvia y audita los cambios finales del espacio de trabajo contra reglas y requisitos.

El modelo se ejecuta en proceso bajo demanda en macOS, Linux y Windows sobre Apple silicon, NVIDIA CUDA, Vulkan y CPU, sin necesidad de servidor ni puerto dedicado. Su peso compilado ocupa 1,10 GB y declara una ventana de contexto por defecto de 32.768 tokens, con maximo nativo de 262.144 tokens. Es relevante ahora porque los flujos de agentes locales con modelos de contexto largo desperdician gran parte de la ventana en salidas de herramientas (logs, diffs, listados) y fallan en tareas de edicion precisa; un modelo pequeno especializado que filtra y audita reduce ese coste sin sacrificar el modelo principal.

La ficha se basa exclusivamente en la informacion publicada en el repositorio de Hugging Face y en la model card; los datos no declarados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-2B; detalles internos no disponibles |
| Parametros totales | 2B (clase 2B, segun modelo base Qwen/Qwen3.5-2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens por defecto en servicio; 262.144 tokens maximos nativos |
| Tipos de cuantizacion | 4-bit NL4 (formato `.antk` compilado, 1,10 GB) |
| Idiomas soportados | Multilingue (evaluado en 32 idiomas y 9 familias de escritura) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.antk` (runtime 4-bit NL4); tokenizer.json y tokenizer_config.json incluidos |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B de Alibaba Cloud bajo licencia Apache-2.0 y ha sido afinado por Desert Ant Labs y convertido a pesos 4-bit NL4 en formato `.antk`, con verificacion SHA-256 en la descarga por parte de la CLI. La model card no detalla la arquitectura interna (atencion, capas, dimensiones) ni el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

Lo que si se documenta es el regimen de evaluacion y el diseno funcional: el modelo se ha especializado en cinco tareas concretas (condensacion de salidas de herramientas, recuperacion de anclas de edicion, auditoria de checks independientes, notas de traspaso y planificacion de tareas) sobre un conjunto de 960 ejemplos retenidos repartidos en 32 idiomas y 9 familias de escritura, con un balance 50/50 entre casos limpios y defectuosos en la tarea de auditoria. La decodificacion empleada en las mediciones es "plain 4-bit NL4 decode".

## Capacidades

- Condensacion de salidas de herramientas: resume logs, diffs y listados ruidosos antes de que ocupen la ventana del modelo principal.
- Recuperacion de anclas de edicion: corrige anclas exactas cuando una edicion de fichero se desvia del objetivo.
- Auditoria de checks independiente: revisa cambios finales del espacio de trabajo contra reglas y requisitos, con casos limpios y defectuosos.
- Generacion de notas de traspaso (handover) entre pasos o sesiones.
- Planificacion de tareas (tasking) dentro de flujos de CLI.
- Soporte multilingue declarado y evaluado en 32 idiomas y 9 familias de escritura.
- Entrada exclusivamente de texto; no se declara vision, audio ni modo de razonamiento extendido.
- No se documenta soporte de tool calling o function calling generico fuera de su rol especifico en la CLI Desert Ant.
- Ejecucion en proceso bajo demanda dentro de la CLI, con carga y descarga controlables (`/scout`, `/scout off`, `--no-scout`, variable `DESERTANT_NO_SCOUT=1`).
- Modo servidor compartido (`da serve ant-scout`) para reutilizar una instancia entre varias sesiones de terminal.

## Casos de uso

- Condensacion de salidas de herramientas en sesiones de agente: el modelo resume logs, diffs y listados antes de que entren en la ventana del modelo principal, lo que permite mantener sesiones largas con modelos de 32K o 128K sin agotar el contexto.
- Reparacion de ediciones de fichero: cuando una edicion generada por el modelo principal produce un ancla que no coincide con el fichero real, Scout recalcula el ancla exacta y evita fallos de aplicacion en pipelines de edicion automatizada.
- Auditoria de cambios antes de commit: Scout revisa el conjunto de cambios del espacio de trabajo contra reglas y requisitos declarados, con una tasa del 100,0% en la tarea de check audit segun la evaluacion publicada.
- Notas de traspaso entre sesiones: genera resumenes estructurados del estado del trabajo para retomar tareas en otra terminal o tras reiniciar el modelo principal.
- Planificacion de tareas en CLI: descompone una peticion en pasos ejecutables dentro de `da run --dir <carpeta>`, con una tasa del 100,0% en la tarea de tasking de la evaluacion.
- Despliegue en portatil o estacion de trabajo sin GPU dedicada: al ejecutarse sobre CPU, Vulkan o Apple silicon con 1,10 GB de pesos, permite usar el flujo de agente en equipos donde no cabe un segundo modelo grande.
- Servidor compartido en equipos de desarrollo: `da serve ant-scout --port 18438 --context 32768` expone una unica instancia para varias sesiones, reduciendo el consumo de memoria agregado.

## Benchmarks y rendimiento

Evaluacion sobre 960 ejemplos retenidos en 32 idiomas y 9 familias de escritura:

| Modelo | Condensacion (192) | Recuperacion de edicion (192) | Auditoria de checks (192) | Handover (192) | Tasking (192) | Global (960) |
|---|---:|---:|---:|---:|---:|---:|
| Desert Ant Scout (1,10 GB, 4-bit NL4) | 99,5% | 99,5% | 100,0% | 100,0% | 100,0% | 99,8% |
| Qwen3.5-4B (base) | 31,2% | 49,5% | 51,6% | 0,0% | 9,9% | 28,4% |
| Qwen3.5-2B (base) | 28,1% | 21,9% | 53,1% | 0,0% | 0,0% | 20,6% |

Tasas de exito extremo a extremo con la CLI Desert Ant (Ant Stride) sobre Multilingual Public Docs (60 tareas, modelos primarios en 4 bits estandar, decodificacion plana):

| Modelo y contexto | Modelo solo | Goose | Ant Stride + Desert Ant Scout |
|---|---:|---:|---:|
| Muse Glimmer 1.5 (128K) | 55/60 (91,7%) | 49/60 (81,7%) | 57/60 (95,0%) |
| Muse Glimmer 1.5 (32K) | 52/60 (86,7%) | 53/60 (88,3%) | 59/60 (98,3%) |
| Qwen4 35B-A3B (128K) | 41/60 (68,3%) | 47/60 (78,3%) | 55/60 (91,7%) |
| Inkling-2-Mini (128K) | 40/60 (66,7%) | 36/60 (60,0%) | 57/60 (95,0%) |

Rendimiento y memoria medidos en un Mac mini M6 de 32 GB con `da serve` a 32K de contexto:

| Metrica | Valor |
|---|---:|
| Tamano del fichero de pesos | 1,10 GB |
| Velocidad de decodificacion (Mac mini M6, 32 GB, 32K contexto) | 199,6 tok/s |
| Contexto por defecto en servicio | 32.768 tokens |
| Contexto nativo maximo | 262.144 tokens |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,10 GB de pesos en 4-bit NL4, mas overhead de runtime y cache KV; el overhead exacto no esta disponible.
- GPU recomendadas: no se especifican modelos concretos; la model card declara soporte para Apple silicon, NVIDIA CUDA, Vulkan y CPU.
- Cabe en GPU de consumo: si, dado el tamano de 1,10 GB; no se detallan modelos concretos de RTX.
- Plataformas: macOS, Linux y Windows.
- Opciones de despliegue: CLI Desert Ant (`da chat`, `da run`, `da pull ant-scout`) y servidor compartido `da serve ant-scout --port 18438 --context 32768 --no-open --no-ui --no-dir`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 199,6 tok/s en Mac mini M6 de 32 GB a 32K de contexto con decodificacion 4-bit NL4 plana. No se publican cifras para CUDA, Vulkan o CPU.
- Requisito de memoria: la CLI carga Scout en proceso solo cuando detecta margen de memoria libre suficiente por encima del modelo principal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Desert Ant Scout | 2B (4-bit NL4, 1,10 GB) | 32K por defecto, 262K maximo | Modelo auxiliar especializado para CLI de agentes | Apache-2.0 | Hugging Face y CLI Desert Ant |
| Qwen3.5-2B (base) | 2B | No disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4B | No disponible | Modelo generalista | No disponible | Hugging Face |

En la evaluacion propia de Desert Ant Labs, Scout obtiene un 99,8% global frente al 20,6% de Qwen3.5-2B y el 28,4% de Qwen3.5-4B en las cinco tareas especializadas. Esta comparacion es interna al fabricante y no se ha contrastado con terceros. No se dispone de datos de benchmarks generales que permitan comparar capacidades fuera de ese regimen.

## Limitaciones y advertencias

- Modelo de proposito estrecho: la propia model card indica que no es un modelo de chat general ni de razonamiento primario; usarlo fuera de su rol produce resultados no evaluados.
- Dependencia de la CLI Desert Ant: el formato `.antk` y el runtime no tienen SDK para Android, iOS ni JavaScript, y no se documenta compatibilidad con otros motores de inferencia.
- Estado beta: la version publicada es v0.1.0 y la model card marca el estado como Beta.
- Riesgo de alucinacion: no se publican tasas de alucinacion ni evaluaciones fuera del conjunto de 960 ejemplos; las tareas de auditoria y handover con un 100,0% declarado proceden de una evaluacion del fabricante con balance controlado 50/50.
- Cobertura linguistica: se declara multilingue y evaluado en 32 idiomas, pero no se detalla el reparto por idioma ni el rendimiento por lengua individual.
- Sesgos: no se documentan sesgos conocidos ni analisis de seguridad.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-2B y la dependencia del runtime propietario de la CLI.
- Contexto: el maximo nativo es de 262.144 tokens, pero la configuracion por defecto en servicio es de 32.768; superar el valor por defecto requiere configuracion explicita.
- Datos de hardware limitados: las cifras de velocidad solo cubren Apple silicon; no hay mediciones publicadas en CUDA, Vulkan ni CPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/desert-ant-labs/ant-scout
- Pesos v0.1.0: https://huggingface.co/desert-ant-labs/ant-scout/tree/v0.1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Instalacion de la CLI (macOS y Linux): https://desertant.com/install.sh
- Instalacion de la CLI (Windows): https://desertant.com/install.ps1
