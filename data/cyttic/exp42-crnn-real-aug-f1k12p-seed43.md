# cyttic/exp42-crnn-real-aug-f1k12p-seed43

## Resumen

exp42-crnn-real-aug-f1k12p-seed43 es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, Handwritten Text Recognition) desarrollado por el usuario cyttic en el contexto del proyecto "Pinkas pilot (exp42)". Se trata de un modelo CRNN (Convolutional Recurrent Neural Network) con cabecera CTC entrenado desde cero para leer líneas de texto en documentos manuscritos del corpus Pinkas. No es un modelo de lenguaje generativo: su función es transcribir imágenes de líneas de texto manuscrito a secuencias de caracteres.

El modelo se ha entrenado con 374 líneas reales del corpus Pinkas, con aumento de datos activado en tiempo de entrenamiento (rotación A1, fold 1), y se ha evaluado sobre tres páginas de desarrollo (108 líneas) obteniendo un CER de 0,1301 y un WER de 0,4177 en decodificación greedy con contraste estirado. El checkpoint corresponde a la semilla 43 y a una ejecución de ajuste fino "from scratch" sobre 12 páginas adaptadas.

Con 5.329.926 parámetros, es un modelo compacto orientado a una tarea muy específica de lectura de manuscritos históricos. Su relevancia radica en el dominio: los corpus de manuscritos históricos como Pinkas presentan retos de variabilidad caligráfica, y este tipo de CRNN ligeros son una alternativa práctica frente a modelos multimodales grandes para digitalización de archivos. Los pesos se distribuyen en formato safetensors bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (Convolutional Recurrent Neural Network) con cabecera CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de line-level HTR, no secuencial de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para reconocimiento de texto en imágenes: una pila convolucional que extrae rasgos visuales de la imagen de línea, seguida de capas recurrentes que modelan la secuencia temporal y una cabecera CTC que alinea la salida con la transcripción sin necesidad de segmentación por carácter. El modelo se ha entrenado "from scratch" (sin inicialización desde un checkpoint previo) y posteriormente ajustado en la ejecución `crnn_f1k12p_real_aug_s43` con semilla 43.

Los datos de entrenamiento son 374 líneas reales del corpus Pinkas, extraídas de 12 páginas adaptadas. Se aplicó aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`, incluyendo una transformación de rotación (A1, fold 1). Las páginas retenidas para validación son pinkas:Page 130_2, pinkas:Page 115_1, pinkas:Page 121_2, pinkas:Page 130_1, pinkas:Page 107_1 y pinkas:Page 122_1. El conjunto de desarrollo consta de 3 páginas (108 líneas) evaluadas con contraste estirado y decodificación greedy.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea en documentos históricos del corpus Pinkas.
- Transcripción de secuencias de caracteres mediante decodificación CTC (greedy en la evaluación reportada).
- Robustez parcial a variaciones de caligrafía dentro del dominio Pinkas gracias al aumento de datos con rotación.
- Funcionamiento sobre imágenes de línea con preprocesado de contraste estirado.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de capacidades multilingües declaradas ni de modo "thinking".
- No tiene capacidades de visión general, audio ni generación de texto libre.

## Casos de uso

- Digitalización de archivos históricos Pinkas: el modelo transcribe líneas manuscritas de este corpus concreto, adecuado para proyectos de preservación documental que trabajen con este conjunto.
- Pipeline de HTR por líneas: integrado tras un detector de líneas, permite convertir imágenes de página en texto plano para indexación y búsqueda.
- Investigación en HTR histórico: sirve como baseline reproducible (semilla 43, datos y scripts citados) para comparar técnicas de aumento de datos en manuscritos.
- Extracción de texto para estudios genealógicos o históricos sobre documentos Pinkas, donde el CER de 0,1301 en desarrollo es aceptable con revisión humana.
- Prototipado de sistemas de lectura de manuscritos en entornos con recursos limitados, dado su tamaño reducido (5,3 M de parámetros).
- Generación de transcripciones preliminares para corrección manual en proyectos de crowdsourcing, usando el WER de 0,4177 como referencia de esfuerzo de revisión.
- Evaluación de técnicas de preprocesado (contraste estirado, rotación) sobre un dominio acotado, comparando contra los resultados de desarrollo publicados.

## Benchmarks y rendimiento

| Metrica | Conjunto | Resultado |
|---|---|---|
| CER | Dev (3 paginas, 108 lineas, contraste estirado, greedy) | 0,1301 |
| WER | Dev (3 paginas, 108 lineas, contraste estirado, greedy) | 0,4177 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para pesos en fp32 (5,3 M de parámetros, ~21 MB), más memoria para activaciones de imagen; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna; una RTX 3060 o superior es más que suficiente. Para lotes grandes, A100 o H100 no aportan ventaja significativa por el tamaño del modelo.
- Cabe en GPU consumer (GTX 1060, RTX 2060, RTX 4090, etc.) y también en CPU para inferencia por líneas.
- Opciones de despliegue: al ser un CRNN con pesos safetensors, requiere cargar la arquitectura correspondiente en PyTorch; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-f1k12p-seed43 | CRNN + CTC (HTR) | 5,3 M | no aplica | MIT | Hugging Face |
| Modelos HTR tipo CRNN sobre IAM/READ | CRNN + CTC | variable (millones) | no aplica | variable | Repos académicos |
| Modelos multimodales tipo TrOCR | Transformer encoder-decoder | decenas a cientos de millones | no aplica | variable | Hugging Face |

No se dispone de resultados de benchmarks comparables publicados en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente con 374 líneas del corpus Pinkas; el rendimiento fuera de este corpus no está garantizado.
- Conjunto de entrenamiento pequeño, lo que aumenta el riesgo de sobreajuste a las caligrafías y páginas de entrenamiento.
- WER de 0,4177 en desarrollo indica que una fracción importante de palabras requiere corrección humana.
- No se declaran idiomas soportados; la salida depende del alfabeto presente en el corpus Pinkas.
- No es un modelo generativo ni conversacional: no admite instrucciones en lenguaje natural ni tool calling.
- Riesgo de alucinación en el sentido de sustituciones o inserciones de caracteres por errores de decodificación CTC, especialmente en líneas degradadas.
- Licencia MIT permite uso comercial, pero debe respetarse la atribución del corpus Pinkas (CC-BY-4.0, Rabaev, Kurar Barakat, El-Sana, Zenodo 2019).
- No se han publicado datos de sesgo; al tratarse de un corpus histórico, puede reflejar las características de una colección documental concreta.
- Para producción, se recomienda validar sobre el dominio objetivo y mantener revisión humana dado el CER/WER reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-f1k12p-seed43
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0): https://zenodo.org (referencia citada en la model card; enlace directo no disponible)
