# Mihai-LeanZero/Qwen3.8-27B-Atlassian-Q4-mlx

## Resumen

Qwen3.8-27B-Atlassian-Q4-mlx es una cuantizacion de 4 bits del modelo Qwen3.8-27B-Atlassian, un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.8-27B especializado en el ecosistema Atlassian (Forge, Jira, Confluence y Jira Service Management). Lo desarrolla LeanZero, consultora especializada en migraciones y gobernanza de Atlassian, y el modelo esta pensado para generar aplicaciones Forge completas, resolver dudas sobre APIs y construir manifiestos validos contra el esquema oficial.

El modelo parte de los pesos bf16 fusionados (adaptador LoRA integrado a precision completa) y se cuantiza con 4 bits y tamano de grupo 64, lo que reduce el peso a unos 15 GB segun mlx-lm. Incorpora una cabeza MTP (multi-token prediction) distribuida como fichero `mtp.safetensors` aparte. El identificador del repositorio indica 26.895.993.856 parametros reales en safetensors, es decir, aproximadamente 27B.

Es relevante porque demuestra un ciclo de entrenamiento con rejection sampling y validacion automatica (validador de manifiestos de Atlassian, allow-list de scopes y compilacion con `tsc` contra los tipos reales de `@forge/*`), ademas de fine-tuning anclado con penalizacion KL para evitar el olvido catastrofico. La version publicada es la release v0.5, cuantizada y evaluada integramente en un Apple Silicon Mac Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8), adaptador LoRA fusionado; cabeza MTP adicional |
| Parametros totales | 26.895.993.856 (~27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; evaluado con exito a 4k, 32k y 128k en la prueba de needle recall |
| Tipos de cuantizacion | 4 bits, group size 64 (via mlx-lm); existe version 8 bits del mismo modelo |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), mas `mtp.safetensors` para la cabeza MTP |

## Arquitectura y entrenamiento

El modelo base es un transformer Qwen3.8 de aproximadamente 27B parametros, ajustado con LoRA sobre el modelo Qwen/Qwen3.8-27B. El adaptador se entrena en seis rondas documentadas por el autor. La ronda 1 usa unos 3,7M tokens en dos epocas con doce apps Forge escritas por LeanZero, 175 manifiestos generados desde el esquema `@forge/manifest` 13.4, ejemplos de UI Kit (`@forge/react` 12), hechos extraidos de 1.820 secciones de documentacion de Forge, endpoints y scopes de las especificaciones OpenAPI de Jira, Jira Software, JSM, Assets, Admin y Confluence, 1.400 pares pregunta-respuesta y 220 hilos publicos de la Atlassian Developer Community, con un 7% de replay de codigo general.

Las rondas posteriores aplican rejection sampling: el modelo genera apps completas y solo se conservan las que pasan el validador de manifiestos, la allow-list de scopes y `tsc` contra los tipos reales. La ronda 6 (release v0.5) expande el adaptador de 16 bloques a rank 32 hasta los 32 bloques entrenables a rank 128 (de 47M a 400M parametros) y entrena 2.600 pasos sobre 7,5M tokens con un 20% de datos generales auto-destilados del modelo base. Emplea fine-tuning anclado con penalizacion KL sobre las predicciones top-32 de la ronda 5 en filas de conocimiento y del modelo base en filas generales, con learning rate 1e-5 y decaimiento coseno. Un experimento DPO sobre 743 pares pass/fail colapso el layout de ficheros (2 de 25 apps) y fue descartado.

## Capacidades

- Generacion de texto y codigo especializado en el stack Atlassian: apps Forge completas, manifiestos, modulos, UI Kit y funciones de backend.
- Conocimiento factual de endpoints y scopes de las APIs de Jira, Jira Software, JSM, Assets, Admin y Confluence.
- Generacion y correccion de manifiestos validos contra el esquema `@forge/manifest` 13.4 y el validador oficial.
- Razonamiento multi-paso con modo thinking (etiquetas think) activable y desactivable.
- Recuperacion en contexto largo: needle recall del 100% a 4k, 32k y 128k tokens.
- Capacidad de correccion iterativa: pares "fix-the-manifest" construidos a partir de errores reales del validador.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente autonomo: no disponible en la informacion proporcionada.
- Multilingue: solo ingles declarado.
- Vision y audio: no disponibles.

## Casos de uso

- Generacion de apps Forge desde un brief de una linea: el modelo produce el manifiesto y el codigo completo de la app; en las pruebas, 31,3 de 35 manifiestos pasan el validador y 30,0 de 35 apps compilan con `tsc` contra los tipos reales de `@forge/*`.
- Correccion automatica de manifiestos invalidos: dado un manifiesto que falla el validador con sus mensajes de error reales, el modelo reescribe el manifiesto corregido; se entreno con 362 y 439 pares de este tipo.
- Asistente de desarrollo en Jira y Confluence: responde preguntas sobre endpoints, scopes y modulos de Forge citando hechos extraidos de la documentacion oficial y de las especificaciones OpenAPI.
- Migraciones de Atlassian: ayuda a mapear configuraciones, permisos y estructuras entre instancias o productos, apoyandose en el conocimiento de las APIs de Admin, JSM y Confluence.
- Gobernanza de adjuntos en Confluence: genera y valida reglas y scripts para auditoria de adjuntos, alineado con el producto Sentinel Vault de LeanZero.
- Automatizacion de flujos en Jira Service Management: construye modulos de workflow, triggers programados y consumidores de colas, areas reforzadas en la ronda 5 con 439 ejercicios especificos.
- Despliegue local en Apple Silicon: al ocupar unos 15 GB en 4 bits, permite ejecutar el modelo en un Mac Studio para tareas de desarrollo sin depender de la nube.

## Benchmarks y rendimiento

| Prueba | Modelo (Q4) | Modelo 8 bits | Base sin ajustar |
|---|---|---|---|
| Sonda de identificadores Atlassian, thinking on (hechos antes de 2026-04) | 85% | 85% | 15% |
| Sonda de identificadores Atlassian, thinking on (hechos despues de 2026-04) | 15% | 15% | 23% |
| Sonda de identificadores Atlassian, thinking off, servido | 85% | no disponible | 31% |
| Concordancia con el teacher, top-1024 KLD | 0,0969 | 0,0339 | no aplica |
| Concordancia con el teacher, top-1 | 95,74% | 99,56% | no aplica |
| Forge shape tasks, manifiestos validos (de 35) | 31,3 | no disponible | 0 |
| Forge shape tasks, apps que compilan con tsc (de 35) | 30,0 | no disponible | 0 |
| Bucles genuinos (40 prompts x 4 patas) | 0 / 0 / 1 / 0 | no disponible | 2 / 1 / 3 / 4 |
| No terminacion | 38 / 30 / 35 / 13% | no disponible | 60 / 48 / 53 / 25% |
| Needle recall a 4k / 32k / 128k | 100% / 100% / 100% | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: unos 15 GB para los pesos en 4 bits segun mlx-lm, mas overhead de contexto y cache KV; con 128k de contexto la memoria adicional puede ser considerable.
- GPU recomendadas: Apple Silicon (el modelo esta en formato MLX y se entreno y evaluo en un Mac Studio); no se documenta soporte para CUDA.
- Cabe en GPU de consumo: si, en Apple Silicon con memoria unificada de 32 GB o superior; no aplica a GPUs NVIDIA consumer por el formato MLX.
- Opciones de despliegue: mlx-lm y el fork Rapid-MLX de LeanZero (engine wheel `leanzero_engine-0.14.3+lz.29`); no se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27B-Atlassian-Q4-mlx | ~27B | no disponible (probado a 128k) | Atlassian / Forge | apache-2.0 | MLX safetensors 4 bits |
| Qwen3.8-27B-Atlassian (8 bits) | ~27B | no disponible | Atlassian / Forge | apache-2.0 | MLX safetensors 8 bits |
| Qwen/Qwen3.8-27B (base) | ~27B | no disponible | Generalista | no disponible | safetensors |

No se dispone de datos de benchmarks de modelos de proposito general comparables en la informacion proporcionada; la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- Solo declara soporte de ingles; el rendimiento en castellano no esta evaluado.
- La sonda de identificadores sobre hechos posteriores a 2026-04 cae al 15% (frente al 23% del base), lo que indica conocimiento desactualizado o degradado en informacion reciente.
- El modelo 4 bits pierde precision respecto al 8 bits: KLD top-1024 de 0,0969 frente a 0,0339 y top-1 de 95,74% frente a 99,56%.
- Tasa de no terminacion elevada en la bateria de bucles (hasta 38% en una de las patas de muestreo), aunque inferior al base; conviene fijar limites de tokens y detectores de bucle en produccion.
- Riesgo de alucinacion en APIs, scopes y endpoints no cubiertos por el corpus de entrenamiento; validar siempre los manifiestos con el validador oficial y compilar contra los tipos reales.
- El ajuste se centro en Forge, Jira, JSM y Confluence; otros productos Atlassian pueden estar peor cubiertos.
- Licencia apache-2.0, que permite uso comercial, pero el modelo base Qwen3.8-27B puede tener condiciones adicionales que conviene revisar.
- Formato MLX: el despliegue en infraestructura NVIDIA requiere conversion previa.
- El autor documenta que la ronda 4 no alcanzo el umbral de publicacion (14 de 25 apps frente al 20/20 exigido) y fue descartada; la release v0.5 corresponde a la ronda 6.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mihai-LeanZero/Qwen3.8-27B-Atlassian-Q4-mlx
- Pagina del proyecto Atlassian models de LeanZero: https://leanzero.net/portfolio/atlassian-models
- LeanZero: https://leanzero.net
- CogniRunner: https://leanzero.net/portfolio/cognirunner
- Sentinel Vault: https://leanzero.net/portfolio/sentinel-vault
- LeanZero Management: https://leanzero.net/portfolio/leanzero-management
- Servicios de migraciones Atlassian: https://leanzero.net/services/atlassian-migrations
- Engine wheel Rapid-MLX: https://downloads.leanzero.net/engine/leanzero_engine-0.14.3%2Blz.29-py3-none-any.whl
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
