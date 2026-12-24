# LouisonH/kindy-v4

## Resumen

Kindy v4 es una familia de modelos de clasificación multi-etiqueta en chino para la moderación de contenido en comunidades en línea, desarrollada por LouisonH. El modelo resuelve un problema concreto: detectar de forma automática y simultánea ocho tipos de infracción (violencia y extremismo, contenido sexual, autolesión, conducta no ética, discurso de odio, datos personales, contenido político sensible y publicidad) más una clase `normal`, mediante cabeceras sigmoid independientes con umbrales calibrados por categoría.

La familia incluye un profesor basado en roberta-base de 12 capas (102,27 M de parámetros) y cuatro estudiantes destilados de dos tamaños: roberta-base truncado a 4 capas (45,57 M) y electra-small (12,28 M), cada uno en variante entrenada solo con datos reales o mixta con datos destilados. El modelo recomendado para despliegue es `v4_roberta_L4_mix` (45,57 M; ONNX INT8 de 45,3 MB), y existe una versión cuantizada W8 del profesor que ocupa 166 MB en RSS.

Su relevancia actual radica en que ofrece una alternativa ligera de despliegue en CPU (onnxruntime + tokenizers, sin `transformers`) con umbrales calibrados sobre validación real y una ruta de revisión humana para las categorías sensibles, lo que permite integrar filtrado en tiempo real en plataformas con presupuestos de memoria muy ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia roberta-base y electra-small); clasificación multi-etiqueta con 9 cabeceras sigmoid |
| Parametros totales | 102,27 M (v4_teacher); 45,57 M (roberta_L4_mix y roberta_L4_real); 12,28 M (electra_mix y electra_real) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length en el ejemplo de inferencia) |
| Tipos de cuantizacion | INT8 ONNX (ORT CPU); W8 weight-only (INT8 en almacenamiento, cómputo en float32, bloque 128) |
| Idiomas soportados | zh (chino) |
| Licencia | CC BY 4.0 (uso comercial permitido con atribución) |
| Formato de pesos | PyTorch checkpoint (`.pt`), ONNX INT8 (`.onnx`), ONNX W8 (`.onnx` + `.data`) |

## Arquitectura y entrenamiento

La familia se organiza en torno a dos backbones (`hfl/chinese-roberta-wwm-ext` y `hfl/chinese-electra-180g-small-discriminator`, ambos Apache-2.0) y dos estrategias de destilación. El profesor es un roberta-base de 12 capas; los estudiantes roberta son el mismo backbone truncado a 4 capas, y los estudiantes electra son electra-small de 12 capas. Cada estudiantes existe en dos versiones: `real` (solo datos reales, 17.201 muestras de entrenamiento: COLD 12.303 + 0o0 4.523 + o0o_review 375) y `mix` (29.767 muestras: 17.201 reales + 12.702 destiladas, sin solapamiento con los benchmarks). La validación es de 1.912 muestras íntegramente reales.

El entrenamiento empleó fusión de etiquetas de dos profesores, control de calidad de destilación en cuatro niveles y filtrado de confianza con out-of-fold de 5 pliegues (se descartaron 136 muestras sintéticas). La salida son 9 probabilidades sigmoid con umbrales por categoría calibrados sobre la validación real (`calibrated_thresholds` en los JSON de metadatos). La versión W8 exige recalcular los umbrales sobre la validación. No se documenta uso de RLHF ni DPO; el modelo es un clasificador supervisado, no generativo.

## Capacidades

- Clasificación multi-etiqueta en chino de contenido generado por usuarios: 8 categorías de infracción más `normal`.
- Detección simultánea de varias etiquetas por documento mediante cabeceras sigmoid independientes.
- Umbrales calibrados por categoría para ajustar precisión y exhaustividad por separado.
- Enrutado a revisión humana para `self_harm` y `political_sensitive`, que no se rechazan automáticamente.
- Inferencia en CPU de bajo consumo sin `transformers` (onnxruntime + tokenizers) mediante `light_infer.py`.
- Despliegue con ONNX INT8 (12,8 MB electra; 45,3 MB roberta L4) y W8 (166 MB RSS en el profesor).
- Sin soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio: es un clasificador de texto.

## Casos de uso

- Moderación en tiempo real de comentarios y publicaciones en foros chinos: cada texto se puntúa contra las 8 categorías con umbrales calibrados y se rechaza o envía a revisión según política, con latencia baja al ejecutarse en CPU vía ONNX.
- Prefiltrado en colas de revisión humana: el modelo prioriza los casos de `self_harm` y `political_sensitive` para que un moderador los procese primero, reduciendo la cola sin automatizar el rechazo.
- Detección de datos personales (PII) en publicaciones antes de su almacenamiento o indexación, aprovechando la etiqueta `pii` para anonimizar o bloquear.
- Filtrado de publicidad no declarada y spam en comunidades: la categoría `advertising` permite retirar publicaciones promocionales antes de que alcancen el muro.
- Despliegue en entornos con presupuesto de memoria ≤ 350 MB: `v4_electra_mix_int8.onnx` (12,8 MB) o `v4_roberta_L4_mix_int8.onnx` (45,3 MB) caben en contenedores pequeños y máquinas sin GPU.
- Auditoría y etiquetado retrospectivo de archivos históricos: procesar lotes de textos con `light_infer.py` para generar métricas de incidentes por categoría y alimentar informes de cumplimiento.
- Servicio de clasificación en una pasarela de contenido con variante W8 del profesor cuando se necesita mayor calidad (F1 50,33 en CHILLGuardTest con 166 MB de RSS).

## Benchmarks y rendimiento

Macro-F1 calibrado por suite (datos de la model card):

| Modelo | Parametros | val | cold_test_v3 | o0o_test | hard_negative | adversarial | cold_test_old | distill_test |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| v4_teacher | 102,27M | 0,7113 | 0,438 | 0,4707 | 0,9262 | 0,6441 | 0,6518 | 0,7556 |
| v4_roberta_L4_mix | 45,57M | 0,5804 | 0,3272 | 0,3452 | 0,9086 | 0,6593 | 0,6668 | 0,724 |
| v4_roberta_L4_real | 45,57M | 0,5217 | 0,3344 | 0,3982 | 0,8842 | 0,6538 | 0,6442 | 0,3053 |
| v4_electra_mix | 12,28M | 0,4945 | 0,2698 | 0,3615 | 0,8981 | 0,6373 | 0,6306 | 0,6169 |
| v4_electra_real | 12,28M | 0,428 | 0,2767 | 0,236 | 0,9026 | 0,6313 | 0,6112 | 0,2002 |

CHILLGuardTest (51.745 textos en chino, 0/1):

| Modelo | F1 | Notas |
|---|---:|---|
| v4_teacher | 50,30 | INT8 ONNX: 32,91; W8: 50,33 (val 0,7145) |
| v4_roberta_L4_mix | 33,04 | INT8 ONNX: 32,91; recomendado para despliegue |
| v4_roberta_L4_real | 32,21 | |
| v4_electra_mix | 38,97 | |
| v4_electra_real | 24,87 | |

El profesor ocupa el puesto 12 de un ranking público de 18 modelos. Las preguntas calibradas y los umbrales provienen de 1.912 muestras de validación real; no hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- Inferencia en CPU: opción principal. ONNX INT8 de electra-small (12,8 MB) y roberta L4 (45,3 MB) para contenedores pequeños.
- Profesor W8: 166 MB de RSS con textos cortos en batch 1; 257 MB con 512 tokens.
- GPU: no se documentan requisitos ni recomendaciones de GPU; el despliegue está orientado a ORT CPU.
- Cabe en cualquier GPU consumer por su tamaño (≤ 102 M de parámetros), aunque la model card no lo cuantifica.
- Opciones de despliegue: onnxruntime + tokenizers (`light_infer.py`), PyTorch con `kindy_loader.py`; compatible con vLLM/llama.cpp/Ollama no está documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CHILLGuardTest F1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Kindy v4 teacher | 102,27 M | 512 > | 50,30 | CC BY 4.0 | Hugging Face |
| Kindy v4 roberta_L4_mix | 45,57 M | 512 | 33,04 | CC BY 4.0 | Hugging Face |
| CHILLGuard-1.7B | no disponible | no disponible | 82,72 | no disponible | ranking público citado en la model card |
| Qwen3Guard-0.6B-Strict | no disponible | no disponible | 73,97 | no disponible | ranking público citado en la model card |
| Kindy v5 | no disponible | no disponible | 50,44 (Max W8) / 57,38 (Ultra INT4) | no disponible en esta ficha | Hugging Face |

Los modelos guard LLM superan en precisión a Kindy v4, mientras que Kindy v4 ofrece un consumo de memoria notablemente menor.

## Limitaciones y advertencias

- Diseñado exclusivamente para chino; fuera del dominio en inglés clasifica casi todo como seguro y no sirve como guardrail general.
- Ocho categorías fijas: las infracciones no contempladas caen en una zona gris que se deriva a revisión humana.
- `self_harm` y `political_sensitive` no se rechazan automáticamente en producción: requieren revisión humana.
- Calidad inferior a los guard LLM especializados (CHILLGuard-1.7B 82,72; Qwen3Guard-0.6B-Strict 73,97 en CHILLGuardTest).
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí de falsos positivos y falsos negativos en las categorías; un umbral mal calibrado degrada la precisión.
- La cuantización W8 exige recalibrar los umbrales sobre la validación; usar los umbrales de FP32 con W8 introduce error.
- Licencia CC BY 4.0: permite uso comercial con atribución obligatoria (Kindy / LouisonH, enlace y mención de modificaciones).
- Repositorio recién creado (20 de diciembre de 2026) con 0 descargas y 0 likes: poca validación comunitaria y riesgo de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/LouisonH/kindy-v4
- Kindy v5: https://huggingface.co/LouisonH/kindy-v5
