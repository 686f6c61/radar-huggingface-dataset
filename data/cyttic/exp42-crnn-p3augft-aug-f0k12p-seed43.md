# cyttic/exp42-crnn-p3augft-aug-f0k12p-seed43

## Resumen

exp42-crnn-p3augft-aug-f0k12p-seed43 es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el autor cyttic dentro de la serie experimental "exp42". No es un modelo de lenguaje: es un lector de líneas de texto manuscrito entrenado específicamente sobre el corpus Pinkas, un conjunto de documentos históricos hebreos manuscritos. El modelo parte de un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k` con semilla 43.

El modelo resuelve la transcripción de líneas manuscritas del dataset Pinkas, con 5.329.926 parámetros totales y un tamaño de repositorio inferior a 0,1 GB. Se entrenó con 428 líneas reales de 12 páginas adaptadas del corpus, con aumento de datos activado (`exp42_pinkas/pinkas_augment.py`) y validación cruzada de páginas (held-out). Los resultados publicados en páginas de desarrollo son CER 0.0939 y WER 0.3279 con decodificación greedy sobre 108 líneas de 3 páginas.

Su relevancia es acotada y experimental: se trata de un checkpoint de investigación de bajo perfil (0 descargas, 0 likes en el momento de la consulta), útil como referencia para pipelines de OCR histórico sobre escritura hebrea manuscrita y para reproducir los experimentos de la serie exp42, no como modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas de imagen, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscrito hebreo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una CRNN con salida CTC, el esquema clásico para reconocimiento de texto en imágenes: una pila convolucional extrae características de la imagen de la línea y una capa recurrente modela la secuencia antes de la decodificación CTC, que permite alinear imagen y transcripción sin segmentación explícita a nivel de carácter. El checkpoint es un ajuste fino del modelo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k`, con semilla 43.

El entrenamiento usó 428 líneas reales del corpus Pinkas procedentes de 12 páginas adaptadas, con aumento de datos activado (`exp42_pinkas/pinkas_augment.py`) y un esquema de validación por páginas retenidas (pinkas:Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1). El conjunto de desarrollo consta de 3 páginas y 108 líneas, evaluadas con contraste estirado y decodificación greedy. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un modelo OCR).

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas (OCR a nivel de línea), con salida de transcripción mediante decodificación CTC.
- Entrenado específicamente sobre escritura hebrea manuscrita del corpus Pinkas (documentos históricos).
- Decodificación greedy soportada; los resultados publicados se obtuvieron con este modo.
- Aumento de datos en tiempo de entrenamiento (rotación, entre otras transformaciones del script `pinkas_augment.py`).
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento, visión general, audio ni generación de texto libre.
- Capacidades multilingües: no disponible; el entrenamiento se limita al corpus Pinkas.

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo transcribe líneas manuscritas del corpus Pinkas y puede integrarse en un pipeline de digitalización para generar transcripciones preliminares que luego revise un paleógrafo.
- Investigación en OCR histórico: sirve como checkpoint de referencia para comparar arquitecturas CRNN+CTC frente a modelos transformer en escritura manuscrita semítica.
- Reproducibilidad de experimentos: al publicar `results.json`, `dev_predictions.tsv` y el log de entrenamiento, permite reproducir el ajuste fino y validar el esquema de partición por páginas.
- Generación de datos de entrenamiento: sus predicciones sobre páginas no vistas pueden usarse como pseudoetiquetas para ampliar el corpus anotado, con revisión humana posterior.
- Evaluación de aumento de datos: el checkpoint permite medir el impacto del pipeline `pinkas_augment.py` frente a variantes sin aumento, dado que la serie exp42 incluye checkpoints comparables.
- Búsqueda y recuperación documental: las transcripciones generadas pueden indexarse para búsqueda por texto en colecciones de manuscritos, facilitando el acceso a documentos históricos.
- Prototipado de lectores OCR especializados: por su tamaño reducido (5,3 M de parámetros), es viable entrenarlo y desplegarlo en entornos con recursos limitados para experimentar con dominios de escritura similares.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.0939 |
| WER (Word Error Rate) | 0.3279 |
| Líneas de evaluación | 108 |
| Páginas de evaluación | 3 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 5,3 M de parámetros, los pesos en fp32 ocupan aproximadamente 21 MB y en fp16 unos 11 MB.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) es suficiente; también es viable en CPU para inferencia por lotes pequeños.
- Cabe holgadamente en GPU consumer y en sistemas embebidos con suficiente memoria.
- Opciones de despliegue: al ser un modelo CRNN con pesos safetensors y sin arquitectura de lenguaje estándar, requiere el código de inferencia del proyecto exp42; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER (Pinkas dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-f0k12p-seed43 | 5,3 M | no aplica | 0.0939 | MIT | Hugging Face |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k (modelo base) | no disponible | no aplica | no disponible | MIT (según repo) | Hugging Face |
| Otros modelos OCR de manuscritos hebreos | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo transcribe líneas manuscritas del dominio Pinkas; el rendimiento fuera de ese corpus (otras manos, otras épocas, otros idiomas) es desconocido y probablemente degradado.
- CER del 9,4 % y WER del 32,8 % en desarrollo implican un volumen notable de errores; no es apto para transcripción automática sin revisión humana.
- Riesgo de alucinación léxica: la decodificación CTC puede producir caracteres o palabras plausibles pero incorrectos en pasajes degradados.
- Sesgos: el corpus Pinkas procede de un número limitado de escribas y páginas (12 páginas adaptadas, 428 líneas), lo que puede introducir sesgo hacia estilos concretos de escritura.
- Limitaciones de idioma: no se declaran idiomas soportados; el entrenamiento se limita al hebreo manuscrito del corpus.
- Licencia MIT para el checkpoint, pero el corpus Pinkas subyacente es CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que su uso debe respetar la atribución del dataset.
- Al ser un checkpoint experimental de la serie exp42, no hay garantías de mantenimiento ni soporte.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-f0k12p-seed43
- Modelo base del ajuste fino: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): https://zenodo.org/records/3235201 (referencia citada en la model card)
- Repositorio del autor: https://huggingface.co/cyttic
