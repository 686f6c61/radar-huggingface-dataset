# Astera-Labs/astera-pii-redactor-eu-nano

## Resumen

Astera-pii-redactor-eu-nano es un modelo de clasificación de tokens (token-classification) especializado en la detección y redacción de información personal identificable (PII) y secretos en textos multilingües. Lo desarrolla Astera-Labs y está diseñado para integrarse en pipelines empresariales de cumplimiento normativo (RGPD, HIPAA, PCI-DSS) con requisitos estrictos de latencia y despliegue en CPU.

El modelo se basa en una arquitectura ModernBERT reducida de 4 capas (mmBERT-small) con 10.843.099 parámetros totales, un vocabulario de 8.192 tokens con fallback de bytes UTF-8 y una "red de seguridad" de checksums híbrida. Se distribuye principalmente como un único archivo ONNX cuantizado a QUInt8 de 10,52 MB, lo que permite inferencia sin PyTorch y con una latencia de 3,53 ms por petición en CPU x86 estándar.

Su relevancia radica en la combinación de un tamaño extremadamente reducido (106 veces menor que alternativas como piiranha-v1), licencia Apache-2.0 totalmente permisiva para uso comercial y un conjunto de artefactos de cumplimiento empresarial (AI_BOM, informes de evaluación, auditoría de seguridad y mapeo regulatorio). Está pensado para despliegues en el borde (edge), logs y aplicaciones donde no es viable ejecutar modelos de cientos de megabytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT reducido (mmBERT-small), 4 capas, encoder tipo transformer |
| Parametros totales | 10.843.099 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card menciona latencia a L=64, pero no se declara la ventana máxima) |
| Tipos de cuantizacion | QUInt8 (ONNX), 8-bit; pesos safetensors en precisión original |
| Idiomas soportados | en, de, fr, es, it, nl y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (QUInt8, 10,52 MB) y safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura ModernBERT de 4 capas (denominada mmBERT-small en la model card), con 10,8 millones de parámetros y un vocabulario de 8.192 tokens que incorpora fallback de bytes UTF-8 para evitar tokens desconocidos (`<unk>`) en textos con caracteres no latinos o símbolos. Incluye además una "red de seguridad" de checksums híbrida orientada a la detección de identificadores estructurados (IBAN, tarjetas, etc.).

Los datos de entrenamiento declarados incluyen el dataset ai4privacy/pii-masking-300k y google-research-datasets/mbpp (este último empleado para medir la tasa de falsos positivos en código Python). La model card no detalla el número exacto de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO; al tratarse de un modelo de clasificación de tokens, el ajuste se realiza mediante supervisión sobre etiquetas de entidades. La innovación destacable es la exportación directa a QUInt8 ONNX y la inclusión de scripts de fine-tuning para personalizar entidades por país o empresa en menos de cinco minutos.

## Capacidades

- Detección y clasificación de entidades PII en 29 categorías canónicas (nombres, direcciones, correos, teléfonos, IBAN, tarjetas, identificadores fiscales, etc.).
- Redacción y pseudonimización de texto: sustitución de entidades por marcadores tipo `<PERSON_1>`, `<EMAIL_1>`, con mapa de restauración.
- Detección de secretos y credenciales en textos y logs (etiquetas de compliance: GDPR, HIPAA, PCI-DSS).
- Soporte multilingüe en seis idiomas europeos (inglés, alemán, francés, español, italiano y neerlandés).
- Políticas de redacción configurables: exclusión de entidades, modo regulatorio y patrones personalizados (por ejemplo, identificadores internos mediante regex).
- Inferencia en CPU sin dependencia de PyTorch (solo ONNX Runtime), apta para entornos edge.
- Capacidad de fine-tuning y reexportación a QUInt8 ONNX para entidades personalizadas.
- No es un modelo generativo: no produce texto libre, razonamiento ni código; su tarea es exclusivamente de etiquetado de tokens.

## Casos de uso

- Redacción de logs de aplicación en producción: el modelo procesa cada línea o bloque de log en 3,53 ms en CPU, lo que permite insertarlo en el pipeline de logging para enmascarar correos, IBAN o identificadores antes de que se almacenen en sistemas de observabilidad.
- Cumplimiento del RGPD en atención al cliente: se puede aplicar a transcripciones de conversaciones multi-turno para pseudonimizar nombres, direcciones y teléfonos antes de enviarlas a sistemas de analítica o a modelos generativos de terceros.
- Saneamiento previo de prompts hacia LLM: actúa como filtro de entrada que elimina PII y secretos del texto del usuario antes de reenviarlo a una API externa, reduciendo el riesgo de fuga de datos.
- Procesamiento de documentos financieros: detección de IBAN, números de tarjeta y códigos de identificación fiscal en extractos o facturas, con la red de checksums híbrida como refuerzo para identificadores estructurados.
- Despliegue en el borde (edge) y dispositivos con recursos limitados: al ocupar 10,52 MB en ONNX QUInt8 y no requerir GPU, cabe en contenedores ligeros, funciones serverless o incluso entornos embebidos.
- Anonimización de datasets para investigación: permite limpiar corpus multilingües antes de compartirlos o publicarlos, manteniendo la trazabilidad mediante el mapa de restauración de la pseudonimización.
- Integración en pipelines de CI/CD para escaneo de secretos: la tasa de falsos positivos del 0,00 % en código Python (MBPP, 250 funciones) lo hace adecuado para revisar repositorios sin generar ruido excesivo.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | astera-pii-redactor-eu-nano (10,5 MB) | iiiorg/piiranha-v1 (1.120 MB, NC-ND) |
|---|---|---|
| Zero-shot ai4privacy-300k PII F2 | 65,8 % | 64,7 % |
| Zero-shot ai4privacy-300k PII Recall | 63,4 % | No disponible |
| Zero-shot ai4privacy-300k Typed Span F1 | 61,4 % | No disponible |
| FPR en código Python real (MBPP, 250 funciones) | 0,00 % (0/250) | 3,20 % (8/250) |
| Sondas empresariales multilingües y de secretos | 35/37 (0 FP en decoys) | 25/37 (1 FP en decoys) |
| Recall PII multilingüe held-out (6 idiomas) | 95,7 % (94,0 % crítico) | No disponible |
| Recall ciego en nivel crítico UE (6 idiomas) | 95,6 % | No disponible |
| FPR en documentos empresariales con negativos difíciles | 0,17 % | No disponible |

Además, la model card declara una latencia de 3,53 ms en CPU x86 estándar (batch size 1, longitud 64) y una reducción de tamaño de 106 veces frente a piiranha-v1.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el archivo ONNX QUInt8 de 10,52 MB puede ejecutarse íntegramente en CPU con un consumo de memoria del orden de decenas de MB.
- GPU recomendadas: no necesarias. En caso de usarse, cualquier GPU moderna (RTX 4090, A100, H100) puede acelerar la inferencia mediante ONNX Runtime con proveedores CUDA, aunque el beneficio frente a CPU es marginal para este tamaño.
- Cabe en cualquier GPU de consumo e incluso en CPU de un solo núcleo; también es apto para dispositivos edge.
- Opciones de despliegue: ONNX Runtime (principal), SDK propio `astera_pii` instalable desde GitHub, y exportación a otros runtimes compatibles con ONNX. La model card no menciona soporte oficial para vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de clasificación de tokens de este tamaño).
- Latencia y throughput: 3,53 ms por petición (BS=1, L=64) en CPU x86 estándar según el autor; aproximadamente 50 veces más rápido que piiranha-v1 (~180 ms).

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| astera-pii-redactor-eu-nano | 10,8 M | 10,5 MB (ONNX QUInt8) | No disponible | Apache-2.0 | PII y secretos, 29 entidades, 6 idiomas |
| iiiorg/piiranha-v1 | No disponible | 1.120 MB | No disponible | NC-ND (no comercial) | PII multilingüe |
| Modelos NER genéricos tipo spaCy o XLM-R fine-tuned | Variable (desde decenas de M hasta cientos de M) | Variable | Variable | Variable (MIT, Apache-2.0 o propietaria) | NER general, no específico de PII/secretos |

La comparativa directa con piiranha-v1 es la única que aporta el autor: el modelo nano es 106 veces más pequeño, unas 50 veces más rápido en CPU, obtiene un F2 ligeramente superior en zero-shot (65,8 % frente a 64,7 %) y reduce los falsos positivos en código Python a cero. Para alternativas NER genéricas no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- El recall zero-shot en ai4privacy-300k es del 63,4 %, lo que implica que aproximadamente un tercio de las entidades PII no se detectan en ese escenario; para producción con requisitos estrictos de cumplimiento conviene validar con datos propios y considerar fine-tuning.
- No es un modelo generativo: no puede resumir, razonar ni generar texto; su uso está limitado al etiquetado de tokens.
- La longitud máxima de contexto no está declarada en la información disponible; la latencia publicada corresponde a secuencias de 64 tokens, por lo que el rendimiento en documentos largos no está documentado.
- Cobertura lingüística limitada a seis idiomas europeos; no se declara soporte para otras lenguas.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí existe riesgo de falsos negativos y falsos positivos en la detección de entidades, especialmente en dominios no representados en el entrenamiento.
- Aunque la licencia es Apache-2.0 y permisiva para uso comercial, el autor no detalla la procedencia completa de los datos de entrenamiento ni posibles sesgos en los datasets utilizados (ai4privacy-300k, MBPP).
- El despliegue recomendado depende de ONNX Runtime y del SDK propio del autor; la integración con otros ecosistemas (vLLM, TGI) no está soportada de forma nativa.
- La fecha de creación del repositorio (2026-12-08) y el bajo número de descargas (61) y likes (0) sugieren un modelo muy reciente y con poca validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Astera-Labs/astera-pii-redactor-eu-nano
- Repositorio GitHub: https://github.com/Astera-Labs/astera-pii-redactor-eu
- Release v1.0.0: https://github.com/Astera-Labs/astera-pii-redactor-eu/releases/tag/v1.0.0
- Notebook de inicio rápido en CPU: https://colab.research.google.com/github/Astera-Labs/astera-pii-redactor-eu/blob/main/notebooks/quickstart_cpu.ipynb
- Notebook de localización y reentrenamiento: https://colab.research.google.com/github/Astera-Labs/astera-pii-redactor-eu/blob/main/notebooks/localize_and_finetune.ipynb
- Script de fine-tuning: https://github.com/Astera-Labs/astera-pii-redactor-eu/blob/main/scripts/finetune_custom_pii.py
- Organización en Hugging Face: https://huggingface.co/Astera-Labs
- Perfil de GitHub: https://github.com/Astera-Labs
- Modelo complementario astera-mcp-guard: https://huggingface.co/Astera-Labs/astera-mcp-guard-nano
