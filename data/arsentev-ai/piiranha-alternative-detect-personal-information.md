# arsentev-ai/piiranha-alternative-detect-personal-information

## Resumen

PII Detector es un modelo de clasificación de tokens (token classification) especializado en la detección y redacción de información personal identificable (PII) en textos en inglés. Lo desarrolla arsentev-ai y se presenta explícitamente como una alternativa abierta bajo licencia MIT a Piiranha-v1, cuyo uso comercial está restringido por una licencia CC BY-NC-ND 4.0. El modelo resuelve un problema muy concreto de cumplimiento y privacidad: localizar datos personales en el texto antes de que este se envíe a registros, herramientas de analítica, APIs de terceros o a un modelo de lenguaje.

Técnicamente se trata de un fine-tuning de microsoft/deberta-v3-xsmall, un transformer encoder de 70.689.042 parámetros (aproximadamente 71M). Detecta 17 tipos de datos personales: nombre, correo electrónico, teléfono, dirección postal, ciudad, código postal, fecha de nacimiento, SSN, identificador fiscal, número de identificación, permiso de conducir, tarjeta de crédito, número de cuenta, nombre de usuario, contraseña, dirección IP y secretos como claves de API.

Su relevancia actual radica en la combinación de tamaño reducido, velocidad en CPU y licencia permisiva: según el autor, es 4 veces más pequeño y 3,9 veces más rápido en CPU que Piiranha-v1, y oculta más datos personales en cuatro de los cinco conjuntos de prueba declarados. Está pensado para ejecutarse como paso previo de saneamiento en pipelines de datos, no como modelo generativo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-xsmall), token classification |
| Parámetros totales | 70.689.042 (aproximadamente 71M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens por ventana; soporta textos largos con `stride=128` |
| Tipos de cuantización | no disponible (pesos safetensors en fp32/fp16 según el repo) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT (uso comercial permitido) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de microsoft/deberta-v3-xsmall, un encoder basado en DeBERTa-v3 con atención desacoplada y embeddings de posición relativos, adaptado aquí a una cabeza de clasificación de tokens para etiquetado BIO de entidades PII. El resultado es un modelo discriminativo de 71M de parámetros que asigna una etiqueta a cada token y agrupa las predicciones en spans mediante `aggregation_strategy="simple"`.

La información disponible no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no procede en un modelo discriminativo). El autor declara evaluación sobre NVIDIA Nemotron-PII, Gretel PII masking EN v1, Gretel synthetic PII finance y ai4privacy pii-masking-400k, lo que sugiere que el entrenamiento se apoyó en corpus sintéticos y públicos de PII en inglés. Para textos de más de 512 tokens, la model card recomienda usar ventanas solapadas con `stride=128` para cubrir el documento completo.

## Capacidades

- Detección de 17 tipos de PII: NAME, EMAIL, PHONE, STREET_ADDRESS, CITY, ZIPCODE, DATE_OF_BIRTH, SSN, TAX_ID, ID_NUMBER, DRIVER_LICENSE, CREDIT_CARD, ACCOUNT_NUMBER, USERNAME, PASSWORD, IP_ADDRESS y SECRET.
- Clasificación de tokens con salida de spans, offsets de carácter y puntuación de confianza por entidad.
- Redacción mediante sustitución de cada span por su tipo (por ejemplo, `[EMAIL]`), con utilidad de ejemplo incluida en la model card.
- Procesamiento de textos largos mediante ventanas solapadas (`stride=128`).
- Integración directa con el pipeline `token-classification` de transformers y compatible con endpoints.
- Capacidad monolingüe: solo inglés.
- No es un modelo generativo: no hace razonamiento, código, matemáticas ni tool calling.

## Casos de uso

- Saneamiento de registros previo a logging: el modelo se ejecuta sobre cada línea de log antes de persistirla y sustituye correos, teléfonos y direcciones IP por etiquetas de tipo, evitando filtrar datos personales a sistemas de observabilidad.
- Preprocesado antes de enviar texto a un LLM: se detectan y redactan nombres, correos y números de tarjeta en el prompt del usuario antes de llamar a una API externa, reduciendo la exposición de datos a terceros.
- Cumplimiento de RGPD en pipelines de analítica: se aplica como paso de anonimización sobre eventos de producto y tickets de soporte, con la ventaja de una licencia MIT que permite uso comercial sin restricciones.
- Enmascarado de datasets para entrenamiento: se procesan corpus de texto para eliminar PII antes de publicarlos o reutilizarlos en el entrenamiento de otros modelos, usando ventanas solapadas para documentos largos.
- Atención al cliente automatizada: se redactan los datos personales de las conversaciones multi-turno antes de almacenarlas o analizarlas, manteniendo el contexto útil para el análisis de calidad.
- Detección de secretos en repositorios y documentación: la etiqueta SECRET permite localizar claves de API y contraseñas en texto libre, integrándose en revisiones previas a la publicación.
- Despliegue en entornos con CPU: con 49,3 textos/s en CPU (8 hilos) y 331 textos/s en GPU, es viable como servicio de saneamiento en tiempo casi real sin GPU dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el model-index de la model card:

| Conjunto de prueba | Recall (spans ocultos) | F1 PII (carácter) | Macro-F1 por tipo |
|---|---|---|---|
| NVIDIA Nemotron-PII (test) | 0,992 | 0,994 | 0,983 |
| Gretel PII masking EN v1 (test) | 0,994 | 0,995 | 0,971 |
| Gretel synthetic PII finance EN (test) | 0,919 | 0,941 | 0,907 |
| ai4privacy pii-masking-400k (validation) | 0,827 | 0,723 | 0,623 |

El autor compara además el recall de spans ocultos con OpenMed PII Small (0,984 / 0,888 / 0,715 / 0,825 / 0,962) y con Piiranha-v1 (0,662 / 0,531 / 0,385 / 0,947 / 0,537) en cinco conjuntos de prueba. No se han publicado en la información disponible resultados de benchmarks de propósito general como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 para 71M de parámetros; en la práctica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está optimizado para CPU.
- Cabe en GPU consumer: sí, en todas las GPU consumer modernas e incluso en iGPU.
- Opciones de despliegue: pipeline de transformers, endpoints compatibles, exportación a ONNX para inferencia en CPU; no se menciona soporte específico de vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a modelos generativos).
- Latencia y throughput declarados: 49,3 textos/s en CPU con 8 hilos y 331 textos/s en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Uso comercial | Recall declarado (5 conjuntos) |
|---|---|---|---|---|---|
| Este modelo (arsentev-ai) | 71M | 512 tokens por ventana | MIT | Sí | 0,992 / 0,994 / 0,919 / 0,827 / 0,995 |
| Piiranha-v1 (iiiorg) | no disponible | no disponible | CC BY-NC-ND 4.0 | No | 0,662 / 0,531 / 0,385 / 0,947 / 0,537 |
| OpenMed PII Small | no disponible | no disponible | no disponible | no disponible | 0,984 / 0,888 / 0,715 / 0,825 / 0,962 |

Los datos de Piiranha-v1 y OpenMed PII Small proceden de la comparativa publicada por el autor de este modelo, por lo que conviene tratarlos con cautela y verificarlos de forma independiente.

## Limitaciones y advertencias

- Solo procesa inglés; no hay soporte multilingüe declarado.
- Ventana de 512 tokens por defecto: los documentos largos requieren ventanas solapadas con `stride=128`, lo que aumenta el coste de cómputo y puede duplicar detecciones en los solapes.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`); el rendimiento en ai4privacy pii-masking-400k cae notablemente (F1 de carácter 0,723, macro-F1 0,623), lo que indica menor robustez en dominios distintos al de entrenamiento.
- Riesgo de falsos positivos y negativos: al ser un modelo discriminativo puede etiquetar como PII texto que no lo es (por ejemplo, números que parecen tarjetas) o pasar por alto formatos poco habituales.
- No detecta PII en imágenes, audio ni en idiomas distintos del inglés.
- El modelo no genera explicaciones ni razonamiento; la decisión de redacción debe acompañarse de validación humana en flujos sensibles.
- Aunque la licencia MIT permite uso comercial, el modelo base DeBERTa-v3-xsmall tiene su propia licencia que conviene revisar antes de redistribuir pesos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arsentev-ai/piiranha-alternative-detect-personal-information
- Repositorio con código y evaluación: https://github.com/arsentev-ai/piiranha-alternative-detect-personal-information
- Modelo base: https://huggingface.co/microsoft/deberta-v3-xsmall
- Modelo al que sustituye (Piiranha-v1): https://huggingface.co/iiiorg/piiranha-v1-detect-personal-information
- Dataset NVIDIA Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset Gretel PII masking EN v1: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- Dataset Gretel synthetic PII finance multilingual: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Dataset ai4privacy pii-masking-400k: https://huggingface.co/datasets/ai4privacy/pii-masking-400k
