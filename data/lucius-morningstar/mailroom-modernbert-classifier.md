# Lucius-Morningstar/mailroom-modernbert-classifier

## Resumen

mailroom-modernbert-classifier es un clasificador jerárquico de documentos juridicos y corporativos desarrollado por el usuario Lucius-Morningstar para el pipeline de ingesta LLM-Mailroom. Se construye sobre el encoder ModernBERT-base de Answer.AI (22 capas, 768 dimensiones ocultas, contexto de 8.192 tokens) y anade una cabeza de clasificacion `doc_type` con 6 clases mas cinco cabezas de subclase especificas por tipo de documento. Resuelve el problema del pre-chequeo determinista en la entrada de documentos legales, actuando como filtro previo antes de que un LLM se encargue de tareas de clasificacion mas finas.

El modelo es relevante por su enfoque hibrido: un encoder BERT acoplado a cabezas jerarquicas con calibracion por temperatura y ventaneo con solapamiento, lo que permite procesar documentos largos sin perder coherencia entre ventanas. Con 149 millones de parametros, ofrece un coste de inferencia bajo y una latencia predecible, adecuado para entornos de produccion donde se requiere determinismo y trazabilidad.

La version recomendada para produccion es la revision `m9a-local-20260927-014429` (Arm B, 3 epocas, lambda_dt=0.65), que alcanza una precision de 0.9505 en `doc_type` sobre un conjunto de test retenido de 323 documentos. Las puertas de subclase para `contract` y `correspondence` no se cumplen, por lo que el autor recomienda delegar las colas ambiguas al clasificador LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base) con cabezas de clasificacion MLP jerarquicas |
| Parametros totales | 149.014.272 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (ventaneo con solapamiento de 512 tokens) |
| Tipos de cuantizacion | bf16 (pesos del backbone); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (backbone, ~298 MB) + heads.pt (cabezas jerarquicas) + ONNX |

## Arquitectura y entrenamiento

El backbone es `answerdotai/ModernBERT-base`, un encoder transformer de 22 capas con 768 dimensiones ocultas y ventana de contexto de 8.192 tokens, operado en bf16. Sobre el se anaden seis cabezas MLP con dropout 0.1: una cabeza `doc_type` con 6 clases (`contract`, `merger_agreement`, `corporate_record`, `correspondence`, `insurance_claim`, `unknown`) y cinco cabezas de subclase para `contract` (24 clases), `corporate_record` (10), `correspondence` (7), `insurance_claim` (6) y `merger_agreement` (5). La clase `unknown` es solo de inferencia (abstencion), no se entrena.

El procesamiento de documentos largos se realiza mediante ventaneo a nivel de token con ventanas de 8.192 tokens y solapamiento de 512. La decision de `doc_type` se toma por voto de pluralidad entre ventanas; la subclase se decide por pluralidad solo entre las ventanas cuyo voto de `doc_type` coincide con la clase ganadora. Cada cabeza incorpora calibracion por escalado de temperatura (`temperatures.json`). El entrenamiento se realizo sobre el dataset `Lucius-Morningstar/mailroom-modernbert-training`, con 3 epocas y `loss_lambda_dt=0.65` en la version principal. No se documenta el numero total de tokens de entrenamiento ni si hubo RLHF/DPO (no aplica a un encoder de clasificacion).

## Capacidades

- Clasificacion jerarquica de documentos en 6 tipos principales y 5 conjuntos de subclases (hasta 24 clases en `contract`).
- Clasificacion de documentos largos mediante ventaneo con solapamiento de 512 tokens.
- Abstencion controlada mediante la clase `unknown` (solo inferencia) para documentos fuera de distribucion.
- Calibracion por cabeza mediante escalado de temperatura, lo que permite umbrales de confianza ajustables.
- Extraccion de caracteristicas (feature-extraction) del backbone ModernBERT.
- Soporte de exportacion ONNX para despliegue optimizado.
- Integracion con text-embeddings-inference y endpoints compatibles.
- Capacidades multilingues: limitadas al ingles.

## Casos de uso

- Triaje de entrada en bufetes y departamentos juridicos: el modelo clasifica cada documento entrante en `contract`, `merger_agreement`, `corporate_record`, `correspondence` o `insurance_claim` antes de derivarlo al flujo correspondiente, con una precision de 0.9505 en `doc_type`.
- Pre-filtro determinista antes de un LLM: al actuar como pre-chequeo en el pipeline LLM-Mailroom, reduce el coste de invocar un modelo generativo para la clasificacion inicial y aporta trazabilidad reproducible.
- Clasificacion de contratos por subtipo: la cabeza `contract` con 24 clases permite distinguir entre acuerdos de agencia, licencia, joint venture, distribucion, outsourcing, etc., util para la gestion de contratos (CLM).
- Organizacion de registros corporativos: la cabeza `corporate_record` con 10 clases (articles_of_incorporation, board_resolution, bylaws, powers_of_attorney, etc.) facilita el archivo y la recuperacion documental en repositorios societarios.
- Gestion de reclamaciones de seguros: la cabeza `insurance_claim` con 6 clases (auto, carrier, inpatient, outpatient, pde, property) permite enrutar siniestros al equipo adecuado.
- Clasificacion de correspondencia entrante: la cabeza `correspondence` con 7 clases (demand, email, letter, meeting_request, memo, notice, press_release) sirve para priorizar comunicaciones y detectar requerimientos legales.
- Analisis de acuerdos de fusion: la cabeza `merger_agreement` con 5 clases (all_cash, all_stock, mixed_cash_stock, mixed_cash_stock_election, other) permite segmentar operaciones corporativas por estructura de contraprestacion.
- Extraccion de embeddings para busqueda semantica: el backbone ModernBERT puede usarse como extractor de caracteristicas para indexar documentos juridicos y construir motores de recuperacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Release | Epocas | lambda_dt | doc_type accuracy (held-out) | subclass accuracy condicional | gate_met |
|---|---:|---:|---:|---:|---|
| m9a-local-20260927-014429 (Arm B, principal) | 3 | 0.65 | 0.9505 | 0.5831 | true |
| m9a-local-gpu1-armA-1ep-20260927-025236 (Arm A, smoke) | 1 | 0.50 | 0.8638 | 0.4839 | false |

Conjunto de test retenido: 323 documentos, ventanas de 8.192 tokens, nunca usado para entrenamiento, calibracion ni ajuste de umbrales. Las puertas de subclase del issue #112 no se cumplen para `contract` ni `correspondence` (2 de 4 superadas en la version principal).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-1 GB en bf16 (298 MB de backbone mas cabezas y activaciones); en fp32, alrededor de 1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100, L4, T4 o RTX 4090 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, etc.) e incluso en CPU para volumenes moderados.
- Opciones de despliegue: transformers, ONNX Runtime, text-embeddings-inference, endpoints compatibles; el autor recomienda cargar una revision fijada (nunca `main` flotante) en produccion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mailroom-modernbert-classifier | 149 M | 8.192 | Clasificacion jerarquica de documentos legales | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-base | 149 M | 8.192 | Encoder base (feature-extraction) | Apache 2.0 | Hugging Face |
| BERT-base (Google) | 110 M | 512 | Encoder base | Apache 2.0 | Hugging Face |
| Legal-BERT | 110 M | 512 | Dominio legal, encoder | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- La precision de subclase condicional es baja (0.5831) y las puertas del issue #112 no se cumplen para `contract` y `correspondence`; el autor recomienda usar el clasificador LLM para las colas ambiguas de subclase.
- La clase `unknown` es solo de inferencia y no se entrena, por lo que su comportamiento ante documentos fuera de distribucion depende de umbrales de calibracion.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea en documentos atipicos o con estructura no vista.
- Sesgos conocidos: no documentados en la informacion proporcionada; al entrenarse sobre un dataset juridico especifico, puede presentar sesgo de dominio hacia ese corpus.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda fijar la revision de produccion y validar el comportamiento en el dominio propio.
- El modelo requiere cargar las cabezas personalizadas (`heads.pt`) ademas del backbone; no es un pipeline estandar de transformers sin el bundle `mailroom_ml`.
- El repo ocupa 2,9 GB, lo que incluye artefactos de evaluacion y multiples revisiones; conviene descargar solo la revision fijada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucius-Morningstar/mailroom-modernbert-classifier
- Revision principal: https://huggingface.co/Lucius-Morningstar/mailroom-modernbert-classifier/tree/m9a-local-20260927-014429
- Revision smoke (Arm A): https://huggingface.co/Lucius-Morningstar/mailroom-modernbert-classifier/tree/m9a-local-gpu1-armA-1ep-20260927-025236
- Informe de evaluacion principal: https://huggingface.co/Lucius-Morningstar/mailroom-modernbert-classifier/blob/main/eval_report_m9a-local-20260927-014429.json
- Informe de evaluacion Arm A: https://huggingface.co/Lucius-Morningstar/mailroom-modernbert-classifier/blob/main/eval_report_m9a-local-gpu1-armA-1ep-20260927-025236.json
- Dataset de entrenamiento: https://huggingface.co/datasets/Lucius-Morningstar/mailroom-modernbert-training
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Informe M9a principal (repo): https://github.com/LLM-Mailroom-Services/mailroom-ml/blob/main/reports/M9a-REPORT-m9a-local-20260927-014429.md
- Informe M9a Arm A (repo): https://github.com/LLM-Mailroom-Services/mailroom-ml/blob/main/reports/M9a-REPORT-m9a-local-gpu1-armA-1ep-20260927-025236.md
- Comparativa Arm A vs Arm B: https://github.com/LLM-Mailroom-Services/mailroom-ml/blob/main/reports/M9a-COMPARE-ArmA-vs-ArmB-20260927.md
