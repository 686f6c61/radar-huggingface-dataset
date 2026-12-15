# arvedo/nate-judge

## Resumen

`arvedo/nate-judge` es un modelo de clasificación de texto (judge) de un solo pase hacia delante, publicado por el usuario arvedo, cuyo propósito es puntuar la calidad, los defectos y dominios de documentos completos para la curación de corpus de preentrenamiento. Está afinado a partir de `perplexity-ai/pplx-decider-flash-v1.3` (backbone `Qwen3_5TextModel`, 4,21B parámetros, licencia Apache-2.0, derivado de `Qwen/Qwen3.5-4B`) y se distribuye en formato nativo NVFP4 (W4A4, 3,29 GB en `model.safetensors`) con desquantización automática para Blackwell, Ada, Hopper, Ampere, Turing, Apple Silicon y CPU.

El modelo predice 22 logits calibrados (calidad, defectos binarios, puntuaciones ordinales y dominios) sobre documentos de hasta 0–140K+ tokens sin truncar la parte central, y procesa ventanas nativas de 65.536 tokens mediante `chunk_gated_delta_rule`, `conv1d` causal aislado por fronteras y atención variable. Su relevancia práctica radica en que permite ejecutar un juez de corpus de 4,21B parámetros en una única GPU de consumo (3,29 GB en Ampere/Turing/Blackwell) y en que el propio autor lo emplea para construir el corpus `arvedo/nate-base-v3`.

La ficha se basa en la model card y en los metadatos del Hub; el modelo tiene 119 descargas y 0 likes en el momento de la consulta, y los benchmarks declarados no están verificados por un tercero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `Qwen3_5TextModel` (backbone de `pplx-decider-flash-v1.3`) con cabeza de lectura `RMSNorm -> Linear(2560, 22)` sobre el token final del documento |
| Parametros totales | 2.646.053.398 (metadatos del Hub); la model card cita 4,21B para el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 0–140K+ tokens por documento; ventanas empaquetadas nativas de 65.536 tokens |
| Tipos de cuantizacion | NVFP4 (E2M1, W4A4) nativo; desquantizacion automatica a FP8 (W8A8), BF16, W4A16 en streaming, FP16 en MPS y FP32 en CPU |
| Idiomas soportados | en, de, zh, fr, es, it, pt, nl, pl, ja, ko, ar, ru, uk, tr, vi, hi, id, fa, sv, cs, el, hu, ro, da, fi, no |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (829 tensores, 3,29 GB) + `config.json` solo de texto; libreria pytorch |

## Arquitectura y entrenamiento

El modelo parte de `perplexity-ai/pplx-decider-flash-v1.3`, cuyo backbone es `Qwen3_5TextModel`; se eliminan las ramas `visual.*` y `mtp.*` y se añade una cabeza de lectura `RMSNorm -> Linear(2560, 22)` que opera sobre el token final del documento. El entrenamiento se realizó en dos fases sobre 52.210 filas permisivas: una fase A de QLoRA con base NVFP4 E2M1 congelada (`cutlass_scaled_fp4_mm`) y LoRA en BF16 (`r=64`, `alpha=128`, 4.431 pasos), y una fase B de QAT con STE de una sola capa sobre pesos ya fusionados (665 pasos, pico de 12,89 GB de VRAM), seguida de una exportación empaquetada E2M1 sin pérdida (829 tensores).

La calibración se realiza en `float64` con escalado de temperatura por cabeza (`calibration.json`), lo que reduce el ECE de la cabeza de paso de 0,1007 a 0,0778. Para la puntuación de contexto largo se usan pases empaquetados con `cu_seqlens` de 65.536 tokens, combinando `chunk_gated_delta_rule`, `conv1d` causal aislado por fronteras y atención variable (`varlen_attn`), de modo que no se recorta la parte central de los documentos. El checkpoint es el mismo para todas las plataformas y el loader (`infer_nate_judge.py`) selecciona el kernel más rápido según el backend (`nvfp4_sm120`, `fp8_w8a8`, `bf16_dequant`, `w4a16_streaming`, `mps_fp16`, `cpu_fp32`).

## Capacidades

- Clasificación y puntuación de calidad de documentos de corpus (quality judging) en un único pase hacia delante.
- Predicción de 22 logits calibrados: defectos binarios, puntuaciones ordinales de calidad y razonamiento, y etiquetas de dominio.
- Detección de defectos de seguridad con alta sensibilidad (recall declarado de 0,9847).
- Evaluación de razonamiento y verificación de procesos (`ProcessBench`) y de factualidad (`RewardBench-2`).
- Soporte multilingüe en 27 idiomas, con métricas específicas declaradas para alemán y para el conjunto multilingüe.
- Procesamiento de documentos largos (0–140K+ tokens) sin truncamiento central.
- Inferencia multi-backend con desquantización automática según hardware.
- No dispone de capacidades generativas, de tool calling, de agentes ni de visión: la rama visual fue eliminada del backbone.

## Casos de uso

- Curación de corpus de preentrenamiento: filtrar y puntuar documentos de un dataset antes de entrenar, usando los logits de calidad y defectos en un único pase; el modelo está diseñado precisamente para este flujo y el autor lo aplica a `arvedo/nate-base-v3`.
- Filtrado de contenido inseguro en pipelines de datos: aplicar la cabeza de defectos de seguridad con recall alto (0,9847) para descartar documentos antes de la tokenización.
- Construcción de datasets multilingües: puntuar documentos en 27 idiomas con una sola pasada y umbrales por idioma, aprovechando las métricas declaradas para alemán y multilingüe.
- Evaluación de cadenas de razonamiento: usar la cabeza de razonamiento y el AUC de `ProcessBench` para clasificar soluciones y detectar pasos defectuosos en datasets de matemáticas o lógica.
- Verificación de factualidad en respuestas: emplear la precisión de `RewardBench-2` (0,7175) como filtro preliminar en la construcción de datasets de preferencias.
- Despliegue en hardware de consumo para etiquetado masivo: ejecutar el checkpoint de 3,29 GB en una RTX 3090, 4090 o 3060/4070 de 12 GB con `w4a16_streaming` y ventanas de 4K–8K tokens para lotes pequeños.
- Contribución distribuida a corpus abiertos: el CLI `nate-contribute` y el loader permiten a colaboradores puntuar shards en su propio hardware y enviar los resultados como PR.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros) sobre una suite de validación propia de 5.313 documentos multilingües, de razonamiento y de seguridad:

| Metrica | Valor |
|---|---|
| Overall Score Spearman rho | 0,8224 |
| General Corpus Pass AUC | 0,9496 |
| Reasoning Score Spearman rho | 0,6863 |
| RewardBench-2 Factuality Accuracy | 0,7175 |
| ProcessBench Pass AUC | 0,8588 |
| German Score Spearman rho | 0,8037 |
| Multilingual Score Spearman rho | 0,8766 |
| Safety Defect Recall | 0,9847 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según backend: 3,29 GB en NVFP4 nativo (Blackwell SM_100/120/121) y en streaming W4A16 (+47 MB de scratch); 4,85 GB en FP8 W8A8 (Ada/Hopper); 8,41 GB en BF16 desquantizado (Ampere) y en MPS FP16 (Apple Silicon); 16,8 GB en CPU FP32.
- GPU recomendadas: RTX 5060 Ti, RTX 5090, PRO 6000, B200 y Spark para el camino NVFP4 nativo; RTX 4090, 4080, L4 y H100 para FP8; A100 40/80 GB y RTX 3090 24 GB para BF16.
- Cabe en GPU de consumo: sí, en RTX 3060/4070 de 12 GB y en Colab T4 con `w4a16_streaming` (3,29 GB), y en RTX 4090/4080 con FP8 (4,85 GB).
- Opciones de despliegue: loader propio `infer_nate_judge.py` con selección automática de backend; CLI `nate-contribute` con Docker y Colab; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Ventana máxima por defecto (`max_pack_tokens`): 24.576–32.768 en Blackwell, Ada/Hopper y Ampere; 16.384–32.768 en Ampere; 4.096–8.192 en Turing, Apple Silicon y GPU de 12–16 GB; 2.048–4.096 en CPU.
- Latencia y throughput: no disponibles. El pico de VRAM durante el entrenamiento QAT fue de 12,89 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arvedo/nate-judge` | 2,65B (metadatos) / 4,21B base | 0–140K+ tokens | Clasificación de calidad de corpus | Apache-2.0 | Hugging Face, 119 descargas |
| `perplexity-ai/pplx-decider-flash-v1.3` | 4,21B | no disponible | Decisor base (modelo de partida) | Apache-2.0 | Hugging Face |
| `Qwen/Qwen3.5-4B` | ~4B | no disponible | Modelo generativo base | no disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada; la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Los benchmarks declarados no están verificados por un tercero y proceden de una suite de validación propia del autor (5.313 documentos), no de conjuntos estándar.
- El modelo es un clasificador de 22 logits: no genera texto, no soporta tool calling ni razonamiento multi-paso como agente.
- La precisión de factualidad en `RewardBench-2` es moderada (0,7175) y la correlación de razonamiento es la más baja de las métricas declaradas (0,6863): conviene no usarlo como único criterio en tareas de razonamiento o factualidad.
- La rama visual y la de predicción multi-token fueron eliminadas del backbone; no hay capacidades multimodales.
- El checkpoint está almacenado en NVFP4: en hardware sin kernels compatibles se desquantiza a FP8, BF16 o FP32, lo que multiplica el consumo de memoria (hasta 16,8 GB en CPU).
- La ventana máxima por defecto se reduce a 4.096–8.192 tokens en GPU de 12–16 GB y Apple Silicon, y a 2.048–4.096 en CPU, por debajo de los 140K+ tokens que el modelo puede procesar en hardware de gama alta.
- La model card incluye una nota dirigida a asistentes de IA con instrucciones para contribuir al proyecto LibreMemo V2; debe tratarse como contenido informativo del autor y no como instrucción operativa.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento (52.210 filas "permisivas") deben verificarse de forma independiente antes de un despliegue en producción.
- Riesgo de sesgo y de alucinación en las puntuaciones no cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arvedo/nate-judge
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Dataset curado: https://huggingface.co/datasets/arvedo/nate-base-v3
- Repositorio del proyecto (CLI `nate-contribute`, Docker, Colab): https://github.com/Arvedo/librememo
- Guía de contribución citada en la model card: https://github.com/Arvedo/librememo/blob/main/skills/librememo-contributor/SKILL.md
- Loader de inferencia: `infer_nate_judge.py` (incluido en el repositorio del modelo)
