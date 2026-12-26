# Chargezen/Chargezen-ScamPulse-10M-ONNX

## Resumen

Chargezen-ScamPulse-10M-ONNX es un clasificador de texto binario publicado por Chargezen orientado a la deteccion de phishing, fraude en facturas y compromiso de correo empresarial (BEC) en bandejas de cuentas a pagar. Se distribuye como ONNX cuantizado en INT8 dinamico (18,01 MB) con 9.911.461 parametros activos no-embedding (11.533.477 totales). Su propuesta no es generar texto, sino actuar como filtro de primera linea en milisegundos sin salida de datos a la nube.

El modelo combina un codificador hibrido Dilated-Conv1D + transformer pre-norm de 5 capas con 384 dimensiones de representacion, un hook determinista de 8 hechos calculados (dominio, rail bancario, comprobaciones aritmeticas del tipo `Subtotal + Tax != Total Due`) y un umbral de conformal prediction ajustado solo sobre la particion de validacion benigna (`alpha = 0.01`, `q_hat = 0.0044`). Esta calibracion ofrece una garantia de falsos positivos de muestra finita frente a clasificadores softmax sin calibrar.

Es relevante porque resuelve dos fallos tipicos en filtrado de facturas: la generalizacion a dominios de remitente no vistos en entrenamiento y el control matematico de falsos positivos en facturas legitimas. El modelo se presenta como paso previo a un modelo generativo de mayor tamano (Chargezen-Invoice-Scam-Guard-2B) al que se enrutan los casos marcados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Dilated-Conv1D + transformer pre-norm de 5 capas, 384 dimensiones |
| Parametros totales | 11.533.477 (incluye embeddings de token y posicion de 4.096 x 384) |
| Parametros activos | 9.911.461 (no-embedding) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamico (ONNX) y FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder_int8.onnx de 18,01 MB; FP32 de 44,05 MB) |

## Arquitectura y entrenamiento

El codificador es una red hibrida que combina capas convolucionales dilatadas 1D con un transformer pre-norm de 5 capas sobre una representacion de 384 dimensiones. Sobre esa representacion se proyectan 8 hechos computados deterministamente (dominio del remitente, rail de pago, comprobaciones aritmeticas de importes y otros) que actuan como features auxiliares, permitiendo al modelo detectar fraudes que dependen de discrepancias numericas ademas de patrones textuales.

El tokenizador es un `DomainWordHashTokenizer` ajustado estrictamente sobre el conjunto de entrenamiento (cero leakage) con vocabulario de 4.096 y 512 buckets FNV-1a hash de 32 bits con comportamiento identico en Python y JavaScript, lo que permite ejecucion WASM en navegador. No se indica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF/DPO. La innovacion principal es la calibracion por split-conformal sobre validacion benigna con `alpha = 0.01`, que fija el umbral `q_hat = 0.0044` y garantiza empíricamente `0.00%` de falsos positivos en test benigno.

## Capacidades

- Clasificacion binaria de texto entre factura/aviso legítimo y fraude (phishing, BEC, invoice fraud).
- Deteccion de anomalias por dominio del remitente no vista en entrenamiento.
- Deteccion de discrepancias aritmeticas en facturas mediante el hook de hechos computados.
- Calibracion conformal con umbral de falsos positivos controlado (`q_hat = 0.0044`).
- Ejecucion en CPU single-thread (6,32 ms p50) y en WebAssembly via ONNX Runtime.
- Verificacion SHA-256 del binario ONNX frente a un manifest publicado.
- No dispone de generacion de texto, tool calling, agentes ni capacidades multimodales.
- Idiomas soportados no disponibles en la model card.

## Casos de uso

- Filtrado de bandeja de cuentas a pagar: el modelo actua como primera barrera sobre cada correo entrante y marca mensajes con probabilidad superior a `q_hat` para revision humana, reduciendo la exposicion a facturas fraudulentas antes de que un operador abra el PDF.
- Ejecucion en navegador mediante WASM: un webmail corporativo puede clasificar avisos de proveedores localmente en el cliente del usuario sin exportar correspondencia a APIs externas, cumpliendo requisitos de soberania de datos.
- Deteccion de facturas manipuladas aritmeticamente: el hook de 8 hechos detecta casos donde `Subtotal + Tax != Total Due`, un patron habitual en fraude de facturas que los filtros basados solo en texto no capturan.
- Preatencion previa a triaje generativo: los correos marcados se enrutan a Chargezen-Invoice-Scam-Guard-2B para generar avisos en lenguaje natural y payloads de retencion para ERP, delegando la comunicacion al modelo grande y a una verificacion telefonica fuera de banda.
- Verificacion de proveedores nuevos: cuando aparece un dominio de remitente no visto, el modelo puntua el mensaje sin necesidad de reglas estaticas ni listas de dominios conocidos.
- Screening en pipelines de seguridad de correo: integracion como worker Python que consume el ONNX y envia puntuaciones a una cola de moderacion, manteniendo throughput de unas 151,1 carpetas/segundo en un M5 Pro con un hilo.
- Auditoria regulatoria de falsos positivos: la calibracion conformal permite documentar un limite superior de falsos positivos con `alpha = 0,01`, util en controles internos de cumplimiento.

## Benchmarks y rendimiento

Resultados en `InvoiceScamBench-2027` (test con dominios de proveedor no vistos):

| Modelo / variante | Accuracy | Macro-F1 | AUROC | AUPRC | 10-Bin ECE | Brier | Tamano / p50 CPU |
|---|---:|---:|---:|---:|---:|---:|---|
| TF-IDF (1-2g) + L2 LogisticRegression (C=4.0) | 95,65% | 0,7757 | 1,0000 | 1,0000 | 0,0697 | 0,0480 | baseline clasico |
| Chargezen-ScamPulse-10M-ONNX (FP32) | 99,57% | 0,9964 | — | — | — | — | 44,05 MB |
| Chargezen-ScamPulse-10M-ONNX (INT8) | 99,57% | 0,9964 | 1,0000 | 1,0000 | 0,0166 | 0,0091 | 18,01 MB / 6,32 ms |

- Mejora de +3,91 puntos sobre TF-IDF + LR: IC 95% bootstrap pareado [+1,30%, +6,96%], McNemar exacto bilateral `p = 1,172e-02`.
- Concordancia top-1 con FP32: 100,00%.
- Calibracion conformal en validacion benigna: `q_hat = 0,0044`; FPR empírico en test benigno 0,00%; TPR en estafa 100,00%.
- Latencia en Apple M5 Pro 1 hilo CPU: p50 6,316 ms; p95 8,083 ms; p99 9,004 ms; 151,1 documentos/segundo.

## Requisitos de hardware

- VRAM de inferencia: no aplica, es un modelo de 18,01 MB en INT8 (44,05 MB en FP32) que cabe en RAM de cualquier portatil moderno.
- GPU recomendadas: no necesita GPU; se ejecuta con CPUExecutionProvider de ONNX Runtime. Cualquier GPU moderna puede acelerarlo si se usa un provider CUDA/TensorRT, aunque no aporta cifras adicionales la model card.
- Consumer GPU: cabe en cualquier GPU de consumo y tambien en CPU de escritorio o movil via WASM.
- Despliegue: ONNX Runtime en Python, ejecucion WASM en navegador, integracion en workers Python de un hilo. Compatible con Hugging Face Spaces.
- Latencia y throughput: p50 6,316 ms, p95 8,083 ms, p99 9,004 ms, ~151 documentos/segundo en un hilo Apple M5 Pro.

## Comparativa con modelos similares

No se han publicado comparaciones frente a otros clasificadores de fraude en facturas aparte del baseline TF-IDF + logistic regression; la model card referencia como pareja de triaje generativo `Chargezen-Invoice-Scam-Guard-2B` (LoRA y GGUF).

| Modelo | Parametros | Contexto | Accuracy (InvoiceScamBench-2027) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Chargezen-ScamPulse-10M-ONNX (INT8) | 9,9M activos / 11,5M totales | no disponible | 99,57% | Apache 2.0 | HF / ONNX / WASM |
| TF-IDF + L2 LogisticRegression (C=4.0) | no disponible | no aplica | 95,65% | no disponible | baseline clasico |
| Chargezen-Invoice-Scam-Guard-2B | ~2B | no disponible | no disponible | no disponible | HF (LoRA y GGUF) |

## Limitaciones y advertencias

- No genera texto ni produce payloads estructurados para ERP; debe combinarse con un modelo generativo o con logica fuera del modelo para la respuesta.
- Riesgo de falsos positivos en proveedores legítimos que cambian de banco de compensacion manteniendo un dominio valido; la model card recomienda verificacion telefonica fuera de banda ante un flag.
- Idiomas soportados no disponibles; la calibracion se ha realizado sobre `InvoiceScamBench-2027` y no se reportan validaciones en otros dominios linguisticos o sectores.
- Sesgos: la mayoria de vendor domains vistos en entrenamiento condicionan la deteccion; dominios no vistos dependen del tokenizador hash y de los hechos computados.
- Riesgo de alucinacion bajo: es un clasificador, no genera texto; el riesgo real es de clasificacion erronea en casos fuera de distribucion.
- Licencia Apache 2.0 permite uso comercial sin restricciones conocidas, pero los datasets (`InvoiceScamBench-2027`) y el modelo companion 2B no detallan en la model card su regimen de uso completo.
- El umbral conformal `q_hat = 0,0044` esta garantizado para la distribucion de validacion benigna; puede requerir recalibracion en nuevos entornos de cuentas a pagar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-ScamPulse-10M-ONNX
- Space demo (Radar WASM): https://huggingface.co/spaces/Chargezen/Invoice-BEC-and-Phishing-Scam-Radar
- Modelo companion LoRA: https://huggingface.co/Chargezen/Chargezen-Invoice-Scam-Guard-2B-LoRA
- Modelo companion GGUF: https://huggingface.co/Chargezen/Chargezen-Invoice-Scam-Guard-2B-GGUF
- Guia de produccion: https://chargezen.com/blog/invoice-bec-scam-radar-qwen-2b-macbook-mlx
- Pagina de producto: https://chargezen.com/one
- Dataset: https://huggingface.co/datasets/Chargezen/InvoiceScamBench-2027
