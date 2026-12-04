# cyttic/exp42-crnn-real-aug-k6p-seed43

## Resumen

exp42-crnn-real-aug-k6p-seed43 es un modelo de reconocimiento óptico de caracteres manuscritos (handwritten text recognition, HTR) desarrollado por el usuario cyttic en el contexto de un proyecto de investigación denominado "Pinkas pilot (exp42)". Consiste en una red neuronal convolucional recurrente (CRNN) con función de pérdida CTC, entrenada desde cero sobre 136 líneas reales extraídas de 6 páginas del dataset Pinkas, un corpus de manuscritos hebreos históricos. El modelo no es un modelo de lenguaje generativo ni un asistente conversacional: es un lector de líneas de texto manuscrito.

El modelo se publica como un checkpoint de 5.329.926 parámetros (aproximadamente 5,3 millones) en formato safetensors, con licencia MIT. Su relevancia es acotada y experimental: se trata de un artefacto de investigación para transcripción de manuscritos históricos, no de un modelo de propósito general. El entrenamiento incluyó aumentación de datos en tiempo de entrenamiento mediante el script `pinkas_augment.py` del propio proyecto.

Los resultados reportados por el autor en las páginas de desarrollo (3 páginas, 108 líneas, con estiramiento de contraste y decodificación greedy) son un CER de 0,2436 y un WER de 0,6815. Estos valores indican un rendimiento modesto, coherente con un corpus de entrenamiento muy reducido (136 líneas) y un modelo pequeño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus Pinkas es de manuscritos hebreos) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con pérdida CTC, el esquema clásico para reconocimiento de texto en imagen: una pila convolucional extrae características de la imagen de la línea de texto, una capa recurrente modela la secuencia y la decodificación CTC alinea la salida con la transcripción sin necesidad de segmentación a nivel de carácter. El modelo se entrena "from scratch" (sin inicialización desde otro checkpoint) con semilla 43.

El entrenamiento utilizó 136 líneas reales de 6 páginas del dataset Pinkas, con aumentación de datos activada en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`. No se especifica el número de tokens ni de épocas, ni si hubo etapas de refinamiento posteriores. La evaluación se realizó sobre 3 páginas de desarrollo (108 líneas) con estiramiento de contraste y decodificación greedy, reportando CER 0,2436 y WER 0,6815.

## Capacidades

- Reconocimiento de líneas de texto manuscrito (HTR) sobre imágenes de línea, mediante decodificación CTC.
- Transcripción de manuscritos del corpus Pinkas (hebreo histórico), con las limitaciones derivadas del pequeño conjunto de entrenamiento.
- No dispone de generación de texto libre, razonamiento, código, matemáticas ni visión general.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo está orientado al dominio específico del corpus Pinkas.
- No dispone de modo de razonamiento (thinking), audio ni otras modalidades.

## Casos de uso

- Transcripción asistida de manuscritos hebreos históricos: el modelo puede procesar imágenes de línea y producir una hipótesis de transcripción que un paleógrafo revise y corrija, aprovechando el CER de 0,2436 reportado en desarrollo.
- Prototipado de pipelines HTR: sirve como componente de referencia para comparar arquitecturas CRNN+CTC frente a enfoques basados en transformers en tareas de transcripción de manuscritos.
- Investigación en aumentación de datos: el checkpoint permite reproducir el efecto de `pinkas_augment.py` sobre el rendimiento en un corpus pequeño (136 líneas).
- Indexación y búsqueda aproximada en archivos digitalizados: las transcripciones generadas, aun con errores, pueden alimentar índices de texto para localizar páginas relevantes antes de la revisión humana.
- Reproducibilidad experimental: al incluir `results.json`, `dev_predictions.tsv` y el log de entrenamiento, el modelo sirve para replicar el experimento exp42 con la semilla 43.
- Docencia y formación en HTR: ejemplo compacto (5,3 M de parámetros) para ilustrar el flujo completo de un lector CTC, desde la imagen de línea hasta la secuencia de caracteres.

## Benchmarks y rendimiento

| Metrica | Conjunto | Valor |
|---|---|---|
| CER | Dev: 3 paginas, 108 lineas, contraste estirado, greedy | 0,2436 |
| WER | Dev: 3 paginas, 108 lineas, contraste estirado, greedy | 0,6815 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no son aplicables a un modelo de reconocimiento de texto manuscrito.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 5,3 M de parámetros, el modelo en precisión completa ocupa del orden de decenas de megabytes, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con suficiente memoria para el lote de imágenes de línea; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada moderna son suficientes.
- Cabe en GPU consumer: sí, sin restricciones prácticas de memoria.
- Opciones de despliegue: al ser un checkpoint safetensors de una arquitectura CRNN específica, requiere el código del proyecto `exp42_pinkas` para cargarlo; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje transformer generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-k6p-seed43 | 5,3 M | no aplica | CER 0,2436 / WER 0,6815 (dev propio) | MIT | Hugging Face |
| Alternativas HTR para manuscritos hebreos | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos OCR genericos (p. ej. TrOCR) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos verificables en la información proporcionada; las alternativas de la misma categoría no están documentadas aquí, por lo que la comparación cuantitativa se marca como no disponible.

## Limitaciones y advertencias

- Corpus de entrenamiento muy reducido (136 líneas de 6 páginas): alta probabilidad de sobreajuste y escasa generalización a otras manos, épocas o estilos caligráficos.
- CER de 0,2436 y WER de 0,6815 en desarrollo: el WER superior al 68 % implica que más de dos tercios de las palabras presentan algún error; no apto para transcripción automática sin revisión humana.
- Sesgos conocidos: no documentados; el modelo está sesgado hacia el subconjunto concreto del corpus Pinkas empleado.
- Riesgo de alucinación: en decodificación CTC el modelo puede producir secuencias de caracteres plausibles pero incorrectas, especialmente en zonas de la imagen ambiguas.
- Limitaciones de idioma: no se declaran idiomas soportados; el dominio es el hebreo histórico del corpus Pinkas y no hay garantías fuera de él.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación; el dataset Pinkas subyacente es CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que debe respetarse la atribución correspondiente.
- Caveat para producción: el modelo requiere el código del proyecto `exp42_pinkas` para la carga y el preprocesado (estiramiento de contraste), y no está integrado en frameworks de serving estándar.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-k6p-seed43
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona URL directa en la información disponible.
- Repositorio del proyecto `exp42_pinkas` (script `pinkas_augment.py`): no disponible como enlace en la información proporcionada.
- Paper o blog asociado: no disponible.
