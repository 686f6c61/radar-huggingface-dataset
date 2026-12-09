# Moinaknaskar/indian-contract-clause-classifier

## Resumen

El Indian contract clause classifier es un modelo de clasificación de texto basado en BERT, desarrollado por el usuario Moinaknaskar, que asigna a una cláusula contractual una de 14 categorías tipificadas (`governing_law`, `dispute_resolution`, `indemnity`, `limitation_of_liability`, `force_majeure`, `confidentiality`, `termination`, `assignment`, `intellectual_property`, `payment_and_taxes`, `notices`, `representations_warranties`, `insurance`, `boilerplate`). Parte de InLegalBERT, un BERT-base preentrenado sobre sentencias de tribunales indios, y se afina con cláusulas de contratos estadounidenses del corpus LEDGAR junto con cláusulas extraídas de contratos modelo públicos del Gobierno de la India.

El modelo aborda un problema concreto: la mayoría de los corpus de cláusulas contractuales (CUAD, LEDGAR) provienen de presentaciones ante la SEC estadounidense y no reflejan la redacción de los contratos indios (arbitraje bajo la Arbitration and Conciliation Act de 1996, tribunales en ciudades indias, stamp duty, GST, eventos de fuerza mayor "Political" y "Non-Political"). La propuesta del autor es medir con honestidad cuánto transfiere un clasificador entrenado mayoritariamente con contratos estadounidenses a contratos indios y cuánto ayudan unas pocas centenas de cláusulas indias y el preentrenamiento jurídico indio.

El resultado principal es matizado: el modelo alcanza macro-F1 de 0,782 y exactitud de 0,841 sobre contratos indios no vistos, pero una línea base de TF-IDF más regresión logística con los mismos datos obtiene 0,810 y 0,877, con intervalos de confianza solapados. El autor reconoce explícitamente que el modelo no supone una mejora clara sobre un modelo de palabras clave en ese conjunto de prueba. El repositorio ocupa 0,4 GB y acumula 37 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base), afinado para clasificacion de texto |
| Parametros totales | 109.493.006 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (BERT-base, tipicamente 512 tokens; no confirmado en la informacion) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; cuantizaciones GGUF/ONNX no publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | law-ai/InLegalBERT |
| Dataset de entrenamiento | coastalcph/lex_glue (LEDGAR) + clausulas de contratos publicos del Gobierno de India |
| Numero de etiquetas | 14 |
| Tamano del repositorio | 0,4 GB |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT-base (12 capas, 768 dimensiones ocultas, 110 M de parametros aproximadamente) inicializado desde InLegalBERT, un checkpoint preentrenado sobre sentencias de tribunales indios. Sobre esa base se añade una cabeza de clasificación lineal para las 14 etiquetas y se afina de forma supervisada. No hay indicios de RLHF, DPO ni decodificación especulativa: es un clasificador discriminativo estándar, no un modelo generativo.

El entrenamiento combina dos fuentes. Por un lado, las cláusulas de contratos estadounidenses del corpus LEDGAR (parte de LexGLUE, `coastalcph/lex_glue`). Por otro, 515 cláusulas indias de entrenamiento extraídas de contratos modelo públicos del Gobierno de la India (acuerdos de compra de energía, concesiones de residuos sólidos, concesiones de suministro de agua, acuerdos de consultoría de carreteras y un acuerdo de operación y mantenimiento hospitalario). Las etiquetas indias se derivan de los encabezados de cláusula, con una tasa de ruido estimada en torno al 5 % tras dos comprobaciones manuales de 50 cláusulas cada una (antes de las correcciones era del 16 % aproximadamente). El conjunto de prueba indio se construye a partir de familias de contratos completamente ausentes en entrenamiento, eliminando duplicados cercanos (coseno TF-IDF ≥ 0,85) tanto respecto a entrenamiento (66 eliminados) como dentro del propio test (62 eliminados), lo que deja 195 cláusulas de prueba.

## Capacidades

- Clasificación de cláusulas contractuales en 14 categorías tipificadas, una etiqueta por cláusula.
- Especialización en contratos indios: reconoce fórmulas de arbitraje, jurisdicción en ciudades indias, stamp duty, GST y fuerza mayor con subcategorías "Political" y "Non-Political".
- Manejo de cláusulas de fuerza mayor y limitación de responsabilidad, categorías que no existen en LEDGAR y que un modelo entrenado solo con datos estadounidenses no puede predecir correctamente.
- Salida de probabilidades por clase (logits + softmax), útil para umbrales de confianza y revisión humana.
- Capacidad multilingüe: únicamente inglés; no se documenta soporte de hindi ni de otras lenguas indias.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking: es un clasificador, no un modelo generativo.
- No tiene capacidades de visión, audio ni generación de texto libre.

## Casos de uso

- Triaje de contratos en despachos jurídicos: el modelo clasifica cada cláusula de un contrato entrante para que el revisor humano localice rápidamente indemnizaciones, limitaciones de responsabilidad o cláusulas de terminación, reduciendo el tiempo de revisión inicial. Es adecuado porque la tarea es de etiquetado cerrado y el coste de un error se mitiga con revisión posterior.
- Extracción de metadatos en gestores documentales: integrar el clasificador en un pipeline de ingesta para etiquetar automáticamente cláusulas y alimentar un índice de búsqueda o un repositorio contractual, aprovechando que el modelo es pequeño (0,4 GB) y se ejecuta en CPU.
- Detección de cláusulas de riesgo en contratos de concesión pública: identificar `limitation_of_liability`, `indemnity` y `force_majeure` en plantillas de concesiones de infraestructura, un dominio donde el autor documenta que los contratos reutilizan redacción de plantilla y el solapamiento léxico es una señal fuerte.
- Preprocesado para modelos generativos posteriores: usar la clasificación para segmentar un contrato y enviar solo las cláusulas relevantes a un LLM de contexto largo, reduciendo coste y ruido en la fase de generación de resúmenes o de preguntas y respuestas.
- Investigación empírica sobre transferencia entre jurisdicciones: el modelo y su evaluación sirven como referencia reproducible para estudiar cuánto transfieren los corpus estadounidenses (LEDGAR, CUAD) a contratos indios y cuánto aporta el preentrenamiento jurídico local.
- Filtrado y control de calidad en anotación: aplicar el clasificador como preetiquetador en una herramienta de anotación humana, con umbral de confianza, para acelerar el etiquetado de nuevas cláusulas y detectar discrepancias entre el encabezado y el contenido.
- Monitorización de contratos en producción: clasificar cláusulas de nuevas versiones de un contrato para detectar cambios en secciones críticas (por ejemplo, modificaciones en `termination` o `payment_and_taxes`) entre revisiones.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. El conjunto de prueba indio contiene 195 cláusulas de familias de contratos ausentes en entrenamiento; los intervalos de confianza al 95 % provienen de 1.000 remuestreos bootstrap.

| Modelo | Datos de entrenamiento | Macro-F1 test indio (IC 95 %) | Exactitud test indio | Macro-F1 LEDGAR | ECE test indio |
|---|---|---|---|---|---|
| TF-IDF + regresion logistica | ledgar_only | 0,641 (0,529–0,688) | 0,713 | 0,962 | 0,128 |
| TF-IDF + regresion logistica | ledgar+india | 0,810 (0,695–0,853) | 0,877 | 0,961 | 0,099 |
| law-ai/InLegalBERT | ledgar_only | 0,676 (0,569–0,716) | 0,703 | 0,972 | 0,201 |
| law-ai/InLegalBERT (modelo final) | ledgar+india | 0,782 (0,685–0,831) | 0,841 | 0,969 | 0,111 |

Hallazgos adicionales reportados: añadir 515 cláusulas indias eleva el macro-F1 indio en 0,107 para InLegalBERT y 0,169 para TF-IDF, y la exactitud en 0,138 y 0,164 respectivamente, sin degradar el rendimiento en LEDGAR (0,972 → 0,969). El escalado de temperatura ajustado en validación estadounidense (T = 1,168) solo reduce el error de calibración indio de 0,124 a 0,111. Puntos débiles documentados: `limitation_of_liability` obtiene F1 de 0,000 (3 cláusulas de prueba, sin ejemplos en LEDGAR) y `notices` tiene precisión de 0,400. De los 31 errores de prueba leídos manualmente, 10 fueron errores del modelo, 6 errores de etiqueta, 2 contaminaciones de texto por extracción de PDF y 2 casos genuinamente ambiguos. No se probó si el preentrenamiento jurídico indio aporta ventaja frente a bert-base o LEGAL-BERT.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4–0,5 GB en fp32 para los 109,5 M de parámetros, más el overhead del runtime; en la práctica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada. Funciona en CPU para volúmenes moderados; una RTX 4090, A100 o H100 solo aportan ventaja en throughput por lotes grandes.
- Cabe en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en entornos sin GPU.
- Opciones de despliegue: transformers con PyTorch, Text Embeddings Inference (el modelo está marcado como compatible con endpoints), ONNX Runtime si se exporta, y FastAPI o similares para servir la cabeza de clasificación. No se publican pesos GGUF para llama.cpp ni Ollama, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al ser un BERT-base, se espera del orden de milisegundos por cláusula en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 test indio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indian contract clause classifier (este modelo) | 109,5 M | no disponible | 0,782 | MIT | Hugging Face, 37 descargas |
| TF-IDF + regresion logistica (linea base del autor) | no aplica | no aplica | 0,810 | no disponible | Codigo en GitHub del autor |
| law-ai/InLegalBERT (sin afinar) | ~110 M | 512 tokens (BERT-base) | 0,676 (solo LEDGAR) | no disponible en la informacion | Hugging Face |
| LEGAL-BERT (BERT-base juridico) | ~110 M | 512 tokens | no evaluado en el test indio | no disponible en la informacion | Hugging Face |

La comparación más relevante es interna al propio proyecto: el modelo final no supera de forma estadísticamente significativa a la línea base TF-IDF con los mismos datos, y el autor no evaluó variantes con bert-base ni LEGAL-BERT, por lo que no puede atribuirse la mejora al preentrenamiento jurídico indio.

## Limitaciones y advertencias

- El modelo no supera claramente a una línea base TF-IDF más regresión logística en el conjunto de prueba indio (0,782 frente a 0,810 de macro-F1, con intervalos solapados); el autor lo declara explícitamente.
- Conjunto de prueba pequeño (195 cláusulas, varias categorías con menos de 10 ejemplos), lo que limita la potencia estadística para separar modelos.
- `limitation_of_liability` obtiene F1 de 0,000 por falta de ejemplos en LEDGAR y solo 3 cláusulas de prueba; `notices` tiene precisión de 0,400.
- Ruido de etiqueta estimado en torno al 5 % en los datos indios, derivado de usar encabezados de cláusula como etiqueta.
- Errores de extracción de PDF documentados: texto de una cláusula vecina puede colarse en otra.
- Probabilidades sobre cláusulas indias algo sobreconfiadas: el escalado de temperatura ajustado en datos estadounidenses no corrige del todo la calibración (ECE 0,111).
- Sesgo de dominio: entrenado con contratos modelo públicos del Gobierno de la India y presentaciones estadounidenses; el rendimiento en contratos privados, en otras jurisdicciones o en lenguas distintas del inglés no está evaluado.
- Solo inglés; sin soporte de hindi ni de otras lenguas indias.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea silenciosa: conviene usar umbrales de confianza y revisión humana en producción.
- Licencia MIT, que permite uso comercial, pero el autor no ofrece garantías sobre la exactitud en dominios no evaluados; verificar la procedencia de los datos de entrenamiento si se redistribuye.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Moinaknaskar/indian-contract-clause-classifier
- Modelo base InLegalBERT: https://huggingface.co/law-ai/InLegalBERT
- Dataset de cláusulas indias (metadatos): https://huggingface.co/datasets/Moinaknaskar/indian-contract-clauses
- Dataset LexGLUE (LEDGAR): https://huggingface.co/datasets/coastalcph/lex_glue
- Código y evaluación completa: https://github.com/MoinakNaskar/indian-contract-clause-classifier
