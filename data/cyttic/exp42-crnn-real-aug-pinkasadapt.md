# cyttic/exp42-crnn-real-aug-pinkasadapt

## Resumen

`exp42-crnn-real-aug-pinkasadapt` es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito desarrollado por el usuario cyttic en Hugging Face. Se trata de un lector CRNN (Convolutional Recurrent Neural Network) con decodificación CTC, entrenado desde cero para transcribir líneas de texto manuscrito del corpus Pinkas, un conjunto de datos histórico de registros manuscritos judíos publicado en Zenodo en 2019.

El modelo forma parte de una serie de experimentos (exp42) orientados a la adaptación de sistemas de lectura de manuscritos históricos. Con 5.329.926 parámetros, es un modelo compacto y especializado, no un modelo de lenguaje generativo. Su relevancia radica en su aplicación práctica a la digitalización y transcripción automática de documentos históricos manuscritos, un campo donde los modelos genéricos de OCR rinden mal por la variabilidad caligráfica y el deterioro de los soportes.

El entrenamiento empleó 564 líneas reales del corpus Pinkas distribuidas en 18 páginas, con aumento de datos activado. La evaluación en 3 páginas de desarrollo (108 líneas) reporta un CER de 0,1117 y un WER de 0,3750 en decodificación greedy con contraste realzado. El modelo se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por lineas, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN (red neuronal convolucional recurrente) con cabecera de decodificación CTC, un diseño clásico para reconocimiento de texto en imágenes. La parte convolucional extrae características visuales de la línea de texto y la parte recurrente modela la secuencia de caracteres, mientras que CTC permite alinear secuencias de longitud variable sin segmentación explícita a nivel de carácter. No se dispone de información detallada sobre el número de capas, canales o unidades recurrentes.

El entrenamiento se realizó desde cero (finetune from scratch) sobre 564 líneas reales del corpus Pinkas, procedentes de 18 páginas de adaptación, con semilla 42. Se aplicó aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. No se menciona el uso de RLHF, DPO ni datos sintéticos adicionales. El corpus Pinkas proviene de Rabaev, Kurar Barakat y El-Sana, publicado en Zenodo en 2019 bajo licencia CC-BY-4.0.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea mediante decodificación CTC.
- Transcripción de documentos históricos manuscritos del corpus Pinkas.
- Robustez parcial frente a variaciones de contraste, gracias al preprocesamiento con realce de contraste empleado en evaluación.
- Aumento de datos integrado en el flujo de entrenamiento para mejorar la generalización.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No es un modelo generativo de texto ni multilingüe en el sentido convencional.
- No dispone de modo thinking, visión general ni audio.

## Casos de uso

- Digitalización de archivos históricos: el modelo transcribe líneas manuscritas del corpus Pinkas, lo que permite convertir registros históricos en texto indexable y buscable.
- Investigación genealógica y estudios históricos: facilita la lectura automatizada de registros comunitarios manuscritos, reduciendo el trabajo manual de transcripción.
- Preservación digital en bibliotecas y archivos: sirve como componente de pipelines de digitalización para fondos manuscritos con caligrafía similar a la del corpus de entrenamiento.
- Anotación asistida: genera transcripciones preliminares que revisores humanos pueden corregir, acelerando la creación de corpus anotados.
- Evaluación de técnicas de aumento de datos: al documentar el efecto de la aumentación en un CRNN, resulta útil como referencia metodológica en experimentos de OCR histórico.
- Prototipado de sistemas OCR especializados: su tamaño reducido (5,3 M de parámetros) permite integrarlo en entornos con recursos limitados para pruebas de concepto.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card y corresponden al conjunto de desarrollo (3 páginas, 108 líneas, contraste realzado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1117 |
| WER (Word Error Rate) | 0,3750 |
| Conjunto de evaluacion | 3 paginas, 108 lineas (dev) |
| Decodificacion | greedy |
| Preprocesamiento | contraste realzado |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB dado el tamaño de 5,3 M de parámetros en safetensors.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) es suficiente; también funciona en CPU para inferencia por lotes pequeños.
- Cabe en cualquier GPU consumer e incluso en dispositivos embebidos con suficiente memoria.
- Opciones de despliegue: carga directa con PyTorch/safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-pinkasadapt | 5,3 M | no aplica | OCR manuscrito (Pinkas) | MIT | Hugging Face |
| TrOCR (Microsoft) | 334 M (base) | no aplica | OCR manuscrito e impreso | MIT | Hugging Face |
| CRNN clasico (original) | variable | no aplica | OCR de texto | variable | Multiples repos |

No se dispone de datos de rendimiento comparativos publicados en la información proporcionada. La comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Entrenado exclusivamente con 564 líneas del corpus Pinkas; la generalización a otros corpus, caligrafías o idiomas es muy limitada.
- El WER de 0,3750 indica que aproximadamente una de cada tres palabras se transcribe incorrectamente en el conjunto de desarrollo, lo que exige revisión humana en producción.
- El CER y WER reportados corresponden a solo 108 líneas de 3 páginas, una muestra pequeña que puede no ser representativa.
- No se documentan sesgos específicos, pero al tratarse de un corpus histórico concreto puede heredar sesgos de la caligrafía y el estilo de los escribanos representados.
- Riesgo de alucinación en el sentido de transcripciones incorrectas plausibles, especialmente en caracteres ambiguos o deteriorados.
- Licencia MIT permite uso comercial, pero el corpus de entrenamiento Pinkas está bajo CC-BY-4.0, lo que puede requerir atribución en determinados usos.
- No se especifican los idiomas soportados; el corpus Pinkas es de manuscritos históricos, presumiblemente en hebreo o lenguas relacionadas, pero no se confirma.
- No apto para OCR de texto impreso moderno ni para tareas generativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-pinkasadapt
- Corpus Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): https://zenodo.org/record/3234305 (referencia citada en la model card; URL exacta no verificada en la información disponible)
