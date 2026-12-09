# flintglass/PrismRedact-Large

## Resumen

PrismRedact-Large es un modelo de clasificación de tokens (token-classification) especializado en la detección y redacción de información personal identificable (PII), información sanitaria protegida (PHI) y secretos de desarrollador (credenciales, claves de API, tokens). Lo desarrolla flintglass y se construye mediante fine-tuning sobre `answerdotai/ModernBERT-large`, con 395.856.921 parámetros totales y una ventana de contexto nativa de 8.192 tokens. Su pipeline es `token-classification` y se distribuye bajo licencia Apache 2.0, lo que lo diferencia de la mayoría de alternativas populares del ecosistema, que emplean licencias no comerciales.

El problema que aborda es doble. Por un lado, los modelos PII más descargados de Hugging Face están limitados a 512 tokens y, por tanto, pierden detección cuando el dato sensible aparece en documentos largos. Por otro, muchos de ellos presentan tasas de falsos positivos muy elevadas sobre logs benignos de ingeniería. PrismRedact-Large declara un F1 medio de 0.9540 en cuatro benchmarks de redacción, un 0.9994 de F1 en detección de secretos de desarrollo con 0.00% de falsos positivos sobre documentos sin PII, y un 95.5% de recall a profundidad del 95% en documentos de 6.500 tokens.

Es relevante ahora porque el uso de modelos open-weight con contexto largo y licencia permisiva permite integrar redacción en pipelines de producción sin las restricciones de las licencias CC-BY-NC. El modelo unifica 12 clases de entidad en una sola taxonomía, exporta a ONNX con verificación de equivalencia numérica y admite despliegue en CPU, lo que lo hace apto para filtros previos a registros, bases de datos o envíos a terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large), atención con soporte de contexto largo |
| Parametros totales | 395.856.921 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | ONNX FP32 verificado (1.58 GB); INT8 dinámico deliberadamente omitido por degradación de GeGLU; cuantizaciones GGUF/INT8 no documentadas |
| Idiomas soportados | Inglés y multilingüe (evaluado en neerlandés, inglés, francés, alemán, italiano, español y sueco) |
| Licencia | Apache 2.0 (con atribución CC BY 4.0 al dataset upstream `nvidia/Nemotron-PII`) |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-large, un encoder transformer con atención optimizada para contexto largo y capas GeGLU, y se ajusta como clasificador de tokens para etiquetado BIO de entidades sensibles. La ventana nativa de 8.192 tokens es el rasgo diferencial frente a los baselines de 512 tokens: permite procesar contratos, correos, payloads JSON y logs completos sin truncamiento. El repo ocupa 2.4 GB e incluye exportaciones ONNX FP32 con una diferencia máxima de logits de 0.000113 frente a PyTorch y una coincidencia exacta de tokens de 1.0000.

El entrenamiento se compone exclusivamente de datos abiertos y sintéticos: `nvidia/Nemotron-PII` (CC BY 4.0), `gretelai/synthetic_pii_finance_multilingual` (Apache 2.0) y corpus programáticos propios de Flintglass (`DevSecrets`, `LongDoc-8K` y, para v2, `PrismRedact-Hard-Corpus`). El autor declara explícitamente cero datos de `ai4privacy` de uso no comercial. La model card advierte que el conjunto de test `PrismRedact-Hard` comparte el mismo generador sintético que el split de entrenamiento (plantillas y dominios disjuntos, pero no un benchmark OOD humano independiente), lo que es un caveat metodológico relevante al interpretar las cifras.

## Capacidades

- Detección y redacción de PII y PHI en 12 clases unificadas: `PERSON`, `EMAIL`, `PHONE`, `ADDRESS`, `DATE_DOB`, `GOV_ID`, `FINANCIAL`, `CREDENTIAL`, `IP_NETWORK`, `MEDICAL_ID`, `ORG`, `VEHICLE_ID`.
- Detección de secretos de desarrollador: claves de API, tokens y credenciales embebidas en logs, CI y payloads.
- Procesamiento de documentos largos de hasta 8.192 tokens sin truncamiento, con recall estable (~95%) en todas las profundidades del documento.
- Capacidad multilingüe en siete idiomas evaluados (neerlandés, inglés, francés, alemán, italiano, español, sueco), con F1 variable según idioma.
- Salida a nivel de span (etiquetado BIO) apta para sustitución o enmascarado de caracteres exactos.
- Inferencia en CPU mediante exportación ONNX, además de PyTorch.
- No soporta tool calling, agentes, generación de texto ni razonamiento multi-paso: es un modelo discriminativo de etiquetado.

## Casos de uso

- Redacción previa a logging: insertar el modelo como filtro en el pipeline de logs para enmascarar correos, teléfonos, identificadores y credenciales antes de escribir en sistemas de observabilidad; el contexto de 8.192 tokens permite procesar entradas de log largas completas.
- Cumplimiento RGPD en atención al cliente: redactar PII de transcripciones y correos de soporte antes de almacenarlos o enviarlos a terceros, con detección de `PERSON`, `EMAIL`, `PHONE`, `ADDRESS` y `GOV_ID`.
- Saneado de repositorios y CI/CD: escanear diffs, ficheros de configuración y salidas de build en busca de `CREDENTIAL` e `IP_NETWORK`; el 0.00% de FPR sobre logs benignos reduce el ruido de alertas en pipelines.
- Preparación de datasets para entrenamiento: anonimizar corpus multilingües antes de publicarlos o usarlos en fine-tuning, aprovechando el soporte de siete idiomas.
- Envío seguro de documentos a LLMs de terceros: capa de preprocesado que redacta contratos y expedientes antes de pasarlos a una API externa, evitando fugas de datos sensibles.
- Gestión documental sanitaria: detección de `MEDICAL_ID` y PHI en informes clínicos largos para cumplir requisitos de protección de datos sanitarios.
- Enmascarado en bases de datos y volcados: procesar registros y dumps de texto de gran longitud en lote, con despliegue ONNX en CPU para abaratar costes.

## Benchmarks y rendimiento

Evaluación sobre 7.600 documentos held-out. Redact Char F1 mide redacción binaria sobre caracteres no blancos del documento completo; Strict Span F1 exige coincidencia exacta de inicio, fin y clase.

| Modelo | Licencia | Contexto | Avg 4-Bench Redact F1 | Nemotron-PII | Gretel 7-Lang | DevSecrets (FPR) | LongDoc-8K (recall 95%) | Strict 12-Class Span F1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `iiiorg/piiranha-v1` | CC-BY-NC-ND | 512 | 0.4350 | 0.6385 | 0.4811 | 0.4211 (47.4%) | 0.1991 (3.8%) | — |
| `Isotonic/distilbert_ai4privacy_v2` | CC-BY-NC | 512 | 0.4899 | 0.7415 | 0.3517 | 0.6761 (100.0%) | 0.1904 (5.2%) | — |
| `lakshyakh93/deberta_finetuned_pii` | MIT | 512 | 0.5047 | 0.7098 | 0.2525 | 0.7969 (100.0%) | 0.2596 (8.1%) | — |
| **`PrismRedact-Large`** | **Apache 2.0** | **8.192** | **0.9540** | **0.9893** | **0.8650** | **0.9994 (0.0%)** | **0.9625 (95.5%)** | **0.8679** |
| `PrismRedact-Multilingual` (307M) | Apache 2.0 | 8.192 | 0.9584 | 0.9907 | 0.8773 | 0.9994 (0.0%) | 0.9661 (95.6%) | 0.8805 |
| `PrismRedact-Small` (140M) | Apache 2.0 | 8.192 | 0.9598 | 0.9914 | 0.8814 | 0.9994 (0.0%) | 0.9672 (96.0%) | 0.8898 |

Recall needle-in-a-haystack según profundidad del dato en documentos de 600 a 6.500 tokens:

| Modelo | 0% | 25% | 50% | 75% | 95% |
|---|---:|---:|---:|---:|---:|
| `iiiorg/piiranha-v1` | 30.9% | 9.7% | 7.2% | 5.5% | 3.8% |
| `lakshyakh93/deberta_finetuned_pii` | 67.1% | 24.0% | 14.8% | 12.2% | 8.1% |
| **`PrismRedact-Large`** | **96.2%** | **95.6%** | **96.2%** | **94.8%** | **95.5%** |

F1 por entidad (Strict Span) en Nemotron-PII: `EMAIL` 0.9975, `IP_NETWORK` 0.9884, `MEDICAL_ID` 0.9884, `PERSON` 0.9875, `PHONE` 0.9873, `FINANCIAL` 0.9831, `VEHICLE_ID` 0.982, `ADDRESS` 0.9617, `DATE_DOB` 0.9552, `ORG` 0.9458, `CREDENTIAL` 0.9321, `GOV_ID` 0.9277. En DevSecrets, `PHONE` cae a 0.4876, mientras que el resto de clases se mantiene por encima de 0.99. Por idioma (Gretel / LongDoc-8K): inglés 0.7667 / 0.9117, español 0.6092 / 0.8308, sueco 0.6453 / 0.7862, alemán 0.6421 / 0.765, francés 0.682 / 0.7646, neerlandés 0.5866 / 0.7098, italiano 0.5762 / 0.7538.

## Requisitos de hardware

- Inferencia PyTorch en FP32: pesos de aproximadamente 1.58 GB; VRAM estimada de 2-3 GB con overhead de activaciones para lotes pequeños.
- Inferencia ONNX FP32: 1.58 GB de fichero; ejecutable en CPU sin GPU, con latencia dependiente del número de tokens de entrada.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más (RTX 3060, RTX 4060, RTX 4090) es suficiente; A100/H100 solo necesarias para alto throughput en lote.
- Cabe holgadamente en GPU consumer; también en CPU para despliegues de bajo volumen.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime, y servidores compatibles con el pipeline `token-classification` (por ejemplo, TGI o endpoints compatibles de Hugging Face). No se documenta soporte específico de vLLM ni llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Avg Redact F1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `PrismRedact-Large` | 395M | 8.192 | 0.9540 | Apache 2.0 | Hugging Face, ONNX |
| `PrismRedact-Small` | 140M | 8.192 | 0.9598 | Apache 2.0 | Hugging Face |
| `iiiorg/piiranha-v1` | no disponible | 512 | 0.4350 | CC-BY-NC-ND | Hugging Face |
| `lakshyakh93/deberta_finetuned_pii` | no disponible | 512 | 0.5047 | MIT | Hugging Face |

Frente a los baselines de 512 tokens, la diferencia principal es la ventana de contexto y la licencia permisiva. Curiosamente, las variantes Small y Multilingual de la propia familia superan ligeramente a Large en el F1 agregado, por lo que Large no es la opción más rentable en precisión pura; su ventaja relativa debe evaluarse en el equilibrio entre tamaño y resto de métricas.

## Limitaciones y advertencias

- El benchmark `PrismRedact-Hard` comparte generador sintético con el entrenamiento, por lo que las cifras no equivalen a una evaluación OOD humana independiente.
- Rendimiento multilingüe desigual: el F1 por idioma en Gretel oscila entre 0.5762 (italiano) y 0.7667 (inglés); el español obtiene 0.6092 en Gretel, muy por debajo del inglés.
- La clase `PHONE` en DevSecrets cae a 0.4876 de F1, lo que indica confusión en ese dominio concreto.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos negativos y positivos en la detección; el 0.00% de FPR se mide sobre un conjunto sintético concreto de logs benignos y puede no generalizar.
- La licencia Apache 2.0 del modelo convive con la atribución CC BY 4.0 exigida por el dataset upstream `nvidia/Nemotron-PII`; es necesario conservar el crédito a NVIDIA en redistribuciones.
- No es un modelo generativo: no puede sustituir texto ni razonar; solo etiqueta spans.
- Solo se ha verificado exportación ONNX FP32; la cuantización INT8 dinámica se descarta por degradación de GeGLU, y no se documentan GGUF ni otras cuantizaciones.
- Con 34 descargas y 0 likes, el modelo tiene adopción muy baja y poca validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRedact-Large
- Demo en CPU (Space): https://huggingface.co/spaces/flintglass/PrismRedact-Demo
- Variante Multilingual: https://huggingface.co/flintglass/PrismRedact-Multilingual
- Variante Small: https://huggingface.co/flintglass/PrismRedact-Small
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset Gretel PII finance multilingüe: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Corpus PrismRedact: https://huggingface.co/datasets/flintglass/PrismRedact-Corpus
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
