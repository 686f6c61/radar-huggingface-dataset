# developmentseed/gazet-models

## Resumen

`developmentseed/gazet-models` es un repositorio que agrupa las distintas ejecuciones de entrenamiento (runs) de los modelos de lenguaje pequenos desarrollados por Development Seed para su geocodificador en lenguaje natural, gazet, y para sus experimentos de text-to-SQL espacial sobre DuckDB. Cada carpeta corresponde a una ejecucion concreta con los pesos fusionados en formato transformers, el adaptador LoRA, el log de entrenamiento y las respuestas del modelo a los conjuntos de test. El repositorio incluye modelos derivados de SmolLM2-135M-Instruct, Qwen3-0.6B, Qwen3.5-2B, Qwen3.5-0.8B, Qwen2.5-Coder-0.5B y LFM2.5-350M.

El modelo recomendado para geocodificacion es `plan-v5-smol135` (145 MB en GGUF q8_0), basado en SmolLM2-135M-Instruct: identifica lugares en una pregunta y redacta un plan JSON. Para text-to-SQL espacial se recomienda `rl2-v31-q3-06b`, basado en Qwen3-0.6B y afinado con GRPO en dos rondas (640 MB en q8_0, 397 MB en q4_k_m). Ambos estan disenados para ejecutarse en CPU de portatil y en el navegador via wllama, lo que los hace relevantes como ejemplo de modelos especializados de menos de 1.000 millones de parametros que cubren tareas geoespaciales concretas sin depender de infraestructura GPU.

El repositorio tiene 6.581 descargas y un tamano total de 48,3 GB, al incluir todos los runs intermedios y comparaciones. La informacion disponible no desglosa parametros totales ni longitud de contexto por run; los datos disponibles por run figuren en las tablas de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (segun modelos base: SmolLM2, Qwen3, Qwen3.5, Qwen2.5-Coder, LFM2.5) |
| Parametros totales | No disponible de forma unica: 135M (`plan-v5-smol135`), 350M (`plan-v1-lfm350`), 0.5B (`sql-v2-coder05-pub`), 0.6B (`rl2-v31-q3-06b`, entre otros), 0.8B (`sql-v1-r16-pub`), 2B (`sql-v2-q35-2b-pub`) |
| Parametros activos | No es un modelo MoE; no aplica |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF q8_0 y q4_k_m (disponibles en runs con GGUF); pesos fusionados en safetensors de transformers |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` con `license_name: per-run`; runs sobre SmolLM2, Qwen3, Qwen3.5 y Qwen2.5-Coder bajo Apache-2.0; `plan-v1-lfm350` bajo LFM Open License v1.0 |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp), adaptadores LoRA |

## Arquitectura y entrenamiento

Todos los modelos del repositorio parten de modelos base transformer decoder-only de la familia SmolLM2, Qwen3, Qwen3.5, Qwen2.5-Coder y LFM2.5, sobre los que se aplica SFT (supervised fine-tuning) y, en las ejecuciones de SQL, GRPO (group relative policy optimization) en una o dos rondas. Las ejecuciones de geocodificacion (`plan-*`) se entrenan con datos del conjunto `chatml/gazet_plan_v5` (o versiones v1 a v4) derivados de `developmentseed/gazet-dataset` y con preguntas multi-lugar; las ejecuciones de text-to-SQL (`sql-*`, `rl-*`, `rl2-*`) se entrenan con datos `chatml/v2_pub`, `chatml/v3_pub` y `rl/v3_pub` (y variantes `v1`, `v3_up3`). Existe tambien un modelo conjunto `joint-v1-q3-06b-pub` que cubre planes de gazet y SQL en un mismo modelo.

Los modelos `-pub` son reentrenamientos de ejecuciones internas con la misma configuracion sobre datos sin dos tipos de filas no publicables: limites NUTS de la UE (uso no comercial) y unas 210 parejas servidas por un proveedor cuyos terminos prohiben entrenar sobre su salida. En la mayoria de casos las diferencias contra los runs originales caen dentro del ruido, salvo `rl-q3-06b-lr2e5-pub`, que resulta 4,8 puntos inferior en `dev v1`. La evaluacion de los modelos de plan y SQL se realiza sobre los conjuntos NUTS-free (gold v1: 291 preguntas; gold v2: 137; dev v1: 686; dev new: 313; dev v3: 246) mediante coincidencia de ejecucion tolerante (lenient execution match) en porcentaje, con prompts planos sin pistas de valores.

## Capacidades

- Generacion de planes JSON de geocodificacion: identificacion de lugares en una pregunta y produccion de un plan JSON con IDs limitados a los candidatos.
- Generacion de SQL espacial para DuckDB a partir de tarjetas de esquema y una pregunta en lenguaje natural.
- Razonamiento en contexto conversacional y multi-turno (tag `conversational`).
- Inferencia en CPU y en navegador mediante llama.cpp y wllama (GGUF).
- Ejecucion sobre modelos base con licencia Apache-2.0 en la mayoria de runs; el run `plan-v1-lfm350` usa la LFM Open License v1.0.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no; solo ingles (`en`).

## Casos de uso

- Geocodificacion en produccion: usar `plan-v5-smol135` con los prompts de `gazet.lm` (`_PLACES_SYSTEM_PROMPT`, `plan_messages`), decodificar bajo el esquema JSON `gazet.plan.plan_schema` con temperatura 0 y compilar el plan a SQL en `src/gazet/plan.py`.
- Aplicacion en navegador: cargar `gguf/gazet-plan-v5-smol135-q8_0.gguf` (145 MB) via wllama para geocodificar sin servidor; es el modelo que carga la demo de navegador de gazet.
- Generacion de SQL espacial sobre DuckDB: usar `rl2-v31-q3-06b` en GGUF q8_0 (640 MB) o q4_k_m (397 MB) con el formato de prompt de `dataset/generative/student.py` y el modo de pensamiento desactivado; es el modelo de la pestana SQL de la demo de navegador.
- Prototipado de pipelines geoespaciales: emplear las carpetas de runs para comparar variantes (SFT frente a GRPO, Qwen3 frente a Qwen3.5 o Qwen2.5-Coder) con las respuestas de `predictions/` y los informes de `dataset/generative/eval/` en el repositorio de gazet.
- Despliegue en portatil o entornos sin GPU: `plan-v5-smol135` y `rl2-v31-q3-06b` caben en CPU y en memoria reducida, reduciendo coste operativo en procesos de normalizacion de direcciones o lugares.
- Evaluacion reproducible: usar los logs de entrenamiento, adaptadores LoRA y predicciones incluidas en cada carpeta para reproducir resultados y analizar diferencias dentro del ruido (intervalos de confianza del 95 % de aproximadamente ±5,5 puntos en gold v1 y ±8 en gold v2).
- Modelo combinado: `joint-v1-q3-06b-pub` permite cubrir planes de gazet y SQL en un mismo modelo con un 48,1 de coincidencia en gold v1 y 47,4 en gold v2.

## Benchmarks y rendimiento

Resultados de los modelos de geocodificacion (plan):

| Run | Base | Resultado |
|---|---|---|
| `plan-v5-smol135` | SmolLM2-135M-Instruct | Multi-lugar held-out 89,2 % con las mismas caracteristicas; test gazet 82,0 % misma geometria (referencias corregidas), lugares 99,1 % |
| `plan-v1-smol135` | SmolLM2-135M-Instruct | Test gazet 78,9 % misma geometria |
| `plan-v1-q3-06b` | Qwen3-0.6B | 82,6 % |
| `plan-v1-lfm350` | LFM2.5-350M | 82,9 % |

Resultados de los modelos de text-to-SQL (coincidencia de ejecucion tolerante, %):

| Run | Base | gold v1 | gold v2 | dev v1 | dev new | dev v3 |
|---|---|---|---|---|---|---|
| `rl2-v31-q3-06b` | Qwen3-0.6B | 58,4 | 61,3 | 82,5 | 73,5 | 82,9 |
| `rl-v31-q3-06b` | Qwen3-0.6B | 55,3 | 61,3 | 81,3 | 74,4 | 85,4 |
| `sql-v31-q3-06b` (sin GGUF) | Qwen3-0.6B | 51,9 | 57,7 | 79,2 | 70,9 | 81,7 |
| `rl2-v3-q3-06b` | Qwen3-0.6B | 52,9 | 65,0 | 81,3 | 74,4 | 81,7 |
| `sql-v2-q35-2b-pub` | Qwen3.5-2B | 54,0 | 70,1 | 81,0 | no disponible | no disponible |
| `sql-v2-coder05-pub` | Qwen2.5-Coder-0.5B | 48,1 | 44,5 | 71,6 | no disponible | no disponible |
| `joint-v1-q3-06b-pub` | Qwen3-0.6B | 48,1 | 47,4 | 76,4 | no disponible | no disponible |
| `sql-v1-r16-pub` | Qwen3.5-0.8B | 43,0 | no disponible | 70,0 | no disponible | no disponible |
| `rl2-q3-06b-pub-lr1e5` | Qwen3-0.6B | 56,4 | 53,3 | 77,7 | 73,2 | no disponible |
| `rl-q3-06b-lr2e5-pub` | Qwen3-0.6B | 56,7 | 46,7 | 75,8 | no disponible | no disponible |
| `sql-v2-q3-06b-pub` | Qwen3-0.6B | 44,7 | 43,1 | 74,2 | no disponible | no disponible |
| `modal-repro-sql-v2-q3-06b-pub` (sin GGUF) | Qwen3-0.6B | 45,4 | 46,0 | 74,9 | 66,8 | 46,7 |
| `sql-v3up3-q3-06b` (sin GGUF) | Qwen3-0.6B | 45,7 | 58,4 | 78,7 | 69,0 | 81,7 |
| `sql-v3-q3-06b` (sin GGUF) | Qwen3-0.6B | 48,5 | 59,1 | 78,1 | 68,7 | 82,5 |
| `rl-v3-q3-06b` (sin GGUF) | Qwen3-0.6B | 50,5 | 58,4 | 81,9 | 73,8 | 81,3 |

Los intervalos de confianza del 95 % son aproximadamente ±5,5 puntos en gold v1, ±8 en gold v2, ±3 en dev v1 y ±5 en dev new y dev v3, por lo que diferencias pequenas caen dentro del ruido. Los datos de benchmarks generales (MMLU, HumanEval, GSM8K) no aparecen en la informacion disponible.

## Requisitos de hardware

- Inferencia de geocodificacion: `plan-v5-smol135` en GGUF q8_0 pesa 145 MB y se ejecuta en CPU de portatil y en navegador via wllama.
- Inferencia de text-to-SQL: `rl2-v31-q3-06b` en GGUF q8_0 pesa 640 MB y en q4_k_m 397 MB; disenado para ejecutarse en portatil y en el navegador.
- GPU recomendada: no se especifican GPUs concretas en la informacion proporcionada; los modelos estan pensados para CPU. No hay datos de latencia ni throughput.
- Opciones de despliegue: llama.cpp (carpetas `gguf/`), wllama en navegador, transformers para los pesos fusionados; hay una pequena aplicacion en `dataset/generative/demo/` del repositorio de gazet.
- vLLM, TGI, Ollama y despliegue con GPU: no se mencionan en la informacion disponible.
- Cabe en GPU de consumo: no hay datos de VRAM; por el tamano de los pesos (145-640 MB en GGUF) los modelos de 135M y 0,6B son compatibles con GPUs de consumo, pero no se confirma en la informacion.

## Comparativa con modelos similares

| Modelo | Base | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `plan-v5-smol135` | SmolLM2-135M-Instruct | No disponible | Test gazet 82,0 % misma geometria; multi-lugar 89,2 % | Apache-2.0 (base) | 145 MB GGUF y transformers en el repo |
| `plan-v1-q3-06b` | Qwen3-0.6B | No disponible | Test gazet 82,6 % | Apache-2.0 (base) | Repo |
| `plan-v1-lfm350` | LFM2.5-350M | No disponible | Test gazet 82,9 % | LFM Open License v1.0 | Repo |
| `rl2-v31-q3-06b` | Qwen3-0.6B | No disponible | gold v1 58,4; dev v1 82,5 | Apache-2.0 (base) | 640 MB (q8_0) / 397 MB (q4_k_m) |
| `sql-v2-q35-2b-pub` | Qwen3.5-2B | No disponible | gold v1 54,0; gold v2 70,1 | Apache-2.0 (base) | Repo |

La comparativa con otros modelos de geocodificacion o text-to-SQL fuera del repositorio no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia `other` con `license_name: per-run`: hay que revisar la licencia de cada carpeta. La mayoria de runs derivan de modelos Apache-2.0; `plan-v1-lfm350` depende de la LFM Open License v1.0.
- Solo ingles (`en`); no se declaran capacidades multilingues.
- Contexto: no disponible en la informacion; los modelos estan disenados para prompts de gazet y esquemas de SQL concretos.
- Riesgo de alucinacion: no se cuantifica en la informacion disponible; los planes JSON se restringen a IDs candidatos mediante `gazet.plan.plan_schema` y temperatura 0 para mitigar.
- Las ejecuciones `-pub` retiran los limites NUTS de la UE (uso no comercial) y unas 210 parejas de un proveedor con terminos que prohiben entrenar sobre su salida; los runs sin sufijo `-pub` mantienen esas filas y sus restricciones.
- Los runs `plan-v2`, `plan-v3`, `plan-v4` y los anteriores a `plan-v5` se conservan como pasos intermedios; para geocodificacion se recomienda `plan-v5-smol135` y para SQL `rl2-v31-q3-06b`.
- En SQL, las diferencias pequenas en las metricas estan dentro de la incertidumbre (intervalos de ±3 a ±8 puntos segun conjunto), por lo que cambios de pocos puntos no son significativos.
- `rl-q3-06b-lr2e5-pub` es 4,8 puntos inferior en dev v1 respecto al run interno original.
- El tamano del repo (48,3 GB) no debe interpretarse como tamano del modelo; incluye todos los runs y pesos.
- El recuento de descargas (6.581) y la ausencia de likes (0) no garantizan soporte activo; el repositorio se actualiza (ultimo cambio el 30 de diciembre de 2026).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/developmentseed/gazet-models
- Proyecto gazet en GitHub: https://github.com/developmentseed/gazet
- Demo en navegador: https://developmentseed.org/gazet/
- Datasets: https://huggingface.co/datasets/developmentseed/gazet-sql-data y https://huggingface.co/datasets/developmentseed/gazet-dataset
- Informes y evaluaciones: `dataset/generative/eval/`, `eval/gazet_plan/report.txt`, `eval/gazet_multi/report.txt`, `REVIEW.md` y `FINDINGS.md` en el repositorio de gazet (no se incluyen URLs directas en la informacion proporcionada).
