# cyttic/trocr-small-BY5-bridgeinit-selfinit

## Resumen

trocr-small-BY5-bridgeinit-selfinit es un modelo de reconocimiento óptico de caracteres (OCR) basado en la arquitectura TrOCR en su variante small, desarrollado por el usuario cyttic. Se trata de un ajuste fino (fine-tuning) del checkpoint cyttic/trocr-hebrew-small-untrained, un modelo TrOCR small orientado a hebreo que aún no había sido entrenado. El resultado es un modelo vision-encoder-decoder para la tarea image-text-to-text, es decir, recibe una imagen de texto y genera la transcripción correspondiente.

El modelo tiene 235.097.600 parámetros y un tamaño de repositorio de 2,8 GB, lo que lo sitúa en la gama ligera de modelos OCR. La relevancia de esta ficha es limitada pero concreta: se trata de un experimento de investigación sobre inicialización de puentes (bridge init) y autoinicialización en el ajuste fino de TrOCR para hebreo, con resultados de evaluación todavía muy pobres (CER de 0,7729 y WER de 1,1879), lo que indica que el modelo no es apto para uso en producción sin un entrenamiento adicional sustancial.

La licencia MIT facilita su reutilización y experimentación, pero la ausencia de documentación sobre el dataset de entrenamiento, los idiomas soportados y los casos de uso previstos limita seriamente su evaluación. Esta ficha recoge toda la información disponible y señala explícitamente los datos que el autor no ha publicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR small) |
| Parámetros totales | 235.097.600 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers) |
| Idiomas soportados | no disponible (el modelo base está orientado a hebreo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR, un diseño vision-encoder-decoder en el que un encoder visual procesa la imagen del texto y un decoder autorregresivo genera la secuencia de caracteres. La variante small reduce el número de parámetros respecto a las versiones base y large, lo que abarata la inferencia a costa de capacidad. El checkpoint parte de cyttic/trocr-hebrew-small-untrained, un modelo sin entrenar, y aplica una estrategia de inicialización denominada en el nombre del modelo como bridge init y self init, presumiblemente orientada a estabilizar el arranque del ajuste fino.

El entrenamiento se realizó durante 1 época con un total de 15.500 pasos, batch size efectivo de 16 (batch 8 con acumulación de gradientes de 2), learning rate de 5e-5 con scheduler lineal y 1.550 pasos de warmup, optimizador AdamW fused y precisión mixta nativa AMP. El dataset de entrenamiento no está documentado ("unknown dataset" en la model card). La pérdida de validación descendió de 6,5331 a 6,0410 a lo largo del entrenamiento, con un CER que osciló entre 0,7657 y 0,7982 y un WER entre 1,1255 y 1,2820, sin una mejora clara y sostenida más allá del paso 8.000.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de texto, generando la transcripción como texto.
- Pipeline image-text-to-text de transformers, integrable mediante AutoProcessor y VisionEncoderDecoderModel.
- Entrenamiento con métricas de CER y WER, lo que permite evaluar la calidad de transcripción carácter a carácter y palabra a palabra.
- No hay evidencia documentada de soporte de tool calling ni function calling.
- No hay evidencia documentada de capacidades de agente ni de razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo base está orientado a hebreo y el autor no declara idiomas.
- No se documentan modos especiales como thinking mode, visión general, audio ni otras modalidades.

## Casos de uso

- Investigación en inicialización de modelos OCR: el modelo sirve como punto de partida para estudiar el efecto de bridge init y self init en el ajuste fino de TrOCR, comparando curvas de pérdida y CER frente a inicializaciones aleatorias.
- Reproducción de experimentos de OCR en hebreo: dado que el checkpoint base es hebreo, puede emplearse como referencia en pipelines de investigación que evalúen la viabilidad de TrOCR small para esta lengua, siempre con la advertencia de que el CER actual (0,7729) es demasiado alto para uso real.
- Baseline para comparativas académicas: útil como línea base de bajo coste computacional (235 M de parámetros) frente a modelos OCR más grandes en estudios de escalado.
- Pruebas de integración del pipeline image-text-to-text de transformers: permite validar el flujo de carga, preprocesado y generación en entornos de desarrollo antes de sustituir el modelo por uno entrenado.
- Docencia y formación: ejemplo práctico de ajuste fino de un vision-encoder-decoder con métricas CER y WER, adecuado para talleres sobre evaluación de OCR.
- Generación de datos sintéticos de entrenamiento: aunque con baja calidad, puede usarse para producir transcripciones aproximadas que luego se filtren manualmente en la construcción de datasets de OCR.
- No se recomienda su uso en atención al cliente, generación de código, matemáticas ni ninguna tarea de texto general, ya que no es un modelo de lenguaje y no ha sido entrenado para ello.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto de evaluación no especificado):

| Métrica | Valor |
|---|---|
| Loss (evaluación) | 6,0410 |
| CER | 0,7729 |
| WER | 1,1879 |

Evolución durante el entrenamiento (extracto):

| Paso | Validation loss | CER | WER |
|---|---|---|---|
| 2000 | 6,5331 | 0,7890 | 1,2575 |
| 8000 | 6,1586 | 0,7657 | 1,1255 |
| 12000 | 6,0781 | 0,7771 | 1,1789 |
| 15500 | 6,0410 | 0,7729 | 1,1879 |

No se han publicado resultados comparativos con otros modelos en la información disponible. Un WER superior a 1 indica que el número de errores a nivel de palabra supera el número de palabras de referencia, lo que confirma que el modelo no ha convergido a una calidad utilizable.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (235 M de parámetros) más memoria para activaciones y el encoder visual; en la práctica, menos de 2 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son suficientes y en la mayoría de casos sobredimensionadas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers con VisionEncoderDecoderModel y TrOCRProcessor; exportación a ONNX para inferencia optimizada; no se documenta soporte específico de vLLM, TGI, llama.cpp ni Ollama, que están orientados a modelos de lenguaje y no a este pipeline.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER/WER publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trocr-small-BY5-bridgeinit-selfinit | 235 M | no disponible | CER 0,7729 / WER 1,1879 | MIT | Hugging Face |
| microsoft/trocr-small-printed | no disponible en la información | no disponible | no disponible | MIT | Hugging Face |
| microsoft/trocr-base-printed | no disponible en la información | no disponible | no disponible | MIT | Hugging Face |
| cyttic/trocr-hebrew-small-untrained | no disponible en la información | no disponible | no disponible (sin entrenar) | no disponible | Hugging Face |

La comparación cuantitativa con alternativas no es posible con los datos proporcionados; los modelos de Microsoft se citan como referencia de la misma familia arquitectónica, pero sus métricas no se han incluido en la información disponible.

## Limitaciones y advertencias

- Calidad insuficiente para producción: CER de 0,7729 y WER de 1,1879 indican que el modelo falla en la mayoría de caracteres y palabras; no debe desplegarse en ningún flujo real sin reentrenamiento.
- Dataset de entrenamiento no documentado: el autor indica "unknown dataset", lo que impide evaluar sesgos, cobertura lingüística y posibles problemas de licencia de los datos.
- Idiomas no declarados: aunque el modelo base es hebreo, no se confirma qué lenguas cubre el ajuste fino ni si el modelo funciona fuera de ese ámbito.
- Riesgo elevado de alucinación en la transcripción: con pérdidas de validación superiores a 6, es probable que el decoder genere secuencias incoherentes o repetitivas.
- Documentación incompleta: la model card está generada automáticamente y deja sin cubrir las secciones de descripción, usos previstos y datos de entrenamiento.
- Licencia MIT: permite uso comercial y modificación, pero el usuario asume toda la responsabilidad sobre la calidad y el origen de los datos de entrenamiento, no verificados por el autor.
- Sin métricas de benchmarks comparativas: no hay resultados en MMLU, HumanEval, GSM8K ni otros estándares, ya que no es un modelo de lenguaje general.
- Modelo de investigación con 20 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/trocr-small-BY5-bridgeinit-selfinit
- Modelo base: https://huggingface.co/cyttic/trocr-hebrew-small-untrained
- Perfil del autor: https://huggingface.co/cyttic
