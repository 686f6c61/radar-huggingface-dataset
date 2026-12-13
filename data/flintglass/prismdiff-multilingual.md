# flintglass/PrismDiff-Multilingual

## Resumen

PrismDiff-Multilingual es un encoder multilingue de 307 millones de parametros desarrollado por Flintglass Labs, obtenido mediante fine-tuning de `jhu-clsp/mmBERT-base` sobre el corpus sintetico `flintglass/PrismDiff-Hard-Corpus`. Su tarea es la revision automatizada de pull requests: clasifica pares de diffs de Git en una etiqueta `APPROVE` (cambio limpio) u ocho categorias concretas de bug (`off_by_one_boundary`, `null_empty_edge_case`, `security_auth_bypass`, `state_mutation_aliasing`, `numerical_rounding_overflow`, `ordering_tiebreak_logic`, `error_handling_swallow`, `expiry_window_logic`). Se distribuye como `AutoModelForSequenceClassification` con `num_labels=9`, integrable directamente en `transformers` sin codigo personalizado.

El modelo sigue la arquitectura ModernBERT (familia mmBERT) y se publica junto con pesos ONNX en FP32 (1230,8 MB) e INT8 (308,6 MB), lo que permite despliegue en CPU con `onnxruntime` a bajo coste. La propuesta de valor es un clasificador especializado y ligero que supera en su tarea a modelos generativos de decenas de miles de millones de parametros evaluados zero-shot, con una huella de inferencia de dos ordenes de magnitud menor.

La relevancia actual reside en la combinacion de licencia permisiva (Apache-2.0 sobre las aportaciones propias, MIT del modelo base), soporte multilingue y artefactos ONNX verificados numericamente, lo que lo hace apto para integrarse en pipelines de CI/CD de revision de codigo sin dependencia de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT) |
| Parametros totales | 307.537.161 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (PyTorch y ONNX), INT8 (ONNX) |
| Idiomas soportados | en, multilingual |
| Licencia | Apache-2.0 (aportaciones Flintglass); modelo base MIT |
| Formato de pesos | safetensors, ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-base`, un encoder de la familia ModernBERT orientado a multilingue, y se ajusta como clasificador de secuencias con 9 etiquetas. La salida es una clasificacion de un par de diffs de PR: la etiqueta 0 corresponde a `APPROVE` y las etiquetas 1 a 8 a categorias especificas de bug. El checkpoint publicado corresponde a la epoca 5, con umbral de decision 0,42 seleccionado sobre `validation.jsonl` (300 pares en 2 dominios disjuntos, mejor pairwise de validacion 76,33%).

El entrenamiento se realizo sobre `flintglass/PrismDiff-Hard-Corpus`, un corpus 100% sintetico de diffs contrafactuales verificados por ejecucion, generado por un pipeline dual con `openai/gpt-oss-120b` y `google/gemma-4-26b-a4b-it`, cubriendo 14 dominios de entrenamiento. Los splits emplean dominios de ingenieria estrictamente disjuntos y diffs unicos, aunque sintetizados por el mismo pipeline. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplico RLHF o DPO (no procede en un encoder de clasificacion).

## Capacidades

- Clasificacion de pares de diffs de Git en 9 etiquetas (una de aprobacion y ocho de bug).
- Deteccion de categorias especificas de defecto: limites off-by-one, casos borde null/vacio, bypass de autenticacion, aliasing por mutacion de estado, redondeo/desbordamiento numerico, logica de desempate por ordenacion, silenciamiento de errores y logica de ventanas de expiracion.
- Revision automatizada de pull requests con salida discreta y umbral configurable.
- Soporte multilingue declarado (en y multilingual); el alcance exacto de idiomas no esta detallado.
- Inferencia en CPU via ONNX INT8 con `onnxruntime`, sin codigo personalizado.
- Compatibilidad nativa con `transformers` mediante `AutoModelForSequenceClassification`.
- No dispone de generacion de texto, tool calling, capacidades de agente ni vision; es un clasificador puro.

## Casos de uso

- Puerta de calidad en CI/CD: integrar el modelo como paso previo al merge que marque PRs con probabilidad de bug por encima del umbral 0,42, bloqueando la fusion hasta revision humana. Su formato ONNX INT8 permite ejecutarlo en runners sin GPU.
- Triaje de revision de codigo: clasificar cada PR entrante en una de las ocho categorias de bug para enrutarlo al revisor o equipo especializado (por ejemplo, seguridad para `security_auth_bypass`).
- Analisis estatico complementario: usar el clasificador como segunda opinion sobre diffs que las herramientas tradicionales marcan como limpios, capturando patrones semanticos que los linters no detectan.
- Monitorizacion de repositorios: procesar por lotes el historico de PRs para estimar la tasa de defectos por categoria y por dominio de ingenieria.
- Filtrado previo a revision con LLM: descartar con bajo coste los diffs limpios y reservar las llamadas a modelos generativos grandes solo para los casos sospechosos, reduciendo coste y latencia.
- Revision en entornos con requisitos de privacidad: al ejecutarse localmente en CPU con ONNX, permite analizar codigo propietario sin enviar diffs a servicios externos.
- Soporte a equipos multilingues: aplicar el modelo sobre repositorios con comentarios y codigo en varios idiomas gracias a su base mmBERT.

## Benchmarks y rendimiento

Evaluacion sobre `PrismDiff-Hard` (`hard_test`, n = 500 pares contrafactuales / 1.000 diffs, 4 dominios no vistos), datos copiados de los JSON de evaluacion del autor:

| Modelo | Pairwise Acc | Bug F1 | Hard-Benign FPR | Bug Recall | 8-Class Cat Acc |
|---|---:|---:|---:|---:|---:|
| PrismDiff-Multilingual FP32 (th=0,42) | 78,20% | 87,62% | 6,20% | 82,80% | 78,20% |
| PrismDiff-Multilingual ONNX INT8 (th=0,42) | 77,40% | 87,01% | 7,00% | 82,40% | 78,80% |
| PrismDiff-Multilingual FP32 (th=0,50 por defecto) | 77,60% | 87,03% | 5,40% | 81,20% | 77,00% |
| Gemma-4-31B-IT | 53,80% | 75,88% | 26,60% | 77,40% | 63,40% |
| Qwen3.8-27B | 51,80% | 76,49% | 35,00% | 83,60% | 66,00% |
| Qwen3.6-35B-A3B | 50,40% | 74,88% | 35,00% | 80,80% | 63,00% |
| GPT-OSS-120B | 47,00% | 74,62% | 41,80% | 84,40% | 63,80% |
| DeepSeek-V3.2 | 39,20% | 73,12% | 53,40% | 88,40% | 72,00% |

Verificacion ONNX: FP32 con `max_abs_diff = 1,00e-05` frente a PyTorch; INT8 verificado sobre los 1.000 diffs retenidos.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en FP32 el modelo ocupa aproximadamente 1,23 GB y en INT8 unos 309 MB.
- GPU recomendadas: cualquiera con al menos 2 GB de VRAM si se desea aceleracion; A100, H100 o RTX 4090 son sobredimensionadas para este encoder.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4060, etc.) e incluso en CPU.
- Opciones de despliegue: `transformers` (PyTorch), `onnxruntime` (FP32 e INT8), potencialmente `vLLM` no aplica al ser encoder; `llama.cpp` y `Ollama` no estan soportados por el formato.
- Latencia y throughput: no disponibles en la informacion proporcionada; el tamano INT8 sugiere inferencia en CPU en el orden de milisegundos por par, pero no se documenta cifra concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pairwise Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismDiff-Multilingual | 307M | no disponible | 78,20% | Apache-2.0 / MIT base | Hugging Face, ONNX incluido |
| Gemma-4-31B-IT | 31B (aprox.) | no disponible | 53,80% | no disponible en la ficha | zero-shot, sin fine-tuning |
| Qwen3.8-27B | 27B (aprox.) | no disponible | 51,80% | no disponible en la ficha | zero-shot, sin fine-tuning |
| GPT-OSS-120B | 120B (aprox.) | no disponible | 47,00% | no disponible en la ficha | zero-shot, sin fine-tuning |

La comparacion es asimetrica: los modelos generativos se evaluaron zero-shot, mientras que PrismDiff esta fine-tuneado especificamente para la tarea. No se dispone de otros clasificadores especializados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El corpus de entrenamiento y evaluacion es 100% sintetico y generado por el mismo pipeline dual; el rendimiento en codigo real de produccion puede diferir del reportado.
- El umbral 0,42 esta ajustado sobre validacion; en dominios distintos puede requerir recalibracion.
- Tasa de falsos positivos sobre benignos dificiles del 6,20% (FP32) y 7,00% (INT8): puede generar ruido en repositorios con muchos PRs limpios.
- Bug recall del 82,80% implica que aproximadamente uno de cada seis bugs no se detecta.
- Solo clasifica en las ocho categorias definidas; defectos fuera de ese conjunto no se identifican como bug.
- El alcance multilingue no esta detallado; la evaluacion reportada no desglosa por idioma.
- Licencia: las aportaciones Flintglass son Apache-2.0, pero la redistribucion de pesos derivados debe conservar el aviso MIT de mmBERT en `LICENSE-mmBERT`; conviene revisar el cumplimiento en uso comercial.
- No es un modelo generativo: no produce explicaciones ni parches, solo etiquetas.
- Riesgo de alucinacion no aplica en sentido estricto, pero si de sobreconfianza en la etiqueta asignada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismDiff-Multilingual
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset: https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
