# Chargezen/Chargezen-FinePrint-12M-ONNX

## Resumen

Chargezen-FinePrint-12M-ONNX es un clasificador de cláusulas contractuales en inglés desarrollado por Chargezen, pensado para detectar "trampas" en letra pequeña (renovaciones automáticas, subidas de precio, cesión de datos para entrenamiento de IA, etc.) sin enviar documentos confidenciales a APIs externas. Se distribuye como modelo ONNX cuantizado a INT8 de 18,01 MB (44,05 MB en FP32), con un encoder de 11.533.477 parámetros y un gancho determinista de 8 características contractuales.

La propuesta técnica combina un encoder tipo Transformer con convoluciones dilatadas en paralelo (dilation 1, 2 y 4), cinco capas de self-attention pre-norm (d_model 384, 6 cabezas), pooling atencional de saliencia y una proyección aprendida sobre 8 hechos contractuales normalizados (días de preaviso, disparador de renovación automática, porcentaje de subida de precio, etc.). El modelo procesa párrafos individuales de hasta 128 tokens (≤750 caracteres) y añade una calibración split-conformal (alpha = 0,02, q_hat = 0,2849) que acota la tasa de falsos positivos.

Su relevancia radica en el despliegue local: 7,888 ms de latencia p50 en un solo hilo de Apple M5 Pro (126 cláusulas/s), ejecución vía WebAssembly en navegador con cero egreso de red y una licencia Apache-2.0 permisiva. Está diseñado como primera etapa de filtrado antes de escalar párrafos marcados a un modelo mayor (Chargezen-FinePrint-Trap-4B-GGUF) o a revisión legal humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con 3 ramas de Conv1D dilatadas en paralelo (dilation 1, 2, 4), 5 capas de self-attention pre-norm (d_model 384, 6 cabezas), pooling atencional de saliencia y proyección sobre 8 características contractuales |
| Parametros totales | 11.533.477 (9.911.461 activos sin embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (≤750 caracteres), párrafos individuales de contrato |
| Tipos de cuantizacion | Dynamic INT8 (ONNX); también disponible en FP32 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder_int8.onnx, encoder FP32); incluye config.json, onnx/tokenizer.json y onnx/manifest.json con SHA-256 |

## Arquitectura y entrenamiento

El modelo, denominado internamente ChargezenDomainEncoder11M, es un encoder de clasificación de texto que combina dos ramas de información: por un lado, un tokenizador específico del dominio (DomainWordHashTokenizer, solo para entrenamiento) con vocabulario de 4.096 entradas y 512 buckets de hash FNV-1a de 32 bits diseñados para coincidir bit a bit con Math.imul de JavaScript en navegador; por otro, una rama estructural con tres convoluciones dilatadas en paralelo (dilation 1, 2 y 4) que capturan dependencias locales y multi-palabra, seguidas de cinco capas de self-attention pre-norm. El pooling se realiza mediante atención sobre la saliencia de tokens, y la salida se fusiona con una proyección aprendida sobre 8 características deterministas extraídas del contrato.

El entrenamiento utiliza datos del dataset FinePrintTrapBench-2027 de Chargezen, que según la model card ingiere cláusulas reales de contratos comerciales provenientes de CUAD v1 (The Atticus Project, CC-BY-4.0, basado en filings públicos de la SEC EDGAR) y de TeraflopAI/SEC-EDGAR. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La calibración de umbrales se realiza mediante split-conformal sobre las puntuaciones benignas del split de validación (n = 75), con alpha = 0,02 y q_hat = 0,2849.

## Capacidades

- Clasificación binaria de cláusulas contractuales en inglés para detectar trampas en letra pequeña (renovación automática, bloqueos de preaviso con números escritos en palabras, subidas de precio, penalizaciones de terminación, cláusulas de cesión de datos para entrenamiento de IA).
- Extracción determinista de 8 características contractuales normalizadas (notice_days_norm, auto_renew_trigger, price_hike_pct_norm, is_uncapped_or_floor, ai_training_or_data_grab, termination_penalty_flag, clause_word_count_norm, composite_rule_risk).
- Calibración conformal con cota matemática de falsos positivos (alpha = 0,02, q_hat = 0,2849; FPR empírico 0,0000 en test).
- Ejecución en navegador mediante WebAssembly con tokenizador compatible con JavaScript (hash FNV-1a con Math.imul), sin egreso de red.
- Inferencia en CPU con ONNX Runtime (proveedor CPUExecutionProvider).
- Procesamiento de párrafos individuales de hasta 128 tokens; no dispone de memoria entre documentos ni de contexto multi-cláusula.
- No soporta tool calling, agentes, visión ni audio según la información disponible.

## Casos de uso

- Filtrado previo en navegador de borradores de órdenes de compra de proveedores: el modelo se ejecuta en WebAssembly sobre cada párrafo del documento antes de que el usuario decida compartirlo, evitando el envío de precios y condiciones comerciales a APIs externas (cero egreso de red).
- Revisión de contratos en pipelines de procurement: integrado como primera etapa de clasificación con latencia de 7,888 ms p50 por cláusula, permite marcar automáticamente párrafos con riesgo de renovación automática o bloqueos de preaviso antes de escalar a un modelo mayor o a asesoría legal.
- Detección de cláusulas de cesión de datos para entrenamiento de IA en acuerdos con proveedores: la característica determinista ai_training_or_data_grab y la rama de convoluciones dilatadas capturan formulaciones que las reglas de palabras clave pierden.
- Auditoría de contratos en entornos con requisitos de confidencialidad estrictos: al no requerir conexión de red ni GPU, encaja en estaciones de trabajo de finanzas o legal con CPU convencional y una latencia p95 de 8,723 ms.
- Automatización de alertas de subidas de precio no limitadas: la característica price_hike_pct_norm y is_uncapped_or_floor permiten flaggear cláusulas de precio con topes o suelos anómalos en procesos de renovación masiva.
- Screening de condiciones de terminación y penalizaciones en contratos marco: la característica termination_penalty_flag y el clasificador combinado identifican cláusulas con penalizaciones antes de firmar acuerdos estándar.
- Integración en herramientas de edición de contratos (Word, Google Docs) vía complemento que ejecuta el ONNX localmente con verificación de integridad SHA-256 del manifiesto.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test de FinePrintTrapBench-2027:

| Modelo / variante | Accuracy | Macro-F1 | Trap AUROC | Trap AUPRC | 10-bin ECE | Brier | Tamaño | M5 Pro 1 hilo p50 / p95 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| TF-IDF (1-2g) + L2 LogisticRegression (C=1.0) | 0,9749 | 0,9749 | 0,9974 | 0,9991 | 0,1871 | 0,1006 | — | — |
| Chargezen-FinePrint-12M-ONNX (FP32) | 1,0000 | 1,0000 | — | — | — | — | 44,05 MB | — |
| Chargezen-FinePrint-12M-ONNX (Dynamic INT8) | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 0,0127 | 0,0002 | 18,01 MB | 7,888 ms / 8,723 ms |

Notas adicionales declaradas por el autor: la cuantización INT8 mantiene un 100,00 % de acuerdo top-1 con FP32; la mejora sobre TF-IDF es de +2,51 % de accuracy (IC bootstrap pareado del 95 %: [+0,72 %, +4,31 %]; McNemar bilateral exacto p = 1,562e-02); la calibración conformal alcanza FPR empírico de 0,0000 y recall de 1,0000 en test.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo corre en CPU. El archivo INT8 ocupa 18,01 MB (FP32: 44,05 MB).
- GPU recomendadas: no necesaria; el despliegue declarado usa CPUExecutionProvider de ONNX Runtime.
- Cabe en cualquier CPU consumer moderna; el autor reporta 7,888 ms p50 y 8,723 ms p95 por cláusula en un solo hilo de Apple M5 Pro.
- Opciones de despliegue: ONNX Runtime (Python), WebAssembly en navegador (con tokenizador JS compatible), verificación de integridad SHA-256 mediante onnx/manifest.json. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (el modelo es ONNX de clasificación, no generativo).
- Rendimiento: 126,0 cláusulas/s en un hilo (Apple M5 Pro).
- Repositorio: 0,1 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro-F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chargezen-FinePrint-12M-ONNX | 11,53 M | 128 tokens | 1,0000 | Apache-2.0 | Hugging Face, ONNX + WASM |
| TF-IDF (1-2g) + LogisticRegression (C=1.0) | no aplica (baseline) | no aplica | 0,9749 | no disponible | baseline del estudio |
| Chargezen-FinePrint-Trap-4B-GGUF | ~4 B (según nombre) | no disponible | no disponible | no disponible en la información | Hugging Face (escalado posterior recomendado por el autor) |

No hay otros modelos comparables documentados en la información proporcionada. El autor recomienda usarlo como etapa previa al modelo Chargezen-FinePrint-Trap-4B-GGUF para párrafos marcados.

## Limitaciones y advertencias

- Solo inglés: no soporta castellano ni otros idiomas.
- Solo procesa párrafos individuales de hasta 128 tokens (≤750 caracteres); no tiene memoria entre documentos ni contexto de exhibits cruzados.
- Diseñado como filtro de primera etapa: no sustituye la revisión legal; las alertas conformales deben reenviarse a un modelo mayor o a asesoría licenciada antes de tomar decisiones.
- Los resultados de benchmark (Macro-F1 = 1,0000) se obtienen en un dataset propietario del propio autor (FinePrintTrapBench-2027) y sobre un split de test pequeño (la validación tiene n = 75), por lo que la generalización a contratos fuera de distribución no está verificada.
- La cota de falsos positivos se ha calibrado solo sobre cláusulas benignas del split de validación; cambios de dominio o estilos contractuales nuevos pueden degradar la calibración.
- La licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento derivan de CUAD v1 (CC-BY-4.0) y de SEC EDGAR, con obligaciones de atribución a The Atticus Project y a la licencia CC BY 4.0; se debe revisar el disclaimer de The Atticus Project.
- El tokenizador de dominio (DomainWordHashTokenizer) está diseñado solo para entrenamiento; sólo el tokenizador exportado (onnx/tokenizer.json) y el manifiesto SHA-256 deben usarse en producción.
- Riesgo de alucinación de etiquetas en formulaciones ambiguas o con número escrito en palabras fuera del vocabulario hash de 512 buckets.
- El modelo no realiza generación de texto ni razonamiento multi-paso; es únicamente un clasificador binario con features auxiliares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-FinePrint-12M-ONNX
- Dataset FinePrintTrapBench-2027: https://huggingface.co/datasets/Chargezen/FinePrintTrapBench-2027
- Demo WebAssembly: https://huggingface.co/spaces/Chargezen/FinePrint-AutoRenewal-Trap-Detector
- Modelo escalado recomendado: https://huggingface.co/Chargezen/Chargezen-FinePrint-Trap-4B-GGUF
- Dataset CUAD v1: https://huggingface.co/datasets/theatticusproject/cuad-qa
- Proyecto The Atticus Project: https://www.atticusprojectai.org/cuad
- Disclaimer de The Atticus Project: https://www.atticusprojectai.org/disclaimer
- Paper CUAD (Hendrycks et al., 2021): https://arxiv.org/abs/2103.06268
- Datos SEC EDGAR (TeraflopAI): https://huggingface.co/datasets/TeraflopAI/SEC-EDGAR
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Notebook de inicio rápido (ruta en el repositorio): notebooks/quickstart_colab.ipynb
