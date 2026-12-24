# cyttic/exp42-crnn-real-f0k12p-seed44

## Resumen

`cyttic/exp42-crnn-real-f0k12p-seed44` es un modelo de reconocimiento óptico de escritura manuscrita (HTR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario cyttic dentro del piloto experimental "Pinkas pilot (exp42)". El modelo se ha entrenado desde cero ("finetune from scratch") con la semilla 44 sobre 428 líneas reales del corpus Pinkas, un conjunto de manuscritos históricos hebreos publicado en Zenodo por Rabaev, Kurar Barakat y El-Sana (2019, licencia CC-BY-4.0).

Se trata de un modelo de nicho orientado a la transcripción automática de documentos históricos, no a la generación de texto general. Su relevancia radica en que demuestra un flujo reproducible (semilla fija, partición de páginas held-out, métricas de validación en CER y WER) para experimentar con arquitecturas CRNN+CTC sobre un corpus muy pequeño de líneas manuscritas reales. El repositorio pesa 0.0 GB y el modelo tiene 5.329.926 parámetros en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional recurrente) con decodificación CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscritos históricos hebreos del corpus Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema CRNN clásico: capas convolucionales para extraer características espaciales de cada línea de texto y capas recurrentes para modelar la secuencia, con una cabeza CTC que permite decodificar secuencias de longitud variable sin segmentación previa a nivel de carácter. La configuración del run `crnn_f0k12p_real_s44` indica una variante de parámetros `f0k12p` (interpretable como una combinación de filtros y kernels, aunque el detalle exacto no está documentado en la model card).

El entrenamiento se realizó desde cero con la semilla 44 sobre 428 líneas reales del corpus Pinkas, correspondientes a 12 páginas "adapt". No se aplicó aumento de datos en tiempo de entrenamiento ("Train-time augmentation: off"). La validación utilizó la rotación A1 con fold 0 y un conjunto held-out de seis páginas: `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. El conjunto de desarrollo comprende 3 páginas y 108 líneas, con contraste estirado y decodificación greedy.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de documentos históricos del corpus Pinkas (hebreo manuscrito).
- Transcripción secuencia-a-secuencia mediante decodificación CTC (greedy en la evaluación reportada).
- Salida de predicciones por línea en formato TSV (`dev_predictions.tsv`).
- Entrenamiento reproducible con semilla y partición de páginas documentadas.
- No incluye generación de texto libre, razonamiento, código, visión general ni tool calling.

## Casos de uso

- Digitalización de manuscritos históricos: el modelo transcribe líneas manuscritas del corpus Pinkas, útil en proyectos de patrimonio documental que necesitan texto buscable a partir de imágenes de páginas escaneadas.
- Investigación en HTR de bajo recurso: sirve como línea base reproducible (semilla y partición held-out fijadas) para comparar arquitecturas CRNN+CTC sobre corpus de pocas líneas.
- Evaluación de pipelines de preprocesado: al documentarse contraste estirado y decodificación greedy, el modelo permite medir el impacto de técnicas de mejora de imagen en CER y WER.
- Prototipado de OCR histórico para archivos judíos: aunque con errores elevados (CER 0.1632), puede usarse como primer paso de anotación asistida en colecciones del mismo tipo documental.
- Generación de corpus etiquetados: las predicciones en TSV facilitan la revisión humana y el posterior ajuste fino del modelo.
- Reproducibilidad de experimentos: el repositorio incluye el log de entrenamiento y `results.json`, útil para auditar la reproducibilidad de experimentos en entornos académicos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.1632 | Dev (3 páginas, 108 líneas, contraste estirado, greedy) |
| WER | 0.4950 | Dev (3 páginas, 108 líneas, contraste estirado, greedy) |

No se han publicado resultados de benchmarks en la información disponible más allá de las métricas de desarrollo anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, coherente con 5,33 M de parámetros; no disponible el dato exacto en la model card.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 4090, RTX 3090, RTX 4070) es sobredimensionada; incluso una GPU integrada o CPU puede bastar para inferencia de una sola línea.
- Cabe en cualquier GPU consumer y en CPU sin problemas, dado el tamaño del modelo.
- Opciones de despliegue: carga directa con `transformers`/`safetensors`, exportación a ONNX o TorchScript; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un CRNN).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cyttic/exp42-crnn-real-f0k12p-seed44 | 5.329.926 | no disponible | CC-BY-NC-SA-4.0 | Hugging Face |
| Modelos HTR tipo Kraken (segmentation+reconocimiento) | no disponible | no disponible | MIT (software) | GitHub / PyPI |
| Modelos TrOCR (Microsoft) | 62 M – 334 M | no disponible | MIT | Hugging Face |
| Modelos del corpus Pinkas base (líneas en Zenodo) | no disponible | no disponible | CC-BY-4.0 | Zenodo |

La comparativa con alternativas concretas no está disponible en la información proporcionada; las filas de Kraken, TrOCR y el corpus Pinkas se incluyen solo como referencia de categoría.

## Limitaciones y advertencias

- Entrenado sobre tan solo 428 líneas reales de 12 páginas: riesgo alto de sobreajuste y baja generalización a otras manos, estilos o resoluciones.
- CER de 0.1632 y WER de 0.4950 en el conjunto de desarrollo: la tasa de error a nivel de palabra es elevada, por lo que la salida requiere revisión humana en la mayoría de aplicaciones.
- Sin aumento de datos en entrenamiento ("Train-time augmentation: off"), lo que limita la robustez ante variaciones de iluminación, inclinación o contraste.
- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y obliga a compartir derivados bajo la misma licencia; advertencia importante para despliegues en producción empresarial.
- El corpus Pinkas está en hebreo manuscrito; no hay evidencia de capacidades multilingües ni de textos impresos.
- No se documentan sesgos conocidos ni riesgos de alucinación en el sentido de modelos generativos, pero sí errores de transcripción sistemáticos propios del decodificado CTC greedy.
- No se especifican detalles del preprocesado de las imágenes de entrada más allá del contraste estirado en dev.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-f0k12p-seed44
- Corpus Pinkas (Zenodo, Rabaev, Kurar Barakat, El-Sana, 2019): https://zenodo.org/records/3437080 (referencia citada en la model card; enlace no verificado)
- Zenodo (búsqueda del dataset Pinkas): https://zenodo.org/ (licencia CC-BY-4.0)
