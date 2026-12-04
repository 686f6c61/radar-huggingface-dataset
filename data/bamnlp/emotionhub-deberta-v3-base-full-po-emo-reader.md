# bamnlp/emotionhub-deberta-v3-base-full-po-emo-reader

## Resumen

El modelo `emotionhub-deberta-v3-base-full-po-emo-reader` es un clasificador de emociones multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) para la plataforma emotionanalysis.de. Se construye mediante fine-tuning de `microsoft/deberta-v3-base` sobre el corpus PO-EMO, un conjunto de poemas en aleman e ingles anotados con emociones esteticas. El modelo predice seis emociones (anger, fear, joy, sadness, nostalgia, suspense) aplicando una sigmoide sobre los logits y umbrales ajustados por etiqueta.

La arquitectura subyacente es DeBERTa-v2, un transformer encoder con atencion desacoplada, y el checkpoint final contiene 184.426.758 parametros en formato safetensors con pesos en float16. El modelo esta pensado para el analisis de emociones en texto literario, especialmente poesia, donde las emociones esteticas como la nostalgia o el suspense tienen un peso que los clasificadores genericos no capturan.

Su relevancia radica en la especializacion: frente a clasificadores de emociones de dominio general, este modelo incorpora etiquetas propias del corpus PO-EMO y umbrales calibrados por clase, lo que lo hace adecuado para investigacion en humanidades digitales y analisis literario computacional. La licencia CC BY 4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (transformer encoder, base) |
| Parametros totales | 184.426.758 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de DeBERTa-v3-base; la model card usa truncation a 256) |
| Tipos de cuantizacion | no disponible (pesos publicados en float16; compatible con cuantizacion estandar via transformers) |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-base`, un transformer encoder de tipo DeBERTa-v2 con atencion desacoplada (disentangled attention) que separa el contenido y la posicion relativa de cada token en dos vectores distintos. Sobre esta base se anade una cabeza de clasificacion multi-etiqueta con seis salidas, una por emocion, y se entrena con perdida de entropia cruzada binaria independiente por etiqueta (equivalente a una sigmoide por clase).

El entrenamiento se realizo sobre el corpus PO-EMO (Haider, Eger, Kim, Klinger, Menninghaus, 2020, LREC), que anota emociones esteticas en poesia alemana e inglesa. La model card indica que el modelo se entreno con semilla 13 y que los umbrales de decision se ajustaron por etiqueta: anger 0.50, fear 0.10, joy 0.40, sadness 0.35, nostalgia 0.35, suspense 0.15. No se detalla el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO; al tratarse de un clasificador, no aplica generacion ni alineamiento por preferencias.

## Capacidades

- Clasificacion multi-etiqueta de emociones: devuelve una probabilidad independiente por cada una de las seis emociones (anger, fear, joy, sadness, nostalgia, suspense).
- Prediccion con umbrales calibrados por etiqueta, con fallback a la emocion mas probable si ninguna supera su umbral.
- Analisis de texto literario y poetico en aleman e ingles, incluyendo emociones esteticas (nostalgia, suspense) poco cubiertas por clasificadores genericos.
- Procesamiento por lotes con truncation a 256 tokens (configurable hasta 512).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder de clasificacion, no un modelo generativo.
- No tiene capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Analisis de corpus poeticos: clasificar automaticamente miles de poemas en aleman e ingles por perfil emocional, permitiendo estudios de historia literaria a escala sobre la evolucion de emociones esteticas como la nostalgia.
- Humanidades digitales: enriquecer ediciones digitales con metadatos emocionales por poema o estrofa, facilitando busquedas y visualizaciones tematicas en bibliotecas digitales.
- Investigacion en psicologia de la estetica: medir la presencia de suspense y nostalgia en corpus experimentales para contrastar hipotesis sobre la recepcion emocional de textos literarios.
- Moderacion de contenido sensible en contextos editoriales: detectar textos con carga emocional negativa (anger, fear, sadness) en flujos de publicacion de poesia o narrativa breve, derivando a revision humana.
- Filtrado y recomendacion editorial: clasificar manuscritos o poemas por tono emocional para emparejarlos con antologias, revistas o lectores afines.
- Investigacion comparada aleman-ingles: analizar diferencias interculturales en la expresion emocional literaria usando un unico modelo bilingue con etiquetas consistentes.
- Anotacion asistida: pre-etiquetar corpus para anotadores humanos, reduciendo el coste de proyectos de anotacion emocional en dominios literarios.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation macro-F1 | 0.404 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones con otros clasificadores de emociones. El unico dato de rendimiento reportado es el macro-F1 de validacion de 0.404 sobre el corpus PO-EMO.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en float16 (184 M de parametros), menos de 1 GB en float32.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso CPU son viables para lotes pequenos.
- Cabe holgadamente en GPU consumer (GTX 1660, RTX 2060 en adelante) y en CPU para inferencia por lotes.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (TEI), endpoints compatibles de Hugging Face; tambien es posible exportarlo a ONNX para inferencia optimizada.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera throughput alto (cientos o miles de textos por segundo en GPU) y latencia de milisegundos por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-full-po-emo-reader | 184 M | 512 | Clasificacion multi-etiqueta de emociones literarias (de/en) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 | Modelo base generico (encoder) | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 | Clasificacion de emociones en ingles (7 clases) | MIT | Hugging Face |

La comparativa con clasificadores de emociones de dominio general no esta disponible en la informacion proporcionada; las alternativas listadas son referencias de la misma familia o categoria, no comparaciones de rendimiento verificadas.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre poesia (corpus PO-EMO); su rendimiento en prosa, redes sociales o texto conversacional no esta validado y probablemente sea inferior.
- Macro-F1 de validacion de 0.404, moderado; algunas etiquetas con umbrales muy bajos (fear 0.10, suspense 0.15) pueden generar falsos positivos frecuentes.
- Solo soporta aleman e ingles; no cubre castellano ni otras lenguas.
- No es un modelo generativo: no puede explicar sus predicciones ni razonar sobre el texto, solo emitir probabilidades.
- Riesgo de sesgo derivado del corpus literario: la distribucion de emociones en poesia no refleja la del lenguaje cotidiano.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero exige citar los papers de los corpus de entrenamiento (PO-EMO, LREC 2020).
- El repositorio tiene muy pocas descargas (3) y ningun like en el momento de la consulta; no hay evidencia de validacion independiente por terceros.
- Los umbrales estan ajustados al corpus de validacion; en produccion conviene recalibrarlos sobre datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-full-po-emo-reader
- Plataforma del grupo: https://www.emotionanalysis.de/
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper del corpus PO-EMO: Haider, Eger, Kim, Klinger, Menninghaus (2020), "PO-EMO: Conceptualization, Annotation, and Modeling of Aesthetic Emotions in German and English Poetry", LREC.
