# cyttic/exp42-crnn-p3augft-aug-fixed100-f2k3p-seed44

## Resumen

exp42-crnn-p3augft-aug-fixed100-f2k3p-seed44 es un modelo de reconocimiento óptico de caracteres manuscritos (HCR/OCR) basado en una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, desarrollado por el usuario cyttic dentro de una serie experimental denominada exp42. El modelo está especializado en la lectura de líneas manuscritas del corpus Pinkas, un conjunto de documentos históricos en hebreo, y se ha obtenido mediante fine-tuning del checkpoint previo cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k con la semilla 44.

El entrenamiento se realizó sobre 83 líneas reales del corpus Pinkas, con aumento de datos activado (rotación A1 fold 2) y un esquema fijo de 100 épocas sin selección de modelo por páginas de desarrollo. El conjunto de validación (3 páginas, 108 líneas, con contraste extendido y decodificación greedy) alcanza un CER de 0,1712 y un WER de 0,5383.

Se trata de un modelo de nicho, con 5.329.926 parámetros y pesos en formato safetensors, publicado bajo licencia MIT. Su relevancia es limitada fuera del ámbito de la transcripción de manuscritos históricos, pero resulta útil como referencia reproducible de experimentos de OCR con CTC sobre el dataset Pinkas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolutional recurrent neural network) con salida CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por línea, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscrito hebreo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC (Connectionist Temporal Classification), un diseño clásico para reconocimiento de texto en imagen que combina extracción de características convolucionales, modelado secuencial recurrente y decodificación CTC sin necesidad de alineamiento carácter a carácter. El modelo cuenta con 5.329.926 parámetros y se ha obtenido por fine-tuning del checkpoint cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k con la semilla 44.

El entrenamiento utilizó 83 líneas reales del corpus Pinkas, con aumento de datos activado (rotación A1 fold 2) y páginas retenidas como conjunto de evaluación (pinkas:Page 112_2, 127_2, 131_1, 116_2, 105_2 y 113_1). El esquema de entrenamiento fue fijo: 100 épocas hasta el modelo final, sin selección de checkpoint guiada por las páginas de desarrollo. Los datos provienen del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito por línea sobre el corpus Pinkas.
- Decodificación CTC con estrategia greedy en la evaluación publicada.
- Aumento de datos basado en rotación durante el entrenamiento.
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión general.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües; el entrenamiento se limita al corpus Pinkas.
- No dispone de modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Transcripción de líneas manuscritas del corpus Pinkas: el modelo puede procesar imágenes de líneas de los documentos del dataset y devolver la secuencia de caracteres mediante decodificación CTC, aprovechando que fue ajustado específicamente sobre 83 líneas reales de ese corpus.
- Investigación en reconocimiento de escritura histórica: sirve como punto de partida reproducible (semilla 44, esquema fijo de 100 épocas) para comparar variantes de aumento de datos y arquitecturas CRNN sobre el dataset Pinkas.
- Evaluación de pipelines de OCR con CTC: puede integrarse en un pipeline que segmenta páginas en líneas y aplica el modelo línea a línea, usando el CER/WER de referencia (0,1712 / 0,5383) como línea base.
- Fine-tuning posterior sobre nuevos lotes de líneas: al ser un checkpoint intermedio de una serie experimental, puede reentrenarse con más líneas reales o con otras páginas del corpus para mejorar la cobertura.
- Reproducción de experimentos académicos: permite replicar exactamente el run `crnn_f2k3p_p3augft_aug_fixed100_s44` a partir de los ficheros publicados (model.safetensors, results.json, dev_predictions.tsv y el log de entrenamiento).
- Análisis de errores en transcripción manuscrita: el fichero dev_predictions.tsv permite comparar predicciones y referencias para estudiar patrones de error (CER alto en ciertos glifos o palabras) y guiar mejoras de aumento de datos.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste extendido, greedy) | CER | 0,1712 |
| Dev (3 páginas, 108 líneas, contraste extendido, greedy) | WER | 0,5383 |

No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 5,33 M de parámetros el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer, aunque no se publica una cifra concreta.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente.
- Cabe en GPU consumer: sí, por el tamaño reducido del modelo (5,33 M de parámetros).
- Opciones de despliegue: no disponible; el repo publica pesos en safetensors, sin scripts de inferencia ni integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (CRNN CTC para OCR manuscrito sobre Pinkas) en la información disponible.

## Limitaciones y advertencias

- Entrenado sobre solo 83 líneas reales del corpus Pinkas; la generalización a otras páginas o documentos fuera de ese conjunto no está garantizada.
- El WER de 0,5383 en dev indica una tasa de error elevada a nivel de palabra, aunque el CER (0,1712) es más contenido.
- La evaluación se realizó con contraste extendido y decodificación greedy; el rendimiento puede variar con otras condiciones de imagen o estrategias de decodificación.
- No se documentan sesgos, pero el modelo está restringido a un dominio muy concreto (manuscrito hebreo del corpus Pinkas).
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero el modelo puede producir transcripciones incorrectas en glifos ambiguos o líneas mal segmentadas.
- Licencia MIT: permite uso comercial, pero los datos de entrenamiento (Pinkas Dataset) están bajo CC-BY-4.0, lo que puede requerir atribución en productos derivados.
- No se publican scripts de inferencia, tokenizador ni configuración de despliegue; el uso en producción requeriría reconstruir el pipeline de preprocesado y decodificación.
- El modelo es un checkpoint experimental (semilla 44) de una serie de runs; no hay garantía de que sea la mejor variante de la serie.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-fixed100-f2k3p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k
- Pinkas Dataset (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no se proporciona URL directa en la información disponible.
