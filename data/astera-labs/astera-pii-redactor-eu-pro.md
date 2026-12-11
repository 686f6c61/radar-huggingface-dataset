# Astera-Labs/astera-pii-redactor-eu-pro

## Resumen

Astera-pii-redactor-eu-pro es un modelo de clasificación de tokens (token-classification) especializado en la detección y redacción de información personal identificable (PII) y secretos en textos multilingües. Lo desarrolla Astera-Labs y se distribuye bajo licencia Apache-2.0. Su propósito es servir como capa de cumplimiento normativo (RGPD, HIPAA, PCI-DSS) en pipelines de datos y aplicaciones de IA, permitiendo enmascarar o pseudonimizar datos sensibles antes de que lleguen a otros sistemas.

El modelo se construye sobre una arquitectura ModernBERT (mmBERT-base) de 12 capas, con un vocabulario de fallback de bytes UTF-8 de 32.768 entradas y un total de 85,4 millones de parámetros. Se distribuye principalmente como un único archivo ONNX cuantizado en QUInt8 de 82 MB, pensado para inferencia en CPU sin dependencia de PyTorch, además de los pesos auténticos en safetensors. Cubre seis idiomas europeos (inglés, alemán, francés, español, italiano y neerlandés) y declara detección de 29 entidades canónicas.

Su relevancia actual radica en la combinación de licencia permisiva, tamaño reducido y latencia baja en CPU (~19 ms para secuencias de 64 tokens según el autor), lo que lo hace apto para despliegues en entornos con recursos limitados o requisitos de soberanía de datos. El autor declara métricas de recall del 78,87 % y F2 del 77,7 % en el benchmark zero-shot ai4privacy-300k, además de una tasa de falsos positivos del 0 % sobre código Python real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (mmBERT-base), 12 capas, vocabulario UTF-8 byte-fallback de 32.768 entradas |
| Parametros totales | 85.411.675 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QUInt8 (ONNX), 8-bit; pesos safetensors sin cuantizar |
| Idiomas soportados | en, de, fr, es, it, nl, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (QUInt8, ~82 MB), safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer encoder de tipo ModernBERT con 12 capas y 85,4 millones de parámetros. Un elemento técnico destacable es el vocabulario de fallback de bytes UTF-8 de 32.768 entradas sin token `<unk>`, lo que permite representar cualquier cadena de bytes y evita la pérdida de información en textos con caracteres poco frecuentes o fuera de los idiomas principales. El autor menciona además una "Hybrid Checksum Safety Net", un mecanismo auxiliar de validación por checksum que complementa la salida del modelo para reducir falsos positivos en patrones estructurados.

El entrenamiento se apoya en el dataset ai4privacy/pii-masking-300k y se evalúa sobre google-research-datasets/mbpp para medir falsos positivos en código. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO; estos datos figuran como no disponibles. El autor indica que la evaluación sobre ai4privacy-300k y MBPP es estrictamente zero-shot sobre benchmarks públicos no vistos.

## Capacidades

- Detección y clasificación de entidades PII en seis idiomas europeos, con 29 entidades canónicas declaradas.
- Redacción y pseudonimización de texto: el SDK permite sustituir entidades por marcadores como `<PERSON_1>` o `<EMAIL_1>` y mantener un mapa de restauración.
- Detección de secretos y credenciales en texto (según los tags y las pruebas enterprise declaradas por el autor).
- Políticas de redacción configurables: exclusión de entidades, modo regulatorio y patrones personalizados definidos por el usuario.
- Inferencia en CPU sin PyTorch, mediante ONNX Runtime.
- Capacidad de fine-tuning y reexportación a ONNX QUInt8 en pocos minutos según el autor, para adaptar el modelo a entidades propias de país o empresa.
- No es un modelo generativo: no produce texto libre, razonamiento ni código; su tarea es exclusivamente el etiquetado de tokens.

## Casos de uso

- Cumplimiento del RGPD en pipelines de datos: el modelo actúa como paso previo al envío de documentos a sistemas de terceros, detectando y enmascarando nombres, correos, IBAN y direcciones en alemán, francés, español, italiano y neerlandés.
- Anonimización de registros sanitarios para HIPAA: permite redactar identificadores de pacientes en historiales y notas clínicas antes de su almacenamiento o análisis agregado.
- Protección de datos de tarjetas en entornos PCI-DSS: la detección de números de cuenta y secretos permite filtrar logs de aplicación antes de que se persistan en sistemas de observabilidad.
- Sanitización de logs y trazas de aplicaciones: con una tasa de falsos positivos declarada del 0 % sobre código Python, el modelo puede ejecutarse sobre trazas que contienen fragmentos de código sin enmascarar identificadores de variables legítimos.
- Preprocesado para entrenamiento de modelos: redactar PII en corpus antes de usarlos para fine-tuning, reduciendo el riesgo de memorización de datos personales.
- Pasarela de cumplimiento en asistentes conversacionales: integrado como filtro de entrada y salida en aplicaciones de atención al cliente, con latencia de ~19 ms en CPU que no penaliza la experiencia de usuario.
- Despliegue en entornos con requisitos de soberanía de datos: al ejecutarse en CPU y con un único archivo ONNX de 82 MB, puede desplegarse on-premise sin GPU ni dependencias pesadas.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | astera-pii-redactor-eu-pro | iiiorg/piiranha-v1 |
|---|---|---|
| Zero-shot ai4privacy-300k PII F2 | 77,7 % | 64,7 % |
| Zero-shot ai4privacy-300k PII Recall | 78,9 % | no disponible |
| Zero-shot ai4privacy-300k Typed Span F1 | 65,0 % | no disponible |
| Falsos positivos en código Python real (MBPP, 250 funciones) | 0,00 % (0/250) | 3,20 % (8/250) |
| Pruebas enterprise multilingües y de secretos | 37/37 (0 falsos positivos señuelo) | 25/37 (1 falso positivo señuelo) |
| Recall PII multilingüe en held-out (6 idiomas) | 97,3 % (95,2 % crítico) | no disponible |
| Recall crítico ciego en 6 idiomas de la UE | 99,5 % | no disponible |
| Falsos positivos en documentos enterprise con negativos difíciles | 0,17 % | no disponible |

## Requisitos de hardware

- VRAM estimada: no aplica para el archivo ONNX QUInt8, que se ejecuta en CPU; para los pesos safetensors en precisión completa se estiman en torno a 350 MB de memoria, aunque el autor no publica esta cifra.
- GPU recomendadas: no son necesarias; el modelo está optimizado para CPU x86. Cualquier GPU consumer (RTX 3060 o superior) podría ejecutarlo, pero no es el escenario previsto.
- Cabe en cualquier equipo consumer: el archivo principal ocupa 82 MB y el repositorio completo 0,2 GB.
- Opciones de despliegue: ONNX Runtime (vía el SDK `astera_pii`), y por extensión cualquier runtime compatible con ONNX. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo encoder de clasificación.
- Latencia y throughput: ~19 ms por inferencia con batch size 1 y longitud 64 en CPU x86 estándar, según el autor; aproximadamente 9,5 veces más rápido que iiiorg/piiranha-v1 (~180 ms).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F2 zero-shot (ai4privacy-300k) | FPR en codigo | Licencia | Tamano |
|---|---|---|---|---|---|---|
| astera-pii-redactor-eu-pro | 85,4 M | no disponible | 77,7 % | 0,00 % | Apache-2.0 | 82 MB (ONNX QUInt8) |
| iiiorg/piiranha-v1 | no disponible | no disponible | 64,7 % | 3,20 % | NC-ND (no comercial) | 1.120 MB |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Las métricas de benchmarks están declaradas por el autor y marcadas como no verificadas; conviene reproducirlas antes de usarlas en decisiones de producción.
- El modelo no es generativo: no puede explicar sus decisiones ni generar texto; solo etiqueta tokens.
- La model card no detalla la longitud máxima de contexto ni la composición del dataset de entrenamiento, lo que dificulta evaluar su comportamiento en documentos muy largos.
- El rendimiento en idiomas fuera de los seis declarados no está evaluado.
- La cobertura de las 29 entidades canónicas puede no ajustarse a todas las categorías regulatorias; el autor ofrece fine-tuning para entidades personalizadas, lo que requiere trabajo adicional.
- Aunque la licencia Apache-2.0 permite uso comercial, el cumplimiento normativo final (RGPD, HIPAA, PCI-DSS) es responsabilidad del integrador; el modelo es una ayuda técnica, no una garantía legal.
- La tasa de falsos positivos del 0 % se mide sobre un conjunto concreto de 250 funciones Python y no es extrapolable a todos los lenguajes ni a todos los tipos de código.
- Riesgo de alucinación no aplica en sentido estricto, pero sí existe riesgo de falsos negativos en PII no representada en el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Astera-Labs/astera-pii-redactor-eu-pro
- Organización en Hugging Face: https://huggingface.co/Astera-Labs
- Repositorio GitHub: https://github.com/Astera-Labs/astera-pii-redactor-eu
- Release v1.0.0: https://github.com/Astera-Labs/astera-pii-redactor-eu/releases/tag/v1.0.0
- Notebook de inicio rápido en CPU: https://colab.research.google.com/github/Astera-Labs/astera-pii-redactor-eu/blob/main/notebooks/quickstart_cpu.ipynb
- Notebook de localización y reentrenamiento: https://colab.research.google.com/github/Astera-Labs/astera-pii-redactor-eu/blob/main/notebooks/localize_and_finetune.ipynb
- Script de fine-tuning: https://github.com/Astera-Labs/astera-pii-redactor-eu/blob/main/scripts/finetune_custom_pii.py
- Modelo complementario astera-mcp-guard: https://huggingface.co/Astera-Labs/astera-mcp-guard-pro
- Perfil GitHub de Astera Labs: https://github.com/Astera-Labs
- Dataset ai4privacy/pii-masking-300k: https://huggingface.co/datasets/ai4privacy/pii-masking-300k
- Dataset google-research-datasets/mbpp: https://huggingface.co/datasets/google-research-datasets/mbpp
