# ibrahima2222/mmbert-pii-redaction-small

## Resumen

`mmbert-pii-redaction-small` es un modelo de etiquetado de tokens (token classification) especializado en detectar y redactar datos personales identificables (PII), informacion clinica protegida (PHI) y secretos de desarrollo (API keys, contrasenas, IPs). Lo publica el usuario `ibrahima2222` en Hugging Face y esta construido sobre el backbone `jhu-clsp/mmBERT-small`, un transformer multilingue de 140,7 millones de parametros con atencion RoPE y contexto nativo de 8.192 tokens.

El modelo resuelve un problema concreto de cumplimiento normativo (GDPR, HIPAA): ofrece una alternativa Apache-2.0 de uso comercial a detectores legacy como `iiiorg/piiranha-v1`, que usan ventanas de 256 tokens y licencias no comerciales. Cubre 22 clases de entidad (45 etiquetas BIO), se ha entrenado sobre datasets permisivos (CC-BY-4.0 y Apache-2.0) y se distribuye en PyTorch y ONNX (FP32 e INT8), lo que permite ejecutarlo tanto en servidores como en el navegador mediante transformers.js.

Es relevante ahora porque el contexto de 8.192 tokens (32 veces mayor que las bases mDeBERTa de 256 tokens) permite procesar documentos largos de una sola pasada, y porque la evaluacion publicada muestra mejoras drasticas frente a piiranha-v1 en benchmarks held-out (macro F1 de caracteres de 0,9257 frente a 0,5692).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo encoder (ModernBERT / mmBERT), attention RoPE |
| Parametros totales | 140.658.861 (aprox. 140,7 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (nativo con RoPE) |
| Tipos de cuantizacion | FP32 y INT8 (ONNX); safetensors en precision completa |
| Idiomas soportados | Multilingue; entrenamiento explicito en en, ja, de, fr, es, it, nl, sv y transferencia zero-shot a 22 idiomas europeos (bg, cs, da, el, et, fi, hr, hu, lt, lv, pl, pt, ro, sk entre otros) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer derivado de `jhu-clsp/mmBERT-small` (familia ModernBERT), con atencion basada en RoPE que habilita el contexto de 8.192 tokens. La tarea es token classification con 45 etiquetas BIO que mapean a 22 clases canonicas de entidad, cubriendo identificadores del Safe Harbor de HIPAA, datos personales del GDPR, credenciales financieras, PHI clinica (`MEDICAL_ID`, `DATE_OF_BIRTH`, `AGE`) y secretos de desarrollo (`API_KEY`, `PASSWORD`, `IP_ADDRESS`).

El entrenamiento se realizo exclusivamente con datasets de licencia permisiva: `nvidia/Nemotron-PII`, `nvidia/Nemotron-PII-Japan`, `gretelai/gretel-pii-masking-en-v1` y `gretelai/synthetic_pii_finance_multilingual`. Se documento un control de fugas train/test mediante hashing de 112.571 documentos unicos held-out, verificando cero solapamiento. El entrenamiento uso documentos largos de varios parrafos de hasta 1.024 tokens, y la evaluacion emplea ventanas deslizantes de hasta 2.048 tokens. No se indican detalles sobre RLHF, DPO ni el numero total de tokens de entrenamiento.

## Capacidades

- Deteccion y redaccion de PII en texto multilingue con 22 clases de entidad canonicas (45 etiquetas BIO).
- Deteccion de PHI clinica: identificadores medicos, fechas de nacimiento, edades.
- Deteccion de secretos DevSecOps: API keys, contrasenas, direcciones IP.
- Etiquetado de entidades financieras: cuentas bancarias, tarjetas de credito, IBAN, numeros de cuenta.
- Contexto largo de 8.192 tokens para procesar documentos completos en una sola pasada.
- Ejecucion en navegador mediante transformers.js y exportaciones ONNX.
- Compatibilidad con el pipeline `token-classification` de `transformers` (`AutoModelForTokenClassification`).
- Capacidad multilingue con entrenamiento explicito en 8 idiomas y transferencia zero-shot a 22 idiomas europeos.
- No incluye generacion de texto, tool calling, agentes ni vision: es un modelo discriminativo de etiquetado.

## Casos de uso

- Redaccion de PII en pipelines de cumplimiento GDPR: el modelo detecta y sustituye datos personales en documentos antes de almacenarlos o exportarlos, con la ventaja de usar ventanas de 8.192 tokens que cubren contratos o informes completos sin trocear.
- Anonimizacion de historiales clinicos (HIPAA Safe Harbor): con clases especificas como `MEDICAL_ID`, `DATE_OF_BIRTH` y `AGE`, se puede preprocesar PHI antes de compartir datos con investigacion, con evaluacion zero-shot documentada en 22 idiomas europeos.
- Escaneo de codigo y logs en CI/CD: la deteccion de `API_KEY`, `PASSWORD` e `IP_ADDRESS` permite integrar el modelo como paso previo a commit o публикаcion de logs, evitando fugas de credenciales.
- Redaccion de documentos financieros: las clases `BANK_ACCOUNT`, `CREDIT_CARD`, `ACCOUNT_ID` e IBAN cubren extraccion y enmascarado en informes y extractos, con F1 de caracteres de 0,8953 en el benchmark financiero multilingue.
- Procesamiento en navegador de formularios o textos del usuario: las exportaciones ONNX INT8 (268,4 MB) y la compatibilidad con transformers.js permiten ejecutar la redaccion en cliente sin enviar datos a servidores.
- Moderacion y anonimizacion de conversaciones en atencion al cliente: soporta ingestas largas y multilingues para eliminar nombres, telefonos, correos y direcciones antes de auditar o almacenar transcripciones.
- Redaccion de bases de datos de entrenamiento para modelos generativos: puede aplicarse como filtro previo para eliminar PII de corpus en 22 idiomas antes del preentrenamiento o ajuste fino.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluacion held-out estricta, sin solapamiento train/test):

| Benchmark held-out | mmbert-pii-small (141M) | mmbert-pii-base (307M) | iiiorg/piiranha-v1 (280M, NC) |
|---|---|---|---|
| Nemotron-PII EN test (1.500) | 0,9864 (R=0,9833) / 0,9701 | 0,9858 (R=0,9838) / 0,9637 | 0,5298 (R=0,3626) |
| Gretel PII EN test (1.500) | 0,9955 (R=0,9982) / 0,9726 | 0,9954 (R=0,9983) / 0,9588 | 0,7010 (R=0,5466) |
| Gretel Finance Multi test (1.500) | 0,8953 (R=0,8678) / 0,8318 | 0,8912 (R=0,8666) / 0,8086 | 0,4814 (R=0,3359) |
| Nemotron-PII Japan test (1.500) | 0,9984 (R=0,9975) / 0,9977 | 0,9983 (R=0,9975) / 0,9975 | 0,5491 (R=0,3790) |
| Clinical De-ID 22 idiomas zero-shot (1.980) | 0,7528 (R=0,6626) | 0,8233 (R=0,7429) | 0,5849 (R=0,4201) |
| Macro promedio (5 benchmarks) | 0,9257 | 0,9388 | 0,5692 |

Las celdas muestran `char_F1 (R=char_recall)` y, tras la barra, `typed_relaxed_F1` cuando las taxonomias son comparables.

Desglose por idioma en `gretelai/synthetic_pii_finance_multilingual` test:

| Idioma | Documentos | Char F1 | Recall | piiranha-v1 Char F1 |
|---|---:|---:|---:|---:|
| de | 130 | 0,8879 | 0,8528 | 0,5036 |
| en | 812 | 0,9133 | 0,8939 | 0,4768 |
| es | 95 | 0,8730 | 0,8171 | 0,4462 |
| fr | 106 | 0,9024 | 0,8944 | 0,5345 |
| it | 103 | 0,8666 | 0,8475 | 0,5034 |
| nl | 123 | 0,8326 | 0,7616 | 0,4442 |
| sv | 131 | 0,8761 | 0,8535 | 0,4977 |

Desglose por entidad en `nvidia/Nemotron-PII` held-out test (principales clases):

| Entidad | Soporte | Precision | Recall | Relaxed F1 |
|---|---:|---:|---:|---:|
| DATE_TIME | 1.692 | 0,9228 | 0,9255 | 0,9242 |
| PERSON | 1.575 | 0,9949 | 0,9937 | 0,9943 |
| LOCATION | 1.194 | 0,9837 | 0,9581 | 0,9707 |
| EMAIL | 818 | 0,9988 | 0,9927 | 0,9957 |
| ORGANIZATION | 811 | 0,9675 | 0,9901 | 0,9787 |
| URL | 556 | 0,9876 | 1,0000 | 0,9937 |
| BANK_ACCOUNT | 539 | 0,9530 | 0,9777 | 0,9652 |
| MEDICAL_ID | 483 | 0,9863 | 0,8923 | 0,9370 |
| PHONE | 470 | 0,9873 | 0,9957 | 0,9915 |
| ACCOUNT_ID | 468 | 0,9599 | 0,9722 | 0,9660 |
| DATE_OF_BIRTH | 286 | 0,9795 | 1,0000 | 0,9896 |
| STREET_ADDRESS | 254 | 0,9883 | 0,9961 | 0,9922 |
| CREDIT_CARD | 233 | 0,9708 | 1,0000 | 0,9852 |

## Requisitos de hardware

- Inferencia en CPU: modelo disenado para ejecucion eficiente en CPU; la model card reporta 94,61 ms / 128 tokens para ONNX FP32 y 71,03 ms / 128 tokens para ONNX INT8 en un procesador de 4 nucleos.
- VRAM estimada: no disponible de forma explicita. Con 140,7 M de parametros, en FP32 ocupa en torno a 0,56 GB de pesos (el fichero ONNX FP32 es de 563,1 MB) y en INT8 alrededor de 0,27 GB (268,4 MB).
- GPU recomendadas: no se publican recomendaciones especificas. El tamano permite inferencia comoda en cualquier GPU consumer (RTX 3060, RTX 4090, etc.), ademas de A100 y H100 para lotes grandes.
- Cabe holgadamente en GPU consumer y puede ejecutarse incluso solo en CPU.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), ONNX Runtime, transformers.js en navegador y cualquier runtime compatible con safetensors/ONNX (vLLM, llama.cpp o Ollama no son aplicables a un encoder de etiquetado).
- Latencia y throughput: 94,61 ms / 128 tokens (ONNX FP32, CPU de 4 nucleos) y 71,03 ms / 128 tokens (ONNX INT8, 99,66% de acuerdo de tokens con FP32).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (macro F1 benchmark propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mmbert-pii-redaction-small | 140,7 M | 8.192 tokens | 0,9257 (held-out) | Apache-2.0 | Hugging Face (safetensors, ONNX) |
| mmbert-pii-redaction-base | 307 M | No disponible en los datos | 0,9388 (held-out) | Apache-2.0 | Hugging Face |
| iiiorg/piiranha-v1-detect-personal-information | 280 M | 256 tokens (mDeBERTa) | 0,5692 (mismo benchmark) | No comercial (NC) | Hugging Face |

El modelo small tiene un rendimiento cercano al base (140,7 M frente a 307 M) a una fraccion del coste de computo, y ambos superan ampliamente a piiranha-v1 en todos los benchmarks publicados, ademas de ofrecer una licencia comercial permisible y contexto 32 veces mayor. En la evaluacion zero-shot de de-identificacion clinica el base rinde mejor (0,8233 frente a 0,7528), por lo que el small es preferible por velocidad y el base cuando la prioridad es recall clinico multilingue.

## Limitaciones y advertencias

- Sesgos: no se documentan analisis de sesgo especificos en la informacion disponible; al entrenarse sobre datasets sinteticos, el rendimiento puede degradarse en distribuciones reales distintas.
- Riesgo de alucinacion: al ser un modelo de etiquetado, el riesgo se traduce en falsos positivos o falsos negativos en deteccion de entidades, especialmente en clases con menor soporte (por ejemplo `DATE_TIME` con F1 0,9242 o `MEDICAL_ID` con recall 0,8923).
- Evaluacion clinica zero-shot: el F1 de caracteres de 0,7528 y un recall de 0,6626 indican que en de-identificacion clinica multilingue sin ajuste previo pueden quedar datos sensibles sin detectar; se recomienda revisar manualmente el resultado en contextos sensibles.
- El modelo se publica recientemente (0 descargas y 0 likes en el momento de la consulta) y no cuenta todavia con validacion externa de terceros.
- Longitud de contexto: aunque el backbone soporta 8.192 tokens, el entrenamiento se realizo con documentos de hasta 1.024 tokens y la evaluacion con ventanas de 2.048 tokens; el rendimiento mas alla de ese rango no esta verificado.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias legales ni de cumplimiento normativo; el uso en entornos regulados requiere validacion propia.
- El subconjunto de idiomas con entrenamiento explicito es de 8 (en, ja, de, fr, es, it, nl, sv); los 14 idiomas restantes dependen de transferencia zero-shot con la menor fiabilidad que implica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibrahima2222/mmbert-pii-redaction-small
- Modelo hermano base: https://huggingface.co/ibrahima2222/mmbert-pii-redaction-base
- Backbone: https://huggingface.co/jhu-clsp/mmBERT-small
- Codigo de entrenamiento y evaluacion: https://github.com/ibusnowden/cookbook
- Comparativa destacada (piiranha-v1): https://huggingface.co/iiiorg/piiranha-v1-detect-personal-information
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset Nemotron-PII-Japan: https://huggingface.co/datasets/nvidia/Nemotron-PII-Japan
- Dataset Gretel PII masking EN: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- Dataset Gretel PII finance multilingue: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Benchmark de de-identificacion clinica: https://huggingface.co/datasets/LukasKunhardt/multilingual-clinical-deid-benchmark
