# jamesedit/qwen3.5-4b-hermes-agent-GGUF

## Resumen

`jamesedit/qwen3.5-4b-hermes-agent-GGUF` es un modelo de 4B parámetros derivado de Qwen3.5-4B, publicado en formato GGUF y ajustado específicamente para flujos agénticos de NousResearch Hermes Agent. El autor, jamesedit, ha construido el modelo partiendo de su propio `qwen3.5-4b-opencode-agent` mediante un pipeline de post-entrenamiento en dos etapas (SFT con DoRA+rsLoRA+LoRA+ y RLVR con GSPO, Dr. GRPO y SDPO) y lo distribuye en cuatro ficheros GGUF con cuantizaciones dinámicas.

El modelo cubre las 22 herramientas principales de Hermes Agent y las tres herramientas de puente de herramientas diferidas de la versión v1.1.1 (`tool_search`, `tool_describe`, `tool_call`), conserva el soporte de visión mediante proyector `mmproj` y mantiene los tensores de Multi-Token Prediction (`blk.32.*`). Está orientado a un perfil bilingüe inglés-tailandés con el objetivo declarado de evitar fugas de CJK en las respuestas.

Su publicación es reciente (28 de diciembre de 2026) y cuenta con cero descargas y cero likes, por lo que debe considerarse un modelo experimental de un autor individual, sin validación externa independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con Multi-Token Prediction (MTP, tensores `blk.32.*`) y soporte de visión mediante proyector `mmproj` |
| Parámetros totales | 4.326.350.848 (≈4,33B, según metadatos del Hub) |
| Parámetros activos | No es MoE (no disponible) |
| Longitud de contexto | Hasta 65.536 tokens (64K) recomendado para uso completo con Hermes; el modelo base Qwen3.5-4B no especifica ventana en la información disponible |
| Tipos de cuantización | `UD-Q4_K_XL` (5,46 BPW, 2,76 GiB), `IQ4_NL` (4,99 BPW, 2,52 GiB), `UD-IQ4_XS` (2,47 GiB) y proyector de visión `F16` (0,63 GiB) |
| Idiomas soportados | Inglés (en) y tailandés (th); declara 0% de fugas CJK |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero `mmproj` opcional para visión) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B y de `jamesedit/qwen3.5-4b-opencode-agent`. La primera etapa combina DoRA, rsLoRA y LoRA+ sobre trayectorias bilingües curadas de Hermes generadas por dos profesores especializados en roles (`Qwen4-35B-A3B` para agéntica, skills y anti-bucles; `Muse-Glimmer-1.5-30B` para asistente personal cotidiano) junto con datos remapeados de código, git y web. Los checkpoints resultantes se fusionan mediante un model soup en el espacio de pesos con α=0,65.

La segunda etapa aplica RLVR con auto-destilación en PyTorch puro usando GSPO, Dr. GRPO y SDPO, orientada a disciplina de uso de herramientas, cierre de conversaciones multi-turno y el puente de herramientas diferidas de Hermes v1.1.1. Los dos checkpoints se combinan con un RL soup (α=0,50; 50% etapa 1 y 50% etapa 2). La tokenización y la plantilla de chat siguen el formato de Qwen3.5, con modo de razonamiento activado por defecto mediante etiquetas think.

## Capacidades

- Generación de texto y razonamiento conversacional bilingüe inglés-tailandés.
- Llamada a funciones y uso de herramientas: cobertura de los 22 núcleos de Hermes Agent más tres herramientas de puente de herramientas diferidas (`tool_search`, `tool_describe`, `tool_call`).
- Flujos agénticos y multi-paso: ejecución de tareas como edición de código, ejecución de terminal, gestión de memoria y autorización de skills.
- Modo de razonamiento (thinking mode) mediante etiquetas think, activado por defecto y compatible con la plantilla de chat de Qwen3.5.
- Comprensión de imágenes: pipeline `image-text-to-text` con proyector `mmproj` para `vision_analyze`.
- Multi-Token Prediction (`blk.32.*`) para decodificación especulativa en el runtime compatible.
- Conversaciones multi-turno con cierre controlado (la evaluación reporta distractores de bucle reducidos a cero).

## Casos de uso

- Asistencia agéntica local para desarrolladores: el modelo mantiene el esquema de las 22 herramientas de Hermes y puede ejecutar tareas de lectura, parcheo y terminal en un servidor LM Studio o `llama-server` local; la prueba end-to-end reporta corrección de código con `read_file`, `patch` y `terminal`.
- Orquestación de herramientas diferidas: soporta el flujo `tool_search → tool_describe → tool_call` para catálogos extensos de herramientas donde cargar todos los esquemas en cada turno sería inviable en un 4B de contexto 64K.
- Automatización de tareas programadas: la prueba del autor incluye la creación de un cronjob (`daily-ai-briefing` a las 0 8 * * *) desde lenguaje natural, aplicable a asistentes domésticos o de soporte operativo.
- Memoria persistente de agente: la capacidad `memory` permite escribir ficheros de perfil de usuario (`memories/USER.md`), útil para asistentes personales que deben mantener contexto entre sesiones.
- Atención bilingüe inglés-tailandés: el entrenamiento declarado minimiza el cambio a CJK, lo que lo hace adecuado para asistentes de cara al público en tailandés sin filtrado post-hoc de idioma.
- Análisis visual en local: con el proyector `mmproj` en F16 (0,63 GiB) puede procesar imágenes junto con texto para tareas de inspección o extracción.
- Autoría y gestión de skills: la prueba `skill_manage` crea ficheros `SKILL.md` en el directorio de skills de Hermes, útil para equipos que enriquecen el sistema con herramientas propias.

## Benchmarks y rendimiento

El autor publica dos tablas propias sin validación independiente. Se reproducen con los nombres exactos y sin extrapolar.

### Hermes-Eval-20 (zero-leakage, RTX 4050 6GB, LM Studio, `temp=0.0`)

| Modelo (`UD-Q4_K_XL`) | Puntuación total | Agentic | Daily | Skills | Bucles | Errores de esquema | Fugas CJK | Velocidad media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `r8-soup50` (línea base OpenCode) | 8/20 (40%) | 5/10 | 3/10 | 0/3 | 2 | 5 | 0 | 68,5 tok/s |
| `hermes-s1-soup65` (etapa 1) | 14/20 (70%) | 8/10 | 6/10 | 2/3 | 0 | 2 | 0 | 64,0 tok/s |
| `hermes-s2-rl` (etapa 2) | 14/20 (70%) | 9/10 | 5/10 | 3/3 | 2 | 1 | 0 | 67,3 tok/s |
| `qwen3.5-4b-hermes-agent` (RL soup α=0,50) | 17/20 (85%) | 10/10 | 7/10 | 3/3 | 0 | 1 | 0 | 67,2 tok/s |

### Prueba end-to-end con `hermes.exe` v1.1.1 (RTX 4050 6GB, contexto 64K, 5.905 MiB VRAM)

| Tarea en vivo | Etapa 1 | Final | Efecto verificado |
|---|---:|---:|---|
| T1 Chat en tailandés sin herramientas | PASS | PASS | Respuesta en tailandés sin CJK |
| T2 Corrección de código (`read_file` + `patch` + `terminal`) | PASS | PASS | Parcheo de `buggy.py` y `test_buggy.py` → `TEST_PASS_OK` |
| T3 Memoria persistente (`memory`) | PASS | PASS | Escritura de `memories/USER.md` |
| T4 Autoría de skill (`skill_manage`) | FAIL | PASS | Creación de `skills/dev/quick-git-status/SKILL.md` |
| T5 Cronjob diferido (`tool_search → tool_describe → tool_call`) | FAIL | PASS | Programación de `daily-ai-briefing` (0 8 * * *) en `cron/jobs.json` |
| Total | 3/5 | 5/5 (100%) | |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estandarizados en la información disponible.

## Requisitos de hardware

- VRAM estimada en `UD-Q4_K_XL`: el autor reporta unos 5,9 GiB con contexto de 64K usando todas las herramientas de Hermes (los esquemas y skills inyectados ocupan unos 24K tokens en el primer turno).
- VRAM según cuantización: `UD-Q4_K_XL` 2,76 GiB de pesos; `IQ4_NL` 2,52 GiB; `UD-IQ4_XS` 2,47 GiB; añadir 0,63 GiB si se carga el proyector de visión F16 y el KV cache correspondiente al contexto elegido.
- GPU de consumo recomendada: RTX 4050 6 GB (validada por el autor), así como cualquier tarjeta de 6 GB o más. Con `UD-IQ4_XS` debería caber en 4 GB de VRAM.
- Despliegue: LM Studio, `llama-server` (llama.cpp) y cualquier runtime compatible con GGUF e `imatrix`. La plantilla de chat y la carga del proyector `mmproj` deben configurarse en el runtime.
- Throughput observado: 67,2 tok/s de media en `UD-Q4_K_XL` sobre RTX 4050 6 GB en LM Studio con `temp=0.0`.
- Contexto operativo: 65.536 tokens recomendado para uso completo con Hermes; en 6 GB de VRAM el modelo cabe con ese contexto según la prueba del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jamesedit/qwen3.5-4b-hermes-agent-GGUF` | 4,33B | 64K recomendado (hasta 65.536) | Hermes-Eval-20 17/20; CLI end-to-end 5/5 (autoevaluación del autor) | Apache 2.0 | GGUF en Hugging Face; ecosistema compatible con llama.cpp/LM Studio |
| `jamesedit/qwen3.5-4b-opencode-agent-GGUF` | 4,33B | No disponible | Línea base `r8-soup50` en Hermes-Eval-20: 8/20 | Apache 2.0 | GGUF en Hugging Face |
| `Qwen/Qwen3.5-4B` (base) | 4,33B | No disponible | No disponible en la información | Apache 2.0 (según modelo base) | Pesos oficiales en Hugging Face |
| Otros 4B GGUF agénticos con tool calling | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa fuera del árbol de derivados de jamesedit no puede elaborarse con datos verificados: las cifras disponibles son exclusivamente las de las autoevaluaciones publicadas por el autor.

## Limitaciones y advertencias

- Todas las métricas proceden de una evaluación propia del autor con el creador del modelo y el dataset, sin revisión independiente; deben tratarse como indicativas.
- El perfil bilingüe declarado es inglés y tailandés: el rendimiento en castellano u otros idiomas no está evaluado.
- El sobreajuste a Hermes Agent v1.1.1 es explícito: la eficacia de las herramientas diferidas y del puente de herramientas depende de esa versión, y los cambios de esquema entre versiones pueden degradar el uso de herramientas.
- En el test `Hermes-Eval-20` persisten 1 error de esquema y 3/10 en la categoría Daily; el modo conversacional cotidiano es el punto más débil frente al uso agéntico (10/10).
- El uso completo con Hermes consume unos 24K tokens de prompt en el primer turno; sin contexto de 64K el comportamiento puede degradarse.
- El modelo base Qwen3.5-4B es Apache 2.0, pero conviene revisar los términos del modelo base y de la derivación antes de uso comercial.
- Con 0 descargas y 0 likes en el Hub, no hay evidencia comunitaria de estabilidad, sesgos o seguridad.
- No se han publicado evaluaciones de sesgo, alucinación en dominios sensibles ni pruebas de seguridad de herramientas (por ejemplo, ejecuciones destructivas en terminal).
- El proyector de visión es un fichero aparte; sin cargarlo, el pipeline declarado `image-text-to-text` no funciona.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamesedit/qwen3.5-4b-hermes-agent-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Derivado previo (BF16): https://huggingface.co/jamesedit/qwen3.5-4b-opencode-agent
- Derivado previo (GGUF): https://huggingface.co/jamesedit/qwen3.5-4b-opencode-agent-GGUF
- Repositorio Hermes Agent: https://github.com/NousResearch/hermes-agent
