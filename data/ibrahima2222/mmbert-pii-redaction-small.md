# ibrahima2222/mmbert-pii-redaction-small

## Resumen
`ibrahima2222/mmbert-pii-redaction-small` es un modelo de etiquetado de tokens (NER) de 140,7 millones de parámetros especializado en la detección y redacción de información personal identificable (PII), información de salud protegida (PHI clínica) y secretos de desarrollo (API keys, contraseñas, direcciones IP). Lo desarrolla el usuario ibrahima2222 sobre el backbone multilingüe `jhu-clsp/mmBERT-small`, un transformer bidireccional estilo ModernBERT con atención RoPE y contexto nativo de 8.192 tokens.

El problema que resuelve es la redacción fiable de datos sensibles en documentos largos y multilingües con una licencia permisiva: Apache-2.0, entrenado solo con datasets comerciales (CC-BY-4.0 y Apache-2.0), a diferencia de detectores heredados de 256 tokens con licencias no comerciales como `iiiorg/piiranha-v1`. Cubre 22 clases de entidad canónicas (45 etiquetas BIO), incluyendo identificadores de HIPAA Safe Harbor, datos personales del GDPR, credenciales financieras y secretos de DevSecOps.

Es relevante ahora porque ofrece exportaciones ONNX en FP32 e INT8 (563,1 MB y 268,4 MB) con inferencia en CPU de 4 núcleos a 94,61 ms y 71,03 ms por 128 tokens respectivamente, además de compatibilidad con `transformers.js`, lo que facilita despliegues en navegador, edge y pipelines de cumplimiento normativo sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional estilo ModernBERT (mmBERT) con RoPE; token-classification |
| Parametros totales | 140.658.861 (~140,7M, segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos (entrenado con documentos de hasta 1.024 tokens; evaluado con ventanas deslizantes de hasta 2.048) |
| Tipos de cuantizacion | FP32 y INT8 ONNX (model.onnx y model_quantized.onnx); safetensors en PyTorch |
| Idiomas soportados | Multilingue: entrenamiento explicito en en, ja, de, fr, es, it, nl, sv; transferencia zero-shot a 22 idiomas europeos (bg, cs, da, el, et, fi, hr, hu, lt, lv, pl, pt, ro, sk, etc.) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8) |
| Etiquetas de salida | 22 clases de entidad canonicas / 45 etiquetas BIO |
| Tamano del repositorio | 1,1 GB |
| Librerias compatibles | transformers, transformers.js, ONNX Runtime |

## Arquitectura y entrenamiento
El modelo parte de `jhu-clsp/mmBERT-small`, un backbone multilingüe de la familia ModernBERT con atención bidireccional y codificación posicional rotatoria (RoPE) que permite extender el contexto mucho más allá de los 256 tokens típicos de los baselines basados en mDeBERTa. Sobre ese backbone se aplica una cabeza de token classification con 45 etiquetas BIO para 22 clases de entidad, que cubren identificadores HIPAA Safe Harbor, datos personales GDPR, credenciales financieras (IBAN, tarjeta de crédito, cuenta bancaria), PHI clínica (MEDICAL_ID, DATE_OF_BIRTH, AGE) y secretos de desarrollo (API_KEY, PASSWORD, IP_ADDRESS, USERNAME).

El entrenamiento se realizó exclusivamente con datasets de licencia comercial permisiva: `nvidia/Nemotron-PII`, `nvidia/Nemotron-PII-Japan`, `gretelai/gretel-pii-masking-en-v1` y `gretelai/synthetic_pii_finance_multilingual` (CC-BY-4.0 y Apache-2.0). Se entrenó con documentos largos de varias parrafos de hasta 1.024 tokens y se evaluó con ventanas deslizantes de hasta 2.048. La evaluación se hizo sobre particiones estrictamente held-out, con 112.571 hashes de documento auditados para verificar ausencia de solapamiento entre train y test. El código de entrenamiento y evaluación es reproducible en el repositorio `ibusnowden/cookbook`.

## Capacidades
- Detección de PII en texto multilingüe: nombres, direcciones, correos, teléfonos, fechas, organizaciones, URLs, identificadores de cuenta y tarjeta.
- Detección de PHI clínica: identificadores médicos, fechas de nacimiento y edades, orientada a cumplimiento HIPAA.
- Detección de secretos de desarrollo: API keys, contraseñas, IPs y credenciales en logs o fragmentos de código.
- Clasificación por tipo de entidad con etiquetas BIO (45 etiquetas para 22 clases), apta para redacción selectiva o anonimización por categoría.
- Contexto largo de 8.192 tokens para procesar documentos completos sin trocear en ventanas de 256 tokens.
- Transferencia zero-shot a 22 idiomas europeos en el dominio clínico, además de entrenamiento explícito en 8 idiomas.
- Exportaciones ONNX FP32 e INT8 listas para producción, compatibles con ONNX Runtime y `transformers.js`.
- No dispone de tool calling, modo de razonamiento, generación de código ni capacidades de visión; es exclusivamente un modelo de etiquetado de tokens.

## Casos de uso
- Redacción de PII en atención al cliente: el modelo identifica y permite enmascarar nombres, correos, teléfonos y direcciones en transcripciones y correos antes de almacenarlos, aprovechando el contexto de 8.192 tokens para hilos de conversación completos.
- Cumplimiento GDPR en pipelines documentales: clasifica datos personales por tipo de entidad para aplicar redacción selectiva o reportar inventario de datos personales en documentos europeos multilingües.
- Desidentificación de registros clínicos: detecta MEDICAL_ID, DATE_OF_BIRTH y AGE en cartas clínicas con transferencia zero-shot a 22 idiomas europeos, útil para anonimización previa a conjuntos de investigación.
- Saneamiento de logs y repositorios: detecta API keys, contraseñas e IPs en logs de aplicaciones y mensajes de error antes de enviarlos a sistemas de observabilidad o tickets de soporte.
- Enmascaramiento en frontend con transformers.js: al estar disponible en ONNX, puede ejecutarse en el navegador para redactar PII en formularios o chats antes de enviar el texto al servidor.
- Procesamiento en CPU para entornos sin GPU: con 71,03 ms por 128 tokens en INT8 sobre CPU de 4 núcleos, encaja en servicios de redacción de bajo coste o en portales internos con picos moderados.
- Anonimización de datasets financieros multilingües: cubre IBAN, cuentas bancarias y tarjetas de crédito en inglés, alemán, español, francés, italiano, neerlandés y sueco.

## Benchmarks y rendimiento
Evaluación estrictamente held-out. Las celdas muestran `char_F1 (R=char_recall)` y, tras la barra, `typed_relaxed_F1` cuando las taxonomías son comparables. La evaluación clínica es 100 % zero-shot sobre `LukasKunhardt/multilingual-clinical-deid-benchmark` (1.980 cartas en 22 idiomas).

| Benchmark held-out | mmbert-pii-small (141M) | mmbert-pii-base (307M) | iiiorg/piiranha-v1 (280M, NC) |
|---|---|---|---|
| Nemotron-PII EN (1.500) | 0,9864 (R=0,9833) / 0,9701 | 0,9858 (R=0,9838) / 0,9637 | 0,5298 (R=0,3626) |
| Gretel PII EN (1.500) | 0,9955 (R=0,9982) / 0,9726 | 0,9954 (R=0,9983) / 0,9588 | 0,7010 (R=0,5466) |
| Gretel Finance Multi (1.500) | 0,8953 (R=0,8678) / 0,8318 | 0,8912 (R=0,8666) / 0,8086 | 0,4814 (R=0,3359) |
| Nemotron-PII Japan (1.500) | 0,9984 (R=0,9975) / 0,9977 | 0,9983 (R=0,9975) / 0,9975 | 0,5491 (R=0,3790) |
| Clinical De-ID 22 idiomas zero-shot (1.980) | 0,7528 (R=0,6626) | 0,8233 (R=0,7429) | 0,5849 (R=0,4201) |
| Macro promedio (5 benchmarks) | 0,9257 | 0,9388 | 0,5692 |

Desglose por idioma en `gretelai/synthetic_pii_finance_multilingual` (test):

| Idioma | Documentos | Char F1 (este modelo) | Recall (este modelo) | Char F1 (piiranha-v1) |
|---|---:|---:|---:|---:|
| de | 130 | 0,8879 | 0,8528 | 0,5036 |
| en | 812 | 0,9133 | 0,8939 | 0,4768 |
| es | 95 | 0,8730 | 0,8171 | 0,4462 |
| fr | 106 | 0,9024 | 0,8944 | 0,5345 |
| it | 103 | 0,8666 | 0,8475 | 0,5034 |
| nl | 123 | 0,8326 | 0,7616 | 0,4442 |
| sv | 131 | 0,8761 | 0,8535 | 0,4977 |

Rendimiento por entidad en `nvidia/Nemotron-PII` (held-out test), F1 relajado:

| Entidad | Soporte | Precision | Recall | F1 relajado |
|---|---:|---:|---:|---:|
| DATE_TIME | 1692 | 0,9228 | 0,9255 | 0,9242 |
| PERSON | 1575 | 0,9949 | 0,9937 | 0,9943 |
| LOCATION | 1194 | 0,9837 | 0,9581 | 0,9707 |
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

Datos de latencia publicados por el autor: `onnx/model.onnx` (563,1 MB, FP32) a 94,61 ms por 128 tokens en CPU de 4 núcleos; `onnx/model_quantized.onnx` (268,4 MB, INT8) a 71,03 ms por 128 tokens, con 99,66 % de acuerdo de tokens frente a FP32.

## Requisitos de hardware
- VRAM estimada para inferencia en FP32: aproximadamente 0,6 GB de pesos más activaciones; en BF16/FP16 aproximadamente 0,3 GB; en INT8 ONNX aproximadamente 0,27 GB.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (RTX 3050, RTX 4060, T4), suficiente para procesar ventanas de 8.192 tokens; A100 o H100 no son necesarias salvo para alto throughput en lote.
- Cabe en GPU de consumo: sí, en cualquier RTX 20/30/40 con 4 GB o más; también en CPU (INT8, 71,03 ms por 128 tokens en 4 núcleos).
- Opciones de despliegue: `transformers` con `AutoModelForTokenClassification`, ONNX Runtime (FP32 o INT8), `transformers.js` en navegador; vLLM, TGI y llama.cpp no aplican por ser un modelo de clasificación de tokens, no generativo.
- Latencia y throughput: los únicos datos publicados son los de CPU indicados (94,61 ms FP32 y 71,03 ms INT8 por 128 tokens); throughput en GPU no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Char F1 macro (5 benchmarks) | Clinical De-ID 22 idiomas zero-shot |
|---|---:|---|---|---:|---:|
| mmbert-pii-small (este modelo) | 140,7M | 8.192 infinito nativo (RoPE) | Apache-2.0 | 0,9257 | 0,7528 |
| mmbert-pii-base | 307M | 8.192 nativo (RoPE) | Apache-2.0 | 0,9388 | 0,8233 |
| iiiorg/piiranha-v1 | 280M | 256 tokens (mDeBERTa) | No comercial (NC) | 0,5692 | 0,5849 |

El modelo base (307M) obtiene mejor rendimiento global y clínico zero-shot, pero triplica los parámetros y su coste de inferencia respecto a la variante small. Frente a `piiranha-v1`, la variante small mejora entre 18 y 45 puntos porcentuales de F1 según el benchmark, amplía el contexto de 256 a 8.192 tokens y elimina la restricción no comercial de la licencia.

## Limitaciones y advertencias
- El rendimiento clínico en los 22 idiomas europeos es el punto más débil: F1 de carácter 0,7528 y recall de 0,6626 en zero-shot, muy por debajo del resto de benchmarks (0,89–0,998).
- El rendimiento multilingüe en finanzas (0,8953 global) baja en neerlandés (0,8326, recall 0,7616) y español (0,8730, recall 0,8171), por lo que en idiomas menos representados conviene reforzar con reglas o un modelo complementario.
- MEDICAL_ID es la entidad con menor recall (0,8923) y DATE_TIME la de menor precisión (0,9228), ambas con impacto directo en cumplimiento HIPAA.
- Los benchmarks pertenecen al propio autor y no se han reproducido de forma independiente; las cifras de entidades y documentos deben tomarse con cautela hasta validación exterior.
- Riesgo de alucinación bajo para clasificación, pero pueden producirse falsos positivos sobre nombres de organizaciones legítimas, URLs públicas o fechas no sensibles, y falsos negativos en entidades poco representadas o formatos no vistos (IBAN no estándar, direcciones abreviadas).
- La transferencia multilingüe a los idiomas no entrenados explícitamente (bg, cs, da, el, et, fi, hr, hu, lt, lv, pl, pt, ro, sk) es zero-shot y solo está evaluada en el dominio clínico, no en finanzas ni logs técnicos.
- Para uso comercial, la licencia Apache-2.0 y el entrenamiento exclusivamente sobre datasets permisivos son adecuados, aunque conviene revisar las condiciones de los datasets de origen si se redistribuye el modelo entrenado.
- Es un modelo discriminativo de clasificación de tokens: no genera texto ni puede redactar por sí mismo; el enmascarado o reemplazo debe implementarse en el pipeline que lo consume.
- El modelo es reciente (subido el 26 de diciembre de 2026) con 67 descargas y 0 likes: ecosistema de validación externa todavía muy pequeño.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ibrahima2222/mmbert-pii-redaction-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Variante de mayor tamaño: https://huggingface.co/ibrahima2222/mmbert-pii-redaction-base
- Repositorio de entrenamiento y evaluación: https://github.com/ibusnowden/cookbook
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset Nemotron-PII-Japan: https://huggingface.co/datasets/nvidia/Nemotron-PII-Japan
- Dataset Gretel PII masking EN: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- Dataset Gretel finance multilingüe: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Benchmark clínico multilingüe: https://huggingface.co/datasets/LukasKunhardt/multilingual-clinical-deid-benchmark
- Modelo comparado piiranha-v1: https://huggingface.co/iiiorg/piiranha-v1-detect-personal-information
