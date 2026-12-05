# cyttic/exp42-crnn-p3augft-aug-f0k12p

## Resumen

exp42-crnn-p3augft-aug-f0k12p es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) desarrollado por cyttic dentro del proyecto experimental "exp42" (Pinkas pilot). Se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC, especializada en la transcripción de líneas de texto manuscrito hebreo del corpus histórico Pinkas. El modelo es un fine-tuning del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k`, entrenado con 428 líneas reales del dataset Pinkas y aumentación de datos activada.

Con 5.329.926 parámetros, es un modelo compacto orientado a una tarea muy específica: la lectura de manuscritos históricos. No es un modelo de lenguaje generativo ni un modelo multimodal generalista, sino un sistema de transcripción secuencial entrenado con datos etiquetados del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). Su relevancia es acotada al ámbito de la investigación en digitalización de patrimonio documental hebreo.

La información pública disponible es escasa: el repositorio no declara pipeline, idiomas ni datos de benchmarks más allá de las métricas de desarrollo reportadas en la model card (CER 0,0920 y WER 0,3247 sobre 108 líneas de 3 páginas de dev). El modelo se publica bajo licencia MIT y los pesos están en formato safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscrito hebreo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con salida CTC, el esquema clásico para reconocimiento de texto en imagen: un extractor convolucional de características seguido de una capa recurrente que modela la secuencia y una cabeza de clasificación decodificada mediante CTC (Connectionist Temporal Classification), lo que permite alinear secuencias de imagen y texto sin segmentación explícita a nivel de carácter. No se dispone de detalles sobre el número de capas, dimensión oculta ni configuración exacta del backbone convolucional en la información proporcionada.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k` y se realiza un fine-tuning con 428 líneas reales del corpus Pinkas, semilla 42 y aumentación de datos activada (script `exp42_pinkas/pinkas_augment.py`, con rotación A1 y fold 0). Las páginas retenidas para evaluación son pinkas:Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1. El conjunto de desarrollo consta de 3 páginas (108 líneas) con contraste estirado y decodificación greedy. No se especifica el número de tokens de entrenamiento ni si hubo etapas de RLHF/DPO (no aplicable en un modelo CTC de OCR).

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen procedentes de manuscritos históricos del corpus Pinkas.
- Transcripción secuencial a nivel de carácter y palabra mediante decodificación CTC.
- Manejo de variabilidad de escritura gracias al entrenamiento con aumentación (rotación y transformaciones aplicadas en tiempo de entrenamiento).
- Especialización en escritura hebrea histórica (glyphs del corpus Pinkas), no en hebreo moderno general.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión general, audio ni generación de texto libre.
- Capacidades multilingües: no disponibles; el modelo está entrenado para un único dominio de escritura.

## Casos de uso

- Digitalización de manuscritos históricos hebreos: el modelo transcribe líneas de imágenes de páginas del corpus Pinkas, lo que permite convertir documentos archivísticos en texto indexable y buscable.
- Investigación en humanidades digitales: sirve como componente de un pipeline de transcripción asistida para estudiar el contenido de registros comunitarios históricos sin transcripción manual completa.
- Preprocesado para motores de búsqueda documental: las transcripciones generadas pueden alimentar índices de texto completo sobre archivos históricos.
- Evaluación comparativa de arquitecturas CRNN: al ser un checkpoint reproducible (semilla 42, configuración documentada), resulta útil como baseline en experimentos de reconocimiento de escritura histórica.
- Fine-tuning sobre nuevos corpus de manuscritos: al partir de un modelo preentrenado en glyphs del Pinkas, puede adaptarse a otras colecciones con pocas líneas etiquetadas.
- Prototipado de pipelines OCR en entornos con recursos limitados: sus 5,3 millones de parámetros permiten inferencia en CPU o GPU de gama baja, adecuado para pruebas de concepto.
- Corpus de entrenamiento para modelos mayores: las transcripciones pueden usarse como datos sintéticos o pseudoetiquetas para entrenar sistemas de OCR a mayor escala.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son métricas sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,0920 |
| WER (Word Error Rate) | 0,3247 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones con otros modelos en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (5,3 M de parámetros, aproximadamente 21 MB de pesos); en la práctica, el consumo vendrá dominado por el framework y los buffers de imagen.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050, RTX 2060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: no se documentan en el repositorio; al ser safetensors, requiere cargar los pesos con PyTorch u otro framework compatible. No hay integración declarada con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un CRNN-CTC).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de OCR de manuscritos históricos ni con alternativas del mismo dominio (por ejemplo, modelos basados en TrOCR o Kraken), por lo que no es posible establecer una comparativa rigurosa sin datos adicionales.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente sobre líneas del corpus Pinkas; el rendimiento fuera de ese estilo de escritura y soporte no está garantizado.
- Dataset de entrenamiento pequeño (428 líneas reales), lo que limita la generalización y aumenta el riesgo de sobreajuste a las páginas de entrenamiento.
- WER de 0,3247 en desarrollo indica que aproximadamente una de cada tres palabras presenta algún error; no es adecuado para transcripción sin revisión humana.
- No se han publicado evaluaciones sobre conjuntos de test independientes ni sobre otras colecciones de manuscritos.
- Riesgo de alucinación en el sentido de sustituciones y omisiones de caracteres propias de la decodificación CTC; no genera texto libre, pero puede producir transcripciones incorrectas con apariencia plausible.
- Idiomas soportados no declarados; no debe asumirse capacidad multilingüe.
- Licencia MIT: permite uso comercial, pero el corpus de entrenamiento (Pinkas Dataset) está bajo CC-BY-4.0, por lo que deben respetarse las condiciones de atribución de los datos subyacentes.
- Sin documentación sobre cuantización ni sobre formatos alternativos de despliegue; la integración en producción requiere trabajo adicional de ingeniería.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-f0k12p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/records/3238895 (referencia citada en la model card; no se incluye URL directa en la información proporcionada)
