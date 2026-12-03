# cyttic/exp42-crnn-real-aug-pinkasadapt-seed43

## Resumen

exp42-crnn-real-aug-pinkasadapt-seed43 es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, por sus siglas en inglés) desarrollado por el usuario cyttic en Hugging Face. Se trata de una red neuronal convolucional recurrente (CRNN) con función de coste CTC, entrenada desde cero para leer líneas de texto manuscrito del corpus Pinkas, un conjunto de documentos históricos hebreos. El modelo forma parte de una serie de experimentos (exp42) orientados a la adaptación de sistemas HTR a dominios documentales específicos.

El modelo es deliberadamente pequeño: cuenta con 5.329.926 parámetros y un tamaño de repositorio de 0,0 GB, lo que lo sitúa en la categoría de modelos ligeros para tareas de visión y secuencias. Se ha entrenado con 564 líneas reales del corpus Pinkas correspondientes a 18 páginas adaptadas, aplicando aumentación de datos en tiempo de entrenamiento. La relevancia de este modelo radica en su especialización: no es un modelo de propósito general, sino una herramienta de nicho para digitalización y transcripción automática de manuscritos históricos.

La ficha se basa exclusivamente en la información disponible en la model card y en los metadatos de Hugging Face. No se dispone de información sobre arquitectura detallada, composición del dataset de entrenamiento, ni resultados de benchmarks estándar, por lo que varios apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con CTC (red convolucional recurrente) |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus Pinkas es hebreo histórico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a una CRNN (Convolutional Recurrent Neural Network) con decodificación CTC, un diseño clásico en reconocimiento de texto manuscrito. Las capas convolucionales extraen características visuales de la imagen de la línea de texto y las capas recurrentes modelan la secuencia de caracteres, mientras que CTC permite alinear secuencias sin segmentación previa a nivel de carácter. El modelo se ha entrenado desde cero (finetune from scratch) con semilla 43, dentro del experimento exp42 del autor.

El entrenamiento utilizó 564 líneas reales del corpus Pinkas procedentes de 18 páginas adaptadas, con aumentación de datos activada mediante el script `exp42_pinkas/pinkas_augment.py`. El corpus Pinkas proviene de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019), publicado bajo licencia CC-BY-4.0. No se especifican el número total de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO, que en un modelo HTR no resultan habituales. Tampoco se detalla la profundidad de las capas convolucionales o recurrentes.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de documentos históricos del corpus Pinkas.
- Decodificación CTC con estrategia greedy (la reportada en la model card para el conjunto de desarrollo).
- Entrenamiento con aumentación de datos para mejorar la robustez frente a variaciones en la escritura.
- Adaptación a un dominio documental específico (18 páginas del corpus Pinkas).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del corpus de entrenamiento.
- No se documenta modo thinking, visión general, audio ni otras capacidades especiales.

## Casos de uso

- Digitalización de manuscritos históricos hebreos: el modelo puede transcribir líneas de texto de documentos del corpus Pinkas, facilitando la creación de ediciones digitales y la búsqueda full-text en archivos históricos. Su especialización en este dominio lo hace adecuado frente a modelos OCR genéricos.
- Investigación en HTR: sirve como punto de partida reproducible (semilla 43, configuración documentada) para experimentos de adaptación de dominio en reconocimiento de escritura manuscrita.
- Evaluación de técnicas de aumentación: al haberse entrenado con aumentación activada, permite comparar su efecto frente a variantes sin aumentación dentro de la misma serie experimental exp42.
- Transcripción asistida para historiadores: integrado en un pipeline de preprocesado de imágenes (contraste estirado, segmentación de líneas), puede generar transcripciones preliminares que un experto revise, reduciendo el tiempo de transcripción manual.
- Benchmarking de modelos ligeros: con 5,3 millones de parámetros, es útil como línea base de bajo coste computacional para comparar arquitecturas CRNN-CTC en tareas de lectura de manuscritos.
- Docencia y formación: su tamaño reducido y licencia MIT permiten usarlo en cursos de visión por computador y aprendizaje profundo para ilustrar pipelines HTR completos (imagen, CRNN, CTC, decodificación).

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la model card son los del conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1127 |
| WER (Word Error Rate) | 0,3769 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, lo que es esperable dado que se trata de un modelo HTR y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (5,3 millones de parámetros, aproximadamente 21 MB en fp32), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090 o incluso una GPU integrada moderna son suficientes.
- Cabe en GPU consumer: sí, en todas las gamas actuales e incluso en CPU para inferencia por líneas.
- Opciones de despliegue: al ser un modelo CRNN con pesos safetensors, requiere un runtime compatible con la arquitectura del autor (PyTorch es la opción natural); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por línea en GPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no cita alternativas ni establece comparaciones con otros sistemas HTR. Se indica "no disponible".

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente con 564 líneas de 18 páginas del corpus Pinkas; su generalización a otros documentos, escrituras o dominios es muy limitada y no está evaluada.
- El CER de 0,1127 y el WER de 0,3769 se han medido en el conjunto de desarrollo con contraste estirado y decodificación greedy; el rendimiento en datos reales sin preprocesado puede ser peor.
- No se documentan sesgos conocidos, pero al tratarse de un corpus histórico concreto, el modelo puede reflejar las particularidades de esa colección y fallar en variantes de escritura no representadas.
- Riesgo de alucinación: en HTR, el equivalente es la sustitución o inserción de caracteres incorrectos; con un WER de 0,3769, aproximadamente una de cada tres palabras puede contener errores, lo que exige revisión humana en producción.
- Restricciones de licencia: el modelo se distribuye bajo licencia MIT, que permite uso comercial; sin embargo, el corpus Pinkas subyacente está bajo CC-BY-4.0, por lo que debe respetarse la atribución correspondiente.
- No se documentan limitaciones de contexto ni de idioma más allá de las derivadas del corpus de entrenamiento.
- La fecha de creación del repositorio (2026-12-03) y el hecho de que tenga 0 descargas y 0 likes sugieren que es un experimento reciente y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-pinkasadapt-seed43
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019): no se proporciona el enlace directo en la información disponible; referencia bibliográfica citada en la model card.
