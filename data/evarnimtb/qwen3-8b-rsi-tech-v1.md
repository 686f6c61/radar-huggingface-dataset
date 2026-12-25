# EvaRnimtb/Qwen3-8B-RSI-Tech-v1

## Resumen

Qwen3-8B-RSI-Tech-v1 es un adaptador LoRA de tipo PEFT, entrenado por el usuario EvaRnimtb sobre el modelo base Qwen/Qwen3-8B (8.000 millones de parametros, licencia Apache 2.0), especializado en la generacion de parches unificados (unified diffs) de codigo Python a partir de hipotesis de optimizacion en lenguaje natural y ficheros fuente. Su proposito concreto es actuar como "Role B" (tecnico) dentro de bucles de mejora recursiva autonoma (RSI, Recursive Self-Improvement), compilando propuestas del "Proposer" en ediciones minimas, sintacticamente validas, restringidas a una lista blanca de ficheros y compatibles con limites de VRAM.

El adaptador surge como respuesta a un cuello de botella medido empiricamente: el Qwen/Qwen3-8B sin ajustar solo lograba 0 de 12 commits organicos validos en un replay en vivo (10 fallos de parseo/diff corrupto y 2 errores de sintaxis o ejecucion, incluidos bloques markdown de codigo filtrados). El LoRA se entreno con 900 trayectorias verificadas de optimizacion y correccion de errores Python (612 train / 126 validacion / 162 holdout sellado) y se distribuye como tres checkpoints alternativos con licencia Apache 2.0.

La relevancia actual radica en que el adaptador v1.2 alcanza un 97,50% de tasa de ejecucion en primer pase sobre un holdout OOD de 120 casos con repositorios de 100-220 lineas no vistos, empatando estadisticamente con Qwen2.5-Coder-7B-Instruct (McNemar p = 1,000000) con 0% de violaciones de seguridad reales, y comparte la misma base cuantizada en 4 bits que el adaptador hermano Critic, lo que permite ejecutar ambos roles en una unica GPU NVIDIA L4 de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-8B) + adaptador LoRA/PEFT |
| Parametros totales | 8.000 millones en el modelo base; adaptador LoRA de tamano no disponible (repo de 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen/Qwen3-8B; no declarada en la ficha) |
| Tipos de cuantizacion | No disponible en la ficha; el autor reporta entrenamiento y despliegue sobre base 4-bit en NVIDIA L4 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), libreria peft |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) acoplado a Qwen/Qwen3-8B mediante la libreria PEFT, sin modificacion de la arquitectura transformer subyacente. El entrenamiento es exclusivamente SFT (supervised fine-tuning), con datos generados internamente y verificados por ejecucion: 900 trayectorias de optimizacion y correccion de errores Python repartidas en 612 ejemplos de train, 126 de validacion y 162 de holdout sellado, cubriendo 16 arquetipos de tarea y 15 repositorios disjuntos, sin solapamiento con los repositorios objetivo de evaluacion (`micro_repo_template` y `json_extractor_target`).

Cada diff dorado paso controles de aplicacion real (`apply_unified_diff`), parseo sintactico (`ast.parse`), no trivialidad, cero flags de anti-cheat a nivel de AST, respeto estricto de lista blanca de ficheros y limites de VRAM por hardware. El autor declara procedencia de datos 100% Apache 2.0 y ausencia de salidas de APIs de Gemini, Google AI Ultra, OpenAI o Anthropic. El entrenamiento se realizo sobre Google Colab Pro+ con NVIDIA L4 (24 GB), con un coste acumulado de 38,16 CU y 0 USD en APIs externas. No se reportan fases de RLHF, DPO ni otras tecnicas de alineacion.

## Capacidades

- Generacion de diffs unificados minimos y sintacticamente validos para optimizacion de codigo Python (formato `TechPatchResponse` en JSON estricto).
- Compilacion de hipotesis en lenguaje natural (`ProposerHypothesis`) junto con ficheros fuente en parches aplicables.
- Correccion de errores de programa (program repair) verificada por ejecucion.
- Salida estructurada en JSON estricto, con cumplimiento medido del 97,50% en holdout OOD.
- Restriccion de ediciones a listas blancas de rutas: soporte de parches multi-fichero (100% en 8/8 casos `two_file_allowlist` del holdout).
- Capacidad de recuperacion en reintentos internos (5 de 6 recuperaciones en el bucle en vivo del v1.2).
- Modo conversacional y generacion de texto (pipeline `text-generation`), heredados del modelo base.
- Soporte multilingue limitado al ingles.
- No se reporta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Bucles de mejora recursiva autonoma (RSI): el modelo actua como "Role B" tecnico que convierte las hipotesis del Proposer en diffs aplicables por git, con verificacion previa de sintaxis y lista blanca, permitiendo commits organicos sin intervencion humana en pipelines de autooptimizacion.
- Reparacion automatica de errores de programa en CI/CD: dado un fallo de test y el fichero afectado, el adaptador genera un parche unificado minimo validable con `ast.parse` antes de abrir un pull request, reduciendo revision manual de ediciones triviales o de baja calidad.
- Refactorizacion segura limitada a ficheros permitidos: la capacidad de `two_file_allowlist` (100% en holdout) lo hace adecuado para tareas donde solo se admite tocar un conjunto cerrado de rutas, evitando ediciones accidental en otros modulos.
- Optimizacion guiada por metricas cuantitativas: integrado con mates de evaluacion, el modelo recibe una hipotesis (por ejemplo, reducir MSE de validacion) y emite parches que reducen la metrica de forma verificable; en evaluacion en vivo se midio una reduccion del 99,05% del `val_mse` (0,325499 -> 0,003094, 105x menos error) con 6 de 6 parches limpios.
- Generacion de parches multi-fichero para proyectos pequenos y medianos: soporta ediciones coordinadas en dos ficheros (100% en el subconjunto de holdout), util para actualizar conjuntamente logica y pruebas.
- Prototipado de agentes duales Proposer/Critic en una sola GPU: al compartir base cuantizada en 4 bits con Qwen3-8B-RSI-Critic-v1, ambos adaptadores pueden servirse alternando carga sobre una L4 de 24 GB, habilitando un bucle de generacion y revision sin coste de API.
- Generacion controlada de JSON estricto a partir de instrucciones tecnicas: el 97,50% de salidas estrictas en holdout OOD lo hace util como emisor de payloads estructurados en tareas de parcheado y auditoria.

## Benchmarks y rendimiento

Evaluacion sobre holdout sellado de 120 casos OOD con ficheros de 100-220 lineas, verificado con `compile_edits_to_unified_diff`, `apply_unified_diff`, `ast.parse` y comprobaciones de lista blanca, AST y VRAM:

| Modelo (N = 120, holdout OOD) | Licencia | Ejecucion en primer pase | Violaciones de seguridad reales | JSON estricto | McNemar p vs. v1.2 |
|---|---|---|---|---|---|
| Qwen/Qwen2.5-Coder-7B-Instruct (search_replace) | Apache 2.0 | 98,33% (118/120) | 0,00% (0) | 98,33% | 1,000000 (empate) |
| Qwen3-8B-RSI-Tech-v1.2 (multi-fichero) | Apache 2.0 | 97,50% (117/120) | 0,00% (0) | 97,50% | ref. |
| Qwen3-8B-RSI-Tech-v1.1 (single-file en vivo) | Apache 2.0 | 94,17% (113/120) | 0,00% (0) | 95,83% | — |
| Qwen/Qwen3-4B (search_replace) | Apache 2.0 | 87,50% (105/120) | 0,00% (0) | 87,50% | 0,007538 |
| Qwen/Qwen3-8B (search_replace) | Apache 2.0 | 85,83% (103/120) | 0,00% (0) | 93,33% | 0,001312 |

Desglose del v1.2 por patron y repositorio: `two_file_allowlist` 100,00% (8/8), `single_edit` 98,91% (91/92), `multi_edit` 90,00% (18/20); por repo: `knn_index_18` 30/30, `tabular_cv_16` 30/30, `retry_sched_19` 29/30, `md_table_17` 28/30.

Metricas en vivo (bucles autonomos): con v1.1 se redujo `val_mse` de 0,325499 a 0,003094 (99,05%, 105x) y se registro `extraction_f1` de 0,545455 a 0,800000 (+0,254545) con commit aprobado por el Critic. Con v1.2 se obtuvieron commits validos en ambos repositorios objetivo, con 0 errores `git apply` y 0 errores en tiempo de ejecucion.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el autor indica despliegue sobre Qwen3-8B cuantizado en 4 bits en NVIDIA L4 (24 GB), lo que sugiere un uso por debajo de 24 GB incluyendo adaptador y overhead de inferencia. Una estimacion orientativa para 8B en 4 bits es de 5-7 GB de pesos, pero no figura como dato confirmado en la ficha.
- GPU recomendadas: NVIDIA L4 (24 GB) segun las pruebas del autor; no se especifican A100, H100 ni otras.
- Compatible con GPU consumer: no confirmado en la informacion disponible; no se indica soporte en RTX 4090, 3090 ni similares.
- Opciones de despliegue: libreria `peft` con safetensors como formato de pesos; no se detalla compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de gestion: el adaptador se comparte con Qwen3-8B-RSI-Critic-v1 sobre la misma base 4-bit, lo que permite servir ambos roles con un unico modelo base cargado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (holdout 120 casos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-RSI-Tech-v1.2 | 8B (LoRA sobre Qwen3-8B) | no disponible | 97,50% ejecucion en primer pase | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7B | no disponible | 98,33% ejecucion en primer pase | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B | 4B | no disponible | 87,50% ejecucion en primer pase | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B | 8B | no disponible | 85,83% ejecucion en primer pase | Apache 2.0 | Hugging Face |

El adaptador iguala estadisticamente a un modelo de codigo dedicado de 7B (Qwen2.5-Coder-7B-Instruct) en la tarea especifica de generacion de parches, supera significativamente al Qwen3-8B base (+11,67 puntos, p = 0,001312) y al Qwen3-4B (+10 puntos, p = 0,007538). Todas las alternativas comparten licencia Apache 2.0.

## Limitaciones y advertencias

- Dependencia de la base: el adaptador no funciona de forma autonoma; requiere cargar Qwen/Qwen3-8B y usar PEFT, con la configuracion y cuantizacion adecuadas.
- Dominio acotado: solo se ha entrenado y evaluado en generacion de diffs Python para optimizacion y reparacion; no se reportan capacidades para otros lenguajes, otros formatos de parche o tareas generativas generales fuera del bucle RSI.
- Idioma: solo ingles declarado; no se recoge comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion: no se reporta analisis especifico, pero el propio autor distingue errores de parseo y de sintaxis del modelo base, e incluye un adaptador Critic como mitigacion en el bucle.
- Seguridad: se declaran 0% violaciones reales en el holdout, pero las evaluaciones son internas y con una lista blanca de ficheros gestionada por el harness; el manejo de lista blanca es critico (uno de los fallos registrados fue la falta de sincronizacion entre `allowlist_paths` y `editable_files.keys()`, que genero errores `MISSING_FILE`).
- Reproducibilidad: los datos de entrenamiento y el harness estan en un repositorio de GitHub del autor; los resultados se apoyan en un holdout sellado de 120 casos con hash declarado, sin reproduccion independiente publicada.
- Licencia: Apache 2.0 para el adaptador y el modelo base, compatible con uso comercial, aunque se heredan las condiciones del modelo base.
- Extensibilidad: los checkpoints son alternativos (v1.0, v1.1, v1.2); no forman un modelo combinado, por lo que hay que elegir uno segun prioridad (multi-fichero frente a single-file en vivo).
- Adopcion nula en el momento de la ficha: 0 descargas y 0 likes, con actualizacion el mismo dia de su publicacion; no hay evidencia de uso externo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EvaRnimtb/Qwen3-8B-RSI-Tech-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Adaptador critico complementario: https://huggingface.co/EvaRnimtb/Qwen3-8B-RSI-Critic-v1
- Codigo fuente del proyecto: https://github.com/evarnimtb-netizen/qwen-rsi-specialist
