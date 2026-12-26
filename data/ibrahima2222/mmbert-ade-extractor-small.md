# ibrahima2222/mmbert-ade-extractor-small

## Resumen

mmbert-ade-extractor-small es un modelo de extracción de entidades con etiquetado de tokens (pipeline `token-classification`) desarrollado por el usuario ibrahima2222 bajo licencia Apache-2.0. Su tarea es identificar dos tipos de entidades (`DRUG` y `ADVERSE_EFFECT`) en texto clínico o farmacológico, es decir, detectar fármacos y efectos adversos asociados. Está construido sobre el checkpoint `jhu-clsp/mmBERT-small`, un encoder basado en la arquitectura ModernBERT con 140.643.461 parámetros y una ventana de contexto de 8.192 tokens según la model card.

El modelo se entrena exclusivamente sobre el corpus público ADE-Corpus-v2 (concretamente el tramo `Ade_corpus_v2_drug_ade_relation`), complementado con frases biomédicas verificadas sin eventos adversos, de modo que la model card afirma que no se usaron datos restringidos como MIMIC. Es relevante porque combina contexto largo (8.192 tokens), soporte multilingüe según los metadatos y licencia permisiva, con exportaciones ONNX y compatibilidad con transformers.js, y ofrece métricas de evaluación en un split de test de 1.140 frases con 500 negativos duros sin ADE.

La ficha se publicó en el Hub el 26 de diciembre de 2026, tiene 0 descargas y 0 likes en el momento de la consulta, y su repo ocupa 1,1 GB.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, familia mmBERT; token-classification) |
| Parámetros totales | 140.643.461 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantización | ONNX FP32 y ONNX QUInt8 (`model_quantized.onnx`) |
| Idiomas soportados | inglés y multilingüe (etiquetas `en`, `multilingual`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (Python `transformers`; también transformers.js) |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia ModernBERT (base `jhu-clsp/mmBERT-small`) adaptado a extracción de spans mediante una cabeza de clasificación de tokens con dos clases de entidad, `DRUG` y `ADVERSE_EFFECT`. La model card indica una longitud máxima de 8.192 tokens. Los pesos ocuparon 140.643.461 parámetros en el Hub, con un repositorio de 1,1 GB que incluye los artefactos ONNX.

En el entrenamiento se utilizó el corpus público ADE-Corpus-v2 (`Ade_corpus_v2_drug_ade_relation`), aumentado con frases biomédicas verificadas sin eventos adversos para reducir falsos positivos sobre texto clínico limpio. La model card declara explícitamente que no se emplearon datos restringidos como MIMIC. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF, DPO o ajuste supervisado adicional; estos datos figuran como no disponibles. Tampoco se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

Se distribuyen exportaciones ONNX con paridad de tokenización del 100,00 % frente a PyTorch, y la model card indica latencias en CPU con 128 tokens y 4 hilos: 61,42 ms en FP32 (563,1 MB) y 66,33 ms en QUInt8 (268,4 MB).

## Capacidades

- Extracción de entidades con etiquetado de tokens: spans de `DRUG` y `ADVERSE_EFFECT`.
- Detección de efectos adversos farmacológicos en texto clínico y biomédico.
- Procesamiento de textos largos de hasta 8.192 tokens, útil para notas clínicas extensas o resúmenes de farmacovigilancia.
- Soporte multilingüe declarado en metadatos (`en`, `multilingual`); las métricas publicadas corresponden solo a inglés.
- Compatibilidad con el pipeline `token-classification` de `transformers`, con exportación ONNX y soporte de transformers.js.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento (`think`).

## Casos de uso

- Farmacovigilancia automatizada: extraer pares fármaco–efecto adverso de informes de casos y notificaciones regulatorias para poblar una base de señales de seguridad, aprovechando la ventana de 8.192 tokens para procesar informes completos sin truncar.
- Monitorización de literatura biomédica: aplicar el modelo a resúmenes y texto completo de artículos indexados en PubMed para detectar menciones de eventos adversos por fármaco y priorizar revisiones manuales.
- Procesamiento de narraciones de reacciones adversas: identificar el fármaco implicado y el efecto observado en descripciones libres de pacientes o profesionales para alimentar sistemas de notificación.
- Enriquecimiento de registros EHR/EMR: detectar entidades en notas clínicas por lotes, dado el contexto de 8.192 tokens y la cuantización QUInt8 para despliegue en CPU.
- Extracción dentro de pipelines de NLP clínico: usar el modelo como primer paso de preprocesado que etiqueta entidades antes de un clasificador de frases adversas, por ejemplo junto con el clasificador hermano `mmbert-adverse-drug-event-base`.
- Despliegue en navegador o clínica sin GPU: gracias a la exportación ONNX y a transformers.js, el modelo puede ejecutarse en entornos cliente o dispositivos con CPU, con latencias del orden de 60 ms por secuencia de 128 tokens en CPU de 4 hilos.
- Análisis de historiales farmacoterapéuticos: detectar fármacos y reacciones en historiales largos de pacientes dentro de una ventana de 8.192 tokens para auditoría de seguridad.

## Benchmarks y rendimiento

Métricas de entidades `seqeval` con coincidencia exacta estricta, sobre un split de test reservado de 1.140 frases con 500 negativos duros sin ADE, según la model card:

| Modelo | F1 entidad global | F1 `DRUG` | F1 `ADVERSE_EFFECT` | Precisión | Recuerdo |
|---|---:|---:|---:|---:|---:|
| `mmbert-ade-extractor-small` (141M, 8k ctx, multilingüe) | 0,7972 | 0,8550 | 0,7453 | 0,7776 | 0,8178 |
| `mmbert-ade-extractor-base` (307M, 8k ctx, multilingüe) | 0,7685 | 0,8456 | 0,6994 | 0,7362 | 0,8037 |
| BiomedBERT / PubMedBERT baseline (110M, 512 ctx, solo inglés) | 0,7992 | 0,8758 | 0,7316 | 0,7457 | 0,8609 |

Rendimiento de exportación ONNX (128 tokens, CPU, 4 hilos) según la model card:

| Artefacto | Tamaño | Paridad de tokens vs PyTorch | Latencia CPU |
|---|---:|---:|---:|
| `onnx/model.onnx` (FP32) | 563,1 MB | 100,00 % | 61,42 ms |
| `onnx/model_quantized.onnx` (QUInt8) | 268,4 MB | 100,00 % | 66,33 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,56 GB en FP32 (a partir de los 140,6M parámetros y los 563,1 MB del artefacto ONNX) y unos 0,27 GB en QUInt8; en la práctica, con overhead de activaciones y batch, valores inferiores a 1 GB de VRAM o memoria RAM.
- GPU recomendadas: el modelo cabe en cualquier GPU consumer (RTX 3060, RTX 4090) con amplio margen; para throughput alto con batching se pueden usar A100 o H100, aunque no se aportan cifras de rendimiento para GPU.
- Cabe en GPU consumer: sí; también en CPU, con latencias inferiores a 70 ms por secuencia de 128 tokens según los datos del autor.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), ONNX Runtime, transformers.js; para servidores de alto rendimiento, vLLM, TGI o llama.cpp no aplican del mismo modo al ser un encoder de clasificación (no se documenta su uso para este modelo).
- Latencia y throughput estimados: 61,42 ms (FP32) y 66,33 ms (QUInt8) por 128 tokens en CPU con 4 hilos; no se proporcionan datos de GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 entidad global | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `mmbert-ade-extractor-small` | 141M | 8.192 | 0,7972 | Apache-2.0 | Hub de Hugging Face + ONNX |
| `mmbert-ade-extractor-base` | 307M | 8.192 | 0,7685 | no disponible en la información proporcionada | Hub de Hugging Face |
| BiomedBERT / PubMedBERT baseline | 110M | 512 | 0,7992 | no disponible en la información proporcionada | Hub de Hugging Face |

El modelo pequeño supera ligeramente al `base` en F1 global y en F1 de `ADVERSE_EFFECT`, y queda a 0,002 puntos del baseline PubMedBERT en F1 global mientras ofrece una ventana de contexto 16 veces mayor (8.192 frente a 512 tokens) y soporte multilingüe. No hay datos de benchmarks para otras alternativas de la categoría en la información disponible.

## Limitaciones y advertencias

- Riesgo de alucinación y falsos positivos: aunque se entrenó con negativos verificados, el modelo etiqueta spans y puede producir falsas detecciones en texto clínico ambiguo; el baseline PubMedBERT obtiene mejor recuerdo (0,8609 frente a 0,8178).
- Habla solo inglés en la evaluación: pese a declarar `multilingual`, las métricas publicadas solo cubren inglés, por lo que el rendimiento en otros idiomas está sin verificar.
- Dependencia del descriptor: los efectos adversos se evitan en la métrica global del modelo, pero la precisión (0,7776) indica que al menos 2 de cada 10 predicciones positivas pueden ser incorrectas; requiere validación humana en contextos clínicos regulados.
- Reputación y adopción bajas: el repositorio tiene 0 descargas y 0 likes; el autor no ha publicado todavía evidencias de uso en producción.
- Licencia Apache-2.0: permite uso comercial, pero no exime de responsabilidad sobre el uso en contextos sanitarios regulados; no se explicitan cláusulas adicionales.
- Contexto de entrenamiento limitado al corpus público ADE-Corpus-v2 y frases sin ADE, lo que puede introducir sesgos hacia el vocabulario de ese corpus (fármacos y eventos registrados en él).
- No se documenta el tratamiento de datos privados de pacientes ni un proceso de anonimización: es responsabilidad del usuario verificar el cumplimiento normativo (por ejemplo, RGPD en España) antes de procesar datos clínicos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibrahima2222/mmbert-ade-extractor-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo hermano (`base`): https://huggingface.co/ibrahima2222/mmbert-ade-extractor-base
- Clasificador de frases: https://huggingface.co/ibrahima2222/mmbert-adverse-drug-event-base
- Código reproducible: https://github.com/ibusnowden/cookbook
- Dataset: ade-benchmark-corpus/ade_corpus_v2 (referenciado en la model card)
