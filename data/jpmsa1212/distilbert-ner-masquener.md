# JPMSA1212/distilbert-ner-masquener

## Resumen

distilbert-ner-masquener es un modelo de reconocimiento de entidades nombradas (NER) derivado de Davlan/distilbert-base-multilingual-cased-ner-hrl, afinado por el autor JPMSA1212 para detectar nombres de personas, lugares y organizaciones en documentos de Costa de Marfil y Francia. Su propósito es servir como capa de anonimización de datos personales (PII) que se ejecuta directamente en el navegador antes de que un texto se envíe a un asistente de IA, de modo que la información sensible se enmascare en el cliente y nunca abandone el dispositivo.

El modelo conserva la arquitectura DistilBERT multilingüe en cased de su base (134,7 millones de parámetros) y se distribuye exclusivamente en formato ONNX cuantizado a 8 bits (135 MB), compatible con transformers.js. Mantiene las mismas etiquetas y tokenizador que el modelo de partida, lo que permite sustituirlo sin cambios en el código de integración. La versión actual es la v5, publicada en noviembre de 2026; la v1 sigue accesible en la revisión `17efe1a7`.

La relevancia del modelo reside en su enfoque de privacidad por diseño: se entrenó únicamente con frases sintéticas generadas a partir de listas públicas (sin datos personales reales) y se evaluó sobre documentos administrativos reales no publicados. Frente a su modelo de referencia, mejora la proporción de nombres completamente enmascarados del 67,8 % al 83,9 % en documentos marfileños reales, manteniendo el rendimiento en los corpus multilingües de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT) |
| Parametros totales | 134.741.001 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de DistilBERT, típicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | ONNX int8 (q8); la v1 dispone además de pesos PyTorch |
| Idiomas soportados | fr, en, es, nl, de, it, pt, ar, zh, lv |
| Licencia | AFL-3.0 |
| Formato de pesos | ONNX (v5); ONNX y PyTorch (v1) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tuning) de Davlan/distilbert-base-multilingual-cased-ner-hrl, un DistilBERT multilingüe con vocabulario cased y 134,7 millones de parámetros. La tarea es token-classification con las etiquetas O, B-/I-PER, B-/I-ORG, B-/I-LOC y B-/I-DATE; el modelo no predice fechas (tampoco lo hacía su base), que deben cubrirse con reglas aparte. Se distribuye en ONNX cuantizado a enteros de 8 bits, con el mismo tokenizador y esquema de etiquetas que la versión ONNX de Xenova del modelo base, lo que facilita el reemplazo directo.

El entrenamiento empleó 60.000 frases: 20.000 frases inventadas para Costa de Marfil, Francia y ejemplos sin nombres en seis idiomas, construidas a partir de aproximadamente 230 plantillas (cartas, formularios, tablas, correos, mensajes, peticiones a un asistente) rellenadas con listas públicas (data.gouv.ci, OpenStreetMap, Insee, Code officiel géographique, Wikidata e instituciones escritas a mano). Las personas se generan combinando nombres y apellidos aislados de forma aleatoria, sin ningún nombre completo real. Las otras 40.000 frases son de revisión (CoNLL 2002/2003 en, es, nl y WikiANN en 10 idiomas) con etiquetas sustituidas por las predicciones del modelo de partida, una destilación destinada a evitar el olvido catastrófico. Se entrenó durante 3 épocas con tasa de aprendizaje 2e-5, lotes de 32 y una GPU T4 en Kaggle, conservando la mejor pasada según pérdida de validación. No se usaron datos personales reales en el entrenamiento.

## Capacidades

- Reconocimiento de entidades nombradas de tipo persona (PER), organización (ORG) y lugar (LOC) en texto multilingüe.
- Detección específica de entidades en documentos administrativos de Costa de Marfil y Francia: formularios, documentos multilínea, texto en mayúsculas, iniciales y formas jurídicas (SARL, GmbH, S.p.A., etc.).
- Enmascaramiento de PII orientado a privacidad: pensado para ejecutarse en el navegador mediante transformers.js antes de enviar texto a un servicio externo.
- Manejo de frases sin entidades: la v5 deja intactas el 67 % de las frases sin nombres en seis idiomas (frente al 53 % del modelo de referencia).
- Capacidad multilingüe heredada de la base: francés, inglés, español, neerlandés, alemán, italiano, portugués, árabe, chino y letón.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento; es un modelo exclusivamente de etiquetado de tokens.

## Casos de uso

- Anonimización en el navegador antes de consultar a un asistente de IA: el modelo se ejecuta con transformers.js y ONNX q8 (135 MB) en el cliente, enmascara nombres, organizaciones y lugares y solo después se envía el texto al servicio, reduciendo la exposición de PII.
- Tratamiento de documentos administrativos marfileños y franceses: con una tasa de enmascaramiento completo del 83,9 % en documentos reales, es adecuado para preprocesar expedientes, formularios y correspondencia antes de su archivado o análisis.
- Cumplimiento de protección de datos en pipelines de ingesta: integrado como paso previo a un OCR o a un sistema de gestión documental, permite redactar PII de forma automática en flujos con normativa tipo RGPD.
- Procesamiento de formularios y documentos en mayúsculas: la v5 mejora del 25 % al 53 % el enmascaramiento en documentos en capitales y del 58 % al 89 % en formatos NOM Prénom con iniciales, útil en registros civiles y bases de datos administrativas.
- Detección de formas jurídicas en textos empresariales: con un 89 % de acierto en formas como SARL o GmbH, sirve para identificar organizaciones en contratos, facturas y registros mercantiles.
- Preprocesado para modelos de lenguaje en producción: al ser un modelo pequeño y cuantizado, puede actuar como filtro de privacidad de baja latencia delante de un LLM, sin requerir GPU dedicada.
- Análisis de corpus multilingües: mantiene F1 de 0,896 en CoNLL 2002/2003 (en, es, nl) y 0,436 en MasakhaNER 2.0, por lo que puede emplearse en tareas NER generales en los diez idiomas soportados.

## Benchmarks y rendimiento

Los resultados publicados comparan la v5 con el modelo de referencia medido con el mismo código sobre la versión ONNX cuantizada.

| Conjunto | Referencia | v5 |
|---|---|---|
| Documentos administrativos marfileños reales (25) · nombres totalmente enmascarados | 67,8 % | 83,9 % |
| · precisión del enmascaramiento | 73,4 % | 81,9 % |
| · F1 estricto, personas / lugares | 0,40 / 0,60 | 0,57 / 0,70 |
| Frases sintéticas marfileñas (nombres no vistos), F1 | 0,470 | 0,705 |
| Frases sintéticas francesas, F1 | 0,668 | 0,883 |
| Frases sin ningún nombre (seis idiomas), intactas | 53 % | 67 % |
| CoNLL 2002/2003 (en, es, nl), F1 medio | 0,896 | 0,896 |
| MasakhaNER 2.0 (20 idiomas africanos), F1 medio | 0,439 | 0,436 |
| WikiANN (10 idiomas, etiquetas automáticas), F1 medio | 0,560 | 0,563 |

Casos difíciles escritos a mano (21 familias de 50 frases, proporción de nombres enmascarados):

| Familia | Referencia | v5 |
|---|---|---|
| Nombres que también son palabras (Prudence, Bienvenu…) | 82 % | 98 % |
| NOM Prénom, iniciales (K. Brou, M.-L. Kassi) | 58 % | 89 % |
| Documentos en mayúsculas | 25 % | 53 % |
| Formas jurídicas (SARL, GmbH, S.p.A.…) | 67 % | 89 % |
| Servicios internos, frases intactas | 15 / 50 | 34 / 50 |

El control de aceptación incluye 62 medidas bloqueantes con comparación aparcada por bootstrap y corrección de Holm; no hubo fallos y sí dos alertas no bloqueantes (precisión en direcciones con referencias, −6 puntos; calles con nombre de persona, −4 puntos).

## Requisitos de hardware

- El artefacto principal es ONNX int8 de 135 MB, por lo que la inferencia en CPU es viable con un consumo de memoria en torno a 200-400 MB, apto para navegador y dispositivos de gama media.
- No requiere GPU: está diseñado para ejecutarse en el cliente con transformers.js; en servidor puede correr en CPU con onnxruntime.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.), aunque no es necesario para su tamaño.
- Opciones de despliegue: transformers.js en navegador, onnxruntime en Python (ver `masquener/onnx_ner.py` en el repositorio MasqueNER) y pesos PyTorch de la v1 para frameworks clásicos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| distilbert-ner-masquener (v5) | 134,7 M | no disponible | 10 | AFL-3.0 | ONNX int8 |
| Davlan/distilbert-base-multilingual-cased-ner-hrl (base) | 134,7 M (misma arquitectura) | no disponible | multilingüe | no disponible en la información | PyTorch / ONNX |
| Xenova/distilbert-base-multilingual-cased-ner-hrl | 134,7 M (misma arquitectura) | no disponible | multilingüe | no disponible en la información | ONNX |

La comparación de rendimiento entre el modelo y su base está recogida en la sección de benchmarks: la v5 supera a la referencia en documentos marfileños y franceses y mantiene resultados equivalentes en CoNLL, MasakhaNER y WikiANN.

## Limitaciones y advertencias

- El modelo enmascara a veces palabras ordinarias por error en determinados contextos, según reconoce la propia model card.
- No predice fechas: la etiqueta DATE existe pero el modelo no la emite (igual que su base); deben usarse reglas adicionales.
- La v5 solo se distribuye en ONNX; los pesos PyTorch únicamente están disponibles en la v1 (revisión `17efe1a7`).
- Riesgo de alucinación de entidades: puede marcar como PER, ORG o LOC fragmentos que no lo son, con impacto directo en la precisión del enmascaramiento (81,9 % en documentos reales).
- Rendimiento limitado en idiomas africanos distintos del francés: F1 medio de 0,436 en MasakhaNER 2.0, inferior al de los corpus CoNLL.
- Entrenado solo con datos sintéticos; aunque se evaluó sobre documentos reales, la distribución de estos puede diferir de la de producción.
- Licencia AFL-3.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y de distribución del código fuente modificado antes de integrarlo en un producto.
- Al ser un modelo pequeño y cuantizado, no debe emplearse para tareas generativas ni de razonamiento; su alcance es exclusivamente el etiquetado de tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JPMSA1212/distilbert-ner-masquener
- Modelo base: https://huggingface.co/Davlan/distilbert-base-multilingual-cased-ner-hrl
- Versión ONNX del modelo base: https://huggingface.co/Xenova/distilbert-base-multilingual-cased-ner-hrl
- Repositorio MasqueNER: https://github.com/jpsangare/MasqueNER
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
