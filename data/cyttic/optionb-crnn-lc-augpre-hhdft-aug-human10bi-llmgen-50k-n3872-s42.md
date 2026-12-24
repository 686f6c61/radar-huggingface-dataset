# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n3872-s42

## Resumen

`optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n3872-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) publicado por el usuario `cyttic` en Hugging Face. Se trata de una red neuronal recurrente convolucional (CRNN) con capa de salida CTC, construida al estilo PyLaia: cinco bloques convolucionales seguidos de una BiLSTM de tres capas. Con 5.329.926 parámetros, su tamaño es reducido y está pensado para leer líneas de texto manuscrito, no para generación de lenguaje.

El modelo forma parte de un estudio de curva de aprendizaje (*learning curve*) sobre el *split* HHD Option-B (`cyttic/hhd-optionb-split`), en el que se ha entrenado con 3.872 líneas de 343 escritores y se ha evaluado sobre 955 líneas de test. Parte del preentrenamiento `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. Su relevancia radica en que documenta el rendimiento alcanzable con pocos datos anotados —CER de 0,0656 y WER de 0,2882 en test—, lo que lo convierte en una referencia útil para proyectos de digitalización de manuscritos con presupuesto de anotación limitado.

La licencia CC BY-NC-SA 4.0 restringe el uso comercial, por lo que su aplicación queda orientada a investigación y proyectos académicos o no lucrativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de lectura de línea, sin ventana de contexto en tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors (repo con `model.safetensors`, `results.json`, `test_predictions.tsv` y logs de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC al estilo de PyLaia. El extractor visual son cinco bloques convolucionales que reducen la secuencia de imagen de una línea manuscrita a una secuencia de características, que luego pasa por una BiLSTM de tres capas y una cabeza de clasificación CTC. El número total de parámetros según los metadatos del Hub es de 5.329.926, coherente con un modelo pequeño centrado en HTR y no en generación de texto.

El entrenamiento corresponde al run `lc_wgsaug_n3872_s42`, semilla 42, sobre 3.872 líneas de entrenamiento procedentes de 343 escritores seleccionados mediante subconjuntos anidados de escritores (`SUBSET_SEED 42`). No hubo *phase 2* y la mejor época fue la 74 sobre un conjunto de desarrollo fijo con el 20 % de escritores. El modelo se inicializó desde el checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. Se aplicó aumento de datos durante el entrenamiento (`exp42_pinkas/pinkas_augment.py`), y la evaluación en test usó decodificación greedy sobre entrada con contraste estirado (*contrast-stretched input*).

## Capacidades

- Reconocimiento óptico de escritura manuscrita a nivel de línea (HTR) sobre imágenes de texto manuscrito.
- Decodificación CTC con estrategia greedy.
- Entrada robustecida mediante estiramiento de contraste.
- Entrenamiento con aumento de datos (`pinkas_augment.py`).
- Capacidad multilingüe: no disponible en la información publicada.
- Tool calling, agentes, razonamiento multi-paso, visión general o modalidades adicionales (audio, vídeo): no aplica o no disponible; el modelo está especializado en lectura de líneas.

## Casos de uso

- Digitalización de archivos históricos: el modelo transcribe líneas manuscritas de documentos escaneados y devuelve la secuencia de caracteres, con un CER de 0,0656 en el conjunto de test del estudio, lo que lo hace adecuado para colecciones con baja disponibilidad de transcripciones.
- Evaluación de curvas de aprendizaje en HTR: al haberse entrenado con 3.872 líneas de 343 escritores y publicado el resultado en test, sirve como punto de comparación para estimar cuántos escritores y líneas son necesarios antes de ampliar la anotación.
- Proyectos de investigación con restricciones de cómputo: sus 5,33 millones de parámetros permiten entrenar y ajustar finamente en una sola GPU de gama media o incluso en un portátil con GPU integrada.
- Preetiquetado asistido (pseudoetiquetado) en flujos de transcripción: las predicciones del modelo (`test_predictions.tsv` como ejemplo del formato) pueden servir de borrador inicial que revisen transcriptores humanos, reduciendo el coste de anotación.
- Despliegue en dispositivos con recursos limitados: por su tamaño y formato safetensors, cabe en entornos de inferencia modestos para aplicaciones de lectura de notas manuscritas en línea.
- Reproducibilidad de experimentos académicos: la semilla fija (42), el subconjunto de escritores y los logs de entrenamiento permiten replicar el run `lc_wgsaug_n3872_s42` y estudiar el efecto del aumento de datos y del preentrenamiento.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card corresponden al conjunto de test del estudio (955 líneas, decodificación greedy, entrada con contraste estirado):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,0656 |
| WER (Word Error Rate) | 0,2882 |
| Epoca del mejor modelo | 74 (sobre 20 % de escritores de dev) |
| Lineas de entrenamiento | 3.872 (343 escritores) |
| Lineas de test | 955 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no aplican a un modelo HTR de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 5,33 millones de parámetros en safetensors, el uso de VRAM es mínimo (del orden de decenas de megabytes, sin contar las activaciones de la imagen de entrada).
- GPU recomendadas: al tratarse de un modelo pequeño, puede ejecutarse en cualquier GPU compatible con PyTorch; A100, H100 o RTX 4090 son sobredimensionadas para inferencia.
- Cabe en GPU de consumo: sí, incluidas RTX 3060/4060, GTX 16xx y GPUs integradas, así como en CPU.
- Opciones de despliegue: los pesos están en safetensors y la arquitectura es estilo PyLaia; en la información disponible no se mencionan exportaciones a GGUF, ONNX o scripts de inferencia en vLLM, llama.cpp, Ollama o TGI. Requiere un script de inferencia compatible con la definición del modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas frente a otros modelos HTR (como Kraken, Transkribus o modelos CRNN de PyLaia). Los datos disponibles del propio modelo son: 5.329.926 parámetros, licencia CC BY-NC-SA 4.0, formato safetensors y CER de 0,0656 / WER de 0,2882 en el test de 955 líneas. Comparativa con alternativas: no disponible.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir las obras derivadas bajo la misma licencia y con atribución.
- El entrenamiento se ha realizado con un conjunto reducido (3.872 líneas de 343 escritores), por lo que la generalización a otras manos, estilos o idiomas no está documentada.
- Idiomas soportados: no disponibles en la información publicada.
- Riesgo de alucinación: al ser un modelo CTC, puede producir transcripciones incorrectas o segmentaciones erróneas en manuscritos difíciles; el WER de 0,2882 indica que cerca de una de cada tres palabras puede contener algún error en el conjunto de test.
- El preprocesamiento (estiramiento de contraste) forma parte del protocolo de evaluación; usarlo sin ese paso puede degradar el rendimiento.
- La métrica se reporta sobre un único conjunto de test y sin comparación con otros modelos o arquitecturas en la model card.
- El repositorio indica tamaño 0.0 GB y 0 descargas/0 likes, lo que suele indicar un paquete muy reciente o sin difusión; conviene verificar los archivos antes de integrarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n3872-s42
- Split HHD Option-B: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Checkpoint preentrenado de partida: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
