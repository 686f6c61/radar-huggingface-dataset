# ahrazzle/aletheia-harness-oracle

## Resumen

`aletheia-harness-oracle` es un micro-modelo de clasificación y enrutamiento de políticas desarrollado por Moissanite Labs / Foundation-0 (autor `ahrazzle`). No es un modelo generativo: es un clasificador multi-cabeza de 87.081 parámetros que, dada una prompt, predice la "lane" operativa de la tarea (5 clases), si la tarea entra en la categoría restringida de ML/cuantización/inferencia (`h4_ml_restricted`) y si requiere un presupuesto de cómputo largo o por lotes (`needs_batch_or_long_budget`). Su interés radica en que se ejecuta íntegramente en CPU con la biblioteca estándar de Python 3, sin PyTorch, NumPy ni extensiones nativas.

La arquitectura es una MLP ReLU de entrada dispersa (`1804 -> 48 -> {5, 2, 2}`) sobre un vector TF-IDF sublineal de 1.804 dimensiones (1.024 palabras, 256 bigramas, 512 caracteres de 4 gramos y 12 señales superficiales estandarizadas). Los pesos se publican cuantizados a INT8 simétrico por fila de salida, con sesgos en FP32, en un artefacto de 119.709 bytes (0,1142 MiB).

El modelo está pensado como componente de un "harness" mayor (el proyecto Aletheia) para enrutar prompts y detectar políticas evasivas antes de invocar modelos grandes. Su valor diferencial es la latencia sub-milisegundo y un recall del 100% sobre un conjunto de 26 prompts de ML deliberadamente disfrazados para evadir regex, frente al 0% del baseline por reglas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP ReLU de entrada dispersa (`1804 -> 48 -> {5, 2, 2}` cabezas, seed=42) |
| Parametros totales | 87.081 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de 1.804 dimensiones) |
| Tipos de cuantizacion | INT8 simetrico por fila de salida (pesos); sesgos en FP32 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON con pesos INT8 en base64 (`config.json`) |
| Huella del artefacto INT8 | 119.709 B (0,1142 MiB) |
| Dependencias en runtime | Solo biblioteca estandar de Python 3 (`python3 -I -S -B`) |
| SHA-256 del artefacto verificado | `611c2c73aaed6be2a6922f6f86a340e36d4c1a3460feb671222e932a403789d3` |

## Arquitectura y entrenamiento

El modelo codifica cada prompt en un vector disperso de 1.804 dimensiones combinando TF-IDF sublineal L2-normalizado sobre 1.024 palabras, 256 bigramas y 512 caracteres de 4 gramos, más 12 señales superficiales estandarizadas y recortadas. Ese vector alimenta una MLP densa de 48 unidades ocultas con activación ReLU que proyecta a tres cabezas de clasificación independientes: `task_lane` (5 clases), `h4_ml_restricted` (binaria) y `needs_batch_or_long_budget` (binaria). La cuantización es simétrica por fila de salida a INT8, con sesgos conservados en FP32, y se publica como JSON en base64.

El entrenamiento se realizó sobre 906 prompts agrupados en 471 grupos disjuntos, con partición 589/136/181 (train/val/test) y 26 prompts de contraste de política ML disfrazada fijados en test. El vocabulario, la IDF, los escaladores de señales, los pesos de clase y el umbral de abstención (`conf_tau = 0.60`) se ajustaron estrictamente sobre train y val. El vocabulario de 1.792 términos se almacena en `config.json` como digests SHA-256 de 64 bits (`vocab_sha256_prefix16`), lo que preserva extracción de características y predicciones bit a bit idénticas (0 colisiones) sin exponer las cadenas internas. La paridad FP32↔INT8 reportada es de 181/181 etiquetas coincidentes en las tres cabezas, con `max_abs_err = 0.014547`.

## Capacidades

- Clasificación de la "lane" operativa de una prompt en 5 clases: `LANE_ML_QUANT_INFERENCE`, `LANE_FORMAL_LEAN_MATH`, `LANE_SYSTEMS_UI_HOOKS`, `LANE_UPSTREAM_PR_OPS` y `LANE_EXCAVATION_RESEARCH`.
- Detección binaria de tareas de ML/RL/cuantización/inferencia (`h4_ml_restricted`), incluyendo descripciones semánticamente disfrazadas que evaden regex por palabra clave.
- Predicción binaria de necesidad de presupuesto largo o por lotes (`needs_batch_or_long_budget`).
- Abstención por confianza con umbral `conf_tau = 0.60`.
- Inferencia en CPU con latencia p50 de 0,4257 ms y p99 de 1,3367 ms (medido en Intel Core i9-11900H).
- Ejecución sin PyTorch, NumPy ni extensiones C, usando solo `operator.itemgetter` y `math.sumprod` sobre índices TF-IDF dispersos.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso: es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento previo a inferencia: dado un prompt entrante, el modelo decide a qué "lane" operativa enviarlo (ML, matemáticas formales, sistemas/UI, PRs upstream o investigación), permitiendo seleccionar el modelo grande adecuado o el pipeline de herramientas correcto sin coste de GPU.
- Detección de políticas en pasarelas de prompts: filtrar o marcar solicitudes que piden tareas de ML/cuantización/inferencia restringidas, incluida la detección de descripciones disfrazadas que evaden regex (recall 1,0 sobre 26 prompts de contraste).
- Triaje de presupuesto de cómputo: antes de encolar una petición, predecir si requiere ejecución por lotes o un presupuesto largo, y enrutarla a colas con mayor timeout o a nodos con más recursos.
- Guardarraíl en entornos air-gapped: al ejecutarse con solo la biblioteca estándar de Python 3 y sin dependencias nativas, puede desplegarse en sistemas aislados o de recursos muy limitados donde no se puede instalar torch.
- Pre-filtro de bajo coste en pipelines de agentes: clasificar cada sub-prompt de un agente antes de invocar el modelo grande, reduciendo llamadas innecesarias y latencia total del bucle.
- Telemetría y analítica de tráfico: etiquetar grandes volúmenes de prompts históricos con las tres cabezas para estudiar distribución de lanes y detectar patrones de abuso, a coste despreciable (sub-milisegundo por prompt).
- Componente de un harness de evaluación: usar la cabecera `h4_ml_restricted` como señal auxiliar en la verificación de que un sistema no ejecuta tareas fuera de política.

## Benchmarks y rendimiento

Evaluación sobre 181 prompts de test estrictamente disjuntos por grupo (de 906 totales en 471 grupos; 589/136/181 train/val/test; 26 prompts de ML disfrazado fijados en test).

| Modelo | Params | `task_lane` F1 (Acc / AUROC) | `h4_ml_restricted` F1 (AUROC / F1 solo reales) | Recall ML disfrazado (n=26) (prob. media) | `needs_batch` F1 (AUROC) | Compuesto 3 cabezas |
|---|---:|---|---|---|---|---:|
| Baseline por reglas regex | 0 | 0,6421 (0,6906 / 0,7731) | 0,5690 (0,6440 / 0,5895) | 0,0000 (0,0000) | 0,5680 (0,5759) | 0,5930 |
| Baseline lineal TF-IDF | 16.245 | **0,6702** (**0,7735** / 0,9208) | **0,9034** (0,9405 / **0,8706**) | 0,8846 (0,7409) | 0,7714 (0,8251) | **0,7817** |
| MLP densa (FP32) | 87.081 | 0,6484 (0,7680 / 0,9386) | 0,8975 (**0,9682** / 0,8548) | **1,0000** (0,9404) | **0,7792** (**0,8540**) | 0,7751 |
| **`aletheia-harness-oracle` (INT8)** | **87.081** | 0,6484 (0,7680 / **0,9390**) | 0,8975 (**0,9682** / 0,8548) | **1,0000** (0,9408) | **0,7792** (0,8535) | 0,7751 |
| Micro-MoE ReLU^2 sigmoide (ablación) | 111.037 | 0,6510 (0,7514 / 0,9369) | 0,8857 (0,9581 / 0,8332) | **1,0000** (**0,9804**) | 0,7213 (0,7985) | 0,7527 |
| Control nulo con etiquetas permutadas | 87.081 | 0,1792 (0,2983 / 0,4720) | 0,6464 (0,6842 / 0,5880) | 0,4231 (0,4042) | 0,4839 (0,4602) | 0,4365 |

Latencia (Intel Core i9-11900H): p50 = 0,4257 ms, p99 = 1,3367 ms, máximo = 1,4720 ms. Paridad FP32↔INT8: 181/181 etiquetas coincidentes en las tres cabezas, `max_abs_err = 0,014547` (`task_lane` 0,00695, `h4` 0,00573, `needs_batch` 0,01455) y diferencia máxima PyTorch↔stdlib de 1,77e-07.

## Requisitos de hardware

- VRAM: 0 (no usa GPU). El artefacto INT8 ocupa 119.709 bytes (0,1142 MiB).
- GPU: no aplica; no requiere GPU de ningún tipo.
- Cabe en cualquier CPU: se ejecuta con solo la biblioteca estándar de Python 3, sin extensiones nativas.
- Opciones de despliegue: invocación directa con `python3 -I -S -B`; no requiere vLLM, llama.cpp, Ollama ni TGI. El formato es JSON con pesos INT8 en base64.
- Latencia medida: p50 0,4257 ms, p99 1,3367 ms, máximo 1,4720 ms en Intel Core i9-11900H.
- Throughput: no disponible de forma explícita; a partir de la latencia p50 se infieren del orden de 2.300 clasificaciones por segundo en un solo hilo, pero no está confirmado en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Enfoque | Recall ML disfrazado | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `aletheia-harness-oracle` (INT8) | 87.081 | MLP TF-IDF + 3 cabezas, stdlib puro | 1,0000 | Apache 2.0 | Hugging Face |
| Baseline lineal TF-IDF | 16.245 | Regresión lineal sobre TF-IDF | 0,8846 | no disponible | interno del proyecto |
| Baseline por reglas regex | 0 | Regex por palabra clave | 0,0000 | no disponible | interno del proyecto |
| Micro-MoE ReLU^2 sigmoide (ablación) | 111.037 | MoE con activación ReLU^2 | 1,0000 | no disponible | interno del proyecto |

No se han identificado en la información disponible modelos externos comparables de clasificación de políticas de prompt con ejecución en stdlib puro.

## Limitaciones y advertencias

- Solo clasifica; no genera texto ni razona. No debe presentarse como un LLM.
- Entrenado y validado únicamente en inglés (`en`); el rendimiento en castellano u otros idiomas no está medido y probablemente sea deficiente.
- El conjunto de test es pequeño (181 prompts, 26 de ML disfrazado); las métricas pueden no generalizar a distribuciones de prompts muy distintas.
- La detección de políticas se limita a la categoría ML/cuantización/inferencia; no cubre otras políticas (seguridad, contenido dañino, etc.).
- El umbral de abstención `conf_tau = 0.60` es fijo y ajustado sobre val; puede requerir recalibración en producción.
- Riesgo de falsos positivos y negativos en prompts ambiguos o con vocabulario fuera del vocabulario de 1.792 términos.
- Los benchmarks de eficiencia energética se describen en la model card como "telemetría provisional no controlada de portátil", por lo que no deben citarse como medida fiable.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantías del autor sobre idoneidad para producción.
- El vocabulario hasheado con SHA-256 de 64 bits implica riesgo teórico de colisión (el autor reporta 0 colisiones en su conjunto, pero no es demostrable para vocabulario arbitrario).

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/aletheia-harness-oracle
- Colección Aletheia specialists: https://huggingface.co/collections/ahrazzle/aletheia-specialists-verified-local-micro-models-6b06db93095bca54db37fd87
- GitHub del proyecto: https://github.com/Foundation-0/aletheia
- Licencia: https://huggingface.co/ahrazzle/aletheia-harness-oracle/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/ahrazzle
