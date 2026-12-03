# cyttic/exp42-crnn-p3ft-k12p-seed43

## Resumen

exp42-crnn-p3ft-k12p-seed43 es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) desarrollado por el usuario cyttic dentro de una serie experimental denominada "exp42" y orientada al corpus Pinkas. Se trata de una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, afinada a partir del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k` con semilla 43 sobre 326 líneas reales del dataset Pinkas correspondientes a 12 páginas adaptadas.

El modelo no es un modelo de lenguaje generativo ni un transformer: es un lector de líneas de texto manuscrito histórico entrenado para transcribir imágenes de líneas a secuencias de caracteres. Con 5.329.926 parámetros, es un modelo muy compacto pensado para investigación en paleografía computacional y digitalización de manuscritos históricos, no para despliegue generalista.

Su relevancia es acotada y experimental: el autor reporta un CER de 0,1625 y un WER de 0,5057 sobre 3 páginas de desarrollo (108 líneas) con preprocesado de estiramiento de contraste y decodificación greedy. La licencia MIT facilita su reutilización, pero el alcance del modelo está limitado al dominio del corpus Pinkas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por líneas, no generativo) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (entrenado sobre manuscrito histórico del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, el esquema clásico para reconocimiento de texto en imágenes: un extractor convolucional que procesa la imagen de la línea de texto, una capa recurrente que modela la secuencia de features y una cabeza de clasificación de caracteres decodificada mediante CTC. El modelo parte de un checkpoint previo (`exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k`) y se afina con 326 líneas reales del corpus Pinkas distribuidas en 12 páginas adaptadas, con semilla 43.

Los datos de entrenamiento provienen del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0), un corpus de manuscritos históricos. No se documenta en la información disponible el número de tokens, la composición completa del dataset, ni si se aplicaron técnicas de aumento de datos más allá del preprocesado de contraste mencionado en la evaluación. El repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite reproducir la evaluación reportada.

## Capacidades

- Reconocimiento de líneas de texto manuscrito histórico: transcribe imágenes de líneas a secuencias de caracteres mediante decodificación CTC.
- Afinado específico sobre el corpus Pinkas: especializado en la escritura y el estilo de ese corpus, no en texto impreso ni en manuscrito moderno genérico.
- Preprocesado de contraste: la evaluación reportada emplea imágenes con estiramiento de contraste, lo que sugiere sensibilidad al preprocesado de entrada.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo generativo ni un agente.
- No dispone de capacidades multilingües documentadas ni de modo thinking, visión general o audio.
- No es un modelo de propósito general: su única tarea es la transcripción de líneas de imagen.

## Casos de uso

- Digitalización de manuscritos históricos del corpus Pinkas: el modelo transcribe líneas de imágenes preprocesadas con estiramiento de contraste, adecuado para pipelines de paleografía computacional que ya trabajan con este corpus.
- Investigación en reconocimiento de escritura histórica: sirve como checkpoint de referencia o punto de partida para experimentos de afinado con otras semillas o subconjuntos del dataset.
- Evaluación comparativa de arquitecturas CRNN-CTC: al ser compacto (5,3 M de parámetros) y con resultados y predicciones publicadas (`dev_predictions.tsv`), permite reproducir y comparar frente a otros modelos de la serie exp42.
- Generación de transcripciones auxiliares para revisión humana: con un CER de 0,1625 el modelo puede producir borradores que un paleógrafo corrige, reduciendo el coste de transcripción manual.
- Prototipado de pipelines OCR en entornos con recursos limitados: su tamaño reducido permite ejecución en CPU o GPU de gama baja para pruebas de concepto.
- Análisis de calidad de datos de entrenamiento: comparando las predicciones del modelo con las transcripciones de referencia se pueden detectar líneas mal etiquetadas o imágenes problemáticas en el corpus.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| CER | 0,1625 | 3 páginas de desarrollo, 108 líneas, contraste estirado, greedy |
| WER | 0,5057 | 3 páginas de desarrollo, 108 líneas, contraste estirado, greedy |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un LLM. No se dispone de comparaciones numéricas con otros modelos de la misma serie en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamaño de 5,3 M de parámetros (aproximadamente 21 MB de pesos); en la práctica el cuello de botella es la memoria de activaciones de la CRNN, no los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060 o superior ofrece margen amplio, y el modelo puede ejecutarse en CPU para inferencia por lotes pequeños.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo CRNN); el despliegue requeriría el código de inferencia específico del autor, no incluido en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos de la serie exp42 ni de alternativas CRNN-CTC comparables con los que establecer una comparación numérica fiable.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado y evaluado exclusivamente sobre el corpus Pinkas; el rendimiento fuera de ese dominio no está documentado y previsiblemente será muy inferior.
- WER elevado: un 0,5057 de WER sobre las páginas de desarrollo indica que aproximadamente la mitad de las palabras se transcriben incorrectamente, lo que limita su uso sin revisión humana.
- Evaluación reducida: solo 3 páginas y 108 líneas de desarrollo, por lo que las métricas tienen alta varianza y no garantizan generalización.
- Sensibilidad al preprocesado: los resultados reportados dependen de imágenes con contraste estirado; sin ese preprocesado el rendimiento puede degradarse.
- Riesgo de alucinación de caracteres: como todo modelo CTC, puede emitir secuencias plausibles pero incorrectas, especialmente en zonas de escritura degradada.
- Sesgos: no documentados, pero cabe esperar sesgo hacia el estilo de escritura, la mano y las condiciones de captura presentes en el corpus Pinkas.
- Licencia MIT: permite uso comercial, pero el corpus de entrenamiento (Pinkas Dataset) está bajo CC-BY-4.0, lo que exige atribución si se redistribuyen datos derivados.
- Sin idiomas documentados: no se especifica qué lenguas o sistemas de escritura cubre, más allá del contenido del corpus Pinkas.
- No apto para producción generalista: es un checkpoint experimental de investigación, no un producto con garantías de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-k12p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k12p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible.
