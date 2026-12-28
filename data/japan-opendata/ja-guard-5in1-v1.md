# japan-opendata/ja-guard-5in1-v1

## Resumen

`ja-guard-5in1-v1` es un modelo guardrail multilingüe (específicamente en japonés) desarrollado por `japan-opendata` que ejecuta cinco tareas heterogéneas en un único forward pass sobre un backbone compartido `sbintuitions/modernbert-ja-130m` de 19 capas. Las tareas incluidas son: detección de prompt injection (binaria), toxicidad con 7 etiquetas, phishing con 5 clases, análisis de sentimiento con 3 clases y reconocimiento de entidades nombradas (NER) de información personal (PII) con 18 tipos y 37 etiquetas BIO mediante decodificación Viterbi restringida.

La relevancia de este modelo radica en su enfoque de eficiencia: un único artefacto ONNX de 171,96 MiB (precisión mixta selectiva INT8/FP32) sustituye a cinco modelos especialistas independientes que ocuparían 772,79 MiB en disco y 1.396,1 MB de RSS pico, lo que representa una reducción del 77,7% en almacenamiento. Está diseñado para despliegue sin PyTorch, únicamente con ONNX Runtime, lo que simplifica la integración en pipelines de producción.

El modelo se distribuye con licencia Apache 2.0 y está orientado a casos de uso de moderación de contenido, filtrado de seguridad y anonimización de datos en aplicaciones japonesas. Su tamaño compacto (130 millones de parámetros en el backbone) permite ejecución en CPU con un rendimiento de 38 documentos por segundo y en GPU consumer (RTX 3060) a 1.067,7 documentos por segundo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, 19 capas compartidas) |
| Parámetros totales | 130 millones (backbone `sbintuitions/modernbert-ja-130m`) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (truncamiento configurado a 512 tokens en el ejemplo) |
| Tipos de cuantización | FP32 y precisión mixta selectiva INT8/FP32 |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (sin archivos `.data` externos) |

## Arquitectura y entrenamiento

El modelo utiliza un backbone ModernBERT de 19 capas compartido (`shared_top_L19`) sobre el que se ejecutan cinco cabeceras de tarea en un único forward pass. Las cuatro tareas a nivel de documento (prompt injection binaria, toxicidad con 7 etiquetas, phishing con 5 clases y sentimiento con 3 clases) se combinan con una tarea a nivel de token para NER de PII con 18 tipos de entidad y 37 etiquetas BIO, decodificada mediante Viterbi restringido.

No se dispone de información detallada sobre el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO). El modelo incluye parámetros de calibración congelados (temperaturas y umbrales por tarea) almacenados en `calibration_all_conds.json`, que se aplican en inferencia para ajustar las probabilidades de salida. La evaluación oficial se realizó sobre 25.491 registros distribuidos en 5 splits held-out.

## Capacidades

- Clasificación de prompt injection (binaria) con probabilidad calibrada y umbral configurable.
- Clasificación de toxicidad con 7 etiquetas: `insult`, `indirect_attack`, `exposure_intent`, `threat`, `discrimination`, `sexual_harassment` y `self_harm`, cada una con temperatura y umbral propios.
- Clasificación de phishing con 5 clases y umbral de riesgo configurable.
- Análisis de sentimiento con 3 clases (negativo, neutro, positivo).
- Reconocimiento de entidades nombradas (NER) de PII con 18 tipos: PERSON, ORGANIZATION, ADDRESS, POSTAL_CODE, PHONE, EMAIL, DATE_OF_BIRTH, MY_NUMBER, BANK_ACCOUNT, CREDIT_CARD, DRIVER_LICENSE, PASSPORT, HEALTH_INSURANCE, EMPLOYEE_ID, IP_ADDRESS, URL_PERSONAL, USERNAME y SECRET.
- Decodificación Viterbi restringida para garantizar secuencias BIO válidas en la salida de NER.
- Ejecución sin PyTorch mediante ONNX Runtime (solo requiere `onnxruntime`, `tokenizers` y `numpy`).
- Inferencia en CPU y GPU con un único artefacto ONNX.

## Casos de uso

- Moderación de contenido en foros y redes sociales japonesas: el modelo clasifica toxicidad en 7 categorías y detecta sentimiento en un único forward pass, permitiendo filtrar mensajes dañinos con umbrales ajustados por categoría (por ejemplo, `threat` con umbral 0,25) sin desplegar varios modelos.
- Protección frente a prompt injection en aplicaciones de IA generativa: la cabecera binaria de injection con umbral calibrado (0,265) permite interceptar entradas maliciosas antes de que lleguen al modelo principal, con una tasa de falsos positivos sobre benignos del 1,75% en el split oficial.
- Detección de phishing en correos o formularios: la cabecera de phishing con umbral de riesgo 0,25 y F1 binario de 1,0000 en el split held-out permite bloquear intentos de fraude con cero falsos positivos sobre benignos.
- Anonimización y cumplimiento normativo (GDPR/APPI): el NER de PII con 18 tipos detecta nombres, direcciones, teléfonos, correos, números de tarjeta, pasaportes y secretos en texto japonés, facilitando el enmascaramiento o la redacción antes de almacenar o compartir datos.
- Análisis de satisfacción de clientes: la tarea de sentimiento con 3 clases y ECE de 0,0018 permite clasificar reseñas o tickets de soporte con probabilidades bien calibradas, útil para priorización automática.
- Auditoría de contenido en pipelines de CI/CD: al ejecutarse sin PyTorch y con un único ONNX de 171,96 MiB, puede integrarse como paso de validación en pipelines que procesan documentación o datos de entrenamiento en japonés.
- Filtrado previo en sistemas de generación aumentada (RAG): el modelo puede actuar como guardrail de entrada y salida, detectando injection, toxicidad y PII antes de recuperar o generar respuestas.

## Benchmarks y rendimiento

Evaluación oficial held-out (Wave 2, 25.491 registros en 5 splits):

| Tarea (split oficial) | Métrica | Especialista (SMP) | `hetero_5in1_smp` (171,96 MiB) | Observación |
|---|---|---|---|---|
| Prompt Injection (n=2.500) | F1 binario / FPR benigno | 0,9906 / 0,94% | 0,9841 / 1,75% | -0,65 pt vs especialista (p=0,0042) |
| Toxicidad (n=5.000) | Macro-F1 7 clases / FPR benigno | 0,9788 / 0,044% | 0,9761 / 0,089% | -0,27 pt Macro-F1 |
| Phishing (n=2.990) | F1 binario / Recall holdout | 1,0000 / 1,0000 | 1,0000 / 1,0000 | 100% de acuerdo, FPR benigno 0,00% |
| Sentimiento (n=5.000) | Accuracy 3 clases / ECE15 | 0,9942 / 0,0053 | 0,9910 / 0,0018 | -0,32 pt Acc (p=0,0139), ECE 0,0018 |
| PII-NER (nemotron-test, n=10.001) | Exact Micro-F1 / Doc Exact | 0,9768 / 0,9364 | 0,9903 / 0,9558 | +1,35 pt vs BERT-v3 de 12L (p < 1e-8); ORG 0,9807, SECRET 0,9733 |

Rendimiento en tiempo de ejecución:

| Entorno | Configuración | Throughput | Memoria |
|---|---|---|---|
| CPU (t4, ORT puro) | b=1 | no disponible | 549,4 MB pico |
| CPU (t4, ORT puro) | b=32 | no disponible | 584,5 MB pico |
| CPU (max_len=256) | t4/b16 | 38,0 docs/s (mejor CPU) | no disponible |
| GPU RTX 3060 | fp16/b128 | 1.067,7 docs/s | 437,3 MiB VRAM |

## Requisitos de hardware

- VRAM estimada: 437,3 MiB en RTX 3060 con fp16 y batch 128; el artefacto ONNX de precisión mixta ocupa 171,96 MiB en disco y el FP32 ocupa 508,65 MiB.
- GPU recomendadas: RTX 3060 (medido a 1.067,7 docs/s); cualquier GPU con al menos 512 MiB de VRAM libre es suficiente. No se han publicado datos para A100 o H100.
- CPU: funciona en CPU con ONNX Runtime puro, con un pico de memoria de 549,4 MB (b=1) y 584,5 MB (b=32). Se recomienda un contenedor de 1 GB o más, ya que se supera el límite de 512 MB.
- Cabe en GPU consumer: sí, en RTX 3060 y superiores con 512 MiB de VRAM libre.
- Opciones de despliegue: ONNX Runtime (CPU y GPU) sin PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 38,0 docs/s en CPU (t4/b16, max_len=256) y 1.067,7 docs/s en RTX 3060 (fp16/b128), lo que supone 28,06 veces el mejor rendimiento en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `japan-opendata/ja-guard-5in1-v1` | 130M (backbone) | no disponible (truncado a 512 en ejemplo) | 5 tareas en un forward pass | Apache 2.0 | Hugging Face |
| Especialista SMP (referencia interna del autor) | no disponible | no disponible | 1 tarea por modelo | no disponible | no disponible (referencia en model card) |
| BERT-v3 de 12 capas (referencia interna) | no disponible | no disponible | PII-NER | no disponible | no disponible (referencia en model card) |

No se dispone de información sobre otros modelos comparables publicados con las mismas cinco tareas en japonés.

## Limitaciones y advertencias

- Compromiso en PII de grano fino: aunque el modelo supera al BERT-v3 de 12 capas en `nemotron-test` (+1,35 pt), los falsos positivos en `EMPLOYEE_ID` aumentan de 7 a 127 (F1 de 0,9986 a 0,9854) y la información sobre `DATE_OF_BIRTH` está truncada en la model card.
- Tasa de falsos positivos en prompt injection: 1,75% sobre benignos (28 de 1.600), superior al 0,94% del especialista, con una caída de 0,65 puntos en F1 (p=0,0042).
- Ligera pérdida de rendimiento frente a especialistas en toxicidad (-0,27 pt Macro-F1) y sentimiento (-0,32 pt Accuracy, p=0,0139).
- Solo soporta japonés; no hay datos sobre otros idiomas.
- El contexto máximo no está documentado; el ejemplo de uso trunca a 512 tokens.
- Requiere más de 512 MB de memoria en CPU (pico de 549,4 MB con batch 1), por lo que contenedores de 512 MB fallarán; se recomienda 1 GB o más.
- No se han publicado datos sobre sesgos, tasas de alucinación (aunque es un modelo de clasificación, no generativo) ni comportamiento fuera de dominio.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero no se documentan condiciones específicas de atribución más allá de la licencia estándar.
- El modelo depende de parámetros de calibración congelados (`calibration_all_conds.json`); usar los umbrales por defecto sin ese archivo puede degradar la precisión.

## Enlaces

- Hugging Face: https://huggingface.co/japan-opendata/ja-guard-5in1-v1
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
