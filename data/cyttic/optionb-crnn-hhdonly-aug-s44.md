# cyttic/optionb-crnn-hhdonly-aug-s44

## Resumen

`cyttic/optionb-crnn-hhdonly-aug-s44` es un modelo de reconocimiento óptico de caracteres (OCR) de línea completo, orientado a la lectura de líneas de texto manuscrito. Lo desarrolla el usuario `cyttic` y sigue un esquema CRNN (red convolucional recurrente) con CTC, al estilo de PyLaia: cinco bloques convolucionales seguidos de una BiLSTM de tres capas. Cuenta con 5.329.926 parámetros totales y se ha entrenado desde cero sobre el split Option-B del conjunto HHD (`cyttic/hhd-optionb-split`), con semilla 44 y aumento de datos activado durante el entrenamiento.

El modelo está diseñado para transcribir líneas completas de escritura manual a texto, devolviendo una secuencia de caracteres mediante decodificación CTC voraz (greedy). Sobre el conjunto de test de 955 líneas alcanza un CER de 0,0682 y un WER de 0,2947 cuando la entrada se preprocesa con estiramiento de contraste. Es relevante en el contexto de la transcripción de documentos históricos y manuscritos, donde los modelos ligeros y reproducibles con etiquetado a nivel de línea son preferibles a los modelos generalistas de OCR.

El artefacto se publica en formato `safetensors` y se acompaña de resultados y predicciones de test en el repositorio. La licencia es `cc-by-nc-sa-4.0`, lo que restringe explícitamente el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + BiLSTM) con salida CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (modelo de OCR de línea, procesa imágenes de línea, no secuencias de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

Capas de la red: 5 bloques convolucionales seguidos de una BiLSTM de 3 capas, con cabeza CTC.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN al estilo de PyLaia. Una columna de 5 bloques convolucionales extrae características de la imagen de la línea manuscrita; a continuación, una BiLSTM de 3 capas modela la secuencia temporal resultante y una capa de salida CTC produce las transcripciones, decodificadas en inferencia de forma greedy.

El entrenamiento se realizó desde cero en dos fases sobre el split Option-B del dataset HHD (`cyttic/hhd-optionb-split`): en la fase 1 se entrenó con el 80 % de los escritores de entrenamiento y se seleccionó la mejor época (67) sobre el 20 % restante; en la fase 2 se entrenó durante 67 épocas sobre todas las 4821 líneas de entrenamiento. Se aplicó aumento de datos durante el entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. No se documenta el uso de RLHF, DPO ni datos externos adicionales en la información disponible. La entrada en evaluación se preprocesa con estiramiento de contraste.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea mediante CTC.
- Transcripción a secuencia de caracteres a partir de imágenes de líneas preprocesadas.
- Decodificación greedy de la salida CTC.
- Aumento de datos integrado en el pipeline de entrenamiento (script `pinkas_augment.py`).
- No disponible: soporte de tool calling, function calling, razonamiento multi-paso, agentes, visión general, audio, modo de razonamiento (etiquetas think) o capacidades multilingües explícitas.
- No disponible: idiomas y alfabeto concretos cubiertos; la model card no los detalla.

## Casos de uso

- Digitalización de manuscritos históricos: transcripción línea a línea de documentos escaneados con preprocesado de contraste para alimentar un conjunto de texto indexable. El modelo es adecuado por su tamaño reducido (5,3 M de parámetros) y su entrenamiento específico en líneas manuscritas.
- Procesamiento por lotes de archivos manuscritos: segmentación previa en líneas y paso por el modelo con decodificación greedy para generar transcripciones automáticas de colecciones documentales.
- Investigación en OCR manuscrito: punto de partida reproducible (semilla 44, split publicado, logs y predicciones incluidas) para comparar con otras arquitecturas CRNN sobre el mismo split HHD Option-B.
- Validación de pipelines de aumento de datos: el script `pinkas_augment.py` y los resultados publicados permiten medir el efecto de estrategias de aumento sobre CER y WER.
- Prototipado de transcripción en entornos con recursos limitados: al tener 5,3 M de parámetros, cabe en GPU de consumo y CPU sin cuantización adicional documentada.
- Herramientas de accesibilidad: transcripción de notas manuscritas en dispositivos locales para usuarios con necesidades de digitalización, siempre que el uso no sea comercial (ver licencia).

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto |
|---|---|---|
| CER | 0,0682 | Test HHD Option-B (955 líneas, greedy, estiramiento de contraste) |
| WER | 0,2947 | Test HHD Option-B (955 líneas, greedy, estiramiento de contraste) |
| Parámetros | 5.329.926 | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo es específico de OCR.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 5,3 M de parámetros en `safetensors` (float32/float16) el modelo ocupa del orden de decenas de MB, muy por debajo de cualquier GPU de consumo.
- GPU recomendadas: no disponibles; el tamaño permite ejecución en RTX 3090/4090, A100, H100 o incluso GPU de gama baja y CPU.
- GPU de consumo: cabe en cualquier GPU de consumo actual (p. ej. RTX 3060 en adelante) y en CPU para inferencia por lotes.
- Opciones de despliegue: no disponibles en la información proporcionada; al ser `safetensors` y PyLaia-style, requiere un runtime compatible con PyTorch. No se documenta conversión a GGUF ni soporte en vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han documentado modelos comparables en la información proporcionada. Conviene tener en cuenta que los modelos de OCR de línea tipo CRNN (p. ej. implementaciones PyLaia o CRNN genéricas) suelen compartir arquitectura, pero no se dispone de resultados de esos modelos sobre el mismo split HHD Option-B para realizar una comparación numérica.

| Modelo | Parámetros | Contexto | CER test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-hhdonly-aug-s44 | 5.329.926 | no disponible | 0,0682 | cc-by-nc-sa-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: la model card no documenta análisis de sesgos; al entrenarse sobre HHD (escritores y estilo concretos), el rendimiento puede degradarse en distribuciones de escritura distintas.
- Riesgo de alucinación: propio de modelos CTC secuenciales; sin validación post-proceso puede insertar o sustituir caracteres (CER 0,0682, WER 0,2947 implican errores frecuentes a nivel de palabra).
- Limitaciones de idioma y alfabeto: no disponibles en la información; no se documentan los idiomas cubiertos.
- Restricciones de licencia: `cc-by-nc-sa-4.0` prohíbe el uso comercial y exige compartir las obras derivadas con la misma licencia y atribución.
- Caveats de producción: el resultado depende del preprocesado de entrada (estiramiento de contraste documentado); el modelo devuelve secuencias CTC, por lo que requiere un pipeline de segmentación de líneas y post-proceso de texto.
- Reproducibilidad: se documentan semilla (44), split (`cyttic/hhd-optionb-split`), script de aumento, logs y predicciones de test, lo que facilita la reproducción; no se documenta el script exacto de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s44
- Split del dataset: https://huggingface.co/cyttic/hhd-optionb-split
- Referencia a PyLaia: no disponible en la información proporcionada.
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
