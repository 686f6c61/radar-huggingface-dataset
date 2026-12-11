# Astera-Labs/astera-pii-redactor-eu-small

## Resumen

Astera-Labs/astera-pii-redactor-eu-small es un modelo de clasificación de tokens (token-classification) especializado en la detección y redacción de información personal identificable (PII) y secretos en textos multilingües. Lo desarrolla Astera-Labs y está diseñado para integrarse en flujos de cumplimiento normativo (RGPD, HIPAA, PCI-DSS) con inferencia en CPU. Su propuesta de valor es un equilibrio agresivo entre velocidad, tamaño y precisión: un único archivo ONNX QUInt8 de 34,37 MB que procesa una secuencia de 64 tokens en aproximadamente 10,4 ms en una CPU x86 estándar, sin requerir PyTorch en tiempo de inferencia.

El modelo se basa en una arquitectura ModernBERT de 12 capas (mmBERT-small) con 35.627.995 parámetros totales, un vocabulario de 32.768 tokens con fallback de bytes UTF-8 (sin tokens desconocidos) y una red de seguridad híbrida basada en checksums. Está pensado para despliegues empresariales donde el coste de inferencia y la latencia importan, y donde la detección debe cubrir seis idiomas europeos (inglés, alemán, francés, español, italiano y neerlandés).

Es relevante ahora porque ofrece una alternativa Apache-2.0 totalmente permisiva frente a modelos de redacción PII de mayor tamaño y con licencias más restrictivas, y porque incluye un paquete de cumplimiento de seis archivos (AI_BOM, informe de evaluación, auditoría de seguridad, guía de despliegue, mapeo regulatorio y sumas SHA256) orientado a auditorías empresariales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (mmBERT-small), 12 capas, encoder transformer con vocabulario de bytes UTF-8 |
| Parametros totales | 35.627.995 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona latencia medida a L=64, pero no declara la ventana máxima) |
| Tipos de cuantizacion | QUInt8 (ONNX de 8 bits); pesos safetensors auténticos en precisión completa |
| Idiomas soportados | en, de, fr, es, it, nl, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (QUInt8, archivo único de 34,37 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer ModernBERT de 12 capas (denominado mmBERT-small en la model card) con 35,6 millones de parámetros. Incorpora un vocabulario de 32.768 tokens con fallback a bytes UTF-8, lo que elimina los tokens desconocidos y permite procesar texto multilingüe y caracteres poco frecuentes sin degradación por tokenización. Sobre esta base se añade una "red de seguridad de checksums híbrida" que complementa la detección neuronal con validaciones estructurales (por ejemplo, dígitos de control de IBAN o formatos de tarjeta), reduciendo falsos positivos en cadenas que se parecen a PII pero no lo son.

En cuanto a datos de entrenamiento, la model card cita el dataset ai4privacy/pii-masking-300k y google-research-datasets/mbpp (este último usado para medir la tasa de falsos positivos en código Python). No se detalla el número exacto de tokens de entrenamiento, la composición completa del dataset ni si hubo fases de RLHF o DPO; al tratarse de un modelo de clasificación de tokens, el ajuste es supervisado sobre etiquetas de entidades. La innovación técnica destacable es la combinación de un encoder compacto, cuantización QUInt8 para CPU y un mapeo canónico de 29 entidades PII, junto con la posibilidad de reentrenar y reexportar a ONNX en menos de cinco minutos mediante scripts incluidos.

## Capacidades

- Detección y redacción de PII y secretos sobre 29 entidades canónicas (nombres, correos, IBAN, tarjetas, identificadores, etc.).
- Clasificación de tokens (NER) multilingüe en inglés, alemán, francés, español, italiano y neerlandés.
- Pseudonimización con mapa de restauración: sustituye entidades por marcadores como `<PERSON_1>` y permite revertir el proceso.
- Políticas de redacción configurables: modo regulatorio, exclusión de entidades y patrones personalizados (por ejemplo, identificadores internos de caso).
- Detección de secretos y credenciales en texto, orientada a cumplimiento PCI-DSS y similares.
- Inferencia en CPU sin PyTorch, mediante ONNX Runtime.
- Ajuste fino y reexportación a QUInt8 ONNX para entidades PII personalizadas por país o empresa.
- Baja tasa de falsos positivos en código fuente (0,00 % en 250 funciones Python de MBPP según el autor).

## Casos de uso

- Redacción de PII en pipelines de atención al cliente: el modelo se interpone entre el texto del usuario y el sistema de ticketing para enmascarar nombres, correos e IBAN antes de almacenar o enviar el contenido a un LLM, con latencia de ~10 ms por secuencia de 64 tokens.
- Cumplimiento RGPD en registros y logs: se aplica sobre logs de aplicación y bases de datos de auditoría para pseudonimizar datos personales antes de exportarlos a entornos de análisis, apoyándose en el mapeo regulatorio incluido en el paquete de cumplimiento.
- Protección de datos en herramientas de desarrollo: al tener 0,00 % de falsos positivos en código Python (MBPP), puede ejecutarse sobre repositorios y snippets para detectar secretos embebidos sin marcar erróneamente código legítimo.
- Enmascaramiento previo a LLM en arquitecturas RAG: se usa como paso de saneamiento antes de enviar documentos a un modelo generativo, reduciendo la exposición de datos personales en proveedores externos.
- Cumplimiento HIPAA/PCI-DSS en entornos sanitarios y financieros: detección de identificadores de paciente o de tarjeta en texto libre, con políticas que excluyen entidades no relevantes para cada regulación.
- Despliegue en edge o entornos sin GPU: al ser un ONNX QUInt8 de 34 MB y ejecutarse solo con ONNX Runtime, cabe en contenedores ligeros, portátiles y servidores sin acelerador, lo que facilita el saneamiento local de datos.
- Personalización por jurisdicción: equipos de compliance pueden ajustar el modelo con `scripts/finetune_custom_pii.py` para añadir identificadores fiscales o internos propios de un país en menos de cinco minutos.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | astera-pii-redactor-eu-small (34,4 MB) | iiiorg/piiranha-v1 (1.120 MB, NC-ND) |
|---|---|---|---|
| ai4privacy-300k (zero-shot, 29 entidades) | F2 PII | 76,8 % | 64,7 % |
| ai4privacy-300k (zero-shot) | Recall PII | 76,2 % | no disponible |
| ai4privacy-300k (zero-shot) | F1 typed span | 68,6 % | no disponible |
| MBPP (250 funciones Python) | Tasa de falsos positivos | 0,00 % (0/250) | 3,20 % (8/250) |
| Sondas empresariales multilingües y secretos | Aciertos | 35/37 (0 FP en decoys) | 25/37 (1 FP en decoys) |
| PII held-out multilingüe (6 idiomas) | Recall | 96,9 % (94,9 % crítico) | no disponible |
| Recall crítico ciego UE (6 idiomas) | Recall | 99,1 % | no disponible |

Latencia declarada: 10,4 ms con batch size 1 y longitud 64 en CPU x86 estándar, aproximadamente 17 veces más rápido que iiiorg/piiranha-v1 (~180 ms).

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para inferencia en CPU. En GPU, el archivo ONNX de 34,37 MB ocupa una fracción mínima de memoria.
- GPU recomendadas: no necesarias; cualquier GPU con soporte ONNX Runtime puede ejecutarlo, pero el diseño apunta a CPU.
- Cabe en cualquier equipo consumer: portátiles, contenedores ligeros y servidores sin acelerador, dado el tamaño de 34,4 MB.
- Opciones de despliegue: ONNX Runtime (vía el paquete `astera_pii`), con soporte para safetensors en entornos PyTorch; no se documentan integraciones nativas con vLLM, llama.cpp, Ollama o TGI (no disponible).
- Latencia y throughput: ~10,4 ms por secuencia de 64 tokens en CPU x86 (batch size 1); el throughput agregado no está publicado (no disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| astera-pii-redactor-eu-small | 35,6 M | no disponible | Redacción PII multilingüe, ONNX CPU | Apache-2.0 | Hugging Face + GitHub |
| iiiorg/piiranha-v1 | no disponible (1.120 MB de pesos) | no disponible | Redacción PII | NC-ND (no comercial, sin derivados) | Hugging Face |
| Modelos NER genéricos tipo spaCy o XLM-R | variable (desde ~100 M) | variable | NER general, no específico de PII | variable según modelo | Amplia |

La comparación directa disponible en la model card es con iiiorg/piiranha-v1, donde el modelo de Astera-Labs declara mejor F2 (76,8 % frente a 64,7 %), menor tasa de falsos positivos en código (0,00 % frente a 3,20 %) y una licencia Apache-2.0 permisiva frente a NC-ND. Para alternativas NER genéricas no hay datos comparativos publicados en la información disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- La longitud máxima de contexto no está declarada; la latencia solo se documenta para L=64, por lo que el comportamiento en secuencias largas no está cuantificado.
- La cobertura se limita a seis idiomas europeos; otros idiomas no están soportados de forma declarada.
- Es un modelo de clasificación de tokens, no generativo: no razona ni produce texto, solo etiqueta entidades.
- Riesgo de falsos negativos en formatos de PII poco representados en el dataset de entrenamiento; la red de checksums mitiga parte del problema, pero no lo elimina.
- Aunque la licencia Apache-2.0 permite uso comercial, el cumplimiento normativo real (RGPD, HIPAA, PCI-DSS) requiere validación adicional en cada organización; el paquete de cumplimiento es documentación de apoyo, no una certificación.
- No se han publicado análisis de sesgos demográficos ni de robustez frente a adversariales en la información disponible.
- El modelo tiene 60 descargas y 0 likes en el momento de la ficha, lo que indica adopción aún muy limitada y poca validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Astera-Labs/astera-pii-redactor-eu-small
- GitHub del proyecto: https://github.com/Astera-Labs/astera-pii-redactor-eu
- Release v1.0.0: https://github.com/Astera-Labs/astera-pii-redactor-eu/releases/tag/v1.0.0
- Notebook de inicio rápido en CPU: https://colab.research.google.com/github/Astera-Labs/astera-pii-redactor-eu/blob/main/notebooks/quickstart_cpu.ipynb
- Notebook de localización y reentrenamiento: https://colab.research.google.com/github/Astera-Labs/astera-pii-redactor-eu/blob/main/notebooks/localize_and_finetune.ipynb
- Script de ajuste fino: https://github.com/Astera-Labs/astera-pii-redactor-eu/blob/main/scripts/finetune_custom_pii.py
- Organización en Hugging Face: https://huggingface.co/Astera-Labs
- Perfil de GitHub: https://github.com/Astera-Labs
- Modelo complementario astera-mcp-guard: https://huggingface.co/Astera-Labs/astera-mcp-guard-small
