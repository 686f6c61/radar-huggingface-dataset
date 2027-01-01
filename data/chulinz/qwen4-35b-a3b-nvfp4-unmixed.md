# Chulinz/Qwen4-35B-A3B-NVFP4-unmixed

## Resumen

Qwen4-35B-A3B-NVFP4-unmixed es un checkpoint derivado de `nvidia/Qwen4-35B-A3B-FP4-Local`, un modelo multimodal MoE de la familia Qwen4 (35.000 millones de parametros totales, 3.000 millones activos) cuantizado en NVFP4. Lo publica el usuario Chulinz en Hugging Face bajo licencia Apache 2.0 y su proposito es muy concreto: reducir la aparicion de caracteres de escrituras no permitidas (por ejemplo, caracteres chinos intercalados en respuestas en tailandes).

La intervencion es un ajuste estatico de pesos limitado a la matriz `lm_head`, no un reentrenamiento. Se resta un vector ajustado por grupo de escritura a las filas correspondientes de `lm_head`, de modo que el coste de inferencia no cambia y no hace falta system prompt ni reglas de decodificacion especiales.

Es relevante para quienes despliegan modelos Qwen4 multilingues en entornos con code-switching frecuente (tailandes, chino, ingles), donde la fuga de caracteres de otra escritura es un problema de calidad visible en produccion. El autor reporta una reduccion del 20,2% al 3,0% en la tasa de fuga de escritura en tailandes, sin degradar la precision en lectura o examenes de forma significativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen4_moe`), multimodal (image-text-to-text) |
| Parametros totales | 35B (segun el nombre del modelo y el modelo base) |
| Parametros activos | 3B (A3B del nombre; MoE) |
| Longitud de contexto | 100K tokens verificados en pruebas needle (8K-100K); vLLM configurado a 16K en los ejemplos |
| Tipos de cuantizacion | NVFP4 (weights block-scaled FP4), MXFP8; tags `nvfp4`, `mxfp8`, `modelopt`, `8-bit` |
| Idiomas soportados | Tailandes (th), ingles (en), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo base es `nvidia/Qwen4-35B-A3B-FP4-Local`, un MoE multimodal de Qwen4 con cuantizacion NVFP4 generada mediante NVIDIA ModelOpt. El checkpoint derivado no reentrena: solo edita `lm_head`. Concretamente, se resta `1.5 * w_g` a las filas de `lm_head` de cada grupo de escritura `g` (103.277 filas modificadas en total). Los vectores `w_g` se ajustan solo sobre el split `dev` de FLORES-200 (997 frases fuente), disjunto del split `devtest` usado para la evaluacion. La fuerza `1.5` es un valor fijo de la receta, no ajustado sobre el conjunto de test.

La edicion busca suprimir la aparicion de caracteres de escrituras ajenas al idioma solicitado. El autor atribuye la causa del problema al propio Qwen4: en 2.000 prompts de FLORES-200, la version oficial `Qwen4-35B-A3B-FP8` fuga al 9,7%, frente al 11,1% de NVFP4 y al 1,5% de `Qwen3.6-35B-A3B-FP8`. Es decir, la cuantizacion NVFP4 amplifica ligeramente un problema ya presente en el modelo original.

## Capacidades

- Generacion de texto en tailandes, ingles y otros idiomas multilingues.
- Capacidad multimodal image-text-to-text (modelo base con codificador de imagen; en vLLM puede omitirse con `--language-model-only`).
- Razonamiento con modo de pensamiento (thinking on/off) y etiquetas think.
- Function calling / tool calling; evaluado en BFCL v3 (`live_simple`, `live_multiple`).
- Comprension lectora en tailandes (Belebele-th), examenes academicos tailandeses (ThaiExam) y OCR tailandes (ThaiOCRBench).
- Manejo de contexto largo: needle a 8K-100K con 100% de acierto.
- Decodificacion especulativa compatible con drafter `Chulinz/Qwen4-35B-A3B-DFlash2-Thai` (DFlash/DFlash2).

## Casos de uso

- Atencion al cliente en tailandes: conversaciones multi-turno con 16K-100K tokens de contexto donde el riesgo de caracteres chinos intercalados era del 20,2%; este checkpoint lo reduce al 3,0% sin prompt adicional.
- Traduccion y generacion multilingue en produccion: mantener siempre la escritura solicituda (99,86% en prompts multilingues) con FLORES-200 chrF casi identico (51,01 frente a 51,12 en 9 idiomas no chinos).
- Verificacion de OCR tailandes: tareas de lectura de documentos con ThaiOCRBench char-F1 del 57,00%, adecuado para pipelines de extraccion de texto.
- Agentes con tool calling: BFCL v3 `live_simple` con exact args del 78,68% (mejora ligera sobre el 77,13% del base), valido para asistentes con llamadas a funciones en ingles.
- Evaluacion academica en tailandes: ThaiExam del 68,50% (frente a 67,43% del base), util para tutoria o generacion de preguntas de examen.
- Razonamiento con contexto largo: needle test a 8K-100K con 100%, apto para analisis de documentos largos en tailandes e ingles.
- Despliegue multilingue en GPU consumer o nodos DGX Spark: cuantizacion NVFP4 y posibilidad de drafter tailandes para 66,8 tok/s en peticiones individuales.

## Benchmarks y rendimiento

| Evaluacion | n | Base NVIDIA | Este checkpoint |
|---|---:|---:|---:|
| Tasa de fuga de escritura: tailandes, thinking off (HyperFlare / vLLM) | 1.260 | 20,2% / 21,6% | 3,0% / 3,5% |
| Tasa de fuga de escritura: tailandes, thinking on (respuesta final) | 200 | 29,5% | 5,5% |
| Tasa de fuga de escritura: 9 idiomas (FLORES-200) | 1.704 | 4,7% | 1,4% |
| Escritura solicitada mantenida (multilingue) | 696 | 99,86% | 99,86% |
| Belebele-th (precision lectura) | 900 | 85,33% | 85,33% |
| ThaiExam (`max_tokens=1.024`) | 565 | 67,43% | 68,50% |
| Global-MMLU-Lite (7 idiomas, sin tailandes) | 2.800 | 73,21% | 73,25% |
| FLORES-200 chrF, 9 idiomas no chinos | 5.397 | 51,12 | 51,01 |
| FLORES-200 chrF, chino (sin tope, n=538) | 540 | 33,35 | 31,73 (32,83 sin tope) |
| ThaiOCRBench char-F1 (13 tareas) | 300 | 57,54% | 57,00% |
| BFCL v3 `live_simple` (exact args) | 258 | 77,13% | 78,68% |
| BFCL v3 `live_multiple` (nombre / exact args) | 1.052 | 89,45% / 74,81% | 89,54% / 73,95% |
| Needle en contexto largo (8K-100K) | 60 | 100,0% | 100,0% |

Baselines en los mismos 1.260 prompts tailandeses (HyperFlare): system prompt 20,2% (sin cambios), `temperature=0` 18,4%, `logit_bias` no soportado (HTTP 400), este checkpoint 3,0%.

## Requisitos de hardware

- VRAM: el autor no publica cifras concretas. El repositorio ocupa 80,1 GB en disco (incluye pesos en safetensors); la cuantizacion NVFP4 reduce el peso respecto a FP16, pero no se da el dato exacto de memoria de inferencia.
- GPU recomendadas: no disponible explicitamente; los ejemplos usan `docker run --gpus all`, lo que sugiere GPU de datacenter (A100, H100) o nodos con memoria unificada como DGX Spark.
- En memoria unificada (DGX Spark): `--gpu-memory-utilization 0,45 --max-num-seqs 8` con `VLLM_ENGINE_READY_TIMEOUT_S=1800`; sin drafter, 0,45 permite 22 peticiones concurrentes de 16K.
- Cabe en GPU consumer: no disponible como afirmacion explicita; la cuantizacion NVFP4 y el drafter tailandes estan pensados para entornos de inferencia local.
- Opciones de despliegue: vLLM (necesita PR 72364 del 2026-12-18 para `"aux_hidden_state": "hc_mix"`), HyperFlare (requiere `hyperflare-inference` `bad1fa34`, `hyperflare-recipes` `a2e0aee` y el patch del repo), Transformers. No se menciona llama.cpp, Ollama ni TGI.
- Latencia/throughput: con el drafter tailandes en vLLM, 66,8 tok/s frente a 58,0 tok/s sin el (+15%) en peticiones individuales; a 4 peticiones concurrentes en tailandes, 145,2 frente a 145,4 tok/s (practicamente igual). Recomendacion: quitar `--speculative-config` para lotes tailandeses o uso solo en ingles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-unmixed (este) | 35B totales / 3B activos | 100K verificados | Fuga tailandes 3,0%; Belebele-th 85,33%; BFCL v3 live_simple 78,68% | Apache 2.0 | Hugging Face, vLLM, HyperFlare |
| nvidia/Qwen4-35B-A3B-FP4-Local (base) | 35B / 3B | 100K | Fuga tailandes 20,2%; Belebele-th 85,33%; BFCL v3 live_simple 77,13% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8 (oficial) | 35B / 3B | no disponible | Fuga en 2.000 prompts FLORES-200: 9,7% | Apache 2.0 | Hugging Face |
| Qwen3.6-35B-A3B-FP8 | 35B / 3B | no disponible | Fuga en 2.000 prompts FLORES-200: 1,5% | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Efecto secundario en chino: FLORES-200 chrF en chino baja de 33,35 a 31,73 con tope de 512 tokens (-1,62, IC [-3,41, -0,16]); sin tope (n=538) la diferencia es -0,48 (IC [-1,21, +0,26]). Las dos respuestas que repitieron una palabra en ingles hasta el tope vinieron del modelo editado. Puede ser un efecto real de suprimir filas Han.
- La cuantizacion NVFP4 del modelo base ya fuga un 11,1% frente al 9,7% de FP8; no es solo un problema de Qwen4 oficial.
- El modelo esta orientado a code-switching tailandes; el beneficio fuera de ese idioma es mas modesto (fuga del 4,7% al 1,4% en 9 idiomas).
- `logit_bias` no esta soportado en HyperFlare (HTTP 400), por lo que no se puede aplicar correccion especifica por token en ese backend.
- Dependencias de version: vLLM requiere el PR 72364; HyperFlare requiere commits concretos (`bad1fa34`, `a2e0aee`) y un patch del repositorio. Sin ellos el despliegue puede fallar por `input_scale` o checks de memoria.
- El recuento de descargas (180) y likes (0) es bajo; el modelo es muy reciente (creado el 26-12-2026) y su validacion independiente es limitada.
- La licencia Apache 2.0 permite uso comercial; las advertencias anteriores son tecnicas, no legales.
- No hay datos de sesgos conocidos mas alla de la fuga de escritura descrita.
- No se proporcionan cifras de VRAM ni latencia para configuraciones sin drafter.

## Enlaces

- Hugging Face: https://huggingface.co/Chulinz/Qwen4-35B-A3B-NVFP4-unmixed
- Modelo base: https://huggingface.co/nvidia/Qwen4-35B-A3B-FP4-Local
- Repositorio unmixed (codigo y vectores): https://github.com/Chulinuwu/unmixed
- Drafter tailandes: https://huggingface.co/Chulinz/Qwen4-35B-A3B-DFlash2-Thai
- HyperFlare inference: https://github.com/NVIDIA/hyperflare-inference
- HyperFlare recipes: https://github.com/local-inference-lab/hyperflare-recipes
- PR vLLM 72364: https://github.com/vllm-project/vllm/pull/72364
- Dataset Belebele: https://huggingface.co/datasets/facebook/belebele
- Dataset ThaiExam: https://huggingface.co/datasets/scb10x/thai_exam
- Dataset ThaiOCRBench: https://huggingface.co/datasets/scb10x/ThaiOCRBench
- Dataset BFCL v3: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- Fichero EVAL.md: https://huggingface.co/Chulinz/Qwen4-35B-A3B-NVFP4-unmixed/blob/main/EVAL.md
- Scripts de evaluacion: https://huggingface.co/Chulinz/Qwen4-35B-A3B-NVFP4-unmixed/tree/main/eval
