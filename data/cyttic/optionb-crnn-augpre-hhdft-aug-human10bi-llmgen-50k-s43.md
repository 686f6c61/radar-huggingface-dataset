# cyttic/optionb-crnn-augpre-hhdft-aug-human10bi-llmgen-50k-s43

## Resumen

`optionb-crnn-augpre-hhdft-aug-human10bi-llmgen-50k-s43` es un modelo de reconocimiento óptico de caracteres (OCR) para lectura de líneas manuscritas, desarrollado por el usuario cyttic y publicado bajo licencia MIT. No es un modelo de lenguaje: se trata de una red convolucional recurrente (CRNN) con capa CTC, al estilo de PyLaia, entrenada específicamente para transcribir líneas de texto manuscrito del conjunto de datos HHD (Handwritten Historical Documents) en su partición Option-B.

Con 5.329.926 parámetros totales, el modelo es deliberadamente compacto: cinco bloques convolucionales seguidos de una BiLSTM de tres capas y una cabeza CTC. Esta arquitectura es el estándar de facto en reconocimiento de escritura manuscrita histórica, donde la eficiencia y la robustez frente a variabilidad caligráfica importan más que la escala.

El modelo parte de un preentrenamiento (`cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`) y se afina en dos fases: una primera con el 80% de los escritores del conjunto de entrenamiento (mejor época en la 75) y una segunda de 75 épocas sobre las 4821 líneas completas. Sobre el conjunto de test (955 líneas, decodificación greedy con entrada contrast-stretched) alcanza un CER de 0.0616 y un WER de 0.2718. Es relevante para investigadores que trabajan en transcripción de documentos históricos y necesitan una línea base reproducible con augmentation activado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema clásico de PyLaia para reconocimiento de líneas: una pila de cinco bloques convolucionales que extraen características visuales de la imagen de la línea, seguida de una BiLSTM de tres capas que modela la secuencia temporal y una capa de salida con pérdida CTC para alinear caracteres sin segmentación explícita. El modelo opera sobre imágenes de línea, no sobre texto, por lo que no tiene ventana de contexto en el sentido de los LLM.

El entrenamiento se realizó en dos fases sobre la partición `cyttic/hhd-optionb-split`. La fase 1 usó el 80% de los escritores de entrenamiento, evaluando en el 20% restante y seleccionando la mejor época (75). La fase 2 continuó durante 75 épocas sobre las 4821 líneas de entrenamiento completas. Se aplicó augmentation en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`, y el modelo parte de un checkpoint preentrenado (`cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`). La decodificación en test fue greedy sobre entrada con contraste estirado (contrast-stretched).

## Capacidades

- Transcripción de líneas de texto manuscrito en imágenes, carácter a carácter, mediante decodificación CTC.
- Reconocimiento robusto a variabilidad caligráfica gracias al augmentation de entrenamiento y al preentrenamiento previo.
- Manejo de escritura manuscrita histórica del corpus HHD (Option-B).
- Salida de secuencia de caracteres alineada sin necesidad de segmentación previa.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo generativo de texto.
- No dispone de capacidades multilingües declaradas ni de modo de razonamiento.
- No procesa audio ni vídeo; su entrada es exclusivamente imagen de línea.

## Casos de uso

- Digitalización de archivos históricos: el modelo transcribe líneas manuscritas de documentos HHD con un CER del 6,16%, adecuado para generar borradores de transcripción que luego revisa un paleógrafo.
- Construcción de corpus etiquetados: al ser reproducible (semilla 43, logs y predicciones incluidas), sirve como línea base para comparar nuevas técnicas de augmentation o arquitecturas en el mismo split.
- Investigación en reconocimiento de escritura: su tamaño reducido (5,3 M de parámetros) permite entrenar y evaluar variantes en una sola GPU consumer, facilitando experimentos controlados.
- Preprocesado de pipelines documentales: integrado tras un detector de líneas, transcribe cada recorte y alimenta un motor de búsqueda sobre fondos históricos.
- Evaluación de robustez caligráfica: la partición por escritores permite medir generalización a escritores no vistos, útil para estudiar sesgos de estilo.
- Docencia y prototipado: el modelo y sus artefactos (results.json, test_predictions.tsv) permiten reproducir el flujo completo de entrenamiento y evaluación en un entorno académico.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0.0616 | Test 955 líneas, greedy, contrast-stretched |
| WER | 0.2718 | Test 955 líneas, greedy, contrast-stretched |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en fp32 (5,3 M de parámetros); en la práctica, el cuello de botella es la memoria de activaciones de la BiLSTM sobre secuencias largas, no el peso.
- GPU recomendadas: cualquier GPU con al menos 4 GB, incluidas GTX 1650, RTX 3060 o superiores; también A100/H100 para lotes grandes.
- Cabe holgadamente en GPU consumer; incluso es viable en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: carga directa con `safetensors` y PyTorch; no hay integración declarada con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (HHD Option-B) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-augpre-hhdft-aug-human10bi-llmgen-50k-s43 | 5.329.926 | no aplica | 0.0616 | MIT | Hugging Face |
| exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k (preentrenamiento del que parte) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Otros CRNN PyLaia para HHD | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en líneas manuscritas del corpus HHD; no generaliza a otros dominios sin reentrenamiento.
- El WER de 0.2718 indica que aproximadamente una de cada cuatro palabras presenta algún error; requiere revisión humana en producción.
- Los resultados se obtuvieron con decodificación greedy y contraste estirado; cambiar el preprocesado puede degradar el CER.
- No hay información sobre sesgos por escritor, género o estilo caligráfico más allá de la partición por escritores.
- Licencia MIT permite uso comercial, pero el modelo se distribuye sin garantías y con documentación mínima.
- No es un modelo de lenguaje: no admite prompts, tool calling ni contexto textual.
- El repositorio aparece con 0 descargas y 0 likes, por lo que no hay validación comunitaria independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-augpre-hhdft-aug-human10bi-llmgen-50k-s43
- Checkpoint de preentrenamiento: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Partición de datos: https://huggingface.co/cyttic/hhd-optionb-split
