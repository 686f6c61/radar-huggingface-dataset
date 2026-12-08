# CobuildX-AI/cbx-hallucination-detector-68M

## Resumen

cbx-hallucination-detector-68M es un modelo de clasificación de tokens especializado en detectar alucinaciones en respuestas generadas por modelos de lenguaje. Lo desarrolla CobuildX-AI y se construye como un fine-tune del encoder jhu-clsp/ettin-encoder-68m, con 68,1 millones de parámetros. Su función es identificar los fragmentos concretos de una respuesta que el contexto proporcionado no respalda, devolviendo cada span con un tipo (factual o soft) y una puntuación de confianza.

El modelo aborda un problema central en sistemas RAG y de generación aumentada por recuperación: distinguir entre paráfrasis correctas y afirmaciones inventadas o contradictorias respecto al contexto. A diferencia de un clasificador a nivel de respuesta, opera a nivel de span, lo que permite señalar exactamente qué parte del texto es problemática. Soporta tres tipos de entrada: question answering sobre pasajes, resúmenes y descripciones generadas a partir de registros estructurados (data-to-text).

Es relevante por su tamaño reducido y su latencia: aproximadamente 14 ms por cada 1.000 tokens en GPU y 230 ms en CPU, lo que lo hace viable como capa de verificación en pipelines de producción. La versión actual es v0.2, con licencia Apache 2.0 y pesos en safetensors. Está disponible también en una variante de 32M.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/ettin-encoder-68m) |
| Parámetros totales | 68.146.179 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (contexto + pregunta + respuesta) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre jhu-clsp/ettin-encoder-68m, un encoder de la familia ModernBERT, y se especializa mediante fine-tuning para token-classification orientada a detección de alucinaciones. La salida es a nivel de token, agrupada posteriormente en spans con tipo y score. El contexto puede ser texto libre o un registro JSON (string, dict o lista); en este último caso se convierte a texto plano, una línea por campo, con claves anidadas transformadas en rutas y valores booleanos o nulos normalizados a yes/no/not given.

El modelo se entrena con tres tipos de entrada (QA sobre pasajes, resúmenes y data-to-text) y distingue dos categorías de span: factual (conflicto o hecho inventado) y soft (tono, elogio o interpretación no respaldada). Ofrece dos modos derivados del mismo modelo: lenient (solo spans factuales, por defecto) y strict (factuales y soft). El umbral de decisión es 0,5 y es ajustable. Según la model card, el modelo no se entrenó con RAGTruth ni con ninguno de los benchmarks reportados. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Detección de spans no respaldados por el contexto en respuestas generadas, con tipo y score por span.
- Identificación de conflictos factuales: números, fechas, nombres, lugares, atributos o causas incorrectas, o significado alterado.
- Identificación de adiciones inventadas: detalles, eventos, citas o cifras que el contexto no contiene, aunque sean verdaderas en el mundo.
- Detección de spans soft: tono, elogio o interpretación no respaldada por el contexto (modo strict).
- Soporte de tres formatos de entrada: QA sobre pasajes, resúmenes y data-to-text desde registros estructurados (JSON).
- Procesamiento por lotes mediante detect_batch.
- Manejo de contextos largos con truncado controlado: si supera 4.096 tokens se recorta el final del contexto, nunca la respuesta, e informa del número de tokens descartados.
- No marca paráfrasis correctas, resúmenes razonables, matizaciones (hedges) ni afirmaciones sobre lo que el contexto no menciona.
- No soporta tool calling, agentes, visión ni audio según la información disponible.

## Casos de uso

- Verificación en pipelines RAG: tras generar una respuesta a partir de pasajes recuperados, el detector señala qué fragmentos no están respaldados por el contexto, permitiendo bloquear o marcar la respuesta antes de mostrarla al usuario.
- Moderación de resúmenes automáticos: en la generación de resúmenes de documentos (por ejemplo, artículos de noticias o informes), el modelo identifica detalles, cifras o citas añadidas que no aparecen en el texto fuente.
- Generación de descripciones desde datos estructurados: en sistemas data-to-text que redactan descripciones a partir de registros JSON (fichas de producto, perfiles, horarios), detecta atributos o valores inventados respecto al registro original.
- Control de calidad en atención al cliente automatizada: se verifica que las respuestas del asistente sobre preguntas frecuentes (horarios, políticas, precios) se ciñan a la documentación de referencia y no inventen datos.
- Evaluación offline de modelos generativos: como métrica de faithfulness a nivel de span en conjuntos de prueba, complementando métricas a nivel de respuesta.
- Filtrado previo en sistemas de anotación humana: los spans marcados se envían a revisores, reduciendo el volumen de texto a inspeccionar manualmente.
- Integración en CI/CD de prompts y bases de conocimiento: ejecutar el detector sobre respuestas de regresión para detectar degradaciones de grounding tras cambios en el sistema de recuperación o en el prompt.

## Benchmarks y rendimiento

Resultados reportados en la model card. F1 de la clase alucinada a nivel de respuesta en HaluEval y HaluBench:

| Modelo | Modo | HaluEval QA | HaluEval resúmenes | HaluBench |
|---|---|---|---|---|
| cbx-hallucination-detector-68M | lenient | 0,686 | 0,590 | 0,621 |
| cbx-hallucination-detector-68M | strict | 0,685 | 0,644 | 0,626 |
| cbx-hallucination-detector-32M | lenient | 0,735 | 0,617 | 0,521 |
| cbx-hallucination-detector-32M | strict | 0,746 | 0,650 | 0,522 |
| TinyLettuce 17M | – | 0,502 | 0,419 | 0,419 |
| TinyLettuce 32M | – | 0,668 | 0,456 | 0,521 |

Resultados en RAGTruth test (spans anotados por humanos; F1 de span sobre caracteres):

| Modelo | Modo | Span F1 | QA / resumen / data-to-text | Answer F1 | Falsas alarmas | Falsas alarmas data-to-text |
|---|---|---|---|---|---|---|
| cbx-hallucination-detector-68M | lenient | 0,315 | 0,357 / 0,221 / 0,323 | 0,616 | 52% | 74% |
| cbx-hallucination-detector-68M | strict | 0,243 | 0,352 / 0,210 / 0,206 | 0,612 | 59% | 95% |
| cbx-hallucination-detector-32M | lenient | 0,280 | 0,363 / 0,236 / 0,224 | 0,597 | 52% | 74% |
| cbx-hallucination-detector-32M | strict | 0,208 | 0,347 / 0,218 / 0,144 | 0,607 | 60% | 95% |

Según la model card, el modelo no fue entrenado con RAGTruth ni con ninguno de los benchmarks anteriores. Los modelos TinyLettuce marcados con aviso fueron entrenados con RAGTruth, por lo que su comparación en ese benchmark no es estrictamente fuera de muestra.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (68M parámetros, aproximadamente 0,27 GB de pesos); el repositorio ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona en A100, H100, RTX 4090 y GPUs de gama media.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna; también se ejecuta en CPU con latencia de aproximadamente 230 ms por 1.000 tokens.
- Latencia: aproximadamente 14 ms por 1.000 tokens en GPU; 230 ms por 1.000 tokens en CPU.
- Opciones de despliegue: el paquete incluye HallucinationDetector en cbx_hallucination.py; la model card no menciona integración explícita con vLLM, llama.cpp, Ollama o TGI. El repositorio incluye requirements.txt y un script example.py para comprobar la instalación.
- El modelo se inicializa en meta y los pesos se asignan en CPU antes de moverlo al dispositivo seleccionado (v0.2).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HaluBench (lenient) | RAGTruth Span F1 (lenient) | Licencia |
|---|---|---|---|---|---|
| cbx-hallucination-detector-68M | 68M | 4.096 | 0,621 | 0,315 | Apache 2.0 |
| cbx-hallucination-detector-32M | 32M | no disponible | 0,521 | 0,280 | Apache 2.0 |
| TinyLettuce 32M (Ettin) | 32M | no disponible | 0,521 | no disponible en la información | no disponible |
| TinyLettuce 17M (Ettin) | 17M | no disponible | 0,419 | no disponible en la información | no disponible |

La variante de 68M obtiene mejores resultados que la de 32M en HaluBench y en RAGTruth, aunque la de 32M supera ligeramente a la de 68M en HaluEval QA. Frente a TinyLettuce, el modelo de 68M supera a ambas variantes en HaluBench y en las métricas de HaluEval resúmenes. No se dispone de datos de otros detectores comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado su comportamiento en otros idiomas.
- Tasa de falsas alarmas elevada: el 52% de las respuestas correctas reciben al menos un span en modo lenient (59% en strict), y en data-to-text alcanza el 74% en lenient y el 95% en strict.
- El Span F1 en RAGTruth es moderado (0,315 en lenient), lo que indica margen de mejora en la localización precisa de spans.
- El modo strict degrada notablemente el rendimiento en data-to-text (Span F1 0,206 y falsas alarmas del 95%).
- El contexto se trunca a 4.096 tokens recortando el final del contexto, lo que puede eliminar información relevante en documentos largos.
- El umbral por defecto es 0,5; ajustarlo implica un compromiso entre sensibilidad y falsos positivos que debe calibrarse por caso de uso.
- No detecta matizaciones, paráfrasis correctas ni afirmaciones sobre lo que el contexto no menciona, lo que puede generar falsos negativos en respuestas evasivas.
- Licencia Apache 2.0: permite uso comercial, pero no se especifican garantías ni condiciones adicionales en la información disponible.
- Riesgo de alucinación del propio detector: al ser un modelo pequeño, puede marcar spans incorrectamente o pasar por alto alucinaciones sutiles.
- No se dispone de información sobre sesgos demográficos o culturales del modelo base ni del fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-hallucination-detector-68M
- Variante de 32M: https://huggingface.co/CobuildX-AI/cbx-hallucination-detector-32M
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- TinyLettuce 17M: https://huggingface.co/KRLabsOrg/tinylettuce-ettin-17m-en
- TinyLettuce 32M: https://huggingface.co/KRLabsOrg/tinylettuce-ettin-32m-en
