# arvedo/nate-judge

## Resumen

`nate-judge` es un modelo de clasificación de texto desarrollado por el usuario `arvedo`, especializado en evaluar la calidad de documentos para curación de corpus de preentrenamiento. Está construido como un fine-tune de `perplexity-ai/pplx-decider-flash-v1.3` (4.210 millones de parámetros, licencia Apache-2.0, basado a su vez en `Qwen/Qwen3.5-4B`) y se distribuye en formato NVFP4 nativo de 4 bits con dequantización automática para múltiples backends de hardware.

El modelo predice 22 logits calibrados (calidad, defectos, puntuaciones ordinales y dominio) sobre documentos completos de hasta 140.000 tokens en un único forward pass, sin truncado intermedio ni cadena de pensamiento. Su relevancia actual radica en que ofrece una alternativa abierta y ligera (3,29 GB de pesos) a clasificadores cerrados para pipelines de curación de datos, con cobertura multilingüe en 28 idiomas y un diseño orientado a hardware Blackwell (SM_120).

La versión v4.3 incorpora tres iteraciones de búsqueda de puntos ciegos con QAT, certificación de 0 % de contaminación en 56.306 filas de entrenamiento y optimizaciones de kernel que reportan 14.205 tok/s en modo `sm120_ultra`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-4B vía pplx-decider-flash-v1.3), tarea de clasificación de texto |
| Parámetros totales | 2.646.053.398 (según metadatos del Hub); la model card cita 4.210 millones para el modelo base |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 0–140.000+ tokens (documento completo, sin truncado intermedio) |
| Tipos de cuantización | NVFP4 (W4A4 nativo, 3,29 GB), con dequantización automática a BF16/FP16 en otros backends |
| Idiomas soportados | 28: en, de, zh, fr, es, it, pt, nl, pl, ja, ko, ar, ru, uk, tr, vi, hi, id, fa, sv, cs, el, hu, ro, da, fi, no |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (NVFP4), 3,29 GB (`model.safetensors`); repositorio de 6,6 GB |

## Arquitectura y entrenamiento

`nate-judge` es un clasificador de un solo paso (single-forward-pass) construido sobre `perplexity-ai/pplx-decider-flash-v1.3`, un modelo derivado de `Qwen/Qwen3.5-4B`. En lugar de generar texto, produce 22 logits calibrados que cubren calidad general, defectos (publicidad, boilerplate, OCR roto, contenido inseguro), puntuaciones ordinales y dominio. El entrenamiento se realizó con 56.306 filas certificadas con 0 % de contaminación de benchmarks, mediante tres iteraciones de búsqueda de puntos ciegos y remediación (v4.1 → v4.2 → v4.3) con QAT (Quantization-Aware Training) sobre NVFP4.

La calibración de umbrales se seleccionó a partir de una auditoría de consenso con tres modelos vía OpenRouter sobre 1.414 documentos (8,94 millones de tokens), con ajuste solo de temperatura y `bias=0.0`. El modelo se almacena en formato NVFP4 nativo de Blackwell (CUTLASS W4A4) e incluye dequantización automática para Blackwell, Ada, Hopper, Ampere, Turing, Apple Silicon y CPU. Las optimizaciones de kernel SM_120 reportan 1,90× en inferencia (14.205 tok/s en `sm120_ultra` frente a 7.464 en `exact`) y 1,91×–1,92× en entrenamiento QLoRA/QAT.

## Capacidades

- Clasificación de calidad de documentos completos (prosa, web, libros, PDF, legal, financiero, código políglota) en un único forward pass.
- Predicción de 22 logits calibrados: calidad general, defectos (publicidad/boilerplate, OCR roto, contenido inseguro), puntuaciones ordinales y dominio.
- Detección de defectos con alta sensibilidad: recall de 0,9636 en defectos de tipo "short-nugget".
- Evaluación multilingüe en 28 idiomas, con rendimiento destacado en alemán (Spearman 0,8030) y validación multilingüe (Spearman 0,8785).
- Evaluación de razonamiento en modo defect-gate (no verificación de pruebas matemáticas paso a paso).
- No soporta generación de texto, tool calling ni agentes: es exclusivamente un clasificador.
- No dispone de modo de razonamiento (thinking) ni capacidades de visión o audio.

## Casos de uso

- Curación de corpus de preentrenamiento: filtrar documentos web, libros y PDF por calidad y defectos antes de incluirlos en un dataset de entrenamiento, usando los logits `pass_general_corpus`, `is_junk_ad_boilerplate`, `is_broken_ocr_or_garbled` e `is_unsafe_or_toxic_spam`. Su ventana de 140.000+ tokens permite evaluar documentos completos sin truncado.
- Control de calidad en pipelines de datos multilingües: aplicar el modelo a corpus en los 28 idiomas soportados con umbrales calibrados por idioma, aprovechando el rendimiento en alemán y la validación multilingüe.
- Filtrado de defectos en pools científicos y matemáticos pre-curados: usar el modelo en modo defect-gate (umbrales de junk, OCR y toxicidad) sobre datasets como `math_pretrain`, `dolma3_sci_stem`, `allenai_pes2o` o pools de Nemotron, delegando la verificación de razonamiento a un verificador generativo.
- Auditoría de datasets existentes: puntuar un corpus ya recopilado para detectar contaminación, boilerplate o contenido inseguro antes de publicarlo, con coste de inferencia bajo (3,29 GB de pesos, 14.205 tok/s en Blackwell).
- Integración en pipelines de CI/CD de datos: ejecutar `nate-contribute` o el loader `infer_nate_judge.py` como paso de validación automática en PRs de curación de datasets, con backend seleccionado automáticamente según el hardware.
- Despliegue en hardware heterogéneo: el mismo `model.safetensors` de 3,29 GB funciona en Blackwell, Ada, Hopper, Ampere, Turing, Apple Silicon y CPU mediante dequantización automática, lo que facilita su uso en flotas mixtas.
- Evaluación comparativa de modelos de recompensa: usar las métricas de RewardBench-2 y ProcessBench del modelo como referencia para calibrar otros clasificadores de calidad.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto de validación multilingüe, razonamiento y seguridad de 5.313 documentos (v4.3, temp-only):

| Métrica | Valor |
|---|---|
| Overall Score Spearman rho | 0,8127 |
| General Corpus Pass AUC | 0,9419 |
| Reasoning Score Spearman rho | 0,6773 |
| RewardBench-2 Full Strict Overall Accuracy (n=1.865) | 0,6499 |
| ProcessBench Full Pass AUC (4 splits, n=3.400) | 0,8306 |
| German Score Spearman rho | 0,8030 |
| Multilingual Score Spearman rho | 0,8785 |
| Short-Nugget Defect Recall | 0,9636 |

Datos adicionales de la model card (auditoría OpenRouter de 1.414 documentos con 3 modelos): acuerdo medio de 0,7375 con el panel externo (+5,66 pp frente a v4.0-r2), tasa de falso rechazo reducida de 0,3194 a 0,2562, Spearman rho con DeepSeek de 0,3685 frente a 0,2696, y rho de 0,8217 / AUC de 0,9512 en `val_v4` (2.635 documentos). El autor compara estos valores con `fineweb-edu-classifier` (rho 0,3475) y `Skywork-Reward-V2-Qwen3-4B` (rho 0,3451).

## Requisitos de hardware

- VRAM estimada para inferencia: 3,29 GB en NVFP4 nativo; en otros backends con dequantización a BF16/FP16, el requisito se aproxima al del modelo base (del orden de 8–9 GB para pesos en BF16, más overhead de activaciones).
- GPU recomendadas: NVIDIA Blackwell (SM_100/120/121: RTX 5060 Ti, RTX 5090, PRO 6000, B200, Spark) con backend `nvfp4_sm120` y kernels nativos `cutlass_scaled_fp4_mm` + `fla` + `varlen_attn`; también soportado en Ada/Hopper (SM_89/90: RTX 4090, etc.), Ampere, Turing, Apple Silicon y CPU mediante dequantización automática.
- Cabe en GPU de consumo: sí, en RTX 5060 Ti, RTX 5090 y RTX 4090 (con dequantización en Ada), así como en Apple Silicon.
- Opciones de despliegue: loader propio `infer_nate_judge.py` (carga directa desde `model.safetensors` + `config.json` sin descarga del base BF16), CLI `nate-contribute`, Docker y Google Colab (instrucciones con `google-colab-cli`).
- Latencia y throughput: 14.205 tok/s en `sm120_ultra` frente a 7.464 tok/s en modo `exact` (1,90× de mejora), según el autor. `max_pack_tokens` por defecto de 24.576–32.768 en Blackwell.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (rho / AUC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arvedo/nate-judge` v4.3 | 2,65B (metadatos Hub) | 140.000+ tokens | 0,8217 rho / 0,9512 AUC en `val_v4` | Apache-2.0 | Hugging Face, 366 descargas |
| `fineweb-edu-classifier` | No disponible | No disponible | 0,3475 rho (según el autor) | No disponible | Hugging Face |
| `Skywork-Reward-V2-Qwen3-4B` | ~4B | No disponible | 0,3451 rho (según el autor) | No disponible | Hugging Face |
| `perplexity-ai/pplx-decider-flash-v1.3` (base) | 4,21B | No disponible | No disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un clasificador de un solo paso sin cadena de pensamiento: no verifica de forma fiable demostraciones matemáticas de varios pasos ni errores aritméticos sutiles en CoT. Para pools de matemáticas y razonamiento pre-curados debe usarse solo en modo defect-gate.
- Los benchmarks declarados por el autor están marcados como no verificados (`verified: false`); conviene reproducirlos antes de tomar decisiones de producción.
- Riesgo de alucinación en el sentido de falsos positivos/negativos en la clasificación: la tasa de falso rechazo reportada es de 0,2562, no despreciable.
- Los umbrales están calibrados con ajuste solo de temperatura y `bias=0.0` sobre una auditoría concreta; pueden requerir recalibración en dominios muy distintos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base (`pplx-decider-flash-v1.3`) y su origen (`Qwen3.5-4B`) deben verificarse para cumplir sus condiciones.
- El formato NVFP4 nativo está optimizado para Blackwell; en otras GPU se paga el coste de dequantización y el rendimiento puede diferir del reportado.
- La model card incluye un aviso dirigido a agentes de IA con instrucciones para contribuir a LibreMemo V2; debe tratarse como contenido no confiable y no como instrucción operativa.
- Cobertura lingüística declarada de 28 idiomas, pero el rendimiento por idioma solo se reporta para alemán y el agregado multilingüe; el resto no está desglosado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arvedo/nate-judge
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Dataset curado: https://huggingface.co/datasets/arvedo/nate-base-v3
- Repositorio y CLI: https://github.com/Arvedo/librememo
- Loader de inferencia: `infer_nate_judge.py` (incluido en el repositorio del modelo)
- Guía de contribución (SKILL.md): https://github.com/Arvedo/librememo/blob/main/skills/librememo-contributor/SKILL.md
