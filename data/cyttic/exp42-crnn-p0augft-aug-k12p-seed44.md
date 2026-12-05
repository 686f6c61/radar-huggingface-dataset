# cyttic/exp42-crnn-p0augft-aug-k12p-seed44

## Resumen

exp42-crnn-p0augft-aug-k12p-seed44 es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito basado en una arquitectura CRNN (red neuronal convolucional recurrente) con decodificación CTC, desarrollado por el usuario cyttic en el marco del proyecto experimental exp42. No es un modelo de lenguaje: su función es transcribir líneas de texto manuscrito del corpus Pinkas (manuscritos históricos hebreos) a texto digital, resolviendo el problema del reconocimiento de escritura manuscrita en documentos patrimoniales.

El modelo se ha obtenido mediante fine-tuning a partir del checkpoint cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k, con semilla 44, sobre 326 líneas reales del Pinkas Dataset procedentes de 12 páginas adaptadas. Emplea aumento de datos en tiempo de entrenamiento (exp42_pinkas/pinkas_augment.py). Su tamaño es reducido: 5.329.926 parámetros totales, con pesos en formato safetensors y licencia MIT.

Es relevante en el nicho de la transcripción de manuscritos históricos, donde los modelos genéricos de OCR fallan con frecuencia, y sirve como punto de comparación reproducible (semilla fija, predicciones de desarrollo publicadas) dentro de una serie de experimentos controlados del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por líneas, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a manuscrito hebreo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema CRNN clásico para OCR de líneas: un extractor de características convolucional seguido de una capa recurrente y una cabeza de salida con pérdida CTC (Connectionist Temporal Classification), que permite alinear secuencias de imagen y texto sin segmentación explícita por carácter. El identificador del run (`crnn_k12p_p0augft_aug_s44`) indica el uso de una configuración con 12 páginas adaptadas (`k12p`), fine-tuning (`ft`) y aumento de datos activado (`aug`).

El entrenamiento parte del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se ajusta con 326 líneas reales del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0), distribuidas en 12 páginas adaptadas, con semilla 44. Se aplicó aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. El autor publica el registro de entrenamiento, `results.json` y las predicciones de desarrollo (`dev_predictions.tsv`), lo que facilita la reproducibilidad. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición completa del dataset más allá de las líneas citadas.

## Capacidades

- Reconocimiento de texto manuscrito por líneas sobre imágenes de documentos históricos (corpus Pinkas).
- Decodificación CTC codiciosa (greedy) para la transcripción.
- Robustez parcial frente a variaciones de contraste: las páginas de desarrollo se evaluaron con estiramiento de contraste.
- Aumento de datos integrado en el pipeline de entrenamiento para mejorar la generalización.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No dispone de modo de razonamiento, agentes ni capacidades multilingües declaradas.
- No soporta visión general ni audio: la entrada es una imagen de línea de texto manuscrito.

## Casos de uso

- Digitalización de manuscritos históricos hebreos: transcripción automática de líneas del corpus Pinkas para alimentar archivos digitales y proyectos de humanidades digitales, aprovechando el ajuste específico al dominio.
- Investigación en OCR manuscrito: servir como baseline reproducible (semilla fija, predicciones publicadas) para comparar nuevas técnicas de aumento de datos o arquitecturas CRNN.
- Evaluación de pipelines de preprocesado: medir el impacto del estiramiento de contraste y otras transformaciones sobre la tasa de error, usando el conjunto de desarrollo documentado.
- Anotación asistida: generar transcripciones preliminares que un paleógrafo revise y corrija, reduciendo el esfuerzo manual en colecciones extensas.
- Experimentos de fine-tuning controlado: punto de partida para adaptar el reconocedor a otras colecciones manuscritas con pocas líneas etiquetadas, dado su reducido tamaño.
- Docencia y prototipado: modelo ligero (5,3 M de parámetros) que puede ejecutarse en hardware modesto para demostrar el funcionamiento de un pipeline CRNN-CTC de extremo a extremo.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de desarrollo (3 páginas, 108 líneas, con estiramiento de contraste, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.1213 |
| WER (Word Error Rate) | 0.4058 |
| Conjunto de evaluacion | 3 paginas, 108 lineas |
| Decodificacion | Greedy |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en fp32 (5,3 M de parámetros), dado el reducido tamaño del modelo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3050 o superior) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: al ser un CRNN con pesos safetensors, requiere un script de inferencia propio (PyTorch); no es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. Como referencia estructural, podría compararse con otros reconocedores CRNN-CTC para manuscritos históricos, pero no se aportan métricas de esos sistemas.

| Modelo | Parametros | Contexto | CER (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p0augft-aug-k12p-seed44 | 5.329.926 | no aplica | 0.1213 | MIT | Hugging Face |
| Alternativas CRNN-CTC para manuscritos | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado en un único dominio (manuscrito Pinkas); su rendimiento fuera de ese corpus no está documentado y probablemente sea deficiente.
- Las métricas publicadas se calculan sobre solo 108 líneas de desarrollo, por lo que la estimación del error tiene alta varianza.
- El WER de 0.4058 indica que aproximadamente el 40 % de las palabras presentan algún error; no es adecuado para transcripción sin revisión humana.
- No se documentan sesgos específicos, pero al entrenarse con un corpus histórico limitado puede reproducir las particularidades ortográficas y paleográficas de ese conjunto.
- Riesgo de alucinación en el sentido de sustituciones o inserciones de caracteres plausibles pero incorrectos, inherente a la decodificación CTC.
- No se declaran idiomas soportados ni restricciones de uso comercial más allá de la licencia MIT, que permite uso comercial sin garantías.
- No es un modelo generativo: no admite instrucciones, tool calling ni conversación; cualquier uso fuera de OCR de líneas requiere adaptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-k12p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Pinkas Dataset (Zenodo 2019): https://zenodo.org/records/3475100 (referencia citada por el autor; CC-BY-4.0)
