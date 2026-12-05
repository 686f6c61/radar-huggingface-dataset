# LukasKunhardt/german-clinical-deid-base

## Resumen

LukasKunhardt/german-clinical-deid-base es un clasificador de tokens (token classification) especializado en la desidentificación de texto clínico en alemán. Detecta nombres de pacientes, médicos y familiares, fechas, edades, direcciones, teléfonos, correos electrónicos, identificadores y profesiones, de modo que esos datos puedan redactarse antes de reutilizar historiales o cartas clínicas. Lo desarrolla Lukas Kunhardt y deriva del modelo base deepset/gbert-base mediante destilación desde su hermano mayor, LukasKunhardt/german-clinical-deid (335M parámetros). Este modelo conserva la misma tarea y las mismas 18 categorías de entidad con solo 109M parámetros.

El modelo resuelve un problema práctico de cumplimiento normativo: la anonimización de datos personales y de salud (PII/PHI) en documentación clínica alemana, un dominio donde los modelos NER genéricos fallan con frecuencia. Su relevancia actual radica en que ofrece una tasa de fugas competitiva con modelos casi tres veces más grandes, y en que se distribuye también en ONNX (fp32, fp16 e int8) para ejecutarse en el navegador y en Node mediante transformers.js. La licencia MIT facilita su integración en productos comerciales.

Arquitectura BERT (encoder transformer) con 109.351.699 parámetros, entrenada sobre el corpus sintético LukasKunhardt/synthetic-german-clinical-letters y evaluada sobre cartas reales de GraSCCo y notas sintéticas de MDeID. El modelo está pensado para alemán; su rendimiento en otros idiomas es notablemente inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), derivado de deepset/gbert-base por destilación |
| Parametros totales | 109.351.699 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16 e int8 (ONNX); safetensors en precisión completa |
| Idiomas soportados | de (principal); en, es, fr, it, nl, pt con rendimiento degradado |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (model.onnx 438 MB, model_fp16.onnx 219 MB, model_quantized.onnx 183 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 109M parámetros con cabeza de clasificación de tokens, construido sobre deepset/gbert-base. Se obtuvo por destilación desde el modelo grande german-clinical-deid (335M), manteniendo las 18 categorías de entidad del original. La tarea es etiquetado BIO a nivel de token, con agregación posterior de spans.

El entrenamiento utiliza el dataset sintético LukasKunhardt/synthetic-german-clinical-letters. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del corpus, ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un modelo de clasificación). La innovación destacable no está en la arquitectura sino en la estrategia de despliegue: el autor publica tres variantes ONNX y valida que la versión int8 conserva la cabeza clasificadora y los embeddings en precisión completa, lo que mantiene la calidad en alemán (F1 de caracteres 0.951 frente a 0.952 del fp32 en datos de desarrollo). Además, el modelo expone un umbral de decisión de 0.01 almacenado en `config.json`, pensado para maximizar la redacción (prioriza evitar fugas sobre la precisión).

## Capacidades

- Detección de entidades de tipo PII/PHI en texto clínico alemán: nombres (paciente, médico, familiar, otra persona, título, iniciales de usuario), fechas, edades, calle, código postal, ciudad, hospital, teléfono, fax, correo electrónico, URL, identificadores y profesiones.
- Clasificación de tokens con 18 tipos de entidad, agregables en spans mediante `aggregation_strategy="simple"` y `stride=128`.
- Umbral de decisión configurable (0.01 en `config.json`) para priorizar la redacción agresiva y minimizar fugas.
- Ejecución en navegador y Node mediante transformers.js con las variantes ONNX (fp32, fp16, int8).
- Integración con Presidio y spaCy a través del paquete auxiliar `german-clinical-deid`.
- Capacidad multilingüe limitada: funciona en en, es, fr, it, nl y pt, pero con tasas de fuga muy superiores a las del alemán.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de clasificación, no generativo.

## Casos de uso

- Anonimización de cartas clínicas antes de archivarlas o compartirlas: el modelo detecta nombres, fechas y direcciones en el texto alemán y permite sustituirlos por marcadores; su umbral de 0.01 reduce las fugas a 1 de cada 41 cartas de GraSCCo.
- Preparación de datasets de investigación: se puede ejecutar sobre grandes volúmenes de notas clínicas para eliminar PII antes de publicar corpus o entrenar otros modelos, con la ventaja de que el int8 (183 MB) permite procesar en entornos con recursos limitados.
- Desidentificación en el navegador: mediante transformers.js y el archivo int8, una aplicación web puede redactar texto clínico localmente sin enviar datos a un servidor, lo que facilita el cumplimiento del RGPD.
- Integración en pipelines de Presidio o spaCy: el paquete `german-clinical-deid` expone `Deidentifier(...).redact(text)`, lo que permite incorporar la redacción como paso previo en flujos de NLP clínico existentes.
- Filtrado previo a la indexación de historiales: antes de almacenar documentos en un sistema de búsqueda o en un RAG, el modelo puede marcar y redactar los spans sensibles para evitar que la PII quede expuesta en los índices.
- Auditoría de cumplimiento: ejecutar el modelo sobre muestras de documentos para estimar la tasa de fugas y documentar el grado de anonimización alcanzado, usando las métricas de la model card como referencia.
- Procesamiento por lotes en servidores sin GPU: al ser un modelo de 109M parámetros con variantes ONNX, puede ejecutarse en CPU con latencia aceptable para volúmenes moderados de documentos.

## Benchmarks y rendimiento

Resultados publicados por el autor. F1 de caracteres sobre las 41 cartas de test de GraSCCo; fuga = documento donde un nombre, ID, teléfono, fax, correo o calle queda redactado menos de la mitad. F1 tipado estricto sobre MDeID alemán (402 notas sintéticas).

| Modelo y lectura | Tamano | GraSCCo char F1 | GraSCCo con fuga | MDeID de con fuga | MDeID de strict typed F1 |
|---|---|---|---|---|---|
| Este modelo, umbral 0.01 (semilla 42) | 109M | 0.948 | 1 / 41 | 11.2 % | 0.439 |
| Este modelo, umbral 0.01, media de 3 semillas | 109M | 0.944 | 1 / 41 | 12.0 % | 0.437 |
| Este modelo, pipeline simple | 109M | 0.975 | 2 / 41 | 29.1 % | no medido |
| german-clinical-deid (large), umbral 0.01 | 335M | 0.960 | 2 / 41 | 11.7 % | 0.475 |
| german-clinical-deid (large), pipeline simple | 335M | 0.980 | 3 / 41 | 21.9 % | no medido |
| Ibrahimbaroud/personal-information-detection-german | 109M | 0.973 | 5 / 41 | 78.6 % | 0.300 |
| Horizon-Labs/pii-redactor-base | 308M | 0.832 | 8 / 41 | 23.4 % | 0.363 |

Rendimiento por idioma en MDeID (porcentaje de notas con fuga, umbral 0.01):

| Lectura | de | en | es | fr | it | nl | pt | los 7 |
|---|---|---|---|---|---|---|---|---|
| Umbral 0.01 | 11.2 % | 16.8 % | 23.0 % | 18.0 % | 16.8 % | 30.1 % | 22.1 % | 19.7 % |

En datos de desarrollo, la variante int8 obtiene F1 de caracteres 0.951 frente a 0.952 del fp32 en 22 cartas de GraSCCo (sin fugas en ninguna), 0.948 frente a 0.949 en 501 cartas de SPARCLING (21 fugas en ambas) y 0.946 frente a 0.948 en 235 notas de MDeID (20 frente a 21 fugas). PyTorch, `onnx/model.onnx` y `onnx/model_fp16.onnx` producen las mismas métricas de F1 y fugas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0.45 GB en fp32, 0.22 GB en fp16 y 0.18 GB en int8 para los pesos; el consumo real de inferencia añade memoria para activaciones y batch.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en RTX 3060, RTX 4090, A100 y H100 sin problemas. El modelo es lo bastante pequeño para ejecutarse en CPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos de gama baja; la variante int8 está pensada para navegador.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js (navegador y Node), el paquete `german-clinical-deid`, y potencialmente vLLM o TGI para servir clasificación de tokens (no confirmado en la model card).
- Latencia y throughput: no disponibles en la información proporcionada. El tamaño reducido sugiere procesamiento rápido en CPU y GPU, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GraSCCo char F1 | MDeID de fuga | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LukasKunhardt/german-clinical-deid-base | 109M | no disponible | 0.948 (umbral 0.01) | 11.2 % | MIT | Hugging Face, ONNX, transformers.js |
| LukasKunhardt/german-clinical-deid | 335M | no disponible | 0.960 (umbral 0.01) | 11.7 % | no disponible | Hugging Face |
| Ibrahimbaroud/personal-information-detection-german | 109M | no disponible | 0.973 | 78.6 % | no disponible | Hugging Face |
| Horizon-Labs/pii-redactor-base | 308M | no disponible | 0.832 | 23.4 % | no disponible | Hugging Face |

El modelo base iguala en tasa de fuga al modelo grande (11.2 % frente a 11.7 %) con un tercio de los parámetros, y supera claramente a las alternativas de tamaño similar en la métrica de fugas, aunque su F1 de caracteres es ligeramente inferior al de Ibrahimbaroud. La licencia MIT y las variantes ONNX le dan una ventaja de despliegue frente a los competidores.

## Limitaciones y advertencias

- El modelo está entrenado para alemán; en otros idiomas las tasas de fuga aumentan notablemente (30.1 % en neerlandés, 23.0 % en español), por lo que no debe usarse como desidentificador multilingüe sin validación.
- La lectura por defecto del pipeline (`aggregation_strategy="simple"`) prioriza la precisión y deja más fugas (29.1 % en MDeID alemán) que la lectura con umbral 0.01; para producción se recomienda esta última o el paquete `german-clinical-deid`.
- Riesgo de fuga residual: incluso con el umbral óptimo, 1 de cada 41 documentos de GraSCCo y el 11.2 % de las notas de MDeID presentan alguna fuga; no es un sistema de anonimización garantizada.
- Riesgo de alucinación de entidades: al ser un clasificador, puede marcar como PII fragmentos que no lo son, lo que provoca redacción excesiva; conviene revisar los falsos positivos en dominios distintos del clínico.
- Sesgos: no se documentan sesgos específicos, pero al entrenarse con datos sintéticos puede no generalizar a variantes dialectales, formatos de carta no vistos o jerga clínica regional.
- Restricciones de licencia: MIT permite uso comercial, pero el autor no ofrece garantías sobre el cumplimiento normativo; la responsabilidad de validar la anonimización recae en el implementador.
- No se han publicado datos sobre longitud de contexto máxima; para documentos largos debe aplicarse ventaneo con `stride`.
- La variante int8 no se evaluó en los conjuntos de test de GraSCCo ni MDeID, solo en datos de desarrollo, por lo que su comportamiento en producción puede diferir ligeramente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LukasKunhardt/german-clinical-deid-base
- Modelo grande hermano: https://huggingface.co/LukasKunhardt/german-clinical-deid
- Modelo base: https://huggingface.co/deepset/gbert-base
- Dataset sintético: https://huggingface.co/datasets/LukasKunhardt/synthetic-german-clinical-letters
- Código y paquete auxiliar: https://github.com/lukaskunhardt/german-clinical-deid
- GraSCCo (corpus de evaluación): https://zenodo.org/records/11502329
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
- Paper referenciado (arXiv:2603.08879): https://arxiv.org/abs/2603.08879
