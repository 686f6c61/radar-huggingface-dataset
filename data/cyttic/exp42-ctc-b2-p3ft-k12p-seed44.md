# cyttic/exp42-ctc-b2-p3ft-k12p-seed44

## Resumen

exp42-ctc-b2-p3ft-k12p-seed44 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura hebrea histórica, concretamente en las anotaciones manuscritas de los registros comunitarios judíos conocidos como Pinkas. Lo desarrolla el equipo cyttic dentro de la serie experimental exp42, y consiste en un ajuste fino (fine-tuning) del checkpoint cyttic/exp42-ctc-p3-pinkasglyph-k12p-llmgen-50k con semilla 44 sobre 326 líneas reales del corpus Pinkas.

El modelo emplea una arquitectura de tipo Vision Transformer (ViT) con cabecera CTC (Connectionist Temporal Classification) para la transcripción de secuencias, lo que permite mapear imágenes de líneas de texto a secuencias de caracteres sin necesidad de alineación previa a nivel de carácter. Con 87,3 millones de parámetros, es un modelo compacto orientado a un dominio muy específico más que a propósito general.

Su relevancia es acotada pero clara: se trata de un artefacto de investigación reproducible (semilla fija, resultados de validación publicados) para la digitalización de patrimonio documental hebreo. No es un modelo conversacional ni un LLM: no genera texto libre, no responde instrucciones y no soporta tool calling. Su utilidad se limita a la transcripción de imágenes de líneas manuscritas del dominio Pinkas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC |
| Parámetros totales | 87.279.756 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a secuencia, no de contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (dominio: hebreo manuscrito histórico, corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de un lector CTC basado en ViT: la imagen de una línea de texto se procesa mediante un transformer visual y la secuencia resultante se decodifica con una cabecera CTC, que aprende la correspondencia entre regiones de la imagen y caracteres sin requerir segmentación explícita. Esta elección es habitual en OCR de manuscritos históricos, donde la variabilidad de escritura hace inviable la segmentación previa en caracteres.

El entrenamiento parte del checkpoint cyttic/exp42-ctc-p3-pinkasglyph-k12p-llmgen-50k y se ajusta sobre 326 líneas reales del corpus Pinkas, correspondientes a 12 páginas adaptadas. La semilla del run es 44 (run b2_k12_s44). Los datos provienen del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni el uso de técnicas de RLHF o DPO, que en un modelo CTC de OCR no resultan de aplicación.

## Capacidades

- Transcripción de imágenes de líneas de texto manuscrito hebreo del dominio Pinkas a secuencias de caracteres.
- Decodificación CTC greedy (así se reportan las métricas de validación).
- Especialización en escritura manuscrita histórica con variabilidad caligráfica.
- No soporta generación de texto libre ni razonamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo está entrenado para un dominio y escritura concretos.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la lectura de imágenes de líneas.

## Casos de uso

- Digitalización de archivos comunitarios judíos: el modelo transcribe líneas manuscritas de registros Pinkas, permitiendo convertir imágenes escaneadas en texto indexable para proyectos de patrimonio documental.
- Investigación en historia judía moderna: los historiadores pueden obtener transcripciones preliminares de anotaciones manuscritas y acelerar la búsqueda de nombres, fechas y eventos en corpus extensos.
- Construcción de corpus anotados: las predicciones del modelo (dev_predictions.tsv) sirven como punto de partida para anotación humana asistida, reduciendo el coste de transcripción manual.
- Evaluación de pipelines OCR para escritura hebrea histórica: al publicar CER y WER de validación, el modelo actúa como referencia reproducible para comparar otros lectores CTC o enfoques basados en transformers.
- Investigación en reconocimiento de escritura manuscrita: el checkpoint permite estudiar el efecto del ajuste fino con pocos datos (326 líneas) sobre un modelo base preentrenado, con semilla fija para reproducibilidad.
- Prototipado de herramientas de acceso a archivos: integrado en una aplicación de consulta de archivos digitalizados, el modelo puede ofrecer búsqueda por texto sobre documentos que de otro modo solo serían consultables como imágenes.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son las métricas de validación sobre las páginas de desarrollo (3 páginas, 108 líneas, con contraste estirado y decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,2763 |
| WER (Word Error Rate) | 0,7425 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no procede aplicarlos a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: con 87,3 millones de parámetros en precisión FP32, el modelo ocupa aproximadamente 0,35 GB de pesos; en FP16, unos 0,17 GB. La VRAM total dependerá del tamaño de las imágenes de entrada y del batch.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 3060, RTX 4090 o A100 funcionan sin problema.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: no se especifican en la model card; al ser un checkpoint safetensors de ViT+CTC, requeriría un script de inferencia propio (por ejemplo, con PyTorch y la librería transformers o código del autor). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no están orientados a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no cita alternativas ni benchmarks frente a otros lectores CTC o sistemas OCR de hebreo histórico, por lo que la comparativa se indica como no disponible.

| Modelo | Parámetros | Contexto | CER dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b2-p3ft-k12p-seed44 | 87,3 M | no aplica | 0,2763 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: entrenado sobre 326 líneas de 12 páginas del corpus Pinkas; el rendimiento fuera de ese dominio (otras manos, épocas o géneros documentales) es incierto y probablemente degradado.
- Métricas de validación modestas: CER de 0,2763 y WER de 0,7425 sobre solo 108 líneas indican que la transcripción requiere revisión humana; no es apto para producción sin corrección posterior.
- Sesgo de corpus: el modelo refleja las características de las páginas de entrenamiento (contraste estirado, adaptaciones concretas) y puede fallar con imágenes en condiciones distintas.
- Riesgo de alucinación de caracteres: como todo modelo CTC, puede producir secuencias plausibles pero incorrectas en regiones ambiguas de la imagen.
- Limitaciones de idioma: no hay información sobre soporte de otros idiomas o escrituras; se asume hebreo manuscrito histórico exclusivamente.
- Licencia MIT: permite uso comercial, pero los datos de entrenamiento (Pinkas Dataset) están bajo CC-BY-4.0, lo que puede imponer obligaciones de atribución en productos derivados.
- Sin pipeline declarado en Hugging Face ni documentación de inferencia: la integración requiere trabajo adicional por parte del usuario.
- Modelo experimental de investigación (serie exp42, semilla 44): no hay garantía de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b2-p3ft-k12p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-ctc-p3-pinkasglyph-k12p-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org (referencia citada en la model card; no se proporciona URL directa en la información disponible)
