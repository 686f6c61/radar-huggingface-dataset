# cyttic/exp42-crnn-p3ft-f0k3p-seed44

## Resumen

exp42-crnn-p3ft-f0k3p-seed44 es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, *handwritten text recognition*) desarrollado por el autor cyttic dentro de una serie experimental denominada "exp42". Se trata de un modelo CRNN (red convolucional recurrente) con decodificación CTC entrenado para leer líneas de texto manuscrito del corpus Pinkas, un conjunto de documentos históricos hebreos. El modelo parte de un *fine-tuning* del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-f0k3p-llmgen-50k` y se ha entrenado con 108 líneas reales del corpus, con semilla 44.

Con 5.329.926 parámetros (aproximadamente 5,3 millones), es un modelo muy compacto orientado a una tarea vertical muy específica: la transcripción de líneas manuscritas del Pinkas Dataset. No es un modelo de lenguaje generalista ni un transformer; es un lector CTC especializado. Su relevancia reside en el ámbito de la investigación en HTR histórico y en la digitalización de archivos manuscritos, no en aplicaciones de propósito general.

La información publicada es escasa: la model card documenta el proceso de entrenamiento, las páginas de validación y las métricas de desarrollo (CER 0,2644 y WER 0,7205 sobre 108 líneas de 3 páginas), pero no detalla arquitectura interna, composición del dataset de entrenamiento más allá de las 108 líneas reales, ni resultados de benchmarks estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el corpus Pinkas es manuscrito hebreo histórico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un CRNN con salida CTC, la arquitectura clásica para reconocimiento de texto en imagen: una pila convolucional extrae características de la imagen de la línea manuscrita y una capa recurrente modela la secuencia, con una cabeza de clasificación CTC que alinea caracteres sin segmentación explícita. La model card no especifica el número de capas convolucionales, el tipo de capa recurrente (LSTM/GRU), la dimensión oculta ni el vocabulario de salida.

El entrenamiento consiste en un *fine-tuning* desde el checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-f0k3p-llmgen-50k` con semilla 44, usando 108 líneas reales del Pinkas Dataset procedentes de 3 páginas adaptadas. La aumentación de datos en tiempo de entrenamiento está desactivada. Se aplicó una partición de validación cruzada por pliegues de rotación (A1 rotation fold 0), dejando fuera las páginas `pinkas:Page 127_1`, `122_2`, `113_2`, `121_1`, `114_2` y `116_1`. El corpus de origen es *The Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). No se documentan técnicas de RLHF, DPO ni innovaciones de decodificación más allá de la decodificación greedy empleada en la evaluación.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas del corpus Pinkas (documentos históricos hebreos).
- Transcripción a nivel de línea con alineación CTC (sin segmentación previa de caracteres).
- Salida de secuencia de caracteres con decodificación greedy.
- No soporta *tool calling* ni *function calling*.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo *thinking* ni capacidades de visión general más allá del reconocimiento de texto en imagen.
- Capacidades multilingües: no documentadas; el modelo está especializado en el dominio del corpus Pinkas.
- No es un modelo generativo de texto libre ni un modelo de propósito general.

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo transcribe líneas manuscritas del Pinkas Dataset y puede integrarse en un pipeline de digitalización de documentos históricos, aunque su CER de 0,2644 exige revisión humana posterior.
- Investigación en HTR histórico: sirve como punto de partida o *baseline* reproducible (semilla 44, partición documentada) para experimentos de *fine-tuning* en reconocimiento de manuscritos.
- Evaluación de técnicas de aumentación y partición: al documentar explícitamente la ausencia de aumentación y el esquema de pliegues de rotación, es útil para comparar metodologías de entrenamiento en HTR.
- Prototipado de lectores CTC compactos: con solo 5,3 millones de parámetros, puede desplegarse en entornos con recursos muy limitados para probar arquitecturas CRNN+CTC.
- Extracción de texto para indexación de archivos: las transcripciones, aun con errores, pueden alimentar sistemas de búsqueda aproximada sobre colecciones manuscritas.
- Reproducibilidad de experimentos: la inclusión de `results.json`, `dev_predictions.tsv` y el log de entrenamiento permite auditar y reproducir los resultados de desarrollo.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas de desarrollo sobre 3 páginas (108 líneas, contraste estirado, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (dev) | 0,2644 |
| WER (dev) | 0,7205 |
| Líneas de evaluación | 108 |
| Páginas de evaluación | 3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con otros modelos HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 millones de parámetros en safetensors, el modelo ocupa del orden de decenas de MB en fp32 y menos en fp16, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100); el cuello de botella será el preprocesado de imagen, no el modelo.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos cientos de MB libres; también es viable en CPU para volúmenes moderados.
- Opciones de despliegue: al ser un CRNN CTC en safetensors, requiere cargar los pesos con PyTorch u otro framework compatible; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a LLM).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos HTR ni referencias a alternativas de la misma categoría.

## Limitaciones y advertencias

- Rendimiento limitado: un CER de 0,2644 y un WER de 0,7205 implican que aproximadamente una de cada cuatro letras y siete de cada diez palabras se transcriben incorrectamente; no es apto para producción sin revisión humana.
- Dominio muy restringido: entrenado con solo 108 líneas reales de 3 páginas del corpus Pinkas; la generalización a otros manuscritos, escribas o idiomas no está documentada.
- Sesgo de dominio: al derivar de un corpus histórico concreto, puede fallar sistemáticamente fuera de ese estilo de escritura.
- Riesgo de alucinación de caracteres: como todo modelo CTC, puede producir secuencias plausibles pero incorrectas en zonas ambiguas del manuscrito.
- Idiomas y contexto: no documentados; no debe asumirse soporte multilingüe ni una ventana de contexto en el sentido de los LLM.
- Licencia MIT para el modelo, pero el corpus Pinkas subyacente es CC-BY-4.0; conviene verificar las obligaciones de atribución al redistribuir datos derivados.
- Sin pipeline declarado en Hugging Face: el uso requiere conocer la interfaz de entrada del CRNN, que no se detalla en la model card.
- Modelo experimental ("pilot", "exp42"): no hay garantía de mantenimiento ni de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-f0k3p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-f0k3p-llmgen-50k
- The Pinkas Dataset (Zenodo, 2019, CC-BY-4.0): https://zenodo.org/record/3231730 (referencia citada en la model card; URL exacta no confirmada en la información disponible)
