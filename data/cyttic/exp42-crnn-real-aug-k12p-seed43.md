# cyttic/exp42-crnn-real-aug-k12p-seed43

## Resumen

exp42-crnn-real-aug-k12p-seed43 es un modelo CRNN (red neuronal convolucional recurrente) con cabecera CTC para reconocimiento óptico de escritura manuscrita (lectura de líneas de texto en imagen), desarrollado por cyttic dentro de un proyecto de investigación denominado "Pinkas pilot" (experimento 42). No es un modelo de lenguaje: es un modelo de visión especializado en transcripción de líneas manuscritas del dataset Pinkas, un corpus de manuscritos hebreos históricos. El modelo se ha entrenado desde cero (finetune from scratch) con 326 líneas reales del dataset, aumentación de datos activada y semilla 43.

El checkpoint contiene 5.329.926 parámetros en formato safetensors, lo que lo sitúa en la categoría de modelos ligeros desplegables en CPU. Su relevancia es acotada y experimental: sirve como referencia reproducible de un pipeline de reconocimiento de texto manuscrito sobre el corpus Pinkas, con métricas de validación publicadas (CER 0,1427 y WER 0,4592 sobre 3 páginas de desarrollo). No se ha publicado información sobre arquitectura detallada, idiomas ni contexto, más allá de lo indicado en la model card.

La licencia es MIT, lo que permite uso comercial y modificación sin restricciones relevantes, aunque el dataset de origen (Pinkas, Zenodo 2019) está bajo CC-BY-4.0 y requiere atribución. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que confirma su carácter de artefacto de investigación más que de modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con cabecera CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible (entrenado sobre líneas manuscritas del corpus Pinkas, presumiblemente hebreo histórico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, el esquema clásico para reconocimiento de texto en imagen: una pila convolucional extrae características de la imagen de la línea, una capa recurrente modela la secuencia y una cabecera CTC produce la transcripción sin necesidad de alineamiento carácter a carácter. El autor indica "finetune from scratch", es decir, entrenamiento desde inicialización aleatoria sobre el subconjunto de datos descrito, con aumentación de datos activada mediante el script `exp42_pinkas/pinkas_augment.py`.

El entrenamiento utiliza 326 líneas reales del dataset Pinkas repartidas en 12 páginas de adaptación, con semilla 43. La validación se realizó sobre 3 páginas de desarrollo (108 líneas) con contraste estirado y decodificación greedy, obteniendo CER 0,1427 y WER 0,4592. No se documenta el número total de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de aumento más allá de la aumentación de imagen mencionada. Tampoco se especifica la profundidad de la pila convolucional, el tipo de capa recurrente (LSTM/GRU) ni el tamaño del vocabulario de salida.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas completas (line-level OCR) mediante decodificación CTC.
- Transcripción de manuscritos del corpus Pinkas, con métricas publicadas sobre páginas de desarrollo.
- Entrenamiento con aumentación de datos, lo que aporta cierta robustez a variaciones de contraste y presentación.
- Despliegue ligero: 5,3 M de parámetros permiten inferencia en CPU sin GPU dedicada.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del OCR.
- No se documentan capacidades multilingües; el entrenamiento se limita al subconjunto Pinkas descrito.
- No dispone de modo thinking ni de etiquetas think en la model card.

## Casos de uso

- Digitalización de manuscritos históricos: el modelo transcribe líneas completas de documentos del corpus Pinkas, adecuado para proyectos de preservación digital que necesiten un lector CTC ligero y reproducible con semilla fija.
- Reproducción de experimentos académicos: al publicarse semilla, configuración de aumentación y métricas de validación, sirve como baseline reproducible para comparar variantes de CRNN en OCR manuscrito.
- Prototipado de pipelines OCR en CPU: con 5,3 M de parámetros, puede integrarse en entornos sin GPU para pruebas de concepto de lectura de líneas manuscritas.
- Etiquetado asistido de corpus: las predicciones de desarrollo (`dev_predictions.tsv`) permiten evaluar la calidad de transcripción antes de incorporar el modelo a un flujo de anotación humana.
- Investigación en aumentación de datos: el script de aumentación publicado permite estudiar el impacto de la aumentación en el CER/WER de un lector CTC.
- Fine-tuning sobre dominios similares: al ser un checkpoint pequeño con licencia MIT, puede servir de inicialización para adaptar el lector a otros corpus de manuscritos con pocas líneas de entrenamiento.
- Docencia y experimentación: ejemplo completo de pipeline CRNN+CTC con métricas y predicciones publicadas, útil para cursos de visión por computador aplicada a OCR.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0,1427 |
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 0,4592 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (5,3 M de parámetros); en la práctica, el cuello de botella es la imagen de entrada, no los pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; también funciona en CPU.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 4090, etc.) y en Raspberry Pi para inferencia por línea.
- Opciones de despliegue: al ser un checkpoint safetensors de una arquitectura CRNN personalizada, requiere cargar los pesos con el código del autor (no incluido en el repo según la información disponible); no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-k12p-seed43 | 5,3 M | OCR de líneas manuscritas (Pinkas) | no aplica | MIT | Hugging Face |
| TrOCR (Microsoft) | 334 M (base) / 558 M (large) | OCR de líneas impresas y manuscritas | no aplica | MIT | Hugging Face |
| CRNN clásico (Shi et al., 2015) | ~8 M | OCR de líneas | no aplica | variable | Repos académicos |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación es orientativa: TrOCR es un transformer mucho mayor y de propósito general, mientras que este checkpoint es un CRNN pequeño especializado en un corpus concreto y con métricas solo sobre su propio conjunto de desarrollo, por lo que no son directamente comparables en rendimiento absoluto.

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación externa.
- Métricas calculadas sobre solo 3 páginas de desarrollo (108 líneas) del mismo corpus, con contraste estirado y decodificación greedy; la generalización a otros documentos no está demostrada.
- WER de 0,4592 indica una tasa de error por palabra elevada, insuficiente para transcripción automática sin revisión humana.
- Entrenado con solo 326 líneas reales, lo que limita la cobertura de estilos, manos y calidades de escaneo.
- No se documentan sesgos, pero el corpus Pinkas es un conjunto histórico específico; el modelo puede fallar en manuscritos fuera de esa distribución.
- La licencia MIT del modelo no exime del cumplimiento de la licencia CC-BY-4.0 del dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), que exige atribución.
- El repositorio no incluye, según la información disponible, el código de definición de la arquitectura, lo que dificulta la carga directa de los pesos sin el código del autor.
- Riesgo de alucinación: en OCR, el equivalente es la sustitución o inserción de caracteres; el CER de 0,1427 implica que aproximadamente 1 de cada 7 caracteres se transcribe incorrectamente en el conjunto de desarrollo.
- No se documentan idiomas soportados ni el vocabulario de salida, lo que impide confirmar el alcance lingüístico real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-k12p-seed43
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): https://zenodo.org/record/3235204 (referencia citada en la model card; no se proporciona URL exacta en la información disponible)
