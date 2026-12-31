# jamesedit/qwen3.5-4b-hermes-agent-GGUF

## Resumen
`jamesedit/qwen3.5-4b-hermes-agent-GGUF` es un fine-tuning del modelo base Qwen3.5-4B, publicado por el usuario jamesedit en formato GGUF y distribuido con licencia Apache 2.0. Está entrenado específicamente para funcionar como agente dentro de NousResearch/hermes-agent (`hermes.exe` v1.1.1), cubriendo las 22 herramientas núcleo de Hermes, las 3 herramientas puente de "deferred tool" (`tool_search`, `tool_describe`, `tool_call`) y capacidades de visión mediante un proyector multimodal opcional (`mmproj`). Su rasgo diferencial es el enfoque bilingüe inglés-tailandés sin filtraciones de CJK ni cirílico, junto con soporte de Multi-Token Prediction (MTP) en 15 tensores.

Se distribuye como cuantizaciones dinámicas de 2.0, con pesos entre 2,5 y 2,7 GiB, pensadas para ejecutarse en GPUs de consumo a partir de 6 GB de VRAM con ventana de 64K tokens. La versión v2.0 (etiquetada `hermes-v2-rl-soup50`) reporta cero errores de herramienta en pruebas end-to-end con `hermes.exe` frente a 10 errores en v1, y un 32% menos de tiempo de ejecución. Es relevante ahora porque demuestra que un modelo de ~4B puede realizar tareas agenticas multiturno con tool calling fiable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B base, con MTP de 15 tensores `blk.32.*`; proyector multimodal F16 opcional) |
| Parametros totales | 4.326.350.848 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 64K recomendados (según la model card, necesario para los esquemas de herramientas de Hermes, ~24K tokens en el primer turno) |
| Tipos de cuantizacion | `UD-Q4_K_XL` (5,46 BPW, 2,762 GiB), `UD-IQ4_XS` (5,21 BPW, 2,636 GiB), `IQ4_NL` (imatrix, 2,579 GiB); proyector de visión F16 (0,626 GiB) |
| Idiomas soportados | Inglés (en) y tailandés (th); sin filtración de CJK ni cirílico |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con imatrix bilingüe y MTP) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-4B y conserva la arquitectura transformer del modelo base, incluyendo 15 tensores de Multi-Token Prediction (`blk.32.*`) y un proyector de visión que se distribuye como archivo GGUF separado. La model card indica que todos los archivos cuantizados incluyen los 393 tensores con imatrix bilingüe. El fine-tuning se construyó sobre la base `jamesedit/qwen3.5-4b-opencode-agent` y cubre las 22 herramientas núcleo de Hermes más las 3 herramientas puente de la versión v1.1.1.

El entrenamiento de la v2.0 (`hermes-v2-rl-soup50`) sigue un pipeline en tres etapas: generación sintética con tres profesores (Qwen4-35B-A3B con LoRA Hermes para Windows/PowerShell 5.1 y recuperación de desbordamientos `<persisted-output>`, Muse-Glimmer-1.5-30B para asistente bilingüe y código en inglés con verificación de ausencia de cirílico), SFT con `DoRA + rsLoRA + LoRA+` en bf16 con `MAX_LEN=8192` sobre 180 filas estratificadas (73 nuevas de v2 y 107 de replay de v1) fusionadas con α=0,65, y RLVR dirigido con `GSPO + Dr. GRPO + SDPO` sobre 100 prompts verificables paso a paso, con un RL Soup exacto (`0.50 SFT-v2 + 0.50 RL-v2`). La model card reporta una tasa de grupo de acierto del 96% en la época 2. Los datos de composición del dataset base de Qwen3.5-4B no están disponibles.

## Capacidades
- Generación de texto y razonamiento multiturno en inglés y tailandés.
- Tool calling y function calling sobre el esquema de las 22 herramientas núcleo de Hermes (incluyendo `skill_manage` y gestión de cron).
- Puente de herramientas diferidas en tres pasos (`tool_search` → `tool_describe` → `tool_call`).
- Ejecución agentica multi-paso con recuperación de desbordamiento (`<persisted-output>`), llamadas a herramientas en paralelo y control de laudos (0 laudos reportados en pruebas de la v2).
- Visión: análisis de imágenes mediante el proyector `mmproj` F16 y la herramienta `vision_analyze`.
- Ejecución en Windows/PowerShell 5.1 con manejo de comillas y rutas.
- Pipeline web en 3 pasos y cierre de respuestas con datos verificados.
- Capacidad de cron (`Cron pass 3/3` según la model card).
- Decodificación con MTP para acelerar la generación.

## Casos de uso
- Automatización de tareas de escritorio en Windows: el modelo ejecuta comandos PowerShell 5.1 con comillas correctas y gestión de rutas, como muestra la prueba T6 de auditoría de carpeta (0 archivos sueltos en un solo intento). Es adecuado por su entrenamiento específico en sintaxis de PowerShell y por caber en GPUs de 6 GB.
- Asistente agentico en bucle con herramientas: para flujos que encadenan búsqueda, descripción y llamada de herramientas diferidas, la prueba T5 muestra exactamente 3 llamadas sin errores (25,9 s frente a 31,8 s en v1).
- Análisis de logs y ficheros de configuración: la prueba T7 sobre un log de 65 KB y un fichero de configuración requirió 7 llamadas con 0 errores de ruta; puede integrarse en pipelines de diagnóstico donde el contexto de 64K permite volcar el contenido completo.
- Autoría automática de skills: la herramienta `skill_manage` completó la tarea T4 en 35,5 s con 3 llamadas (3 veces más rápida que v1); útil para crear y mantener automatizaciones dentro de Hermes.
- Asistente bilingüe inglés-tailandés: sin filtraciones de CJK ni cirílico, sirve para atención multilingüe de usuarios tailandeses o para documentación técnica bilingüe.
- Revisión multimodal de pantallas: con el proyector `mmproj` y `vision_analyze` puede procesar capturas o diagramas en flujos de soporte técnico.
- Evaluación de agentes en entornos simulados: los resultados de `Hermes-Eval-20` (16/20, 115,4 s) permiten usarlo como modelo base de referencia en suites de prueba agenticas antes de desplegar modelos mayores.

## Benchmarks y rendimiento

Pruebas end-to-end en `hermes.exe` v1.1.1 sobre Windows 11 (RTX 4050 6 GB, contexto 64K, verificado con `state.db`):

| Métrica (7 tareas T1–T7) | v1 (`hermes-s2-soup50`) | v2 (`hermes-v2-rl-soup50`) | Delta |
|---|---:|---:|---:|
| Tareas resueltas | 7/7 (con intervención humana en T4) | 7/7 (limpio) | — |
| Errores de herramienta registrados | 10 (9 en T4, 1 en T7) | 0 (0/19) | -100% |
| Intervenciones de control de bucle | 1 | 0 | sin bucles |
| Llamadas totales a herramientas | 30 | 19 | -36,7% |
| Tiempo de ejecución (T2–T7) | 243,1 s | 165,2 s | -32,0% |
| T4 (`skill_manage`) | 107,4 s / 12 llamadas / 9 errores | 35,5 s / 3 llamadas / 0 errores | 3,0× |
| T5 (puente diferido) | 31,8 s / 4 llamadas | 25,9 s / 3 llamadas | exactamente 3 |
| T6 (auditoría) | 18,2 s / 1 llamada | 18,3 s / 1 llamada | 1 intento |
| T7 (log 65 KB) | 43,7 s / 8 llamadas / 1 error | 48,4 s / 7 llamadas / 0 errores | 0 errores de ruta |
| Filtración CJK / cirílico | 0 / 0 | 0 / 0 | limpio |

Suite `Hermes-Eval-20` (LM Studio, RTX 4050 6 GB, `temp=0.0`, cuantización `UD-Q4_K_XL`):

| Modelo | Puntuación | Agentic | Daily | Bucles | Fugas CJK | Tiempo total | Velocidad media |
|---|---:|---:|---:|---:|---:|---:|---:|
| `r8-soup50` (base OpenCode) | 8/20 (40%) | 5/10 | 3/10 | 2 | 0 | — | 68,5 tok/s |
| `hermes-s1-soup65` | 14/20 (70%) | 8/10 | 6/10 | 0 | 0 | — | 64,0 tok/s |
| `hermes-s2-soup50` (v1) | 17/20 (85%) | 10/10 | 7/10 | 0 | 0 | 145,2 s | 67,2 tok/s |
| `hermes-v2-rl-soup50` (v2) | 16/20 (80%) | 9/10 | 7/10 | 0 | 0 | 115,4 s (-20,5%) | 62,5 tok/s |

## Requisitos de hardware
- VRAM estimada: para `UD-Q4_K_XL` (2,762 GiB de pesos) a contexto de 64K se usan aproximadamente 5,9 GiB, según la model card; `UD-IQ4_XS` y `IQ4_NL` reducen ligeramente esta cifra.
- GPU objetivo: la model card reporta pruebas sobre una RTX 4050 de 6 GB; en la misma categoría encajan RTX 4060, RTX 4070, RTX 3060 12 GB, RTX 4090 y, en servidor, cualquier A100 o H100 con holgura.
- Cabe en GPU de consumo si se dispone de al menos 6 GB de VRAM para el contexto de 64K; con contextos menores el margen aumenta.
- Opciones de despliegue: LM Studio y `llama-server` (llama.cpp) están documentados en la model card; otros backends compatibles con GGUF (Ollama, servidores con API compatible con `endpoints_compatible`) no están verificados explícitamente en la información disponible.
- Latencia y rendimiento: 62,5 tok/s de media en la suite `Hermes-Eval-20` sobre RTX 4050; ejecución end-to-end de 7 tareas en 165,2 s.
- El proyector de visión añade 0,626 GiB si se emplea el análisis multimodal.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación `Hermes-Eval-20` | Errores de herramienta (T1–T7) | Licencia |
|---|---|---|---:|---:|---|
| `hermes-v2-rl-soup50` (este) | 4,33 B | 64K | 16/20 (80%) | 0 | Apache 2.0 |
| `hermes-s2-soup50` (v1) | 4,33 B | 64K | 17/20 (85%) | 10 | Apache 2.0 |
| `r8-soup50` (OpenCode base) | 4,33 B | 64K | 8/20 (40%) | no disponible | Apache 2.0 |
| Qwen3.5-4B base | 4,33 B | no disponible | no disponible | no disponible | no disponible en la información |

Existe un compromiso entre v1 y v2: v1 obtiene 85% en el simulador, pero v2 baja a 80% a cambio de eliminar completamente los errores reales de herramienta y reducir un 32% el tiempo de ejecución. No hay datos de modelos comparables fuera de la familia.

## Limitaciones y advertencias
- La ventana efectiva se reduce en la práctica porque Hermes inyecta unos 24K tokens de esquemas y skills en el primer turno; con menos de 64K de contexto pueden producirse fallos de esquema.
- El entrenamiento está orientado a Windows/PowerShell 5.1 y a hermes.exe v1.1.1; el comportamiento en Linux, macOS o en otros agentes no está validado en la información disponible.
- El soporte multilingüe se limita a inglés y tailandés; no hay datos de rendimiento en castellano ni en otras lenguas.
- Riesgo de alucinación: la evaluación se realizó en formato simulado y 7 tareas reales; no se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que la fiabilidad en dominios generales no está cuantificada.
- En `Hermes-Eval-20`, v2 puntúa por debajo de v1 (16/20 frente a 17/20), lo que sugiere una ligera regresión en tareas simuladas de uso cotidiano.
- Licencia Apache 2.0 permisiva, incluido uso comercial, pero el modelo hereda las obligaciones del modelo base Qwen3.5-4B (no detalladas en la información disponible).
- El proyecto pertenece a un autor individual (jamesedit) con 1 like y 1.527 descargas en la fecha de consulta; no hay garantías de mantenimiento ni auditoría externa.
- Los datos del benchmark proceden del propio autor y no se han verificado de forma independiente.

## Enlaces
- Hugging Face: https://huggingface.co/jamesedit/qwen3.5-4b-hermes-agent-GGUF
- Repositorio de hermes-agent (citado en la model card): https://github.com/NousResearch/hermes-agent
- Modelo base: Qwen/Qwen3.5-4B (no se proporciona URL directa en la información disponible)
- Modelo base de fine-tuning: jamesedit/qwen3.5-4b-opencode-agent (no se proporciona URL directa en la información disponible)
