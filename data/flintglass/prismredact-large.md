# flintglass/PrismRedact-Large

## Resumen

PrismRedact-Large es un modelo de clasificación de tokens (token-classification) especializado en la detección y redacción de información personal identificable (PII), información sanitaria protegida (PHI) y credenciales de desarrollador filtradas. Lo desarrolla flintglass y se construye mediante fine-tuning sobre answerdotai/ModernBERT-large, un transformer encoder de 395 millones de parámetros con una ventana de contexto nativa de 8.192 tokens. Su pipeline es token-classification y su licencia es Apache 2.0, lo que lo hace apto para uso comercial sin restricciones adicionales.

El problema que aborda es concreto: la mayoría de los modelos populares de PII en Hugging Face (piiranha-v1, fine-tunes de ai4privacy) emplean licencias no comerciales (CC-BY-NC / CC-BY-NC-ND), truncan la entrada a 512 tokens y presentan tasas de falsos positivos muy elevadas sobre logs benignos. PrismRedact-Large se entrena exclusivamente con datos de licencia permisiva (Nemotron-PII, Gretel synthetic PII y corpus propios DevSecrets y LongDoc-8K) y mantiene la ventana de 8.192 tokens del modelo base.

Su relevancia actual reside en que unifica doce clases de entidad de producción (PERSON, EMAIL, PHONE, ADDRESS, DATE_DOB, GOV_ID, FINANCIAL, CREDENTIAL, IP_NETWORK, MEDICAL_ID, ORG, VEHICLE_ID) en un único modelo con contexto largo, algo que los baselines de 512 tokens no pueden ofrecer: en documentos de 6.500 tokens, los modelos truncados caen a un recall de entre el 3,8 % y el 8,1 % en profundidad del 95 %, mientras que este modelo mantiene en torno al 95,5 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (transformer encoder, fine-tuning para token-classification) |
| Parametros totales | 395.856.921 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | ONNX FP32 (1,58 GB); no se recomienda INT8 dinamico por degradacion de paridad en GeGLU; alternativa BF16 en PyTorch |
| Idiomas soportados | Ingles y multilingue (evaluado en neerlandes, ingles, frances, aleman, italiano, espanol y sueco) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-large, un encoder transformer con atención de contexto largo y activaciones GeGLU, adaptado mediante fine-tuning supervisado a una tarea de etiquetado token a token con doce clases de entidad. El pipeline declarado es token-classification y la salida se agrega con estrategias como `simple` para obtener spans de entidad con puntuación de confianza.

El entrenamiento se realizó exclusivamente sobre datos de licencia permisiva: nvidia/Nemotron-PII (CC-BY-4.0), gretelai/synthetic_pii_finance_multilingual (Apache-2.0) y los corpus programáticos propios DevSecrets y LongDoc-8K, publicados como flintglass/PrismRedact-Corpus. La model card subraya que no se empleó ningún dato de ai4privacy de licencia no comercial. La evaluación se realizó sobre 7.600 documentos reservados, con métricas de Redact Char F1 sobre el documento completo sin truncar, FPR sobre 500 logs benignos sin PII y Strict Span F1 con coincidencia exacta de caracteres y de clase. Se publican exportaciones ONNX verificadas con una paridad de tokens de 1.0000 exacta frente a PyTorch (diferencia máxima de logits de 0,000113).

## Capacidades

- Detección y redacción de PII y PHI en doce clases de entidad unificadas: PERSON, EMAIL, PHONE, ADDRESS, DATE_DOB, GOV_ID, FINANCIAL, CREDENTIAL, IP_NETWORK, MEDICAL_ID, ORG y VEHICLE_ID.
- Detección de secretos de desarrollador filtrados (claves de API, credenciales, tokens) mediante la clase CREDENTIAL, con F1 de 0,9991 en DevSecrets.
- Procesamiento de documentos largos de hasta 8.192 tokens sin truncar, con recall estable en profundidad del 95 % en documentos de 6.500 tokens.
- Capacidad multilingüe evaluada en siete idiomas (neerlandés, inglés, francés, alemán, italiano, español y sueco).
- Baja tasa de falsos positivos sobre logs benignos de ingeniería, CI y UUID (0,00 % de FPR en el conjunto de evaluación).
- Salida compatible con el pipeline `token-classification` de transformers y con exportación ONNX para inferencia en CPU.
- No dispone de tool calling, razonamiento multi-paso ni generación de texto: es un modelo discriminativo de etiquetado, no generativo.

## Casos de uso

- Redacción de PII en pipelines de atención al cliente: el modelo procesa conversaciones multi-turno y correos completos de hasta 8.192 tokens, detectando nombres, correos y teléfonos antes de almacenar o enviar el texto a un tercero, sin la pérdida de recall que sufren los modelos de 512 tokens en la parte final del documento.
- Cumplimiento de RGPD en ingesta de datos: se integra como paso previo al almacenamiento para anonimizar contratos, formularios y expedientes, con clases específicas para GOV_ID y FINANCIAL que permiten aplicar políticas de retención diferenciadas.
- Sanitización de logs de CI/CD y repositorios: la clase CREDENTIAL detecta claves y tokens filtrados en logs de pipelines con un FPR del 0,00 % sobre logs benignos, lo que evita alertas falsas que erosionan la confianza en el sistema de seguridad.
- Protección de PHI en el sector sanitario: la clase MEDICAL_ID (F1 de 0,9884) permite anonimizar identificadores clínicos en historiales e informes antes de compartirlos con proveedores o para investigación.
- Preparación de datasets para entrenamiento: se usa como filtro de anonimización sobre corpus multilingües antes de publicarlos o de alimentar modelos generativos, reduciendo el riesgo de memorización de datos personales.
- Detección de secretos en payloads JSON y MCP: el contexto largo permite analizar payloads completos de agentes y APIs sin truncar, detectando credenciales embebidas en estructuras anidadas.
- Despliegue en CPU para entornos con requisitos de privacidad: la exportación ONNX FP32 (1,58 GB) permite ejecutar la redacción en el propio perímetro, sin enviar datos sensibles a servicios externos.

## Benchmarks y rendimiento

Evaluación apples-to-apples sobre 7.600 documentos reservados. Redact Char F1 mide la redacción binaria de PII sobre todos los caracteres no blancos del documento completo sin truncar; Zero-PII FPR mide la fracción de 500 logs benignos marcados erróneamente; Strict Span F1 exige coincidencia exacta de caracteres y de clase.

| Modelo | Licencia | Contexto | Avg 4-Bench Redact F1 | Nemotron-PII | Gretel 7-Lang | DevSecrets (FPR) | LongDoc-8K (recall a 95 %) | Strict 12-Class Span F1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| iiiorg/piiranha-v1 | CC-BY-NC-ND | 512 | 0,4350 | 0,6385 | 0,4811 | 0,4211 (47,4 %) | 0,1991 (3,8 %) | no disponible |
| Isotonic/distilbert_ai4privacy_v2 | CC-BY-NC | 512 | 0,4899 | 0,7415 | 0,3517 | 0,6761 (100,0 %) | 0,1904 (5,2 %) | no disponible |
| lakshyakh93/deberta_finetuned_pii | MIT | 512 | 0,5047 | 0,7098 | 0,2525 | 0,7969 (100,0 %) | 0,2596 (8,1 %) | no disponible |
| flintglass/PrismRedact-Large (395M) | Apache 2.0 | 8.192 | 0,9540 | 0,9893 | 0,8650 | 0,9994 (0,0 %) | 0,9625 (95,5 %) | 0,8679 |
| flintglass/PrismRedact-Multilingual (307M) | Apache 2.0 | 8.192 | 0,9584 | 0,9907 | 0,8773 | 0,9994 (0,0 %) | 0,9661 (95,6 %) | 0,8805 |
| flintglass/PrismRedact-Small (140M) | Apache 2.0 | 8.192 | 0,9598 | 0,9914 | 0,8814 | 0,9994 (0,0 %) | 0,9672 (96,0 %) | 0,8898 |

Recall needle-in-a-haystack sobre LongDoc-8K-PII (documentos de 600 a 6.500 tokens):

| Modelo | Profundidad 0 % | 25 % | 50 % | 75 % | 95 % |
|---|---:|---:|---:|---:|---:|
| iiiorg/piiranha-v1 (512 tok) | 30,9 % | 9,7 % | 7,2 % | 5,5 % | 3,8 % |
| lakshyakh93/deberta_finetuned_pii (512 tok) | 67,1 % | 24,0 % | 14,8 % | 12,2 % | 8,1 % |
| flintglass/PrismRedact-Large (8.192 tok) | 96,2 % | 95,6 % | 96,2 % | 94,8 % | 95,5 % |

Strict Span F1 por entidad (PrismRedact-Large):

| Clase | Nemotron-PII | DevSecrets |
|---|---:|---:|
| ADDRESS | 0,9617 | no disponible |
| CREDENTIAL | 0,9321 | 0,9991 |
| DATE_DOB | 0,9552 | no disponible |
| EMAIL | 0,9975 | 1,0 |
| FINANCIAL | 0,9831 | no disponible |
| GOV_ID | 0,9277 | no disponible |
| IP_NETWORK | 0,9884 | 1,0 |
| MEDICAL_ID | 0,9884 | no disponible |
| ORG | 0,9458 | 1,0 |
| PERSON | 0,9875 | 1,0 |
| PHONE | 0,9873 | 0,4876 |
| VEHICLE_ID | 0,9820 | no disponible |

Strict Span F1 por idioma:

| Idioma | Gretel-PII | LongDoc-8K |
|---|---:|---:|
| Neerlandes | 0,5866 | 0,7098 |
| Ingles | 0,7667 | 0,9117 |
| Frances | 0,6820 | 0,7646 |
| Aleman | 0,6421 | 0,7650 |
| Italiano | 0,5762 | 0,7538 |
| Espanol | 0,6092 | 0,8308 |
| Sueco | 0,6453 | 0,7862 |

## Requisitos de hardware

- VRAM estimada: en torno a 1,6 GB en FP32 para los pesos (1,58 GB de ONNX); en BF16 en PyTorch, aproximadamente la mitad de los pesos más activaciones, por debajo de 2 GB en la práctica para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; A100, H100, RTX 4090 o RTX 3090 quedan sobredimensionadas para el modelo y se aprovechan mejor con lotes grandes o despliegue concurrente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU mediante la exportación ONNX FP32.
- Opciones de despliegue: transformers con pipeline `token-classification`, ONNX Runtime para CPU, y servidores compatibles con el tag endpoints_compatible. No se documenta soporte específico de vLLM, llama.cpp o Ollama, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada. La model card solo indica que la demo oficial funciona en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg 4-Bench Redact F1 | Licencia comercial | Disponibilidad |
|---|---:|---:|---:|---|---|
| flintglass/PrismRedact-Large | 395M | 8.192 | 0,9540 | Si (Apache 2.0) | Hugging Face, ONNX |
| iiiorg/piiranha-v1 | no disponible | 512 | 0,4350 | No (CC-BY-NC-ND) | Hugging Face |
| Isotonic/distilbert_ai4privacy_v2 | no disponible | 512 | 0,4899 | No (CC-BY-NC) | Hugging Face |
| lakshyakh93/deberta_finetuned_pii | no disponible | 512 | 0,5047 | Si (MIT) | Hugging Face |

Frente a los baselines de 512 tokens, la diferencia principal no es solo de F1 agregado, sino de comportamiento en documentos largos y de tasa de falsos positivos: los tres alternativos evaluados marcan erróneamente entre el 47,4 % y el 100 % de los logs benignos, mientras que PrismRedact-Large no genera falsos positivos en ese conjunto. La variante PrismRedact-Small (140M) obtiene métricas ligeramente superiores en esta evaluación con menor coste computacional, por lo que conviene evaluar ambas antes de fijar una elección en producción.

## Limitaciones y advertencias

- El rendimiento multilingüe es notablemente inferior al inglés: el Strict Span F1 en Gretel-PII cae a 0,5762 en italiano, 0,5866 en neerlandés y 0,6092 en español, frente a 0,7667 en inglés. Para producción en español conviene validar con un conjunto propio.
- La clase PHONE en DevSecrets obtiene un Span F1 de solo 0,4876, muy por debajo del resto de clases; no debe asumirse un rendimiento homogéneo entre entidades.
- El modelo es discriminativo y no genera texto: no puede usarse para reescribir o sintetizar contenido anonimizado, solo para etiquetar spans.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí existe riesgo de falsos negativos en formatos de PII no representados en el corpus de entrenamiento (por ejemplo, identificadores regionales poco comunes).
- La cuantización INT8 dinámica no se recomienda para esta arquitectura por la degradación de paridad en GeGLU; las opciones soportadas son ONNX FP32 o BF16 en PyTorch.
- Aunque la licencia Apache 2.0 permite uso comercial, el cumplimiento normativo (RGPD, HIPAA) depende de la validación del sistema completo y no se deriva automáticamente del uso del modelo.
- El modelo tiene un volumen de descargas muy bajo (17 en el momento de la consulta) y ninguna validación independiente publicada, por lo que las métricas proceden únicamente del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRedact-Large
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRedact-Corpus
- Demo en CPU: https://huggingface.co/spaces/flintglass/PrismRedact-Demo
- Variante multilingüe: https://huggingface.co/flintglass/PrismRedact-Multilingual
- Variante Small: https://huggingface.co/flintglass/PrismRedact-Small
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset Gretel synthetic PII: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
