# cyttic/exp42-crnn-real-f0k3p

## Resumen

exp42-crnn-real-f0k3p es un modelo de reconocimiento óptico de caracteres (OCR) de línea completa basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, entrenado para leer líneas manuscritas del corpus Pinkas. Lo publica el usuario cyttic en Hugging Face como parte de una serie experimental denominada «Pinkas pilot (exp42)», en la que esta ejecución concreta (`crnn_f0k3p_real_s42`) corresponde a un ajuste desde cero con semilla 42 sobre 108 líneas reales de tres páginas del corpus.

El modelo no es un modelo de lenguaje generativo, sino un reconocedor de texto especializado: recibe imágenes de líneas manuscritas y produce transcripciones de caracteres. Con 5.329.926 parámetros, es un modelo pequeño y ligero, pensado para experimentación en reconocimiento de escritura histórica, no para despliegue general.

Su relevancia es acotada: sirve como referencia reproducible de un pipeline CRNN/CTC sobre el Pinkas Dataset (documentos manuscritos hebreos), con métricas publicadas en desarrollo de CER 0.3699 y WER 0.8361. Los resultados son modestos y el modelo está claramente en fase experimental, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por línea, sin ventana de contexto de tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN: un extractor de características convolucional seguido de capas recurrentes y una cabeza de salida entrenada con pérdida CTC (Connectionist Temporal Classification), la formulación estándar para alineamiento secuencial sin segmentación explícita a nivel de carácter. El modelo se ha inicializado y entrenado «from scratch» (sin pesos preentrenados), con semilla 42.

El conjunto de entrenamiento son 108 líneas manuscritas reales extraídas de tres páginas adaptadas del corpus Pinkas, con augmentation desactivada en tiempo de entrenamiento. Se menciona «A1 rotation fold 0» como configuración de validación, con páginas retenidas: `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. Las métricas de desarrollo se calcularon sobre tres páginas (108 líneas) con estirado de contraste y decodificación greedy.

## Capacidades

- Reconocimiento de texto manuscrito en líneas completas mediante imagen a transcripción.
- Decodificación CTC que permite salida de secuencia de longitud variable sin segmentación previa.
- Inferencia sobre líneas con estirado de contraste aplicado como preprocesado recomendado en el dev set.
- Especialización en el dominio del corpus Pinkas (escritura manuscrita hebrea de documentos históricos).
- No dispone de generación de texto libre, tool calling, function calling, razonamiento multi-paso, capacidades de visión general ni modo de pensamiento.

## Casos de uso

- Transcripción de líneas manuscritas del corpus Pinkas: el modelo recibe cada línea recortada y devuelve la secuencia de caracteres, directamente aplicable a la digitalización de este conjunto histórico descrito en Zenodo.
- Línea base experimental de investigación en OCR histórico: se usa como punto de partida reproducible (semilla fija, conjunto definido) en estudios comparativos de modelos CRNN/CTC sobre manuscritatura sefardí.
- Evaluación de pipelines de preprocesado: dado que la model card documenta estirado de contraste y decodificación greedy, el modelo permite comparar variantes de normalización de imagen.
- Pruebas de integración en un pipeline de OCR de línea en producción interna: con menos de 6 millones de parámetros cabe en CPU y permite prototipar el flujo de segmentación de líneas + inferencia + postprocesado.
- Docencia y validación de arquitecturas CRNN: el tamaño reducido y la disponibilidad del log de entrenamiento lo hacen apto para reproducir el procedimiento completo en un artículo o práctica académica.
- Generación de anotaciones preliminares (draft) para revisión humana en proyectos de humanidades digitales, dado el CER de 0.3699 en dev, que exige corrección posterior.
- Análisis de impacto del tamaño del corpus: comparando esta ejecución con la de 108 líneas reales frente a otras variantes de la serie exp42 se puede medir el efecto del volumen de datos.

## Benchmarks y rendimiento

Unicos resultados publicados en la model card, en conjunto de desarrollo (3 páginas, 108 líneas, estirado de contraste, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.3699 |
| WER (Word Error Rate) | 0.8361 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no son aplicables a un modelo de OCR. No hay datos comparativos con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 21 MB de pesos (5,33 M parámetros), más overhead de activaciones mínimo para una imagen de línea; en la práctica cabe holgadamente en cualquier GPU y en CPU.
- En cuantización a 8 bits, alrededor de 5-6 MB de pesos; no se documentos tipos de cuantización soportados, por lo que la aplicación de GGUF u onnx es responsabilidad del usuario.
- GPU recomendadas: innecesarias; bastan a NVIDIA RTX 3050/3060, incluso integradas; también ejecutable en CPU en milisegundos por línea.
- Cabe en cualquier GPU consumer y en dispositivos embebidos por su tamaño.
- Opciones de despliegue: carga directa con `safetensors` / `transformers` (requiere definir la arquitectura exacta que no se publica más allá de CRNN), o exportación manual a ONNX / torchscript; no se indica soporte oficial de vLLM, llama.cpp ni Ollama (no aplican a OCR).
- Latencia y throughput: no disponibles; para 5,3 M parámetros se espera baja latencia por línea, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos similares en la información proporcionada. Como referencia del dominio, el trabajo original del Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019) describe pipelines de reconocimiento sobre el mismo corpus, pero no se dispone de resultados de modelos concretos comparables en esta ficha.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-real-f0k3p | 5,33 M | no disponible | dev CER 0.3699 / WER 0.8361 | CC-BY-NC-SA-4.0 | Hugging Face, 0 descargas |
| Alternativas del corpus Pinkas | no disponible | no disponible | no disponible | CC-BY-4.0 (dataset) | Zenodo 2019 |
| Otros modelos CRNN OCR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial; además exige atribución, compartir igual y mantener la misma licencia en derivados.
- Entrenado sobre un único subconjunto: 108 líneas de tres páginas. La generalización a otras páginas, escribas o dominios es muy limitada.
- Métricas de dev modestas: CER 0.3699 y WER 0.8361 implican que más de un tercio de los caracteres y la mayor parte de las palabras se transcriben mal; el modelo no es utilizable en producción sin corrección humana.
- Sin información de idiomas soportados: la model card no declara idiomas; el dominio Pinkas es hebreo manuscrito histórico, pero no está formalmente documentado en la ficha.
- Riesgo de alucinación/inserción de caracteres: inherente a la decodificación CTC con modelos poco entrenados; puede producir secuencias plausibles no presentes en la imagen.
- Modelo experimental con 0 descargas y 0 likes; no hay evidencia de mantenimiento ni de pruebas independientes de terceros.
- No se publica la arquitectura exacta ni el preprocesado de inferencia de forma detallada; la reproducibilidad depende de los archivos incluidos (model.safetensors, results.json, dev_predictions.tsv y train log) que pueden requerir ingeniería inversa.
- Nombre del repo en formato de carpeta de entrenamiento (crnn_f0k3p) y sin documentación de despliegue: no apto para uso directo por parte de no especialistas.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-f0k3p
- Pinkas Dataset (referencia citada en la model card): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0). No se proporciona URL directa en la información disponible.
- No se han encontrado otros enlaces (paper, blog, repositorio de código o demo) en la información disponible.
