# cyttic/hmt-trocrctc-geom4-s42

## Resumen

`cyttic/hmt-trocrctc-geom4-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) publicado por el usuario `cyttic` dentro de un estudio de aumentación de datos denominado htr-metrics-transfer (oleada 1). El identificador indica una variante TrOCR con cabecera CTC (`trocrctc`) entrenada con un esquema de aumento geométrico (`geom4`) y semilla 42. El problema que aborda es la transcripción automática de texto manuscrito en hebreo (`he`), y su interés radica en que forma parte de una comparativa sistemática de técnicas de aumento de datos con métricas de transferencia documentadas.

El modelo tiene 87.279.756 parámetros (unos 87,3 M) y un repositorio de 0,3 GB en formato safetensors. Se entrenó sobre el split de entrenamiento de `cyttic/hhd-optionb-split` excluyendo los escritores de desarrollo, y se evaluó sobre el conjunto de test HHD Option-B con decodificación greedy y sin modelo de lenguaje, obteniendo CER 0,0712 y WER 0,3156. La licencia es CC BY-NC-SA 4.0, por lo que el uso comercial queda restringido.

Es relevante ahora porque el modelo está publicado recientemente (creado el 30 de octubre de 2026, actualizado el 17 de diciembre de 2026) y expone de forma explícita su configuración experimental, lo que facilita reproducir o comparar los resultados frente a otras variantes de aumento del mismo estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR con cabecera CTC (encoder-decoder de vision y texto, variante `trocrctc`) |
| Parametros totales | 87.279.756 |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a la familia TrOCR, un modelo de visión y lenguaje para reconocimiento de texto en imagen que combina un encoder de visión (tipo ViT) con un decoder de texto transformer. En esta variante, según el sufijo `trocrctc`, la salida se formula mediante una cabecera de Connectionist Temporal Classification (CTC), lo que permite alinear secuencias de caracteres sin necesidad de un decoder autorregresivo completo en la decodificación (greedy decoding). El modelo está especializado en hebreo y se etiqueta como `htr` y `ctc`. No se proporcionan detalles del número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO.

El entrenamiento se realizó sobre el conjunto `cyttic/hhd-optionb-split` (parte de entrenamiento, excluyendo los escritores de desarrollo) con el esquema de aumento `geom4` y la semilla 42, como parte de la oleada 1 del estudio htr-metrics-transfer. La evaluación se hizo sobre el test HHD Option-B con decodificación greedy y sin modelo de lenguaje, arrojando CER 0,0712 y WER 0,3156. Los detalles completos se remiten a un archivo `results.json` no incluido en la información disponible.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo a partir de imágenes de documentos.
- Salida de secuencias de caracteres mediante decodificación CTC, con decodificación greedy documentada.
- Evaluación de transferencia de métricas dentro de un estudio de aumentación de datos (CER y WER).
- No se documentan capacidades de generación de texto general, razonamiento, código, matemáticas, visión genérica ni audio.
- No se documenta soporte de tool calling / function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el único idioma declarado es el hebreo.

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo transcribe imágenes de documentos históricos o administrativos en hebreo, aprovechando su entrenamiento específico en HTR para reducir la intervención manual en la transcripción.
- Preservación y catalogación de patrimonio documental: permite convertir lotes de manuscritos escaneados en texto indexable, con CER medido de 0,0712 sobre el conjunto de test, lo que orienta el nivel de revisión humana necesario.
- Pipelines de OCR en producción con revisión posterior: al estar especializado en hebreo y con decodificación greedy, puede integrarse como etapa inicial de reconocimiento y pasar los segmentos de baja confianza a un revisor o a un modelo de lenguaje externo (que no incluye de serie).
- Investigación en aumentación de datos para HTR: el modelo forma parte de un estudio sistemático (`geom4`, semilla 42) y sirve como punto de comparación reproducible para medir cómo distintas técnicas de aumento afectan al CER y al WER.
- Evaluación de transferencia de métricas: los resultados sobre el test HHD Option-B permiten analizar la relación entre métricas de validación y de test dentro del estudio htr-metrics-transfer.
- Generación de datos etiquetados a gran escala: con un modelo de este tamaño (87,3 M de parámetros) y un repositorio de 0,3 GB, es viable desplegarlo en hardware modesto para pre-etiquetar manuscritos en hebreo antes de una validación humana.

## Benchmarks y rendimiento

| Conjunto | Decodificacion | CER | WER |
|---|---|---|---|
| HHD Option-B test | Greedy, sin modelo de lenguaje | 0.0712 | 0.3156 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: con 87,3 M de parámetros en FP16 se sitúa en torno a 0,2 GB de pesos; en FP32 en torno a 0,35 GB. A esto hay que añadir la memoria de activaciones y del encoder de visión, que depende de la resolución de las imágenes de entrada.
- GPU recomendadas: no hay recomendaciones oficiales. Por tamaño, cualquier GPU con 2-4 GB de VRAM es suficiente, incluidas GPUs de consumo como GTX 1060, RTX 2060 o superiores; también es viable en CPU para volúmenes moderados.
- ¿Cabe en GPU de consumo? Sí, con holgura, dado su tamaño inferior a 100 M de parámetros.
- Opciones de despliegue: no se documentan opciones oficiales; al publicarse en safetensors, es compatible con frameworks estándar de PyTorch/Transformers, y sería convertido a GGUF o ONNX si se requiere despliegue en CPU o vía llama.cpp/Ollama (no incluido de serie).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER/WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrctc-geom4-s42 | 87,3 M | No disponible | 0.0712 / 0.3156 (HHD Option-B) | CC BY-NC-SA 4.0 | Hugging Face |
| TrOCR base (como familia) | ~334 M (base) | No disponible | No disponible | MIT (versión original) | Hugging Face |
| Otras variantes del estudio htr-metrics-transfer | No disponible | No disponible | No disponible en esta ficha | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar el rendimiento numérico con alternativas específicas de HTR en hebreo.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; esto limita su despliegue en productos de pago.
- Especialización en un único idioma: solo se declara hebreo; no hay garantía de funcionamiento en otros idiomas o alfabetos.
- Riesgo de alucinación: como modelo de reconocimiento con decodificación greedy, puede producir transcripciones incorrectas o insertar caracteres espurios en imágenes degradadas; el WER de 0,3156 es notablemente superior al CER de 0,0712, lo que indica errores a nivel de palabra.
- Dependencia de la imagen de entrada: la calidad de la transcripción depende de la resolución y limpieza de las imágenes; no se documentan límites de tamaño ni preprocesado recomendado.
- Sin datos de sesgo: no se han publicado análisis de sesgo demográfico o de escritura.
- Documentación escasa: la model card remite a `results.json` y a un estudio interno del autor; parámetros como contexto, cuantización y despliegue no están documentados.
- Repositorio reciente y con poca adopción (0 descargas, 0 likes en el momento de la consulta): no cuenta aún con validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-geom4-s42
- Dataset de entrenamiento citado: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la información disponible)
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
