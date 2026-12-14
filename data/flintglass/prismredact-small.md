# flintglass/PrismRedact-Small

## Resumen

Flintglass PrismRedact-Small es un modelo compacto de clasificación de tokens (token-classification) especializado en la detección y redacción de información personal identificable (PII), información sanitaria protegida (PHI) y secretos de desarrollador (credenciales, claves API, tokens). Lo desarrolla Flintglass y se construye sobre el modelo base jhu-clsp/mmBERT-small, una arquitectura ModernBERT de 140 millones de parámetros con ventana de contexto nativa de 8.192 tokens.

El modelo resuelve tres problemas concretos que afectan a la mayoría de alternativas open source en el ecosistema: licencias no comerciales (CC-BY-NC / CC-BY-NC-ND), truncamiento a 512 tokens que provoca pérdida drástica de recall en documentos largos, y altas tasas de falsos positivos en logs benignos de ingeniería. PrismRedact-Small se distribuye bajo licencia Apache 2.0, procesa documentos completos de hasta 8K tokens y reporta un 0,00% de falsos positivos en los conjuntos benignos DevSecrets y Nemotron-PII.

Con 140M parámetros, un F1 medio de redacción de 0,9598 en cuatro benchmarks y una recall del 96,0% a profundidad del 95% en documentos de 6.500 tokens, el modelo se posiciona como la variante más ligera y rápida de la familia PrismRedact, pensada para despliegue en CPU y en pipelines de redacción a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder bidireccional con atención eficiente) |
| Parametros totales | 140.651.161 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | ONNX FP32 disponible; cuantizaciones adicionales no disponibles |
| Idiomas soportados | en, es, sv, de, it, fr, nl, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder ModernBERT de 140M parámetros que incorpora atención eficiente y soporte nativo de contexto largo, adaptado aquí a una cabeza de clasificación de tokens con 12 clases de entidad unificadas: PERSON, EMAIL, PHONE, ADDRESS, DATE_DOB, GOV_ID, FINANCIAL, CREDENTIAL, IP_NETWORK, MEDICAL_ID, ORG y VEHICLE_ID.

El entrenamiento combina tres fuentes: nvidia/Nemotron-PII (NVIDIA, CC BY 4.0, con atribución obligatoria), gretelai/synthetic_pii_finance_multilingual (Apache 2.0) y corpus sintéticos programáticos propios de Flintglass (DevSecrets y LongDoc-8K, Apache 2.0). No se utilizó ningún dato de ai4privacy de licencia no comercial. La model card no detalla el número exacto de tokens de entrenamiento ni si hubo fases de RLHF o DPO; al tratarse de una tarea de etiquetado de tokens, el entrenamiento es supervisado sobre spans anotados. La exportación a ONNX FP32 (538 MB) se validó con una concordancia exacta de tokens de 1,0000 y una diferencia máxima de logits de 0,000153 frente a PyTorch.

## Capacidades

- Detección y clasificación de 12 clases de entidad PII, PHI y secretos en texto no estructurado.
- Redacción de credenciales y secretos de desarrollador: claves API, tokens, contraseñas embebidas en logs y payloads.
- Procesamiento de documentos largos de hasta 8.192 tokens sin truncamiento, con recall estable a distintas profundidades.
- Capacidad multilingüe en inglés, español, sueco, alemán, italiano, francés y neerlandés.
- Detección de PII en payloads JSON y estructuras tipo MCP (Model Context Protocol).
- Clasificación a nivel de span con fronteras exactas de carácter y clase de entidad.
- Inferencia en CPU gracias a su tamaño compacto y a la exportación ONNX.
- No soporta generación de texto, tool calling ni razonamiento multi-paso: es un modelo exclusivamente extractivo de etiquetado.

## Casos de uso

- Redacción de PII en pipelines de ingesta de datos: el modelo etiqueta spans de PII en documentos completos de hasta 8K tokens antes de almacenarlos o enviarlos a un LLM, evitando fugas de datos personales en la cadena de procesamiento.
- Sanitización de logs de ingeniería y CI/CD: con un 0,00% de falsos positivos en DevSecrets, puede integrarse en un paso previo al envío de logs a plataformas de observabilidad para enmascarar credenciales filtradas sin romper logs benignos.
- Cumplimiento RGPD en atención al cliente: detección de nombres, correos, teléfonos y direcciones en transcripciones de conversaciones multi-turno antes de su archivado o análisis, aprovechando el contexto largo para no perder entidades al final del documento.
- Redacción de historiales clínicos: la clase MEDICAL_ID (F1 de 0,9938) y el soporte de PHI permiten anonimizar identificadores médicos en informes y registros antes de compartirlos con terceros o usarlos en investigación.
- Procesamiento de contratos y documentos legales: el recall del 96,0% a profundidad del 95% en documentos de 6.500 tokens permite localizar PII enterrada en la parte final de contratos largos, donde los modelos de 512 tokens caen al 3,8%-8,1%.
- Enmascaramiento en pasarelas de API para LLM: como paso previo (guardrail) en un proxy que redacta PII y secretos del prompt del usuario antes de reenviarlo a un modelo generativo, reduciendo el riesgo de exposición de datos a proveedores externos.
- Detección de secretos en repositorios y payloads MCP: clasificación de credenciales e IPs de red en configuraciones y mensajes de herramientas, útil en escaneos de seguridad de código y en agentes que manejan credenciales.

## Benchmarks y rendimiento

Evaluación comparativa sobre 7.600 documentos retenidos. Redact Char F1 mide la redacción binaria sobre todos los caracteres no blancos del documento completo sin truncar; Strict Span F1 exige coincidencia exacta de inicio, fin y clase de entidad.

| Modelo | Licencia | Contexto | Avg 4-Bench Redact F1 | Nemotron-PII | Gretel 7-Lang | DevSecrets (FPR) | LongDoc-8K (recall prof. 95%) | Strict 12-Class Span F1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| iiiorg/piiranha-v1 | CC-BY-NC-ND | 512 | 0,4350 | 0,6385 | 0,4811 | 0,4211 (47,4%) | 0,1991 (3,8%) | — |
| Isotonic/distilbert_ai4privacy_v2 | CC-BY-NC | 512 | 0,4899 | 0,7415 | 0,3517 | 0,6761 (100,0%) | 0,1904 (5,2%) | — |
| lakshyakh93/deberta_finetuned_pii | MIT | 512 | 0,5047 | 0,7098 | 0,2525 | 0,7969 (100,0%) | 0,2596 (8,1%) | — |
| PrismRedact-Large (395M) | Apache 2.0 | 8.192 | 0,9540 | 0,9893 | 0,8650 | 0,9994 (0,0%) | 0,9625 (95,5%) | 0,8679 |
| PrismRedact-Multilingual (307M) | Apache 2.0 | 8.192 | 0,9584 | 0,9907 | 0,8773 | 0,9994 (0,0%) | 0,9661 (95,6%) | 0,8805 |
| **PrismRedact-Small (140M)** | Apache 2.0 | 8.192 | **0,9598** | **0,9914** | **0,8814** | **0,9994 (0,0%)** | **0,9672 (96,0%)** | **0,8898** |

Recall needle-in-a-haystack en LongDoc-8K-PII (600 a 6.500 tokens):

| Modelo | Prof. 0% | Prof. 25% | Prof. 50% | Prof. 75% | Prof. 95% |
|---|---:|---:|---:|---:|---:|
| iiiorg/piiranha-v1 | 30,9% | 9,7% | 7,2% | 5,5% | 3,8% |
| lakshyakh93/deberta_finetuned_pii | 67,1% | 24,0% | 14,8% | 12,2% | 8,1% |
| PrismRedact-Small | 95,6% | 96,1% | 96,9% | 95,3% | 96,0% |

F1 estricto por idioma (PrismRedact-Small): neerlandés 0,664 (Gretel) / 0,7496 (LongDoc-8K); inglés 0,8192 / 0,9271; francés 0,7321 / 0,8262; alemán 0,7149 / 0,7889; italiano 0,6187 / 0,7476; español 0,6752 / 0,8835; sueco 0,7153 / 0,8551.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,6 GB de pesos más memoria de activaciones, holgadamente por debajo de 2 GB en cualquier configuración práctica.
- Cabe en cualquier GPU consumer, incluida una GTX 1060 o superior; también en CPU.
- GPU recomendadas para alto throughput: A100, H100 o L4 para procesamiento por lotes; RTX 4090/3090 para despliegues de baja latencia.
- Despliegue con transformers (PyTorch), ONNX Runtime (exportación FP32 verificada de 538 MB) y, presumiblemente, con servidores de inferencia compatibles con token-classification; vLLM y llama.cpp no aplican a este tipo de modelo.
- Latencia y throughput concretos no disponibles en la información proporcionada; el tamaño de 140M y el contexto de 8K sugieren inferencia en CPU viable para volúmenes moderados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Avg Redact F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismRedact-Small | 140M | 8.192 | 0,9598 | Apache 2.0 | Hugging Face |
| PrismRedact-Multilingual | 307M | 8.192 | 0,9584 | Apache 2.0 | Hugging Face |
| iiiorg/piiranha-v1 | No disponible | 512 | 0,4350 | CC-BY-NC-ND | Hugging Face |
| lakshyakh93/deberta_finetuned_pii | No disponible | 512 | 0,5047 | MIT | Hugging Face |

Frente a las alternativas de 512 tokens, PrismRedact-Small ofrece contexto 16 veces mayor, licencia permisiva para uso comercial y una diferencia de F1 medio superior a 45 puntos. Dentro de la propia familia, la variante Small iguala o supera a las versiones Large y Multilingual en los cuatro benchmarks agregados, con menos de la mitad de parámetros que la Large.

## Limitaciones y advertencias

- El conjunto de evaluación PrismRedact-Hard comparte el mismo pipeline generador sintético que el split de entrenamiento (plantillas y dominios disjuntos, pero no es un benchmark OOD independiente escrito por humanos); los resultados pueden no trasladarse íntegramente a datos reales.
- El rendimiento en idiomas distintos del inglés es notablemente inferior: F1 estricto de 0,6187 en italiano y 0,664 en neerlandés en Gretel-PII, frente a 0,8192 en inglés.
- La clase PHONE muestra un F1 de 0,4876 en DevSecrets, muy por debajo del resto de entidades; conviene validar este caso en producción.
- Riesgo de alucinación de spans: como clasificador de tokens puede marcar falsos positivos en texto ambiguo; la model card reporta 0,00% de FPR solo en los conjuntos benignos evaluados, no en todos los dominios.
- Atribución obligatoria: el entrenamiento incluye nvidia/Nemotron-PII bajo CC BY 4.0, por lo que debe acreditarse a NVIDIA Nemotron-PII en derivados, aunque la licencia del modelo sea Apache 2.0.
- El modelo es exclusivamente extractivo: no genera texto, no razona ni soporta tool calling; debe combinarse con otro componente para tareas de reescritura o enmascaramiento.
- No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset, lo que limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRedact-Small
- Demo en CPU: https://huggingface.co/spaces/flintglass/PrismRedact-Demo
- Modelo hermano Large: https://huggingface.co/flintglass/PrismRedact-Large
- Modelo hermano Multilingual: https://huggingface.co/flintglass/PrismRedact-Multilingual
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset Gretel PII finanzas multilingüe: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Corpus PrismRedact: https://huggingface.co/datasets/flintglass/PrismRedact-Corpus
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
