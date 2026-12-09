# davidmelash/modern_liberta_large_w2048_v7_2026-10-09_r5_s43

## Resumen

Modern-liberta-large-w2048-v7 es un modelo de reconocimiento de entidades nombradas (NER) especializado en la detección de datos personales (PII) en resoluciones judiciales ucranianas. Lo desarrolla davidmelash como un fine-tuning de ModernBERT-large sobre el checkpoint Goader/modern-liberta-large, y su propósito es permitir la anonimización o pseudonimización automática de sentencias antes de su publicación, etiquetando nombres, direcciones, identificadores y otra información personal según las cuatro categorías que emplean los tribunales ucranianos.

El modelo cuenta con 409,8 millones de parámetros y una ventana de 2.048 tokens, y se ha entrenado exclusivamente con datos sintéticos: 16.067 resoluciones publicadas cuyos marcadores de posición se rellenaron con valores ficticios, evitando así el uso de datos personales reales durante el entrenamiento. Está pensado para ejecutarse en CPU sin GPU, lo que facilita su despliegue en entornos con recursos limitados.

Su relevancia actual radica en la combinación de un rendimiento alto en la tarea (F1 macro relajado de 0,9568 sobre un conjunto de prueba de 240 resoluciones) con una licencia MIT permisiva y una arquitectura ModernBERT que soporta contextos largos. El autor señala que, dentro de su familia de modelos v7, los modelos RoBERTa-base igualan el F1 relajado y son unas 2,5 veces más rápidos en CPU, por lo que recomienda esa alternativa para producción, reservando este modelo cuando se priorice la precisión estricta de fronteras.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atención de contexto largo) |
| Parámetros totales | 409.799.689 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (ventana de entrenamiento) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | ucraniano (uk) |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio de 1,6 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT-large adaptado a token-classification, construido sobre el checkpoint Goader/modern-liberta-large y con el tokenizador SentencePiece de LiBERTa incluido como código personalizado (requiere `trust_remote_code=True` y el paquete `sentencepiece`). La tarea se formula como etiquetado BIO con cuatro tipos de entidad: ОСОБА (persona), АДРЕСА (dirección), НОМЕР (número identificador) e ІНФОРМАЦІЯ (otra información identificativa). El entrenamiento se realizó sobre ventanas de 2.048 tokens.

Los datos de entrenamiento proceden de 16.067 resoluciones judiciales publicadas del conjunto lang-uk/court-decisions-uk, cuyos marcadores de posición de anonimización se rellenaron con valores sintéticos, de modo que el modelo nunca vio datos personales reales. No se detalla en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en tareas de etiquetado). La innovación principal es el uso de datos sintéticos para evitar problemas de privacidad en el propio corpus de entrenamiento, junto con la ventana de 2.048 tokens que cubre documentos judiciales completos sin truncamiento agresivo.

## Capacidades

- Detección de entidades de tipo persona (ОСОБА) en cualquier forma y caso gramatical, incluidas iniciales y abreviaturas.
- Detección de direcciones (АДРЕСА) de residencia, estancia o propiedad.
- Detección de identificadores personales (НОМЕР): número de contribuyente (РНОКПП/ІПН), pasaporte o tarjeta de identidad, teléfono, IBAN, tarjeta bancaria, matrícula de vehículo, VIN, número de unidad militar y número de procedimiento de ejecución.
- Detección de otra información identificativa (ІНФОРМАЦІЯ): fecha de nacimiento o defunción, correo electrónico, URL, alias en redes sociales y nombre de unidad militar demandada.
- Etiquetado BIO con distinción de fronteras de entidad (B- e I-).
- Procesamiento de documentos largos mediante ventanas de 2.048 tokens.
- Ejecución en CPU sin necesidad de GPU.
- No soporta tool calling, agentes, visión ni audio: es un modelo exclusivamente de token-classification.

## Casos de uso

- Anonimización de resoluciones judiciales antes de su publicación: el modelo detecta nombres, direcciones e identificadores en el texto completo y permite sustituirlos por marcadores de posición, cumpliendo con las convenciones del registro judicial ucraniano.
- Pseudonimización de expedientes en bufetes y juzgados: se puede integrar en un pipeline previo al archivado para reemplazar datos personales por seudónimos consistentes, aprovechando la distinción entre las cuatro categorías.
- Cumplimiento normativo de protección de datos: en organismos que publican documentación legal, el modelo sirve como capa de verificación automática que marca posibles PII antes de la revisión humana.
- Redacción de documentos legales para terceros: al procesar contratos o sentencias que se comparten con investigadores, el modelo permite eliminar datos identificativos manteniendo la estructura del texto.
- Construcción de corpus de investigación: para liberar datasets de resoluciones judiciales con fines académicos, el modelo facilita la desidentificación masiva sin exponer a personas reales.
- Auditoría de textos ya publicados: permite detectar fugas de datos personales en documentos que deberían haber sido anonimizados, comparando las entidades detectadas con los marcadores presentes.
- Preprocesamiento en pipelines de NLP legal: como paso previo a tareas de clasificación o extracción sobre sentencias, el modelo limpia el texto de PII para evitar sesgos y problemas de privacidad en etapas posteriores.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de prueba de pseudonimización de resoluciones judiciales ucranianas (240 resoluciones). No verificados de forma independiente.

| Métrica | Valor |
|---|---|
| F1 macro (relajado, IoU >= 0,5) | 0,9568 |
| Precisión macro (relajado) | 0,9789 |
| Recall macro (relajado) | 0,9373 |
| F1 macro (estricto, fronteras exactas) | 0,9208 |
| F1 ОСОБА (relajado) | 0,9961 |
| F1 АДРЕСА (relajado) | 0,9673 |
| F1 НОМЕР (relajado) | 0,9821 |
| F1 ІНФОРМАЦІЯ (relajado) | 0,8818 |

El autor indica además que solo 15 de las 864 personas del conjunto de prueba conservan alguna mención de su nombre sin enmascarar, y que las 240 resoluciones (1,4 millones de caracteres) se procesan en unos 5 minutos con PyTorch en la CPU de un portátil.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 409,8 millones de parámetros en fp32 los pesos ocupan aproximadamente 1,6 GB, y en fp16 alrededor de 0,8 GB.
- GPU recomendadas: no se especifican; el modelo está diseñado para funcionar en CPU, por lo que cualquier GPU consumer (RTX 3060, RTX 4090) sería más que suficiente si se desea acelerar.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del modelo.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `sentencepiece`; el pipeline de token-classification funciona para pruebas, aunque para spans exactos se recomienda leer los offsets de SentencePiece y procesar en ventanas de 2.048 tokens.
- Latencia y throughput: aproximadamente 5 minutos para 1,4 millones de caracteres en CPU de portátil con PyTorch; no se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 macro (relajado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modern_liberta_large_w2048_v7 (este) | 409,8 M | 2.048 | 0,9568 | MIT | Hugging Face |
| ukrainian-pii-ner-roberta-base | no disponible | no disponible | dentro de 0,011 del macro F1 de este modelo | MIT (según el autor) | Hugging Face |
| Otros modelos v7 de la familia | no disponible | no disponible | dentro de 0,011 del macro F1 de este modelo | MIT (según el autor) | Hugging Face |

El autor indica que todos los modelos v7 puntúan dentro de 0,011 de F1 macro entre sí, dentro del ruido del conjunto de prueba, y que los RoBERTa-base son unas 2,5 veces más rápidos en CPU. No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente con datos sintéticos; su comportamiento sobre resoluciones reales con patrones no representados en el corpus sintético puede degradarse.
- El rendimiento se ha evaluado sobre un único conjunto de prueba de 240 resoluciones; no hay validación independiente ni resultados en otros dominios legales.
- La etiqueta ІНФОРМАЦІЯ presenta el F1 más bajo (0,8818), por lo que es la categoría con mayor riesgo de omisiones.
- El tokenizador SentencePiece no devuelve offsets de caracteres, lo que puede provocar que el pipeline divida entidades en fragmentos y devuelva `start`/`end` como `None`; para spans exactos hay que implementar la lógica de offsets manualmente.
- Solo soporta ucraniano; no es multilingüe.
- La ventana de 2.048 tokens obliga a trocear documentos más largos, con el riesgo de perder entidades que crucen los límites de ventana.
- Riesgo de alucinación bajo por ser un modelo de etiquetado, pero puede producir falsos positivos en nombres de instituciones o números que no son datos personales.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad para cumplimiento normativo; la revisión humana sigue siendo necesaria en producción.
- El repositorio incluye código personalizado, lo que exige `trust_remote_code=True` y revisar dicho código antes de desplegarlo en entornos sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidmelash/modern_liberta_large_w2048_v7_2026-10-09_r5_s43
- Modelo base: https://huggingface.co/Goader/modern-liberta-large
- Modelo recomendado por el autor (RoBERTa-base): https://huggingface.co/davidmelash/ukrainian-pii-ner-roberta-base
- Repositorio GitHub (código, generador de datos y evaluación): https://github.com/EnderLancer/anonimimizer
- Dataset de resoluciones judiciales: https://huggingface.co/datasets/lang-uk/court-decisions-uk
