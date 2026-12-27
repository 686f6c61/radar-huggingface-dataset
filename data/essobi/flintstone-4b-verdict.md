# essobi/FlintStone-4B-Verdict

## Resumen
FlintStone-4B-Verdict es un adaptador LoRA de rango 16 sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario essobi dentro del proyecto FlintStone, una suite de generacion de datos sinteticos de preentrenamiento. Su funcion concreta es actuar como filtro de calidad y grounding en una sola pasada de inferencia: recibe un texto fuente, una pregunta y una respuesta candidata, y devuelve una probabilidad calibrada de que la respuesta sea correcta y este fundamentada en el texto.

La relevancia del modelo reside en su eficiencia y en su calibracion. Solo requiere `max_tokens=1` y `logprobs=20`, y extrae la probabilidad `p_hard_ok` a partir de la diferencia de logprobs entre los tokens " Yes" y " No", aplicando una calibracion de Platt incluida en el repositorio. Con ello, permite filtrar selectivamente corpus sinteticos y hacer ranking best-of-N sin coste adicional de generacion.

Forma parte de un ecosistema de cinco LoRAs co-alojables en una sola GPU mediante vLLM (`--enable-lora --max-loras 5 --max-lora-rank 64`), cubriendo el ciclo completo: generacion de consultas (Query), planificacion (Instruct), razonamiento (Reasoning), respuesta multilingue (Answer) y verificacion (Verdict).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-4B; el backbone usa `Qwen3_5ForConditionalGeneration` con atencion `self_attn` y `linear_attn` (proyecciones Gated DeltaNet) y MLP |
| Parametros totales | Base Qwen3.5-4B (~4B); adaptador LoRA rango `r=16`, tamano ~117 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | en, es, fr, it, de, pl, nl, la, pt, uk, ar, ru, hi, ja, el (15 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), repo de 0.1 GB |

## Arquitectura y entrenamiento
El adaptador se entrena sobre el backbone congelado Qwen/Qwen3.5-4B con LoRA de rango 16. Las capas adaptadas incluyen `model.language_model.layers.*` en `self_attn`, `linear_attn` (Gated DeltaNet) y `mlp`. La tarea es de clasificacion binaria en un unico token: la cabeza se evalua sobre los tokens " Yes" y " No", y la diferencia de logprobs se transforma en probabilidad mediante `p_hard_ok = sigmoid((logit_diff + 1.45392) / 0.61659)`.

El entrenamiento usa BCE de dos logits en una sola posicion, con repeticion de anclas de fallo mediante `VerdictReplayBuffer` (variante `ld-verdict-v6b-hard_best`). Los parametros de calibracion de Platt se distribuyen en `platt_calibration.json`. El modelo esta pensado para residir en VRAM junto a los otros cuatro LoRAs sobre el mismo backbone, permitiendo sintetizacion, planificacion, razonamiento, respuesta y verificacion en un unico proceso GPU.

## Capacidades
- Evaluacion de grounding: determina si una respuesta candidata esta fundamentada en el texto fuente.
- Evaluacion de correccion: emite un veredicto Yes/No sobre la validez de la respuesta.
- Probabilidad calibrada (`p_hard_ok`) para filtrado selectivo y ranking best-of-N.
- Inferencia en una sola pasada (`max_tokens=1`), apta para lotes masivos de sintesis de datos.
- Soporte de 15 idiomas en la plantilla de evaluacion (incluyendo latin, arabe, hindi, japones y griego).
- Integracion con vLLM (multi-LoRA) y con el CLI `flintstone` para sintetizar y publicar shards Parquet.
- Plantilla de prompt con etiquetas think de chat (`<|im_start|>`/`<|im_end|>`) para evaluaciones yes/no.

## Casos de uso
- Filtrado de corpus sinteticos de preentrenamiento: usar `p_hard_ok` para conservar solo pares (texto, pregunta, respuesta) con alta probabilidad de correccion y grounding, con opcion de abstencion selectiva del 20% que eleva la tasa `hard_ok` a 95.8–96.7%.
- Ranking best-of-N en pipelines de generacion: puntuar multiples respuestas candidatas generadas por los LoRAs hermanos sin coste de generacion adicional (una sola pasada de 1 token).
- Auditoria de datasets existentes: evaluar pares Q/A de un corpus ya construido y detectar respuestas no soportadas por el texto fuente.
- Control de calidad en pipelines CI de datos: integrar el LoRA en un job de `vLLM` que descarta registros con probabilidad baja antes de publicar shards Parquet en Hugging Face Hub.
- Generacion de preguntas guiada por calidad: combinado con FlintStone-4B-Query, usar Verdict para validar las preguntas generadas en los ejes positive/negative/absurd/ambiguous.
- Evaluacion multilingue de QA grounded: verificar respuestas en los 15 idiomas soportados dentro de la misma GPU, sin contenedores externos.
- Deteccion de fuga de frases tecnicas: como filtro secundario del LoRA de respuesta, ya que `Answer` reporta un 5% de fuga de frases tecnicas de contenedor frente al 25% previo.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| AUROC | 0.8058 | Holdout emparejado de 120 filas |
| Brier Score | 0.0718 | Holdout emparejado de 120 filas |
| ECE (Expected Calibration Error) | 0.0600 | Holdout emparejado de 120 filas |
| `hard_ok` retenido (20% abstencion) | 95.8–96.7% | Filtrado selectivo |
| Fallos en banda de confianza superior (top 53%) | 0 | Filtrado selectivo |

No se han publicado resultados de benchmarks de generacion (MMLU, HumanEval, GSM8K) para este adaptador, dado que su tarea es de clasificacion binaria en un token y no de generacion libre.

## Requisitos de hardware
- VRAM: depende del backbone Qwen3.5-4B (~8 GB en fp16, ~4 GB en int8) mas 117 MB del adaptador LoRA; no se han publicado cifras exactas de VRAM en la informacion disponible.
- Co-alojamiento: disenado para residir con los otros cuatro LoRAs (`--max-loras 5 --max-lora-rank 64`) en una unica GPU, reduciendo el numero de procesos necesarios.
- GPU recomendadas: no disponible en la informacion proporcionada; el uso previsto con vLLM sugiere GPU de datacenter (A100, H100) o consumer de gama alta como RTX 4090.
- Despliegue: `vLLM` (multi-LoRA), `transformers` + `peft` via `Qwen3_5ForConditionalGeneration`, y CLI `flintstone serve`.
- Latencia y throughput: no disponibles en la informacion proporcionada; la inferencia requiere solo una pasada con `max_tokens=1`, lo que reduce el coste frente a un juez generativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| essobi/FlintStone-4B-Verdict | LoRA r=16 sobre 4B | No disponible | AUROC 0.8058; Brier 0.0718; ECE 0.0600 | Apache-2.0 | Hugging Face + GitHub |
| essobi/FlintStone-4B-Reasoning | LoRA r=64 sobre 4B | No disponible | 97.73% QAG holdout; 93.10% GSM8K (1-stage); 77.86% hard_ok 7-task | Apache-2.0 (segun repo) | Hugging Face |
| essobi/FlintStone-4B-Answer | LoRA r=32 sobre 4B | No disponible | 95.83% gated hard_ok (120 filas, 15 idiomas) | Apache-2.0 (segun repo) | Hugging Face |
| essobi/FlintStone-4B-Query | LoRA r=32 sobre 4B | No disponible | 55.83% 4-class strict holdout yield | Apache-2.0 (segun repo) | Hugging Face |

No se dispone de comparativas con jueces externos (por ejemplo, modelos de verificacion independientes) en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: el veredicto se apoya en la plantilla de prompt y en la probabilidad calibrada; no se han documentado tasas de falsos positivos mas alla del holdout de 120 filas.
- Limitacion de evaluacion: el holdout reportado es pequeno (120 filas), por lo que las metricas de calibracion pueden variar en dominios fuera de distribucion.
- Dependencia del backbone: el adaptador solo es valido sobre Qwen/Qwen3.5-4B o variantes compatibles; cambiar de backbone invalida la calibracion de Platt.
- Dependencia de plantilla: las metricas asumen el formato de prompt exacto con `max_tokens=1` y `logprobs=20`; desviarse puede alterar `p_hard_ok`.
- Idiomas: el modelo declara 15 idiomas, pero no se detalla el rendimiento por idioma ni la distribucion de datos de entrenamiento.
- Licencia: Apache-2.0, permite uso comercial; el proyecto GitHub y la coleccion se distribuyen bajo la misma licencia, con el corpus de ejemplo bajo CC-BY-4.0.
- Produccion: el modelo es un clasificador binario, no un generador; su uso debe combinarse con los LoRAs de generacion y con un umbral de abstencion calibrado.

## Enlaces
- Hugging Face: https://huggingface.co/essobi/FlintStone-4B-Verdict
- Coleccion FlintStone (5 LoRAs + muestra de corpus): https://huggingface.co/collections/essobi/flintstone-5-lora-synthetic-pre-training-data-forge-6b30812b3195a1105bd601c2
- Repositorio GitHub: https://github.com/data2json/FlintStone
- Post de lanzamiento: https://logprobs.top/2026/12/introducing-flintstone-4b-synthetic-pretraining-forge/
- Dataset de ejemplo: https://huggingface.co/datasets/essobi/FlintStone-Sample-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaptadores hermanos: https://huggingface.co/essobi/FlintStone-4B-Query , https://huggingface.co/essobi/FlintStone-4B-Instruct , https://huggingface.co/essobi/FlintStone-4B-Reasoning , https://huggingface.co/essobi/FlintStone-4B-Answer
