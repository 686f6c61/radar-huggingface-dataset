# marinarosa/caipirinha-1B

## Resumen

Caipirinha-1B es un adaptador LoRA de bajo rango (`r=32`, `alpha=64`, 22,4 millones de parámetros entrenables) publicado por marinarosa sobre el modelo base `openbmb/MiniCPM5-1B`. Su única función es comprimir salidas verbosas de herramientas de agentes de programación y machine learning (logs de shell, tests, builds, diffs de git, tracebacks, ficheros grandes) en un único objeto JSON estricto y anclado al contenido original, con seis claves obligatorias: `status`, `summary`, `key_metrics`, `errors`, `artifacts` y `next_action`.

El interés del modelo radica en que ataca un cuello de botella concreto de los harness de agentes: el coste en tokens de contexto que consumen los logs de herramientas. Con un modelo de ~1B de parámetros y cuantización `Q5_K_M`, ofrece una mediana de compresión de 6,10x manteniendo una tasa de alucinación del 2,92% (1,25% con reintento de grounding) y una precisión de `status` del 96,25%, muy por encima de los modelos instruct sin modificar de tamaño similar.

La ficha se acompaña de un paquete GGUF para CPU, un dataset sintético abierto de 2.056 filas en 6 dominios de herramientas y un repositorio con código y harness de evaluación. La licencia Apache-2.0 y el tamaño reducido lo hacen desplegable en entornos locales sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only `openbmb/MiniCPM5-1B` |
| Parametros totales | No disponible para el adaptador; modelo base de ~1B (dato no explicitado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens en evaluacion (`n_ctx=8192`); entrenamiento con `max_seq_len=4096` |
| Tipos de cuantizacion | `Q5_K_M` (evaluado); `Q4_K_M` probado y descartado por perdida de recall (-6,43 puntos); adaptador en `f16` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) y GGUF (bundle `caipirinha-1B-GGUF`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `openbmb/MiniCPM5-1B` (commit `ac83f813ba7da263c51a9f3ec37c2072597e54af`), con `r=32`, `alpha=64`, `dropout=0.05` y adaptadores aplicados a todas las proyecciones lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento usó `learning_rate=2e-4`, schedule coseno, batch efectivo de 16, pérdida cross-entropy solo sobre la completación en FP32 (`SparseCompletionTrainer`), semilla única 42 y `max_seq_len=4096` (solo 9 de 1.608 filas truncadas). La mejor pérdida de validación se alcanzó en el paso 200 con `eval_loss = 0.3831`, frente a `0.4070` del prototipo `r=16`; en la época 3 la pérdida de validación subió a `0.3918`.

El conjunto de entrenamiento tiene 1.608 filas verificadas: 1.586 logs sintéticos destilados con `DeepSeek-V4.1-Flash` (publicados en `marinarosa/caipirinha-1-open-dataset`, 2.056 filas en 6 dominios) más 22 trazas internas de agentes mantenidas en privado por contener rutas de estaciones de trabajo personales. El entrenamiento es de destilación de salidas de herramientas (*tool-output distillation*); no se menciona RLHF ni DPO. La decodificación en evaluación se realizó con gramática `json_schema` nativa de `llama.cpp` (build b13729), `temperature=0.0`, `max_tokens=1280` y `repeat_penalty=1.05`.

## Capacidades

- Compresión de logs de herramientas a JSON estricto con esquema fijo de seis claves.
- Clasificación de estado en cuatro valores: `success`, `error`, `running`, `partial`.
- Extracción literal de hechos numéricos (`key_metrics`), errores con códigos de salida y citas `fichero:línea` (`errors`) y artefactos como rutas, URLs, SHAs de commit o URIs `hf://` (`artifacts`).
- Generación de `next_action` en una frase cuando se requiere acción.
- Dominios cubiertos en entrenamiento y evaluación: `build_compile_error`, `git_diff_status`, `pytest_unittest`, `python_traceback`, `colab_training_log` y `large_file_or_json`.
- Salida estructurada garantizada mediante gramática JSON nativa en `llama.cpp`.
- No se documentan capacidades de tool calling, uso de agentes multi-paso, visión, audio ni modo de razonamiento explícito con etiquetas think.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Compresión de contexto en harness de agentes: antes de reinyectar la salida de una herramienta en la ventana del agente, Caipirinha reduce logs de hasta varios miles de tokens a un JSON de unas pocas decenas, con una mediana de compresión de 6,10x y 76,93% de recall de hechos críticos. Es adecuado porque el modelo base de 1B cabe en CPU y la latencia es baja.
- Monitorización de CI/CD: parsear salidas de compilación y tests para obtener `status` y `errors` estructurados que alimenten un panel o un sistema de alertas; la precisión de `status` es del 100% en `build_compile_error` y `git_diff_status`.
- Análisis de tracebacks en producción: extraer tipo de error, código de salida y `fichero:línea` de trazas de Python para agrupar y deduplicar incidencias; el dominio `python_traceback` presenta 0% de alucinación en evaluación.
- Resumen de logs de entrenamiento en notebooks: condensar salidas largas de entrenamiento (`colab_training_log`) en métricas numéricas y artefactos, útil para registrar experimentos automáticamente.
- Inspección de diffs y estado de git en pipelines de revisión: convertir la salida de `git diff`/`git status` en un objeto con ficheros afectados y siguiente acción, con 83,79% de recall de hechos críticos en ese dominio.
- Reducción de ficheros JSON o listados de ficheros grandes: el dominio `large_file_or_json` alcanza 7,95x de compresión mediana, adecuado para preprocesar artefactos antes de pasarlos a un modelo mayor.
- Postprocesado de salidas de herramientas en entornos sin GPU: el bundle GGUF con `minicpm5-1b-q5_k_m.gguf` (786,87 MB) y el adaptador `f16` (44,85 MB) permiten ejecución local en CPU.

## Benchmarks y rendimiento

Evaluación sobre el split congelado `locked_test` de 240 filas (40 por dominio), `llama.cpp b13729`, `Q5_K_M`, `n_ctx=8192`, `max_tokens=1280`, `temperature=0.0` y gramática `json_schema` nativa. Semilla única 42; el autor advierte de que no se declara varianza entre semillas.

| Sistema | JSON estricto | Precisión de status | Recall de hechos críticos | Todos los hechos preservados | Alucinación | Compresión mediana |
|---|---:|---:|---:|---:|---:|---:|
| `deterministic_head_tail` | 100,00% | 67,08% | 44,08% | 3,33% | 0,00% | 5,25x |
| `openbmb/MiniCPM5-1B` instruct sin modificar `Q5_K_M` | 94,17% | 77,92% | 27,88% | 0,42% | 10,83% | 7,42x |
| `Qwen/Qwen3-0.6B` instruct sin modificar `Q5_K_M` | 100,00% | 89,17% | 32,48% | 1,25% | 7,50% | 7,79x |
| Prototipo inicial `r=16`, `max_tokens=384` | 90,83% | 87,92% | 77,05% | 29,58% | 4,17% | 5,96x |
| Caipirinha-1B `r=32`, `pass@1` greedy | 99,58% | 96,25% | 76,93% | 27,08% | 2,92% | 6,10x |
| Caipirinha-1B `r=32` + reintento `pass@2` con grounding | 100,00% | 96,67% | 76,65% | 27,08% | 1,25% | 6,11x |

Desglose por dominio (`pass@1` greedy, 40 filas por dominio):

| Dominio | JSON estricto | Precisión de status | Recall de hechos críticos | Todos los hechos preservados | Alucinación | Compresión mediana |
|---|---:|---:|---:|---:|---:|---:|
| `build_compile_error` | 100,00% | 100,00% | 85,36% | 47,50% | 2,50% | 5,86x |
| `git_diff_status` | 100,00% | 100,00% | 83,79% | 35,00% | 5,00% | 4,94x |
| `pytest_unittest` | 100,00% | 95,00% | 82,26% | 27,50% | 2,50% | 8,53x |
| `python_traceback` | 97,50% | 92,50% | 72,22% | 25,00% | 0,00% | 7,71x |
| `colab_training_log` | 100,00% | 92,50% | 70,00% | 12,50% | 2,50% | 5,80x |
| `large_file_or_json` | 100,00% | 97,50% | 67,92% | 15,00% | 5,00% | 7,95x |

Datos estadísticos adicionales reportados: ganancia de recall por bootstrap pareado en `pass@1` de +49,04 puntos sobre `MiniCPM5-1B` instruct sin modificar (error estándar 1,67; IC 95% [+45,72, +52,28]), +44,44 puntos sobre `Qwen/Qwen3-0.6B` instruct (error estándar 1,72; IC 95% [+41,07, +47,75]) y +32,85 puntos sobre truncado determinista head-and-tail. Tests exactos de McNemar bilaterales: precisión de status con 44 victorias y 0 derrotas frente a `MiniCPM5-1B` (`p < 1e-8`) y 18 victorias y 1 derrota frente a `Qwen/Qwen3-0.6B` (`p = 7,6e-5`); grounding con 23 victorias y 4 derrotas frente a `MiniCPM5-1B` (`p = 0,000311`) y 18 victorias y 7 derrotas frente a `Qwen/Qwen3-0.6B` (`p = 0,0433`). El verificador determinista de grounding (en `evals/metrics.py`, inferior a un milisegundo) reintentó las 8 filas fallidas de 240 una vez con `temperature=0.3` y corrigió 5 de 8, llevando el JSON estricto a 100,00% y la alucinación de 2,92% a 1,25%.

## Requisitos de hardware

- Inferencia en CPU con el bundle GGUF: `minicpm5-1b-q5_k_m.gguf` (786,87 MB) más el adaptador `caipirinha-1B-distiller-lora-f16.gguf` (44,85 MB). El autor describe el bundle como apto para CPU local.
- VRAM estimada en GPU: no disponible de forma explícita; por el tamaño del modelo base (~1B) y `Q5_K_M` rondaría el orden de 1 GB de pesos, pero no se publica medición.
- GPUs recomendadas: no disponible. Un modelo de ~1B en `Q5_K_M` es ejecutable en cualquier GPU consumer con 4 GB o más de VRAM, aunque el autor no lo documenta.
- Opciones de despliegue: `llama.cpp` (build b13729 en evaluación), con decodificación por gramática `json_schema` nativa; librería PEFT para cargar el adaptador sobre el modelo base.
- Latencia y throughput: no disponibles. Sí se documenta que el verificador de grounding tarda menos de un milisegundo.
- Presupuesto de decodificación recomendado: `max_tokens=1280` en evaluación; el prototipo con `max_tokens=384` obtenía peores tasas de JSON estricto (90,83%).
- Cuantización `Q4_K_M` desaconsejada: perdió 6,43 puntos de recall frente a `Q5_K_M`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | JSON estricto | Precisión de status | Recall de hechos críticos | Alucinación | Licencia |
|---|---|---|---|---|---|---|---|
| Caipirinha-1B (`r=32`) | Adaptador de 22,4M sobre base ~1B | 8.192 | 99,58% | 96,25% | 76,93% | 2,92% | Apache-2.0 |
| `openbmb/MiniCPM5-1B` instruct | ~1B | No disponible | 94,17% | 77,92% | 27,88% | 10,83% | Apache-2.0 |
| `Qwen/Qwen3-0.6B` instruct | 0,6B | No disponible | 100,00% | 89,17% | 32,48% | 7,50% | No disponible en la información proporcionada |
| Truncado determinista head-and-tail | No aplica | No aplica | 100,00% | 67,08% | 44,08% | 0,00% | No aplica |

La ventaja de Caipirinha-1B es específica de la tarea de destilación de salidas de herramientas: los modelos instruct genéricos de tamaño comparable obtienen buena validez JSON pero un recall de hechos críticos tres veces menor. Frente al truncado determinista, Caipirinha mejora el recall en +32,85 puntos pero introduce un 2,92% de alucinación (1,25% con reintento), mientras que el truncado no alucina por construcción.

## Limitaciones y advertencias

- Modelo entrenado únicamente para destilar salidas de herramientas; no está pensado para generación de texto abierta, razonamiento general, código ni conversación.
- Solo soporta inglés; no hay evidencia de funcionamiento en castellano u otros idiomas.
- Tasa de alucinación no nula (2,92% en `pass@1`, 1,25% con reintento y grounding); en dominios como `git_diff_status` y `large_file_or_json` se sitúa en el 5,00%.
- La tasa de "todos los hechos preservados" es baja en varios dominios (12,50% en `colab_training_log`, 15,00% en `large_file_or_json`, 25,00% en `python_traceback`): comprime bien pero pierde detalles finos.
- Resultados de una sola semilla (42); el autor no declara varianza entre semillas ni intervalos de confianza por dominio.
- La cuantización `Q4_K_M` degrada el recall (6,43 puntos); usar `Q5_K_M` o superior.
- El conjunto de entrenamiento es mayoritariamente sintético (1.586 de 1.608 filas destiladas con `DeepSeek-V4.1-Flash`); puede heredar sesgos o errores del modelo profesor no medidos.
- El uso de gramática `json_schema` de `llama.cpp` es parte de la configuración evaluada; en otros runtimes la validez JSON estricta (99,58%) podría degradarse.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto reciente y sin adopción pública verificada.
- Licencia Apache-2.0, por lo que no hay restricciones conocidas para uso comercial, siempre que se cumpla con los términos de la licencia del modelo base y del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marinarosa/caipirinha-1B
- Bundle GGUF: https://huggingface.co/marinarosa/caipirinha-1B-GGUF
- Dataset abierto: https://huggingface.co/marinarosa/caipirinha-1-open-dataset
- Repositorio de código y evaluación: https://github.com/amphetamarina/caipirinha-1
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Modelo comparado: https://huggingface.co/Qwen/Qwen3-0.6B
