# flintglass/PrismRedact-Multilingual

## Resumen

PrismRedact-Multilingual es un modelo de clasificación de tokens especializado en la detección y redacción de información personal identificable (PII), información sanitaria protegida (PHI) y credenciales de desarrollador filtradas. Lo desarrolla flintglass y se construye mediante ajuste fino supervisado sobre jhu-clsp/mmBERT-base, un transformer encoder de tipo ModernBERT. Con 307 millones de parámetros y una ventana de contexto nativa de 8.192 tokens, resuelve el problema de los modelos de PII convencionales, que suelen truncar el texto a 512 tokens y no detectan entidades situadas en posiciones profundas de documentos largos.

El modelo cubre 12 clases de entidad unificadas (PERSON, EMAIL, PHONE, ADDRESS, DATE_DOB, GOV_ID, FINANCIAL, CREDENTIAL, IP_NETWORK, MEDICAL_ID, ORG, VEHICLE_ID) y declara soporte para más de 1.800 idiomas, con evaluación específica en inglés, español, sueco, alemán, italiano, francés y neerlandés. Su relevancia actual radica en que la mayoría de alternativas populares en Hugging Face emplean licencias no comerciales (CC-BY-NC o CC-BY-NC-ND) y presentan tasas de falsos positivos elevadas sobre logs benignos.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones de atribución para el modelo en sí, aunque el aviso del autor señala que parte de los datos de entrenamiento provienen de nvidia/Nemotron-PII, bajo CC BY 4.0, lo que exige atribución a NVIDIA. El repositorio ocupa 2,8 GB e incluye pesos en safetensors y exportaciones ONNX verificadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-base) |
| Parámetros totales | 307.549.465 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantización | ONNX FP32 y ONNX Per-Channel QUInt8 (según la model card); no se detallan otros formatos |
| Idiomas soportados | en, es, sv, de, it, fr, nl y multilingüe (más de 1.800 idiomas declarados) |
| Licencia | Apache 2.0 (con atribución CC BY 4.0 a NVIDIA Nemotron-PII por los datos) |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de mmBERT-base, un encoder ModernBERT multilingüe que incorpora atención con rotación posicional y ventanas de atención alternas para extender el contexto de forma eficiente. Sobre esa base se aplica un ajuste fino para token-classification con 12 clases de entidad. La ventana nativa de 8.192 tokens es la innovación principal frente a los detectores de PII al uso, que trabajan a 512 tokens y pierden entidades en documentos largos.

El entrenamiento combina exclusivamente datos abiertos: nvidia/Nemotron-PII (CC BY 4.0), gretelai/synthetic_pii_finance_multilingual (Apache 2.0) y corpus sintéticos propios de flintglass (PrismRedact-Corpus, DevSecrets y LongDoc-8K, Apache 2.0). El autor declara explícitamente cero datos de ai4privacy, cuyas licencias son no comerciales. No se especifica el número exacto de tokens de entrenamiento ni si hubo fases de RLHF o DPO; al tratarse de una tarea de etiquetado, el entrenamiento es supervisado token a token. La model card advierte que el conjunto de test PrismRedact-Hard comparte el mismo generador sintético que el split de entrenamiento, por lo que no constituye un benchmark OOD independiente.

## Capacidades

- Detección y redacción de PII en texto: personas, correos, teléfonos, direcciones, fechas de nacimiento, identificadores gubernamentales, datos financieros, IPs y redes, identificadores médicos, organizaciones y matrículas de vehículos.
- Detección de credenciales y secretos de desarrollador (CREDENTIAL), con F1 de 0,9314 en Nemotron-PII y 1,0 en DevSecrets.
- Procesamiento de documentos largos de hasta 8.192 tokens sin truncado, con recall estable en profundidades del 0 al 95 %.
- Capacidad multilingüe evaluada en siete idiomas y declarada para más de 1.800.
- Clasificación a nivel de token con etiquetas de span exactas, apta para pipelines de anonimización automática.
- Exportaciones ONNX listas para inferencia en CPU, con coincidencia exacta de tokens del 1,0000 frente a PyTorch.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso; su función es exclusivamente de etiquetado.

## Casos de uso

- Anonimización de registros sanitarios: el modelo detecta MEDICAL_ID, PERSON, DATE_DOB y ADDRESS en historiales de hasta 8.192 tokens, lo que permite redactar informes clínicos completos sin truncar y cumplir con requisitos de protección de datos.
- Saneamiento de logs de CI/CD y depuración: gracias a la clase CREDENTIAL y a una tasa de falsos positivos del 0,00 % sobre logs benignos, puede integrarse en un paso previo al envío de logs a plataformas de observabilidad para eliminar tokens, claves de API y contraseñas.
- Cumplimiento de RGPD en atención al cliente: redacción automática de conversaciones multi-turno antes de almacenarlas o enviarlas a sistemas de analítica, cubriendo correos, teléfonos y direcciones en varios idiomas europeos.
- Preprocesado de contratos y documentos legales: con 8.192 tokens de contexto detecta entidades enterradas al 95 % de profundidad en contratos de 6.500 tokens, donde los modelos de 512 tokens caen por debajo del 8 % de recall.
- Protección de datos en pipelines de datos para entrenamiento: filtrado de PII en corpus antes de usarlos para ajustar otros modelos, evitando memorización de datos personales.
- Enmascaramiento en herramientas de desarrollo: integración en extensiones de IDE o pasarelas de API que redactan payloads JSON y MCP antes de reenviarlos a servicios externos.
- Cumplimiento en el sector financiero: detección de FINANCIAL, GOV_ID y cuentas en extractos y formularios multilingües, con F1 de span de 0,9819 en la clase FINANCIAL.

## Benchmarks y rendimiento

Evaluación sobre 7.600 documentos reservados. La métrica Redact Char F1 mide la redacción binaria sobre todos los caracteres no blancos del documento completo; Strict Span F1 exige coincidencia exacta de inicio, fin y clase de entidad.

| Modelo | Licencia | Contexto | Avg 4-Bench Redact F1 | Nemotron-PII | Gretel 7-Lang | DevSecrets (FPR) | LongDoc-8K (recall a 95 %) | Strict 12-Class Span F1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| iiiorg/piiranha-v1 | CC-BY-NC-ND | 512 | 0,4350 | 0,6385 | 0,4811 | 0,4211 (47,4 %) | 0,1991 (3,8 %) | no disponible |
| Isotonic/distilbert_ai4privacy_v2 | CC-BY-NC | 512 | 0,4899 | 0,7415 | 0,3517 | 0,6761 (100 %) | 0,1904 (5,2 %) | no disponible |
| lakshyakh93/deberta_finetuned_pii | MIT | 512 | 0,5047 | 0,7098 | 0,2525 | 0,7969 (100 %) | 0,2596 (8,1 %) | no disponible |
| PrismRedact-Large (395M) | Apache 2.0 | 8.192 | 0,9540 | 0,9893 | 0,8650 | 0,9994 (0,0 %) | 0,9625 (95,5 %) | 0,8679 |
| PrismRedact-Multilingual (307M) | Apache 2.0 | 8.192 | 0,9584 | 0,9907 | 0,8773 | 0,9994 (0,0 %) | 0,9661 (95,6 %) | 0,8805 |
| PrismRedact-Small (140M) | Apache 2.0 | 8.192 | 0,9598 | 0,9914 | 0,8814 | 0,9994 (0,0 %) | 0,9672 (96,0 %) | 0,8898 |

Recall por profundidad en LongDoc-8K-PII (600 a 6.500 tokens):

| Modelo | 0 % | 25 % | 50 % | 75 % | 95 % |
|---|---:|---:|---:|---:|---:|
| iiiorg/piiranha-v1 | 30,9 % | 9,7 % | 7,2 % | 5,5 % | 3,8 % |
| lakshyakh93/deberta_finetuned_pii | 67,1 % | 24,0 % | 14,8 % | 12,2 % | 8,1 % |
| PrismRedact-Multilingual | 95,7 % | 95,9 % | 96,5 % | 95,5 % | 95,6 % |

F1 de span estricto por idioma: neerlandés 0,6529 (Gretel) y 0,6909 (LongDoc); inglés 0,7835 y 0,9179; francés 0,6991 y 0,8169; alemán 0,6749 y 0,7654; italiano 0,5964 y 0,7636; español 0,6626 y 0,8949; sueco 0,7022 y 0,8359.

## Requisitos de hardware

- VRAM estimada: en FP32 el modelo requiere unos 1,2 GB de pesos más memoria de activaciones; la exportación ONNX FP32 pesa 1,2 GB. Con cuantización QUInt8 el consumo se reduce aproximadamente a la mitad.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; A100, H100 o L4 quedan sobredimensionadas para inferencia individual y se justifican solo para alto throughput por lotes.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares, e incluso en CPU mediante ONNX, como demuestra la demo pública.
- Opciones de despliegue: transformers con PyTorch, ONNX Runtime (FP32 o QUInt8), y servidores de inferencia compatibles con endpoints de Hugging Face. No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI, que además no son el entorno natural para un encoder de clasificación.
- Latencia y throughput: no disponibles en la información proporcionada; la model card solo indica que la demo funciona en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Redact F1 medio | FPR en logs benignos |
|---|---:|---:|---|---:|---:|
| PrismRedact-Multilingual | 307M | 8.192 | Apache 2.0 | 0,9584 | 0,0 % |
| iiiorg/piiranha-v1 | no disponible | 512 | CC-BY-NC-ND | 0,4350 | 47,4 % |
| Isotonic/distilbert_ai4privacy_v2 | no disponible | 512 | CC-BY-NC | 0,4899 | 100 % |
| lakshyakh93/deberta_finetuned_pii | no disponible | 512 | MIT | 0,5047 | 100 % |

Frente a las alternativas, PrismRedact-Multilingual ofrece el doble de contexto, licencia permisiva para uso comercial y una tasa de falsos positivos nula en los conjuntos evaluados, a costa de un tamaño mayor que los detectores basados en DistilBERT.

## Limitaciones y advertencias

- El conjunto de evaluación PrismRedact-Hard procede del mismo generador sintético que el de entrenamiento, por lo que las métricas pueden sobreestimar el rendimiento en datos reales no vistos.
- El rendimiento multilingüe es desigual: el F1 de span estricto en Gretel cae a 0,5964 en italiano y 0,6529 en neerlandés, muy por debajo del inglés (0,7835).
- La clase PHONE en DevSecrets obtiene un F1 de span de 0,4876, señal de que los números de teléfono en contextos de secretos se detectan de forma poco fiable.
- Aunque la licencia del modelo es Apache 2.0, los datos de Nemotron-PII están bajo CC BY 4.0 y exigen atribución a NVIDIA en trabajos derivados.
- Es un modelo de clasificación, no generativo: no razona, no responde preguntas ni ejecuta herramientas; cualquier uso conversacional requiere un modelo adicional.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos negativos en dominios alejados de los datos sintéticos de entrenamiento.
- No se han publicado datos de sesgo por idioma, género o etnia; conviene validar sobre muestras propias antes de desplegar en producción.
- La cobertura declarada de más de 1.800 idiomas no está respaldada por evaluaciones públicas más allá de los siete idiomas medidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRedact-Multilingual
- Demo en CPU: https://huggingface.co/spaces/flintglass/PrismRedact-Demo
- Modelo hermano Large: https://huggingface.co/flintglass/PrismRedact-Large
- Modelo hermano Small: https://huggingface.co/flintglass/PrismRedact-Small
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRedact-Corpus
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset Gretel PII financiero multilingüe: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Modelo base mmBERT: https://huggingface.co/jhu-clsp/mmBERT-base
