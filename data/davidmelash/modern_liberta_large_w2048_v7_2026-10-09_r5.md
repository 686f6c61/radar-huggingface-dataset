# davidmelash/modern_liberta_large_w2048_v7_2026-10-09_r5

## Resumen

`modern_liberta_large_w2048_v7_2026-10-09_r5` es un modelo de reconocimiento de entidades nombradas (NER) especializado en la detección de datos personales (PII) en resoluciones judiciales ucranianas, desarrollado por el usuario de Hugging Face davidmelash. Su propósito es localizar nombres, direcciones, identificadores fiscales, fechas de nacimiento, correos electrónicos y otra información identificativa para permitir su anonimización o pseudonimización antes de la publicación de sentencias.

Se trata de un fine-tuning de ModernBERT-large (a través del checkpoint intermedio `Goader/modern-liberta-large`) con 409.799.689 parámetros, entrenado sobre 16.067 resoluciones judiciales publicadas cuyos marcadores de anonimización fueron rellenados con valores sintéticos, de modo que el modelo nunca vio datos personales reales durante el entrenamiento. Emplea ventanas de 2.048 tokens y una tokenizador SentencePiece de tipo LiBERTa.

El modelo es relevante porque aborda un problema de cumplimiento normativo concreto (protección de datos en la publicación de resoluciones judiciales) con un coste computacional bajo: funciona en CPU y procesa un conjunto de 240 decisiones (1,4 millones de caracteres) en unos cinco minutos con PyTorch. Su licencia MIT facilita la integración en pipelines de redacción documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder transformer) con tokenizador LiBERTa SentencePiece |
| Parametros totales | 409.799.689 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (ventana de entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ucraniano (uk) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT-large adaptado a clasificación de tokens con etiquetado BIO (`B-ОСОБА`, `I-ОСОБА`, …, `O`). Parte del checkpoint `Goader/modern-liberta-large` y se entrena con ventanas de 2.048 tokens, lo que permite procesar resoluciones judiciales completas o fragmentos largos sin truncar entidades. El repositorio incluye el tokenizador LiBERTa como código personalizado, por lo que requiere `trust_remote_code=True` y el paquete `sentencepiece`.

El entrenamiento se realizó sobre 16.067 resoluciones judiciales publicadas en las que los marcadores de anonimización originales se rellenaron con valores sintéticos, generados por un generador de datos publicado en el repositorio de GitHub del autor. De este modo se evita cualquier exposición a PII real. No se documentan en la información disponible detalles sobre volumen de tokens, composición exacta del dataset, ni sobre fases de RLHF o DPO (no aplicables a un modelo encoder de clasificación). El modelo se etiqueta como `v7` con semilla 42; el autor indica que todos los modelos v7 puntúan dentro de 0,011 de macro F1 entre sí, dentro del ruido del conjunto de test.

## Capacidades

- Detección de entidades de tipo `ОСОБА` (persona): nombres completos, abreviados e invertidos en cualquier caso gramatical.
- Detección de `АДРЕСА` (dirección): domicilio, residencia o dirección de inmuebles.
- Detección de `НОМЕР` (número): РНОКПП/ІПН, pasaporte, teléfono, IBAN, tarjeta bancaria, matrícula, VIN, número de unidad militar y número de procedimiento de ejecución.
- Detección de `ІНФОРМАЦІЯ` (información): fecha de nacimiento o defunción, correo electrónico, URL, alias de redes sociales y nombre de unidad militar demandada.
- Etiquetado BIO a nivel de token, apto para extracción de spans y sustitución en pipelines de anonimización.
- Procesamiento por ventanas de 2.048 tokens para documentos largos.
- Inferencia en CPU sin GPU.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido; es un modelo discriminativo de clasificación de tokens.

## Casos de uso

- Anonimización de resoluciones judiciales antes de su publicación: el modelo detecta nombres, direcciones e identificadores y permite sustituirlos por marcadores o valores sintéticos, cumpliendo las convenciones del registro judicial ucraniano.
- Pseudonimización en pipelines ETL de boletines judiciales: integrado como etapa de NER previa a la indexación, sustituye entidades por seudónimos estables para preservar la coherencia entre documentos sin exponer identidades.
- Redacción de documentos legales internos: bufetes y departamentos jurídicos pueden aplicar el modelo a expedientes antes de compartirlos con terceros o con sistemas de revisión externos.
- Cumplimiento de protección de datos (GDPR equivalente ucraniano): auditoría automatizada de repositorios documentales para localizar PII residual que haya escapado a procesos de anonimización previos.
- Construcción de datasets de investigación: permite eliminar PII de corpus judiciales antes de su publicación para investigación en NLP legal, manteniendo la utilidad lingüística del texto.
- Preprocesamiento para modelos generativos: como etapa previa a la introducción de documentos legales en un LLM, reduce el riesgo de filtrado de datos personales en prompts y registros.
- Moderación y revisión de publicaciones: detección de PII en textos que van a publicarse en portales de transparencia o diarios oficiales.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto de test de pseudonimización de resoluciones judiciales ucranianas (240 decisiones):

| Metrica | Valor |
|---|---|
| Macro F1 (relaxed, IoU >= 0.5) | 0,9470 |
| Macro precision (relaxed) | 0,9776 |
| Macro recall (relaxed) | 0,9202 |
| Macro F1 (strict, límites exactos) | 0,9138 |
| F1 ОСОБА (relaxed) | 0,9966 |
| F1 АДРЕСА (relaxed) | 0,9540 |
| F1 НОМЕР (relaxed) | 0,9671 |
| F1 ІНФОРМАЦІЯ (relaxed) | 0,8701 |

El autor indica además que solo 15 de las 864 personas presentes en las decisiones de test conservan alguna mención de su nombre sin enmascarar.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,8-1,6 GB en FP32 para los 410 M de parámetros; en FP16 alrededor de 0,8 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4090, A100, H100) acelera la inferencia.
- Consumer GPU: sí, en todas las GPU consumer actuales e incluso en portátiles sin GPU dedicada.
- Despliegue: transformers con PyTorch (requiere `trust_remote_code=True` y `sentencepiece`); compatible con endpoints de Hugging Face (`endpoints_compatible`); no se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: el autor reporta unos 5 minutos para 240 decisiones (1,4 millones de caracteres) con PyTorch en la CPU de un portátil, lo que equivale a aproximadamente 4.700 caracteres por segundo en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 (relaxed) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modern_liberta_large_w2048_v7_2026-10-09_r5 | 409,8 M | 2.048 | 0,947 | MIT | Hugging Face |
| ukrainian-pii-ner-modernbert-large | no disponible | no disponible | dentro de 0,011 del v7 | no disponible | Hugging Face |
| ukrainian-pii-ner-roberta-base | no disponible | no disponible | no disponible (recomendado por el autor) | no disponible | Hugging Face |

El autor señala que el modelo recomendado de su familia es `ukrainian-pii-ner-roberta-base`, y que todos los modelos v7 puntúan dentro de 0,011 de macro F1 entre sí. No se dispone de datos comparativos con modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos: aunque el autor reporta buen rendimiento en el conjunto de test, el comportamiento en dominios distintos al judicial ucraniano no está validado.
- Solo soporta ucraniano; no se ha evaluado en ruso ni en textos bilingües.
- El tokenizador LiBERTa no devuelve offsets de caracteres, por lo que el pipeline estándar puede fragmentar entidades; es necesario leer los offsets de SentencePiece y procesar por ventanas de 2.048 tokens para obtener spans exactos.
- La clase `ІНФОРМАЦІЯ` presenta el F1 más bajo (0,8701), por lo que la detección de fechas, correos y nombres de unidades militares es menos fiable que la de personas o direcciones.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos y negativos en la delimitación de entidades; el recall relajado (0,9202) implica que aproximadamente un 8 % de las entidades pueden no detectarse.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las condiciones del modelo base `Goader/modern-liberta-large` y del dataset `lang-uk/court-decisions-uk`.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; debe auditarse antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidmelash/modern_liberta_large_w2048_v7_2026-10-09_r5
- Modelo base: https://huggingface.co/Goader/modern-liberta-large
- Modelo recomendado por el autor: https://huggingface.co/davidmelash/ukrainian-pii-ner-roberta-base
- Modelo de la misma familia: https://huggingface.co/davidmelash/ukrainian-pii-ner-modernbert-large
- Repositorio de código, generador de datos y evaluación: https://github.com/EnderLancer/anonimimizer
- Dataset de resoluciones judiciales: https://huggingface.co/datasets/lang-uk/court-decisions-uk
