# cyttic/exp42-crnn-p3augft-aug-k3p

## Resumen

exp42-crnn-p3augft-aug-k3p es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el autor cyttic dentro del proyecto experimental exp42. El modelo no es un modelo de lenguaje generativo: está especializado en transcribir líneas de texto manuscrito del corpus Pinkas, un conjunto de documentos históricos hebreos manuscritos publicados en Zenodo en 2019. El identificador del run (`crnn_p3augft_aug_k3_s42`) indica que se trata de un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k`, con semilla 42 y aumento de datos activado.

El modelo tiene 5.329.926 parámetros totales (aproximadamente 5,3 millones), lo que lo sitúa en la categoría de modelos ligeros de visión por computador, muy alejado de los grandes modelos de lenguaje. Se entrenó sobre 83 líneas reales del corpus Pinkas correspondientes a 3 páginas de adaptación, partiendo de un modelo preentrenado con datos sintéticos generados por LLM. La relevancia de este modelo es acotada: se trata de un experimento de investigación sobre reconocimiento de escritura manuscrita histórica, no de una herramienta de propósito general.

La model card reporta métricas de desarrollo sobre 3 páginas (108 líneas, con contraste estirado y decodificación greedy): CER de 0,1775 y WER de 0,5534. Estos valores indican un rendimiento moderado en caracteres pero débil a nivel de palabra, coherente con un ajuste fino sobre un conjunto de datos muy reducido. El repositorio tiene un tamaño de 0,0 GB reportado y cero descargas y likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por líneas, no de contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el corpus Pinkas es manuscrito hebreo histórico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con cabecera CTC, el esquema clásico para reconocimiento de texto en imagen: una pila convolucional extrae características de la imagen de la línea manuscrita, una capa recurrente modela la secuencia temporal y la salida se decodifica mediante Connectionist Temporal Classification, que permite alinear secuencias de longitud variable sin segmentación previa a nivel de carácter. El modelo es un finetune del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k`, que a su vez se habría preentrenado con glifos Pinkas y datos sintéticos generados por LLM (según el sufijo `llmgen-50k` del identificador).

El ajuste fino se realizó con semilla 42 sobre 83 líneas reales del corpus Pinkas provenientes de 3 páginas de adaptación, con aumento de datos activado mediante el script `exp42_pinkas/pinkas_augment.py`. No se especifica en la información disponible el número de tokens (no aplica en OCR), la composición exacta del dataset de preentrenamiento, ni si se emplearon técnicas de RLHF o DPO (no procede en este tipo de modelo). El corpus Pinkas proviene de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, publicado en Zenodo en 2019 bajo licencia CC-BY-4.0. El repositorio incluye además `results.json`, `dev_predictions.tsv` y el log de entrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas del corpus Pinkas (transcripción a nivel de carácter y palabra).
- Decodificación CTC greedy sobre imágenes de línea con contraste estirado.
- Ajuste específico al dominio de escritura manuscrita histórica hebrea del corpus Pinkas.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de capacidades multilingües declaradas.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras capacidades multimodales más allá del OCR.

## Casos de uso

- Digitalización de manuscritos históricos del corpus Pinkas: el modelo transcribe líneas manuscritas previamente segmentadas, lo que permite convertir imágenes de páginas en texto editable para proyectos de humanidades digitales.
- Investigación en reconocimiento de escritura manuscrita (HTR): sirve como línea base reproducible (semilla 42, augmentation documentado) para comparar variantes de CRNN sobre el mismo corpus.
- Experimentos de ajuste fino con pocos datos: con solo 83 líneas de entrenamiento, el modelo demuestra el comportamiento de un finetune de bajo régimen sobre un checkpoint preentrenado, útil para estudiar técnicas de adaptación de dominio.
- Evaluación de pipelines de OCR con métricas CER/WER: el repositorio incluye `dev_predictions.tsv` y `results.json`, lo que facilita la comparación de predicciones contra referencias y la integración en herramientas de evaluación.
- Generación de datos de entrenamiento aumentados: el script de augmentation empleado puede reutilizarse para expandir corpus pequeños de escritura manuscrita antes de reentrenar modelos similares.
- Reproducción de experimentos académicos: al estar bajo licencia MIT y publicar pesos en safetensors, permite replicar el run `crnn_p3augft_aug_k3_s42` y verificar las métricas reportadas.

## Benchmarks y rendimiento

Los únicos datos disponibles son las métricas de desarrollo reportadas en la model card, medidas sobre 3 páginas (108 líneas) con contraste estirado y decodificación greedy:

| Métrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1775 | Dev (3 páginas, 108 líneas, greedy) |
| WER | 0,5534 | Dev (3 páginas, 108 líneas, greedy) |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son benchmarks aplicables a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida, del orden de decenas de megabytes, dado que el modelo tiene 5,3 millones de parámetros (aproximadamente 21 MB en fp32 y unos 10 MB en fp16).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Una GTX 1650, RTX 3060 o incluso CPU son adecuadas.
- Cabe holgadamente en cualquier GPU consumer e incluso en dispositivos de borde.
- Opciones de despliegue: no se especifican en la información disponible; al ser un modelo CRNN con pesos safetensors, requeriría un runner compatible con la arquitectura (por ejemplo, PyTorch), no siendo directamente compatible con vLLM, llama.cpp u Ollama, orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de HTR/OCR, y no se dispone de datos de benchmarks de alternativas en el material consultado.

## Limitaciones y advertencias

- El ajuste fino se realizó sobre solo 83 líneas reales de 3 páginas, lo que limita la generalización a otras páginas, estilos de escritura o corpus distintos del Pinkas.
- El WER de 0,5534 en dev indica que más de la mitad de las palabras presentan errores, lo que hace inviable su uso en producción sin revisión humana.
- El CER de 0,1775 implica que aproximadamente un 18 % de los caracteres se transcriben incorrectamente en el conjunto de desarrollo.
- Las métricas se calcularon con contraste estirado y decodificación greedy; otros preprocesados o decodificadores podrían alterar los resultados.
- No se declaran idiomas soportados; el dominio es la escritura manuscrita hebrea histórica del corpus Pinkas.
- Riesgo de sobreajuste a las 3 páginas de adaptación y a las condiciones específicas de aumento de datos empleadas.
- La licencia MIT permite uso comercial de los pesos, pero el corpus Pinkas subyacente está bajo CC-BY-4.0, por lo que la atribución correspondiente debe mantenerse.
- No es un modelo de lenguaje: no genera texto libre, no razona, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de LLM.
- El repositorio reporta 0 descargas y 0 likes, sin evidencia de validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-k3p
- Checkpoint base del finetune: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0): https://zenodo.org/records/3475107 (referencia de Zenodo 2019; URL exacta no confirmada en la información disponible)
- Script de aumento de datos `exp42_pinkas/pinkas_augment.py`: no disponible como enlace público en la información proporcionada
