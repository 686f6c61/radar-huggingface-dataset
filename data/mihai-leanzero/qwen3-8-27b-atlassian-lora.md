# Mihai-LeanZero/Qwen3.8-27B-Atlassian-lora

## Resumen

Qwen3.8-27B-Atlassian-lora es un adaptador LoRA de rango 128 sobre 32 bloques del modelo base Qwen/Qwen3.8-27B, desarrollado por LeanZero (Mihai-LeanZero) para especializar el modelo en el ecosistema Atlassian: Forge, Jira, Jira Service Management (JSM), Assets, Admin y Confluence. El adaptador pesa aproximadamente 1602 MB y se distribuye en formato MLX para su uso con mlx-lm o el fork Rapid-MLX del autor, sobre una base cuantizada a 8 bits.

El problema que resuelve es la falta de conocimiento fiable y actualizado del modelo base sobre las APIs, manifiestos y convenciones de la plataforma Atlassian. El adaptador se entrena con documentación oficial, especificaciones OpenAPI, pares pregunta-respuesta verificados y aplicaciones Forge reales validadas, con el objetivo de generar aplicaciones Forge completas a partir de un brief de una línea que pasen el validador oficial de Atlassian y compilen con TypeScript.

Es relevante ahora porque demuestra una metodología de ajuste fino con rejection sampling, anclaje KL y evaluación contra el validador real de Atlassian, publicada con métricas medibles. La release actual es la v0.5 (round 6), con licencia Apache 2.0, y está orientada exclusivamente a inglés. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Qwen3.8-27B; rank 128, escala 2.0, 32 de 64 bloques, todos los módulos lineales |
| Parametros totales | Aproximadamente 400M parámetros del adaptador (frente a 47M en la ronda 5); el modelo base Qwen3.8-27B no se detalla en la información disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 128k tokens evaluados (needle recall 100% a 4k, 32k y 128k) |
| Tipos de cuantizacion | Base en 8 bits (MLX); el adaptador se aplica sobre la base Q8 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (adaptador LoRA); base en MLX Q8 |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3.8-27B, un transformer del que no se detallan en la información disponible el número de parámetros totales ni la composición exacta de capas. El LoRA tiene rango 128, escala 2.0 y cubre los 32 bloques entrenables (de 64) con todos los módulos lineales, sumando unos 400M parámetros. Se entrenó y cuantizó con mlx-lm y mlx-node, y se sirvió y evaluó con el fork Rapid-MLX del autor sobre un Apple Silicon Mac Studio.

El entrenamiento pasó por seis rondas. La ronda 1 usó aproximadamente 3,7M tokens en dos épocas: doce apps Forge de LeanZero, 175 manifiestos generados del esquema @forge/manifest 13.4 validados con el validador de Atlassian, ejemplos de UI Kit de @forge/react 12, hechos de 1.820 secciones de documentación Forge, endpoints y scopes de las especificaciones OpenAPI de Jira, Jira Software, JSM, Assets, Admin y Confluence, 1.400 pares QA verificados y 220 hilos de la Atlassian Developer Community, con un 7% de replay de código general. Las rondas 3, 4 y 5 incorporaron rejection sampling con puertas de validación (validador de manifiestos, allow-list y tsc), drills por tipo de módulo y pares de corrección de manifiestos fallidos. La ronda 6 (release actual) expandió el adaptador de 16 bloques a rango 32 a los 32 bloques con rango 128 y entrenó 2.600 pasos (1,07 épocas) sobre 7,5M tokens, con fuentes de endpoints y respuestas de comunidad sin límite (3.813 y 1.748 filas), un 20% de filas de auto-destilación del propio base sobre 2.700 prompts humanos, y anclaje KL a las top-32 predicciones del modelo de la ronda 5 en filas de conocimiento y al base en filas generales, con learning rate 1e-5 y decaimiento coseno. Un experimento DPO sobre 743 pares pass/fail colapsó el layout de archivos (2 de 25) y fue descartado.

## Capacidades

- Generación de texto especializada en el ecosistema Atlassian: Forge, Jira, JSM, Assets, Admin y Confluence.
- Generación de aplicaciones Forge completas a partir de un brief de una línea, con manifiestos que pasan el validador oficial de Atlassian y compilan contra los tipos reales de @forge/*.
- Conocimiento de endpoints y scopes de las APIs de Atlassian extraído de las especificaciones OpenAPI.
- Corrección de manifiestos Forge a partir de mensajes de error del validador.
- Soporte de UI Kit (@forge/react 12) con ejemplos que compilan contra las definiciones de tipo reales.
- Recuperación en contexto largo: needle recall del 100% a 4k, 32k y 128k tokens.
- Modo thinking activable y desactivable (etiquetas think); el autor reporta métricas con thinking on y off.
- Capacidad de código general mantenida mediante replay (7% en la ronda 1, 20% de filas generales auto-destiladas en la ronda 6).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Generación de aplicaciones Forge en producción: dado un brief de una línea, el adaptador produce una app completa con manifiesto validado y código que compila contra los tipos de @forge/*; el autor reporta 31,3 de 35 manifiestos válidos y 30,0 de 35 apps compilando con tsc.
- Asistente de desarrollo para Jira y JSM: responder consultas sobre endpoints, scopes y permisos usando el conocimiento extraído de las especificaciones OpenAPI, con una sonda de identificadores Atlassian que alcanza el 85% frente al 15% del base en hechos anteriores a 2026-04.
- Corrección automática de manifiestos: el modelo se entrenó con pares fix-the-manifest construidos a partir de fallos reales del validador, usando los mensajes reales como prompt, lo que permite integrarlo en un paso de reparación dentro de un pipeline de CI.
- Migraciones de Atlassian: apoyar tareas de migración entre instancias y productos (Jira, Confluence, JSM) con conocimiento de esquemas, módulos y scopes, alineado con el servicio de migraciones de LeanZero.
- Gobernanza de adjuntos en Confluence: asistir en la clasificación y el tratamiento de adjuntos conforme a políticas, dado el conocimiento del modelo sobre la API de Confluence y sus permisos.
- Automatización de flujos de trabajo en Jira: generar validadores de workflow, post-functions, consumidores de colas y triggers programados, tipos de módulo reforzados específicamente en la ronda 5.
- Despliegue local en Apple Silicon: servir el adaptador con mlx-lm o Rapid-MLX en un Mac Studio con base Q8, sin depender de GPUs de datacenter, para equipos que trabajan con datos internos de Atlassian.
- Evaluación de contexto largo en documentación: aprovechar el recall del 100% a 128k tokens para consultar grandes volúmenes de documentación Forge (4.117 secciones usadas como material de lectura en la ronda 3) en una sola ventana.

## Benchmarks y rendimiento

| Prueba | Modelo ajustado | Base sin ajustar |
|---|---|---|
| Sonda de identificadores Atlassian, hechos antes de 2026-04 (thinking on) | 85% | 15% |
| Sonda de identificadores Atlassian, hechos después de 2026-04 (thinking on) | 15% | 23% |
| Sonda de identificadores Atlassian, servido con thinking off | 85% / 31% | No disponible |
| Forge shape tasks: manifiestos que pasan el validador de Atlassian (media de 3 muestras por brief) | 31,3 de 35 | 0 en su mejor modo |
| Forge shape tasks: apps completas que compilan con tsc contra tipos @forge/* | 30,0 de 35 | 0 |
| Looping battery: bucles genuinos (40 prompts x 4 patas de muestreo, 2048 tokens) | 0 / 0 / 1 / 0 | 2 / 1 / 3 / 4 |
| Looping battery: no terminación | 38 / 30 / 35 / 13% | 60 / 48 / 53 / 25% |
| Needle recall a 4k / 32k / 128k | 100% / 100% / 100% | No disponible |
| Loop leg a 32k (bucles genuinos, no terminados de 4) | 0 / 4 | 0 / 4 |
| Loop leg a 128k (bucles genuinos, no terminados de 4) | 0 / 4 | 1 / 4 |
| Validation loss en el conjunto held-out limpio (130 filas) | 1,011 en el paso 2500 | 1,326 (ronda 5) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el modelo base completo; el adaptador ocupa aproximadamente 1602 MB en disco y se suma a la base Q8 en memoria.
- El autor entrenó, cuantizó, sirvió y evaluó todo en un único Apple Silicon Mac Studio, lo que indica que el despliegue está pensado para memoria unificada de Apple Silicon, no para GPUs discretas.
- GPU recomendadas: no disponible; no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible; el formato MLX está orientado a Apple Silicon.
- Opciones de despliegue: mlx-lm (resuelve adaptadores solo desde carpeta local, por lo que hay que descargarlo primero) y el fork Rapid-MLX de LeanZero (engine wheel leanzero_engine-0.14.3+lz.29). No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Atlassian-lora (este) | ~400M de adaptador sobre Qwen3.8-27B | 128k evaluados | Atlassian (Forge, Jira, JSM, Confluence) | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen3.8-27B (base) | No disponible en la información | No disponible | General | No disponible en la información | Hugging Face |
| Qwen3.8-27B-Atlassian-Q8-mlx | Base Qwen3.8-27B + adaptador integrado | 128k evaluados | Atlassian | Apache 2.0 | Hugging Face, MLX Q8 |
| Qwen3.8-27B-Atlassian-Q8-base-mlx | Base Qwen3.8-27B en Q8 | No disponible | General (base para adaptadores) | Apache 2.0 | Hugging Face, MLX Q8 |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría (adaptadores LoRA especializados en Atlassian) en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta soporte multilingüe.
- El conocimiento de hechos posteriores a 2026-04 es débil: la sonda de identificadores cae al 15% frente al 23% del base, es decir, el ajuste puede degradar ligeramente el conocimiento reciente.
- Riesgo de alucinación en APIs y scopes no cubiertos por el corpus de entrenamiento; las respuestas deben validarse contra el validador y las especificaciones oficiales.
- El adaptador requiere descarga en carpeta local para mlx-lm; no se resuelve directamente desde el Hub.
- Dependencia del fork Rapid-MLX para las métricas servidas; el comportamiento con otras pilas de inferencia no está documentado.
- El experimento DPO colapsó el layout de archivos (2 de 25), lo que indica sensibilidad al método de alineación; la receta final usa anclaje KL.
- La ronda 4 no se publicó por quedar por debajo del umbral de 20/20 apps completas, lo que sugiere variabilidad entre rondas.
- Uso comercial permitido por Apache 2.0, pero sin garantías del autor sobre exactitud de las APIs generadas.
- Repositorio con 0 descargas y 0 likes: sin validación independiente por parte de la comunidad.
- No se documentan capacidades de tool calling, agentes, visión ni audio, por lo que no deben asumirse en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mihai-LeanZero/Qwen3.8-27B-Atlassian-lora
- Página del autor con el write-up completo: https://leanzero.net/portfolio/atlassian-models
- LeanZero: https://leanzero.net
- CogniRunner: https://leanzero.net/portfolio/cognirunner
- Sentinel Vault: https://leanzero.net/portfolio/sentinel-vault
- LeanZero Management: https://leanzero.net/portfolio/leanzero-management
- Servicios de migraciones Atlassian: https://leanzero.net/services/atlassian-migrations
- Engine wheel de Rapid-MLX: https://downloads.leanzero.net/engine/leanzero_engine-0.14.3%2Blz.29-py3-none-any.whl
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Base Q8 para adaptadores: https://huggingface.co/Mihai-LeanZero/Qwen3.8-27B-Atlassian-Q8-base-mlx
- Versión integrada Q8: https://huggingface.co/Mihai-LeanZero/Qwen3.8-27B-Atlassian-Q8-mlx
