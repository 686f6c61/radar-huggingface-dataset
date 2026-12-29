# marinarosa/alembic-1.1

## Resumen

Alembic 1.1 es un adaptador LoRA de bajo rango publicado bajo licencia Apache-2.0 sobre el modelo base `openbmb/MiniCPM5-1B`, desarrollado por el usuario de Hugging Face `marinarosa`. Su funcion es comprimir salidas verbosas de herramientas de agentes de programacion y machine learning (logs de shell, tests, builds, git, tracebacks, ficheros o JSON grandes) en un unico objeto JSON estricto y fundamentado en el texto de entrada.

El adaptador tiene rango `r=32`, `alpha=64` y `22.4M` parametros entrenables en todas las proyecciones lineales del modelo base. El repo pesa unos `0.1 GB` y se distribuye en formato PEFT/safetensors, con un paquete GGUF adicional para ejecucion local en CPU (`minicpm5-1b-q5_k_m.gguf` de `786.87 MB` y `alembic-1.1-distiller-lora-f16.gguf` de `44.85 MB`).

Su relevancia actual reside en el nicho de la destilacion de salida de herramientas para arneses de agentes: es un modelo muy pequeno (base de 1B) que puede ejecutarse en CPU y que reporta metricas de retencion de hechos criticos muy superiores a `MiniCPM5-1B` y `Qwen3-0.6B` sin ajustar, con `99.58%` de JSON estricto y `76.93%` de recall de hechos criticos en `pass@1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base transformer denso (`openbmb/MiniCPM5-1B`) con adaptador LoRA PEFT sobre todas las proyecciones lineales |
| Parametros totales | No disponible para el adaptador aislado; `22.4M` parametros entrenables en la LoRA; tamano del modelo base no disponible en la informacion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | `4096` tokens de longitud maxima de secuencia durante el entrenamiento; evaluado con `n_ctx=8192` |
| Tipos de cuantizacion | `Q5_K_M` (entorno de evaluacion GGUF), `F16` para la LoRA GGUF; `Q4_K_M` evaluado y descartado por perdida de paridad |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `Apache-2.0` |
| Formato de pesos | `safetensors` (PEFT/LoRA) y `GGUF` (paquete local CPU) |

## Arquitectura y entrenamiento

Alembic 1.1 es un adaptador LoRA de rango `r=32` y `alpha=64` con `dropout=0.05` aplicado a las siete proyecciones lineales del transformer base (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`), sobre `openbmb/MiniCPM5-1B` (commit `ac83f813ba7da263c51a9f3ec37c2072597e54af`). El entrenamiento usa `max_seq_len=4096` (solo 9 de 1.608 filas truncadas), `learning_rate=2e-4` con schedule coseno, batch efectivo `16`, semilla unica `42` y perdida cross-entropy en `FP32` solo sobre los tokens de completado mediante `SparseCompletionTrainer`. El mejor `eval_loss` de seleccion se alcanzo en el paso `200` (`0.3831`, frente a `0.4070` en Alembic 1.0 con `r=16`), y la validacion empeoro a `0.3918` en la epoca 3.

El conjunto de entrenamiento tiene `1.608` filas verificadas: `1.586` logs sinteticos destilados con `DeepSeek-V4.1-Flash` (publicados en `marinarosa/alembic-1-open-dataset`, con `2.056` filas totales y 6 dominios de herramientas) mas `22` trazas internas de agentes no publicadas para proteger rutas personales. La innovacion tecnica principal no esta en la arquitectura, sino en la tarea y el formato: salida restringida por gramatica `json_schema` nativa en `llama.cpp` (build `b13729`) hacia un objeto JSON de seis claves obligatorias (`status`, `summary`, `key_metrics`, `errors`, `artifacts`, `next_action`), complementada por un verificador de grounding sub-milisegundo que reintenta las filas que fallan (reintento con `temperature=0.3` que corrigio 5 de 8 filas y bajo la tasa de alucinacion de `2.92%` a `1.25%`). Resultado negativo documentado: `Q4_K_M` pierde `6.43` puntos de recall respecto a `F16` (`75.20%` a `68.77%`).

## Capacidades

- Compresion de salidas de herramientas a JSON estricto con seis claves obligatorias (`status`, `summary`, `key_metrics`, `errors`, `artifacts`, `next_action`).
- Resumen de logs de compilacion, tests (`pytest`/`unittest`), diffs y estado de `git`, tracebacks de Python, logs de entrenamiento en Colab y ficheros o JSON grandes.
- Extraccion literal de hechos criticos: metricas numericas, codigos de salida, tipos de error, rutas de fichero, lineas (`file:line`), URLs, SHAs de commit y URIs `hf://`.
- Restriccion de formato mediante decodificacion con gramatica `json_schema` nativa (compatible con `llama.cpp`).
- Clasificacion de estado de la ejecucion en `success`, `error`, `running` o `partial`.
- Generacion de `next_action` conciso cuando se requiere accion.
- Soporte de reintento con verificador de grounding (patron `pass@2`): detecta hechos no fundamentados y reintenta.
- No se reportan capacidades de tool calling propio, vision, audio, razonamiento multi-paso ni agentes autonomas; el modelo es un componente de un arnes de agentes, no el agente.
- Multilingue: solo ingles (`en`).

## Casos de uso

- Compresion de logs de CI/CD: en un pipeline que ejecuta builds o tests, el modelo recibe la salida cruda (a menudo miles de lineas) y devuelve un JSON de seis claves con el estado, los codigos de salida y las rutas/líneas de los errores; al ser un adaptador de 1B y ejecutarse en CPU con GGUF, se puede incrustar en cada job sin GPU y reduce el contexto (`6.10x` de compresion mediana) antes de pasarlo al agente.
- Resumen de `git diff` y estado del repositorio para agentes de codigo: convierte la salida de `git status`/`git diff --stat` en resumen con `artifacts` (rutas, SHAs) y `status`, evitando volcar el diff entero en la ventana del modelo orquestador.
- Analisis de tracebacks de Python en produccion: extrae tipo de error, ruta y linea (`file:line`) y propone `next_action`; util como primer filtro en sistemas de monitorizacion de errores antes de invocar un modelo mayor.
- Post-procesado de logs de entrenamiento en notebooks: los logs de Colab suelen ser muy verbosos y con metricas dispersas; el modelo las aísla en `key_metrics` (valores numericos copiados literalmente) y detecta si el `status` es `running` o `partial`.
- Normalizacion de salidas de herramientas en arneses de agentes multi-herramienta: un intermediario unico que convierte la salida heterogenea de shell, tests, build y git en un schema comun para que el orquestador consuma menos tokens y con estructura fija.
- Deteccion de errores en ficheros JSON grandes: el dominio `large_file_or_json` (recall de hechos criticos del `67.92%`) permite inspeccionar ficheros de cientos de KB y devolver solo `artifacts`, `errors` y `summary` en vez del contenido completo.
- Verificacion de calidad de datos de agentes: el propio esquema y el verificador de grounding permiten auditar trazas de agentes para localizar salidas alucinadas (`1.25%` de tasa en `pass@2`) antes de usarlas como datos de entrenamiento.
- Evaluacion comparativa de truncado determinista: como baseline como servicio: el modelo supera al truncado head-tail en `32.85` puntos de recall de hechos criticos, por lo que sirve como alternativa sustituible a una heuristica sin dependencia de modelo.

## Benchmarks y rendimiento

Los datos provienen del split congelado `locked_test` de `240` filas (`40` por dominio) evaluado con `llama.cpp b13729`, `Q5_K_M`, `n_ctx=8192`, `max_tokens=1280`, `repeat_penalty=1.05`, `temperature=0.0` y decodificacion con gramatica `json_schema`. Entrenamiento con semilla unica `42`; los autores no reportan varianza entre semillas.

| Sistema | JSON estricto | Precision de status | Recall de hechos criticos | Todos los hechos preservados | Alucinacion | Compresion mediana |
|---|---:|---:|---:|---:|---:|---:|
| `deterministic_head_tail` | 100.00% | 67.08% | 44.08% | 3.33% | 0.00% | 5.25x |
| `openbmb/MiniCPM5-1B` instruct sin ajustar (`Q5_K_M`) | 94.17% | 77.92% | 27.88% | 0.42% | 10.83% | 7.42x |
| `Qwen/Qwen3-0.6B` instruct sin ajustar (`Q5_K_M`) | 100.00% | 89.17% | 32.48% | 1.25% | 7.50% | 7.79x |
| Alembic 1.0 (`r=16`, `max_tokens=384`) | 90.83% | 87.92% | 77.05% | 29.58% | 4.17% | 5.96x |
| Alembic 1.1 (`r=32`, `pass@1` greedy) | 99.58% | 96.25% | 76.93% | 27.08% | 2.92% | 6.10x |
| Alembic 1.1 (`r=32` + `pass@2` parametrico) | 100.00% | 96.67% | 76.65% | 27.08% | 1.25% | 6.11x |

Desglose por dominio (`pass@1` greedy, 40 filas por dominio):

| Dominio | JSON estricto | Precision de status | Recall de hechos criticos | Todos los hechos preservados | Alucinacion | Compresion mediana |
|---|---:|---:|---:|---:|---:|---:|
| `build_compile_error` | 100.00% | 100.00% | 85.36% | 47.50% | 2.50% | 5.86x |
| `git_diff_status` | 100.00% | 100.00% | 83.79% | 35.00% | 5.00% | 4.94x |
| `pytest_unittest` | 100.00% | 95.00% | 82.26% | 27.50% | 2.50% | 8.53x |
| `python_traceback` | 97.50% | 92.50% | 72.22% | 25.00% | 0.00% | 7.71x |
| `colab_training_log` | 100.00% | 92.50% | 70.00% | 12.50% | 2.50% | 5.80x |
| `large_file_or_json` | 100.00% | 97.50% | 67.92% | 15.00% | 5.00% | 7.95x |

Ganancias pareadas (bootstrap pareado sobre `pass@1`): `+49.04` puntos de recall frente a `MiniCPM5-1B` sin ajustar (SE `1.67`, IC95% `[+45.72, +52.28]`), `+44.44` puntos frente a `Qwen3-0.6B` (SE `1.72`, IC95% `[+41.07, +47.75]`) y `+32.85` puntos frente a truncado determinista. Tests de McNemar exactos bilaterales en `pass@1`: precision de status `44` victorias y `0` derrotas frente a `MiniCPM5-1B` (`p < 1e-8`) y `18-1` frente a `Qwen3-0.6B` (`p = 7.6e-5`); grounding `23-4` frente a `MiniCPM5-1B` (`p = 0.000311`) y `18-7` frente a `Qwen3-0.6B` (`p = 0.0433`).

## Requisitos de hardware

- Inferencia en CPU: viable gracias al paquete GGUF (`minicpm5-1b-q5_k_m.gguf` de `786.87 MB` y LoRA `alembic-1.1-distiller-lora-f16.gguf` de `44.85 MB`), evaluado con `llama.cpp b13729` y `n_ctx=8192`, `max_tokens=1280`.
- VRAM estimada: no disponible de forma explicita; para el modelo base de 1B en `Q5_K_M` el peso ronda los ~0.79 GB, por lo que cabria en cualquier GPU consumer con holgura, aunque el dato no esta publicado.
- GPUs recomendadas: no hay recomendaciones especificas publicadas; el diseno apunta a ejecucion local en CPU.
- GPU consumer: si cabe (modelo base de 1B y adaptador de 22.4M); no se especifican modelos concretos (RTX 4090, etc.).
- Despliegue: `llama.cpp` (probado en build `b13729`) con `json_schema` nativo, PEFT/safetensors via libreria `peft`, y despliegue GGUF local; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se cita un verificador de grounding "sub-milisegundo" y `max_tokens=1280` como limite de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (recall hechos criticos, `locked_test`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alembic 1.1 (`r=32` sobre `MiniCPM5-1B`) | 22.4M entrenables + base 1B | `4096` (entrenamiento) / `8192` (eval) | `76.93%` (`pass@1`), `99.58%` JSON estricto | `Apache-2.0` | Hugging Face + GGUF |
| `openbmb/MiniCPM5-1B` instruct | 1B | No disponible | `27.88%` (`pass@1`), `94.17%` JSON estricto | `Apache-2.0` | Hugging Face |
| `Qwen/Qwen3-0.6B` instruct | 0.6B | No disponible | `32.48%` (`pass@1`), `100.00%` JSON estricto | No disponible en la informacion | Hugging Face |
| Alembic 1.0 (`r=16`) | 22.4M (no disponible el detalle) | `4096` | `77.05%` recall, `90.83%` JSON estricto, `4.17%` alucinacion | `Apache-2.0` | Version anterior del mismo autor |
| Truncado determinista `head_tail` | 0 | N/A | `44.08%` recall, `0%` alucinacion, `5.25x` compresion | N/A | Heuristica sin modelo |

La ventaja de Alembic 1.1 sobre `MiniCPM5-1B` y `Qwen3-0.6B` sin ajustar es de `44`-`49` puntos de recall de hechos criticos, con un coste de `6.10x` de compresion (frente a `7.42x` y `7.79x` de los modelos base, que resumen mas pero retienen menos hechos). Frente a Alembic 1.0 mejora la tasa de JSON estricto (`99.58%` frente a `90.83%`) y reduce la alucinacion (`2.92%` frente a `4.17%`), a costa de un recall ligeramente menor (`76.93%` frente a `77.05%`).

## Limitaciones y advertencias

- Solo ingles (`en`); no se evalua ni soporta castellano.
- Modelo especializado en una unica tarea (compresion de salida de herramientas a JSON); no es un asistente general y no se reportan capacidades de razonamiento, codigo generativo, vision ni tool calling propio.
- Riesgo de alucinacion medido de `2.92%` en `pass@1` y `1.25%` en `pass@2`; el propio esquema exige copiar hechos literalmente, pero el modelo puede omitirlos o inventar metricas (peor en `git_diff_status` y `large_file_or_json`, con `5.00%` de alucinacion cada uno y solo `15.00%` de preservacion de todos los hechos en `large_file_or_json`).
- Preservacion completa de hechos baja (`27.08%` global, `12.50%` en `colab_training_log`): si el consumidor necesita todos los hechos y no solo los criticos, el resumen puede ser insuficiente.
- Evaluacion con semilla unica (`42`); los propios autores indican que no se afirma varianza entre semillas.
- `Q4_K_M` no alcanza paridad de recall (`68.77%` frente a `75.20%` con `F16`), por lo que no se recomienda su cuantizacion agresiva.
- Dependencia de decodificacion con gramatica `json_schema` para el `99.58%` de JSON estricto; en otros runtimes el rendimiento de formato puede degradarse.
- Licencia `Apache-2.0` en adaptador y modelo base, por lo que el uso comercial esta permitido segun la informacion disponible; aun asi, el modelo base tiene sus propios terminos que deben revisarse.
- Entrenado con datos sinteticos destilados de `DeepSeek-V4.1-Flash` (1.586 filas) mas 22 trazas internas privadas no publicadas; no hay auditoria independiente de posibles sesgos de esos datos.
- Ventana de entrenamiento de `4096` tokens, aunque la evaluacion use `n_ctx=8192`: entradas muy largas pueden degradar la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marinarosa/alembic-1.1
- Paquete GGUF: https://huggingface.co/marinarosa/alembic-1.1-GGUF
- Dataset sintetico abierto: https://huggingface.co/marinarosa/alembic-1-open-dataset
- Codigo, notebooks y arnes de evaluacion: https://github.com/amphetamarina/alembic-1
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
