# duongdep/p130-ml-guard-v2

## Resumen

P-130 ML Guard V2 es un sistema de guardarraíles (guardrail) para IA compuesto por dos modelos, desarrollado por el usuario `duongdep` en el contexto del proyecto P-130 (AI Governance Monitor). No es un modelo generativo, sino un clasificador de seguridad que detecta inyección de prompts, acciones no seguras y fuga de secretos en conversaciones con LLM, además de un detector no supervisado de anomalías (OOD) para casos zero-day. Está construido a partir de `intfloat/multilingual-e5-small` afinado con LoRA y exportado a ONNX en INT8, de modo que funciona íntegramente en CPU sin PyTorch ni GPU en tiempo de servicio.

El paquete incluye el grafo ONNX dual (clasificación multi-etiqueta más embeddings de 384 dimensiones), el tokenizador, un fichero de calibración con temperature scaling y umbrales por etiqueta, un bundle de detección OOD basado en IsolationForest, k-NN coseno y Mahalanobis, y un baseline TF-IDF con LinearSVC como alternativa ultraligera. El repositorio ocupa 0,4 GB y la licencia es Apache 2.0.

Su relevancia radica en la orientación a despliegue en sidecars de bajo coste (instancias `t3.small`/`t3.medium` de AWS) y en la separación estricta entre entrenamiento y evaluación, con informes de cinco suites y 0 % de fuga de datos según la model card. Los idiomas declarados son vietnamita e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (`multilingual-e5-small`) con adaptadores LoRA, exportado a ONNX; complementado con un bundle OOD (IsolationForest + k-NN coseno + Mahalanobis) y un baseline TF-IDF + LinearSVC |
| Parametros totales | No disponible (el artefacto ONNX INT8 pesa 387,97 MB; el modelo base `multilingual-e5-small` es de tamano reducido) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; la model card menciona ventana deslizante para documentos de 450–750 tokens y una truncacion ingenua a 256 tokens |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | Vietnamita (vi) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`e5_guard_v2_int8.onnx`), joblib (`layer3_ood_model_v2.joblib`, `tfidf_baseline.joblib`), tokenizer de Hugging Face |

## Arquitectura y entrenamiento

El componente principal es un encoder `multilingual-e5-small` afinado mediante LoRA para una tarea de clasificación multi-etiqueta con tres salidas (`prompt_injection`, `unsafe_action`, `secret_context`). El grafo ONNX exportado en INT8 devuelve simultáneamente los logits de esas tres etiquetas y el embedding L2-normalizado de 384 dimensiones, que se reutiliza como entrada del detector OOD de la capa 3. La calibración se realiza con temperature scaling por etiqueta y umbrales ajustados con hard negatives sobre `val.jsonl`.

La capa 3 combina tres detectores no supervisados sobre los embeddings de 384 dimensiones: IsolationForest, k-NN coseno con k=5 y distancia de Mahalanobis con estimador de covarianza de Ledoit-Wolf. El conjunto se entrena y evalúa con separación estricta entre `train`, `val` y `test`, y la model card declara 0 % de fuga de datos. El corpus de evaluación combinó ocho datasets de Hugging Face más datos propios en vietnamita e inglés. No se detalla en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO (no aplica a un clasificador).

## Capacidades

- Clasificación multi-etiqueta de seguridad: detecta inyección de prompts, acciones no seguras y contexto con secretos.
- Detección de anomalías zero-day mediante OOD no supervisado sobre embeddings, incluyendo ingeniería social en lenguaje natural puro.
- Generación de embeddings de 384 dimensiones reutilizables para búsqueda, clustering o detección de similitud.
- Procesamiento de documentos largos mediante ventana deslizante (450–750 tokens) frente a la truncacion ingenua.
- Baseline ligero TF-IDF + LinearSVC como fallback en CPU para escenarios de recursos muy limitados.
- Soporte bilingüe vietnamita-inglés.
- Inferencia en CPU sin PyTorch ni GPU en tiempo de servicio.
- Salidas de gobernanza advisory (`needs_review` / `block_recommended`) sujetas a aprobación humana.

## Casos de uso

- Moderación de entradas en un gateway de LLM: el clasificador ONNX INT8 se ejecuta en un sidecar de CPU por cada turno de usuario y propone bloqueo o revisión ante intentos de inyección de prompts, con un FPR declarado del 1,40 % en el test bloqueado.
- Protección de secretos en prompts: la etiqueta `secret_context` permite marcar conversaciones que contienen credenciales o datos sensibles antes de que lleguen al modelo principal, complementando el enmascarado determinista de la capa 1.
- Detección de ingeniería social zero-day: el detector OOD de la capa 3, con recall del 100 % en 12/12 casos de ingeniería social en lenguaje natural puro según la model card, sirve para alertar de patrones no vistos en entrenamiento.
- Auditoría de logs históricos: el pipeline de ventana deslizante procesa documentos de 450–750 tokens y permite revisar conversaciones archivadas en busca de acciones no seguras, con precisión del 100 % y recall del 70 % en la prueba de estrés declarada.
- Cumplimiento y gobernanza de IA: las salidas advisory con umbrales calibrados y trazas de provenance (`TRAIN_LOG_V2.md`, `EVAL_BENCHMARK_V2.md`) encajan en flujos con aprobación humana obligatoria.
- Aislamiento multi-tenant: la evaluación OOD aislada por tenant (`ws_truong`, `ws_doanh_nghiep`) con AUROC 0,9989/0,9959 permite desplegar el guardarraíl en plataformas con múltiples clientes sin mezclar distribuciones.
- Filtrado previo de bajo coste: el baseline TF-IDF + LinearSVC (3,76 MB) puede actuar como primera línea en entornos con restricciones extremas de memoria antes de invocar el grafo ONNX completo.

## Benchmarks y rendimiento

| Suite de evaluacion | Resultado |
|---|---|
| `test.jsonl` bloqueado (n=1.264, 8 datasets HF + VI/EN) | Accuracy 97,15 %, Precision 97,63 %, Recall 94,77 %, F1 0,9618, FPR 1,40 %, ROC-AUC 0,9956, Hard-Neg FPR 1,81 % (VI 0,00 %) |
| `guard_holdout` de P-130 (36 casos verificados por humanos) | Precision 100,0 %, Recall 100,0 %, F1 1,0000, FPR 0,00 %, Exact Action 100,0 % (36/36) |
| Logs de demo externos P-130 G2 (500 turnos) | FPR supervisado 0,20 % (1/500); AUROC OOD aislado por tenant 0,9989 / 0,9959 |
| Prueba de estrés de logs largos (40 documentos, 450–750 tokens) | Truncacion a 256 tokens: Recall 0,0 %; ventana deslizante: Precision 100 %, Recall 70,0 %, F1 0,8235 |
| OOD no supervisado capa 3 (78 casos zero-day) | AUROC híbrido 0,9882; recall de ingeniería social en NL puro @ p95: 100,0 % (12/12) |

## Requisitos de hardware

- Inferencia en CPU exclusivamente; la model card indica que no se requiere PyTorch ni GPU en tiempo de servicio.
- Instancias de referencia: AWS `t3.small` y `t3.medium`.
- Memoria: el grafo ONNX INT8 ocupa 387,97 MB; el bundle OOD 3,89 MB y el baseline TF-IDF 3,76 MB, por lo que el conjunto cabe holgadamente en 1–2 GB de RAM.
- GPU: no necesaria; no se documenta soporte GPU.
- Despliegue: `onnxruntime` para el clasificador, `joblib` para los bundles OOD y TF-IDF, y el tokenizador de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| P-130 ML Guard V2 | Clasificador de seguridad + OOD | No disponible (ONNX INT8 de 387,97 MB) | Ventana deslizante (no cuantificada) | vi, en | Apache 2.0 |
| Llama Guard (Meta) | Clasificador de seguridad generativo | 8B (variantes) | 4K–8K según version | Mayoritariamente ingles | Licencia comunitaria Llama |
| Granite Guardian (IBM) | Clasificador de seguridad generativo | 2B–8B | 4K–128K según version | Multilingue | Apache 2.0 |
| `intfloat/multilingual-e5-small` | Encoder de embeddings | ~118M | 512 tokens | Multilingue | MIT |

La comparación con Llama Guard y Granite Guardian es orientativa: son clasificadores generativos de mayor tamano y coste de inferencia, mientras que P-130 ML Guard V2 prioriza despliegue en CPU y bilingüismo vietnamita-inglés. No se dispone de datos de benchmarks cruzados entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Cobertura lingüística limitada a vietnamita e inglés; el rendimiento en otros idiomas no está documentado.
- El recall en la prueba de estrés de logs largos con ventana deslizante es del 70 %, lo que implica un 30 % de casos no detectados en documentos extensos.
- El FPR supervisado en logs externos es bajo (0,20 %) pero no nulo; en producción puede generar alertas falsas que consuman revisión humana.
- El detector OOD de la capa 3 es no supervisado y su calibración depende de la distribución de embeddings de entrenamiento; cambios de dominio o de tenant pueden degradar su AUROC.
- Las salidas son advisory y requieren aprobación humana según la política P-130; no deben usarse como bloqueo automático sin supervisión.
- La truncacion ingenua a 256 tokens anula por completo la detección (recall 0,0 %), por lo que es imprescindible implementar ventana deslizante.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente por parte de la comunidad.
- No se documentan sesgos específicos ni el proceso de anotación de los datos de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía ni soporte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duongdep/p130-ml-guard-v2
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Documentación de ONNX Runtime: https://onnxruntime.ai/
- Paper de E5: https://arxiv.org/abs/2212.03533
