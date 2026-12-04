# cyttic/exp42-crnn-real-aug-k6p

## Resumen

exp42-crnn-real-aug-k6p es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, por sus siglas en inglés) desarrollado por el usuario cyttic en el contexto del llamado "Pinkas pilot" (experimento 42, ejecución `crnn_real_aug_k6_s42`). Se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC entrenada desde cero para leer líneas de texto manuscrito del dataset Pinkas, un corpus de manuscritos hebreos históricos. El modelo se ha afinado con 136 líneas reales extraídas de 6 páginas adaptadas del corpus, aplicando aumento de datos en tiempo de entrenamiento mediante el script `pinkas_augment.py`.

Con 5.329.926 parámetros, es un modelo compacto orientado a una tarea muy específica: la transcripción de líneas manuscritas. No es un modelo de lenguaje generativo ni un modelo multimodal generalista, sino un componente especializado de un pipeline de digitalización documental. Su relevancia radica en que demuestra un flujo de trabajo reproducible (semilla fija 42, registro de entrenamiento y predicciones de desarrollo publicadas) sobre un corpus académico abierto, lo que facilita la replicación y la evaluación por parte de investigadores en humanidades digitales.

El rendimiento publicado en el conjunto de desarrollo es modesto: CER de 0,2311 y WER de 0,6658 sobre 3 páginas (108 líneas) con contraste estirado y decodificación voraz. Estos valores sitúan al modelo en una fase piloto, adecuada para experimentación y análisis de errores, pero no para producción sin un post-procesado o un corpus de entrenamiento mayor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas de imagen, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscrito hebreo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con función de pérdida CTC, el esquema clásico para reconocimiento de texto en imágenes: una pila convolucional extrae características de la imagen de la línea, una capa recurrente modela la secuencia y la decodificación CTC alinea la salida con la transcripción sin necesidad de segmentación a nivel de carácter. El modelo se entrena "from scratch" (sin inicialización desde un checkpoint previo) con semilla 42, sobre 136 líneas reales de 6 páginas adaptadas del corpus Pinkas.

El entrenamiento incorpora aumento de datos en tiempo de ejecución mediante `exp42_pinkas/pinkas_augment.py`, lo que mitiga el reducido tamaño del conjunto (136 líneas). No se documentan en la información disponible el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no procede en un modelo CTC de reconocimiento). Tampoco se detallan innovaciones como decodificación especulativa o atención lineal; el pipeline es el estándar CRNN+CTC. El repositorio incluye `results.json`, `dev_predictions.tsv` y el registro de entrenamiento, lo que permite auditar el proceso.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea sobre imágenes del corpus Pinkas (manuscrito hebreo histórico).
- Decodificación CTC voraz (greedy) sobre las predicciones del modelo.
- Funciona con imágenes preprocesadas mediante estiramiento de contraste (contrast-stretched), según la evaluación de desarrollo.
- Aumento de datos integrado en el entrenamiento (no es una capacidad de inferencia, pero condiciona su robustez).
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el entrenamiento se limita al corpus Pinkas.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales.

## Casos de uso

- Digitalización de manuscritos hebreos históricos: el modelo transcribe líneas del corpus Pinkas y puede integrarse en un pipeline de preservación documental para generar transcripciones preliminares que un revisor humano corrija después, dado su CER de 0,23.
- Investigación en humanidades digitales: sirve como línea base reproducible (semilla fija, registro y predicciones publicadas) para comparar variantes de aumento de datos o arquitecturas CRNN sobre el mismo corpus.
- Análisis de errores y anotación asistida: las predicciones de desarrollo (`dev_predictions.tsv`) permiten estudiar patrones de error por carácter y guiar la ampliación del conjunto de entrenamiento.
- Prototipado de lectores CTC: al ser un modelo pequeño (5,3 M de parámetros), es adecuado para experimentar con preprocesado de imagen (contraste, binarización) y decodificación CTC en entornos con recursos limitados.
- Docencia y formación: su tamaño reducido y su licencia MIT lo hacen apropiado para ejercicios prácticos de entrenamiento de CRNN y evaluación con CER/WER.
- Componente de un sistema mayor de transcripción: puede combinarse con un modelo de lenguaje para corregir la salida CTC y reducir el WER de 0,6658 en flujos de post-procesado.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto |
|---|---|---|
| CER | 0,2311 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |
| WER | 0,6658 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros, el modelo cabe holgadamente en cualquier GPU consumer (menos de 1 GB en fp32).
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 3060 o superior es más que suficiente. Para entrenamiento desde cero, una GPU consumer de gama media acelera el proceso.
- Cabe en GPU consumer: sí, en prácticamente todas (GTX 1650, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: al ser un modelo CRNN en safetensors, requiere cargarlo con PyTorch y ejecutar el pipeline de preprocesado e inferencia propio del autor; no es compatible directamente con vLLM, llama.cpp u Ollama, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-k6p | 5,3 M | no aplica | CER 0,2311 / WER 0,6658 (dev) | MIT | Hugging Face |
| CRNN+CTC estándar (Shi et al., 2015) | variable | no aplica | no disponible | según implementación | referencia académica |
| Modelos HTR tipo Kraken | variable | no aplica | no disponible | según modelo | código abierto |

No se dispone en la información proporcionada de comparativas numéricas con alternativas concretas sobre el mismo conjunto de desarrollo; los modelos citados son referencias de la categoría y no se han evaluado aquí con los mismos datos.

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,2311 y WER de 0,6658 indican que aproximadamente uno de cada cuatro caracteres y dos de cada tres "palabras" se transcriben incorrectamente; no es apto para producción sin revisión humana.
- Conjunto de entrenamiento muy reducido (136 líneas), lo que provoca sobreajuste y escasa generalización a otras manos, épocas o estilos caligráficos.
- Entrenado exclusivamente sobre el corpus Pinkas; no hay evidencia de capacidades multilingües ni de robustez ante otros alfabetos o idiomas.
- Riesgo de alucinación: la decodificación CTC puede producir secuencias plausibles pero incorrectas en zonas de la imagen ambiguas o degradadas.
- Dependencia del preprocesado: los resultados publicados se obtuvieron con contraste estirado; otros preprocesados pueden alterar el rendimiento.
- Sesgos conocidos: no documentados en la información disponible, pero el corpus Pinkas está sesgado hacia un tipo de manuscrito histórico concreto.
- Licencia MIT: permite uso comercial y modificación, pero el corpus Pinkas subyacente (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana) está bajo CC-BY-4.0, por lo que debe respetarse la atribución correspondiente.
- El repositorio ocupa 0,0 GB según la información disponible; conviene verificar el contenido real al descargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-k6p
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); enlace directo no disponible en la información proporcionada.
