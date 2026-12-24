# cyttic/exp43-crnn-exp35recipe-allreal-synpunct-s43

## Resumen

exp43-crnn-exp35recipe-allreal-synpunct-s43 es un modelo de reconocimiento óptico de caracteres (OCR) para líneas de texto manuscrito hebreo, desarrollado por el autor cyttic. Se trata de una red neuronal convolucional recurrente (CRNN) con 5 bloques convolucionales y una BiLSTM de 3 capas, que totaliza 5.329.926 parámetros y emplea una cabeza CTC para la decodificación de secuencias de caracteres.

El modelo se entrenó con la receta exp35 sobre los conjuntos HHD train y test, combinando líneas reales del dataset Pinkas con un 20 % de líneas sintéticas de dígitos y puntuación por época, aumentación Mishkefet y validación cruzada sobre un 10 % de los escritores de HHD. La semilla utilizada es 43. En la mejor época (54), el modelo alcanza un CER de 0,0531 con decodificación greedy y de 0,0475 con beam search de ancho 12 más un modelo de lenguaje de caracteres.

Es relevante para desarrolladores e investigadores en OCR de escritura manuscrita hebrea que necesiten un modelo compacto (5,3 M de parámetros) desplegable en entornos con recursos limitados, con licencia CC BY-NC-SA 4.0 que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con 5 bloques convolucionales + BiLSTM de 3 capas y cabeza CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de línea, procesa imagen de línea completa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (implícito por los datasets HHD y Pinkas); no disponible como lista oficial |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

Ficheros incluidos en el repositorio: `model.safetensors`, `charset.json` (198 clases, blank 0), `results.json` y `train_log.tsv`.

## Arquitectura y entrenamiento

La arquitectura es una CRNN estándar para reconocimiento de texto en imagen: 5 bloques convolucionales que extraen características visuales de la imagen de línea manuscrita, seguidos de una BiLSTM de 3 capas que modela la secuencia de características y una capa de salida CTC con 198 clases de caracteres (índice 0 reservado para blank). El modelo tiene 5.329.926 parámetros, un tamaño muy contenido para tareas OCR.

El entrenamiento siguió la receta exp35: se usaron los conjuntos HHD train+test, SCE como función de pérdida, líneas reales del dataset Pinkas y un 20 % de líneas sintéticas de dígitos y puntuación por época. Se aplicó aumentación Mishkefet y se seleccionó la mejor época sobre el 10 % de los escritores de HHD. La semilla es 43 y la mejor época alcanzada fue la 54. No se especifica el número total de tokens de entrenamiento ni el número de épocas máximo en la información disponible.

## Capacidades

- Reconocimiento de líneas de texto manuscrito hebreo mediante OCR a partir de imágenes.
- Decodificación CTC con greedy o beam search (ancho 12) combinada con un modelo de lenguaje de caracteres.
- Reconocimiento de 198 clases de caracteres, incluyendo dígitos y puntuación (según `charset.json`).
- No se dispone de información sobre tool calling, function calling, capacidades de agente, visión completa (más allá de OCR de líneas), audio, thinking mode ni otras capacidades especiales.
- Capacidades multilingües: no disponibles; los datos de entrenamiento son hebreos (HHD y Pinkas).

## Casos de uso

- Digitalización de archivos manuscritos hebreos: el modelo puede procesar líneas segmentadas de documentos históricos o administrativos y transcribirlas a texto, gracias a su entrenamiento con HHD y Pinkas, orientados a escritura manuscrita hebrea.
- Reconocimiento de formularios manuscritos con dígitos y puntuación: el 20 % de líneas sintéticas de dígitos y puntuación por época lo hace adecuado para campos numéricos y marcas de puntuación en formularios hebreos.
- Integración en pipelines de OCR de bajo coste: con solo 5,3 M de parámetros, puede ejecutarse en CPU o GPU consumer dentro de un flujo de segmentación de líneas y transcripción.
- Investigación en OCR de escritura manuscrita: sirve como línea base reproducible (semilla 43, receta exp35 documentada, resultados CER en `results.json`) para comparar mejoras de arquitectura o aumentación.
- Post-procesado con beam search y modelo de lenguaje de caracteres: la decodificación beam 12 + char LM reduce el CER de 0,0531 a 0,0475, útil en contextos donde la precisión prima sobre la latencia.
- Anotación automática asistida de corpus hebreos: puede transcribir líneas de datasets para su posterior corrección humana en proyectos de digitalización.

## Benchmarks y rendimiento

Resultados del autor sobre la mejor época (54):

| Metrica | Valor |
|---|---|
| CER (greedy) en validación HHD | 0,0531 |
| CER (beam 12 + char LM) en validación HHD | 0,0475 |

No se han publicado resultados de benchmarks en la información disponible más allá de los dos valores anteriores.

## Requisitos de hardware

- Con 5,3 M de parámetros, la inferencia cabezas de imagen por línea es muy ligera; la VRAM estimada es de pocos cientos de MB en fp32 (no se proporcionan cifras oficiales).
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, GTX 1650 y similares) y previsiblemente en CPU para lotes pequeños; no se dispone de datos de latencia o throughput oficiales.
- Opciones de despliegue: no disponibles en la información proporcionada; el formato de pesos es safetensors, por lo que se requerirá un framework compatible (por ejemplo PyTorch) sin cuantizaciones documentadas.
- Para procesar imágenes de línea, el coste dominante será el preprocesado de imagen más que el propio modelo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada (no hay benchmarks ni referencias a alternativas como TrOCR, Kraken, Tesseract u otros modelos de OCR hebreo). Por tanto, la comparativa no está disponible.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y obliga a compartir las obras derivadas con la misma licencia.
- Ámbito restringido al hebreo manuscrito (HHD y Pinkas); el rendimiento en otros idiomas o escrituras no está documentado.
- No hay información sobre sesgos del modelo ni sobre tasas de alucinación en OCR (aunque el CTC produce transcripciones directas, pueden aparecer caracteres incorrectos).
- Entrenado en líneas segmentadas; no incluye detección de líneas ni reconocimiento de página completa.
- El CER de validación (0,0475–0,0531) procede de un 10 % de escritores de HHD; el rendimiento en escritores no vistos fuera de esa partición no está documentado.
- No se especifican longitudes máximas de línea ni comportamiento con imágenes degradadas o ruidosas.
- No se dispone de cuantizaciones optimizadas ni de formatos GGUF/ONNX publicados.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp43-crnn-exp35recipe-allreal-synpunct-s43
- No se han encontrado en la información disponible otros enlaces relevantes (papers, blogs, repositorios o demos).
