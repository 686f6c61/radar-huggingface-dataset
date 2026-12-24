# axiomorph-research/Axiomorph-Verify-v1

## Resumen

Axiomorph-Verify-v1 es un modelo codificador (encoder) de clasificación de texto desarrollado por `axiomorph-research`, orientado a la verificación de fidelidad factual (groundedness) y la detección de alucinaciones en sistemas RAG. Dado un pasaje de contexto recuperado y una afirmación candidata, el modelo predice una de tres clases: `0: SUPPORTED`, `1: UNSUPPORTED` y `2: CONTRADICTED`.

Está construido sobre `jhu-clsp/mmBERT-base` (licencia Apache-2.0) y cuenta con 307 532 547 parámetros de pesos completos según los metadatos del Hub. Su rasgo diferencial es una ventana de contexto nativa de 8 192 tokens combinada con un despliegue orientado a CPU: ONNX INT8 de 517,8 MB con latencias de 22,6–65,0 ms en CPU, lo que permite integrarlo en pipelines de verificación sin depender de GPU.

Además de los pesos, el repositorio incluye umbrales escalares de calibración conformal split-conformal (`verify_v1_conformal_cal_v1.json`) que habilitan un enrutamiento de tres vías `ALLOW / ESCALATE / BLOCK` con perfiles `strict_fpr_1pct` y `balanced_fpr_5pct`, así como toda la utilidad de API compatible con el endpoint de text-classification de Hugging Face y con Text Embeddings Inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-base) |
| Parametros totales | 307 532 547 |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 8 192 tokens (nativo) |
| Tipos de cuantizacion | INT8 (ONNX, 517,82 MB) y FP32 (ONNX 1 173,75 MB; safetensors 1 173,16 MB) |
| Idiomas soportados | en, de, es, fr, cs |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), ONNX (`opset=17`, ejes dinámicos de batch y longitud) |
| Tarea (pipeline) | text-classification |
| Base model | jhu-clsp/mmBERT-base (Apache-2.0) |
| Clases de salida | 3 (`SUPPORTED`, `UNSUPPORTED`, `CONTRADICTED`) |
| Entrada | Pares contexto + afirmación (possible_claim) |
| Tamaño del repo | 3,0 GB |
| Tag / libreria | `transformers`, `onnx`, `text_embeddings_inference`, `endpoints_compatible` |

## Arquitectura y entrenamiento

El modelo es un codificador Transformer basado en ModernBERT (la familia mmBERT de `jhu-clsp`). No se trata de un modelo generativo: no produce texto, sino un logit ternario de coherencia entre el pasaje de contexto y la afirmación candidata. Esta arquitectura está optimizada para contextos largos (8 192 tokens) y para ser económica en CPU.

El modelo card no detalla la composición del dataset de entrenamiento, el número de tokens de preentrenamiento ni si se empleó RLHF o DPO (no aplica al no ser generativo). Sí se indica que la calibración conformal está validada out-of-sample sobre splits públicos (VitaminC test y XNLI EN->DE), con umbrales `tau_allow = -2.43` y `tau_block = +3.72` (strict) / `+3.04` (balanced) sobre el margen `m = max(logit[1], logit[2]) - logit[0]`.

Se despacha como un grafo único ONNX `opset=17` (INT8 y FP32) con ejes de batch y secuencia dinámicos, compatible con `onnxruntime` estándar en Python, C++ y Rust (`ort`), así como con `AutoModelForSequenceClassification` de `transformers` (`trust_remote_code=False`).

## Capacidades

- Verificación de fidelidad factual (groundedness): clasifica una afirmación en `SUPPORTED`, `UNSUPPORTED` o `CONTRADICTED` respecto a un contexto dado.
- Detección de alucinaciones en respuestas generadas por LLMs (RAG).
- Localización de spans de alucinación a nivel de frase cuando se puntúa una respuesta multi-frase frase a frase.
- Grounding multilingüe: entrenado y evaluado para pares cruzados (p. ej. contexto en inglés con afirmación en alemán).
- Enrutamiento conformal de tres vías (`ALLOW / ESCALATE / BLOCK`) con control explícito del falso positivo en soporte (FPR).
- Inferencia en CPU a bajo coste (INT8 ONNX; 22,6 ms con 64 tokens, 34,5 ms con 128, 65,0 ms con 256).
- Soporte de batch dinámico en el grafo ONNX.
- No dispone de tool calling, agentes, generación, visión ni audio: es un clasificador puro.

## Casos de uso

- **Verificación de respuestas RAG en producción**: dado un contexto recuperado y la respuesta generada por un LLM, pasar cada frase o el conjunto al clasificador y aplicar los umbrales conformales para decidir si se devuelve la respuesta (`ALLOW`), se revisa/reexamina con un modelo más grande (`ESCALATE`) o se bloquea (`BLOCK`). Es adecuado por la ventana de 8 192 tokens y la baja latencia en CPU.
- **Filtrado de alucinaciones a nivel de frase**: puntuar frase por frase una respuesta multi-oración y marcar solo los spans con mayor probabilidad de alucinación antes de mostrar al usuario. Usa la capacidad de localización de spans de frase que reporta RAGTruth (0,7889 AUROC).
- **Guardarraíl pre-servicio en atención al cliente**: interceptar afirmaciones de agentes conversacionales que contradicen la base de conocimiento, reduciendo falsos positivos con el perfil `balanced_fpr_5pct` y escalando las dudosas.
- **Revisión de resúmenes generados**: comparar el resumen de un documento con el original (hasta 8 192 tokens) y emitir una etiqueta por frase para marcar afirmaciones no soportadas o contradichas antes de su publicación.
- **Auditoría de consistencia en pipelines multilingües**: verificar afirmaciones generadas en alemán contra documentación en inglés (o viceversa) aprovechando el entrenamiento multilingüe y la validación cruzada en XNLI EN->DE (0,9399 AUROC de alucinación).
- **Verificación de salidas en pipelines de extracción estructurada**: comprobar que los campos extraídos (fechas, importes, entidades) están efectivamente soportados por el pasaje fuente antes de persistirlos.
- **Enrutamiento con SLA de precisión**: usar los perfiles conformales `strict_fpr_1pct` o `balanced_fpr_5pct` según el riesgo del dominio, controlando el porcentaje de afirmaciones soportadas que se bloquean por error (0,29% strict / 1,47% balanced en VitaminC).

## Benchmarks y rendimiento

Se presentan los resultados publicados por el autor del modelo en la model card (evaluados con umbral fijo 0,5 salvo indicación de perfil conformal):

| Benchmark | Split / alcance | Metrica | Resultado |
|---|---|---|---|
| RAGTruth (oficial test) | Documento | `sentence_max` AUROC / QA `sentence_max` AUROC | 0,7632 / 0,8068 |
| RAGTruth Span Localization | Frase vs. spans gold | Sentence-Span AUROC / Balanced Acc | 0,7889 / 0,7220 |
| RAGTruth Balanced Fusion | Doc + sentence_max | Balanced Acc / F1@0.5 (Data2txt F1) | 0,6973 / 0,6316 (0,7869) |
| HaluBench | Dominios estratificados | Overall BAcc / AUROC (HaluEval / PubMedQA BAcc) | 66,92% / 0,7236 (80,3% / 62,1%) |
| LLM-AggreFact (11 datasets) | Test oficial | Macro BAcc / Overall BAcc / Macro AUROC | 70,07% / 71,80% / 0,7618 |
| VitaminC (minimal-edit) | Test oficial | 3-Class Acc / Hallucination AUROC | 84,13% / 0,9692 |
| XNLI EN->DE | Test oficial | 3-Class Acc / BAcc / Hallucination AUROC | 82,80% / 84,09% / 0,9399 |
| XNLI DE->DE | Test oficial | 3-Class Acc / Hallucination AUROC | 79,60% / 0,9304 |

Calibración conformal (evaluación out-of-sample):

| Split publico | Perfil | FPR de soporte en BLOCK | TPR de alucinacion en BLOCK | Catch BLOCK+ESC | ECE bruto |
|---|---|---|---|---|---|
| VitaminC test | strict_fpr_1pct (tau_allow=-2,43; tau_block=+3,72) | 0,29% | 46,78% | 99,39% | 0,0593 |
| VitaminC test | balanced_fpr_5pct (tau_allow=-2,43; tau_block=+3,04) | 1,47% | 74,41% | 99,39% | 0,0593 |
| XNLI EN->DE | strict_fpr_1pct | 0,90% | 41,23% | 98,80% | 0,0367 |
| XNLI EN->DE | balanced_fpr_5pct | 3,00% | 67,92% | 98,80% | 0,0367 |

No se publican comparativas contra modelos de referencia externos en la información disponible.

## Requisitos de hardware

- Inferencia en CPU totalmente viable: latencias medidas con ONNX INT8, 8 hilos, batch=1: 22,6 ms (64 tokens), 34,5 ms (128 tokens), 65,0 ms (256 tokens).
- Tamaño de artefactos: 517,82 MB (INT8 ONNX) y 1 173,75 MB (FP32 ONNX); pesos safetensors FP32 de 1 173,16 MB.
- GPU: no se especifican requisitos en la documentación. Con ~307M parámetros y FP32, el modelo cabe holgadamente en GPUs consumer de 8 GB (RTX 3060, 4070) y en cualquier GPU de datacenter (A100, H100) para throughput elevado.
- Opciones de despliegue: `onnxruntime` (Python, C++, Rust `ort`), `transformers` con `AutoModelForSequenceClassification`, y es compatible con Text Embeddings Inference y con el endpoint de clasificación de Hugging Face (`endpoints_compatible`).
- Throughput: no disponible; solo se proporcionan latencias individuales en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiomorph-Verify-v1 | 307M | 8 192 tokens | NLI/groundedness 3 clases | Apache-2.0 | Hub HF + ONNX |
| jhu-clsp/mmBERT-base (modelo base) | no disponible en esta ficha | no disponible en esta ficha | Encoder multilingüe base | Apache-2.0 | Hub HF |
| Clasificadores NLI de base tipo mDeBERTa | no disponible | ~512 tokens en la mayoría | NLI 3 clases (entailment/neutral/contradiction) | MIT (típico en variantes comunitarias) | Hub HF |
| Verificadores de groundedness basados en LLM generativo | 7B–70B | variable | Verificación/refutación con cadena de razonamiento | variables según base | APIs / pesos abiertos |

No se dispone de datos de comparativa rendimiento-vs-rendimiento frente a alternativas en la información proporcionada. La ventaja observada de Axiomorph-Verify-v1 frente a los verificadores basados en LLM generativo es el coste (CPU, ~65 ms por lote) y la disponibilidad de umbrales calibrados con FPR controlado.

## Limitaciones y advertencias

- Es un modelo de clasificación ternaria; no genera razonamientos ni explicaciones. La atribución a nivel de frase requiere llamadas adicionales (un pase por frase).
- El repositorio indicado en el model card afirma: "This repository contains the limited, standalone public release version of Axiomorph-Verify-v1." Índices de descarga y likes en el Hub son mínimos (2 / 0) en el momento de redactar.
- La calibración conformal está validada en VitaminC test y XNLI EN->DE; el FPR de soporte puede degradar en dominios no cubiertos por estos datasets.
- Los umbrales `tau_allow` / `tau_block` se aplican sobre logits (margen `m`); requieren reescalado si se reentrena o cuantiza de nuevo.
- Riesgo de alucinación de la propia etiqueta: el modelo puede clasificar como `SUPPORTED` una afirmación parcialmente soportada o inferida por sentido común en lugar de evidencia explícita.
- Cobertura de idiomas limitada a en, de, es, fr y cs según los metadatos; no se garantiza rendimiento equivalente fuera de en/de.
- Sesgos heredados del preentrenamiento en mmBERT no cuantificados en la model card.
- Licencia Apache-2.0 permite uso comercial con atribución y aviso de cambios; sin embargo, la etiqueta "limited public release" sugiere que el autor puede restringir futuras versiones o artefactos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Verify-v1
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Repositorio de benchmarks: https://github.com/axiomorph-research/benchmarks
- Contacto de evaluaciones: mailto:evals@axiomorph-research.org
- Artefactos citados en la model card: `onnx/axiomorph_verify_v1_int8.onnx`, `onnx/axiomorph_verify_v1_fp32.onnx`, `model.safetensors`, `verify_v1_conformal_cal_v1.json`
