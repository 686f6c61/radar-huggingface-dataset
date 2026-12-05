# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n3872-s42

## Resumen

El modelo `optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n3872-s42` es un reconocedor de líneas de texto manuscrito (line reader) basado en una arquitectura CRNN con CTC, desarrollado por el autor `cyttic`. No es un modelo de lenguaje generativo pese a las siglas "llmgen" en su nombre: se trata de un sistema de reconocimiento óptico de escritura manuscrita (HTR, Handwritten Text Recognition) construido al estilo PyLaia, con 5 bloques convolucionales seguidos de una BiLSTM de 3 capas. El modelo tiene 5.329.926 parámetros y se distribuye en formato safetensors bajo licencia MIT.

El modelo forma parte de un experimento de curva de aprendizaje (learning curve) sobre el split `cyttic/hhd-optionb-split`, identificado como `lc_wgsaug_n3872_s42` con semilla 42. Se entrenó a partir del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y utiliza 3.872 líneas de entrenamiento procedentes de 343 escritores (subconjuntos anidados de escritores con SUBSET_SEED 42). El mejor epoch fue el 74 sobre un conjunto fijo de desarrollo del 20% de escritores, sin fase 2.

Su relevancia es acotada y experimental: se trata de un artefacto de investigación sobre el efecto del tamaño del conjunto de entrenamiento en HTR, no de un modelo listo para producción general. Los resultados reportados en test (955 líneas, decodificación greedy, entrada con contraste estirado) son CER 0.0656 y WER 0.2882, lo que sitúa su precisión a nivel de carácter en torno al 93,4%.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no de contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para HTR: una pila de 5 bloques convolucionales que extrae características visuales de la imagen de la línea manuscrita, seguida de una BiLSTM de 3 capas que modela la secuencia temporal, y una cabeza de salida CTC para la decodificación alineada sin segmentación explícita. El diseño sigue el estilo PyLaia, habitual en reconocimiento de escritura histórica y manuscrita.

El entrenamiento se realizó sobre el split HHD Option-B (`cyttic/hhd-optionb-split`) con la configuración `lc_wgsaug_n3872_s42`, semilla 42, partiendo del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. Se usaron 3.872 líneas de 343 escritores mediante subconjuntos anidados de escritores (SUBSET_SEED 42), con aumento de datos activo en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`). El mejor epoch fue el 74 sobre un conjunto fijo de desarrollo del 20% de escritores, sin fase 2. No se especifica el número de tokens ni la composición detallada del dataset más allá de las líneas y escritores indicados.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (HTR) mediante decodificación CTC.
- Transcripción de imágenes de líneas manuscritas a secuencia de caracteres.
- Entrenado con aumento de datos (augmentation) para robustez ante variaciones de escritura.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no se documentan idiomas).
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá del reconocimiento de escritura.

## Casos de uso

- Digitalización de archivos manuscritos: el modelo puede transcribir líneas de documentos históricos o administrativos escaneados, aprovechando su entrenamiento con augmentation para tolerar variaciones de trazo y contraste.
- Procesamiento por lotes de formularios manuscritos: integrado en un pipeline que segmente líneas y las pase al modelo, permite extraer texto de encuestas o registros en papel.
- Investigación en HTR: sirve como punto de referencia en estudios de curvas de aprendizaje, ya que su configuración (3.872 líneas, 343 escritores) está documentada y es reproducible con semilla 42.
- Prototipado de sistemas de lectura de líneas: por su tamaño reducido (5,3 M de parámetros) y licencia MIT, es adecuado para experimentar en entornos con recursos limitados.
- Evaluación comparativa de aumentos de datos: al haberse entrenado con `pinkas_augment.py`, permite medir el impacto del augmentation frente a configuraciones sin él.
- Reproducción de experimentos académicos: los artefactos incluidos (results.json, test_predictions.tsv, logs de entrenamiento) facilitan la verificación de resultados en CER y WER.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Test (955 líneas, greedy, contraste estirado) | CER | 0.0656 |
| Test (955 líneas, greedy, contraste estirado) | WER | 0.2882 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros el modelo cabe holgadamente en cualquier GPU consumer, incluso en CPU para inferencia por lotes pequeños.
- GPU recomendadas: cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100); el cuello de botella será el preprocesado de imágenes, no el modelo.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: al ser un checkpoint PyTorch en safetensors con arquitectura PyLaia, requiere el código de inferencia del proyecto (no es compatible directamente con vLLM, llama.cpp u Ollama, que están orientados a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de HTR en la información disponible.

## Limitaciones y advertencias

- Modelo experimental de investigación (curva de aprendizaje), no validado para producción.
- Entrenado con solo 3.872 líneas de 343 escritores; la generalización a escritores y dominios no vistos puede degradarse notablemente.
- El WER de 0.2882 indica que aproximadamente una de cada cuatro palabras se transcribe incorrectamente en el conjunto de test, lo que limita su uso directo en aplicaciones sensibles a la precisión.
- No se documentan idiomas soportados ni sesgos conocidos.
- Riesgo de alucinación inherente a la decodificación CTC: puede producir caracteres plausibles donde la imagen es ambigua.
- Licencia MIT: permite uso comercial, pero sin garantías del autor.
- Requiere el pipeline de preprocesado específico (contraste estirado, segmentación de líneas) para reproducir los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n3872-s42
- Split de datos: https://huggingface.co/cyttic/hhd-optionb-split
- Checkpoint preentrenado: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
