# drifting-walter/kikori

## Resumen

Kikori es un modelo de clasificación de texto en portugués especializado en análisis de sentimiento dirigido a objetivos (target-directed sentiment): dado un nombre de persona y un texto, devuelve una puntuación que indica cómo trata ese texto a esa persona concreta. Lo desarrolla drifting-walter como componente del proyecto rashomon, una herramienta de análisis de medios, y se distribuye con licencia MIT. No es un modelo generativo ni un LLM: es un encoder BERT afinado para una tarea de clasificación de tres clases (negativo, neutro, positivo).

Técnicamente parte de neuralmind/bert-base-portuguese-cased (BERTimbau base), con 108.925.443 parámetros, y se publica en safetensors para Python y en ONNX (fp32 e int8) para su uso con `@huggingface/transformers`. La entrada es un par `(persona, texto)` codificado como `[CLS] persona [SEP] texto [SEP]` con `max_length` 256, y la salida son tres logits en el orden neg, neu, pos, convertidos en una puntuación de -10 a 10.

Su relevancia ahora es acotada pero concreta: resuelve un problema medible (medir el trato de distintos medios hacia la misma figura pública de forma comparable) y lo hace con un contrato de entrada y salida explícito, publicado en `config.json["kikori"]`, y con un conjunto de fixtures para verificar la reproducibilidad entre runtimes. La versión actual cambia la ventana de texto procesada, no la función de puntuación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (BERTimbau base) |
| Parámetros totales | 108.925.443 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (max_length del contrato) |
| Tipos de cuantización | ONNX fp32 y ONNX int8 dinámica per-channel |
| Idiomas soportados | Portugués (pt) |
| Licencia | MIT |
| Formato de pesos | safetensors (Python), ONNX fp32 (436 MB), ONNX int8 (110 MB) |

## Arquitectura y entrenamiento

Es un BERT base portugués (BERTimbau) con una cabeza de clasificación de tres clases. La receta declarada es: batch efectivo 32, learning rate 5e-5, 3 épocas conservando la última, entropía cruzada con pesos de clase y calibración de temperatura sobre un split de validación congelado (temperatura 4.0 ya incorporada a los pesos del clasificador). El entrenamiento se hizo sobre 13.778 pares etiquetados por un profesor LLM, con validación de 1.353 pares separados por documento y congelados durante todo el bucle de datos (macro-F1 0.7684, recall de `pos` 0.697; media de cinco semillas 0.7661 / 0.687).

La innovación relevante no está en la arquitectura sino en el preprocesado: esta versión se entrenó sobre la ventana de texto que envía rashomon desde el issue #154, es decir, el tramo más grande alrededor de la primera mención de la persona que cabe en el presupuesto, cortado en límites de palabra. La versión anterior leía la cabecera del texto, y en documentos rss, nicho y jurídico la persona quedaba fuera del corte en el 37%, 41% y 57% de los pares respectivamente. De las etiquetas de entrenamiento, 637 se reemitieron por el profesor sobre la ventana y 528 conservaron su etiqueta.

## Capacidades

- Clasificación de sentimiento dirigido a una persona concreta en textos en portugués.
- Salida de tres logits (neg, neu, pos) y puntuación continua de -10 a 10; cortes de clase en -2.5 y 2.5.
- Entrada en formato par `(persona, texto)` con `token_type_ids` diferenciados y truncado controlado.
- Inferencia en Python vía transformers (safetensors) y en JavaScript/Node vía `@huggingface/transformers` (ONNX fp32 o q8).
- Compatible con text-embeddings-inference y endpoints compatibles según los tags del repositorio.
- Verificación de reproducibilidad mediante `fixtures.json` (24 pares con puntuaciones esperadas en fp32 e int8).
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un clasificador.

## Casos de uso

- Monitorización de cobertura mediática: comparar cómo distintos medios tratan a la misma figura pública aplicando el modelo a cada par `(persona, texto)` y agregando las puntuaciones por medio; el sesgo por persona se cancela al comparar medios entre sí.
- Análisis de reputación en redes sociales: procesar publicaciones de Bluesky u otras fuentes para medir la evolución temporal del tono hacia un político o directivo, aprovechando que el modelo está entrenado sobre ventanas de 256 tokens.
- Seguimiento de prensa especializada: aplicar el modelo a fuentes rss, nicho y jurídico, donde la versión anterior fallaba porque la mención de la persona quedaba fuera del corte en hasta el 57% de los casos.
- Investigación en comunicación política: generar series comparables de tono por medio y por persona con una métrica calibrada y documentada, con la advertencia de usar el modelo como regla y no como juez.
- Enriquecimiento de pipelines de datos periodísticos: clasificar lotes de documentos en Python con safetensors o en servicios Node con ONNX q8 (110 MB) para etiquetar sentimiento dirigido a entidades.
- Despliegue en el navegador o en el borde: el modelo int8 de 110 MB permite inferencia local en clientes web mediante `@huggingface/transformers` con `dtype: "q8"`, útil para demos o anotación asistida sin servidor.
- Control de calidad de anotaciones: usar `fixtures.json` como test de integración en CI para detectar cambios de puntuación al actualizar runtimes o versiones de la librería.

## Benchmarks y rendimiento

Holdout de 578 pares `(persona, texto)` sobre texto con ventana, etiquetados por profesor LLM (acuerdo profesor-humano ~0.73). El recall de `pos` se mide por el corte de puntuación sobre los 47 pares `pos`.

| Modelo / configuración | Acc | MAE | Recall pos |
|---|---|---|---|
| fp32 | 0.78 | 1.58 | 0.45 (21/47) |
| int8 | 0.78 | 1.67 | 0.38 (18/47) |
| Constante 0 (baseline) | 0.61 | 1.98 | 0.00 |
| Versión anterior (`d03d785`), fp32, mismos 578 | 0.78 | 1.60 | 0.45 (21/47) |

Segundo conjunto congelado de 1.467 pares (519 pares `pos`) para medir recall con algo de precisión: 0.73 ponderado en fp32, 0.71 en int8 (versión anterior 0.71 / no remedido).

Precisión por fuente sobre los 578 pares, fp32: bluesky 0.75, gnews 0.84, rss 0.80, nicho 0.83, jurídico 0.82. Baseline listo para usar: 0.63, 0.73, 0.73, 0.51, 0.82 respectivamente.

## Requisitos de hardware

- VRAM estimada: muy baja; el modelo safetensors fp32 ocupa del orden de 436 MB en pesos, y el ONNX int8 unos 110 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencia aceptable para lotes. Cualquier RTX o incluso iGPU es suficiente.
- Cabe en GPU consumer: sí, en todas las actuales y en muchas integradas.
- Opciones de despliegue: transformers (Python, safetensors), `@huggingface/transformers` (ONNX fp32 o q8), text-embeddings-inference y endpoints compatibles según los tags del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kikori | 108,9 M | 256 tokens | Sentimiento dirigido a persona (pt) | MIT | Hugging Face, ONNX y safetensors |
| neuralmind/bert-base-portuguese-cased | ~108 M | 512 tokens | Modelo base enmascarado (pt) | no disponible en la información | Hugging Face |
| Baseline listo para usar citado en la model card | no disponible | no disponible | Clasificación de sentimiento genérica | no disponible | no disponible |

La comparación directa con alternativas de la misma tarea específica (sentimiento dirigido a objetivos en portugués) no está disponible en la información proporcionada. El baseline genérico citado rinde peor en todas las fuentes medidas salvo jurídico, donde empata (0.82).

## Limitaciones y advertencias

- Sesgo por persona aprendido de etiquetas sesgadas: los pares de Lula tienden a `pos` y los de Tarcísio y los Bolsonaro a `neg`. Medido en la release del 2026-09-09 y no remedido aquí: ante la misma frase hostil corta cambiando el nombre, el modelo puntuó Lula -0.3 y al resto -4.8 a -4.9; en frases favorables y rutinarias no se observó efecto del nombre. Se asume que el sesgo persiste.
- El modelo es una regla de medida, no un juez: está sesgado y el requisito es que lo esté igual para todos los medios, de modo que las comparaciones entre medios sigan siendo válidas. No debe usarse para comparar personas entre sí.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí hay riesgo de clasificación errónea: el recall de `pos` es bajo (0.45 en fp32 sobre el holdout), por lo que muchos casos positivos se clasifican como neutros o negativos.
- Dependencia del preprocesado: con `truncation: true` sobre un par en transformers.js se pierde el `[SEP]` de cierre y la puntuación se desplaza; hay que truncar solo el texto.
- Deriva de int8 entre runtimes: las puntuaciones int8 no son idénticas entre ejecuciones; hay que testear con tolerancia. Ocho de los 24 textos de `fixtures.json` superan el presupuesto en 3 a 10 tokens y pueden desviarse unas décimas si el consumidor recentra en la mención.
- Solo portugués; cualquier uso en otro idioma carece de garantías.
- El acuerdo profesor-humano es ~0.73, lo que acota el techo de calidad de las etiquetas de referencia.
- Licencia MIT permite uso comercial, pero la responsabilidad sobre decisiones tomadas a partir de las puntuaciones recae en el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drifting-walter/kikori
- Repositorio del proyecto: https://github.com/walteraandrade/kikori
- Repositorio rashomon: https://github.com/walteraandrade/rashomon
- Issue sobre la ventana de texto: https://github.com/walteraandrade/rashomon/issues/154
- Modelo base: https://huggingface.co/neuralmind/bert-base-portuguese-cased
