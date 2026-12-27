# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-fixed70-s43

## Resumen

El modelo `optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-fixed70-s43` es un lector de líneas de texto manuscrito basado en una red convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic`. Sigue el estilo de las implementaciones de PyLaia y se ha entrenado sobre el split "Option-B" del conjunto HHD (`cyttic/hhd-optionb-split`), un dataset de escritura manuscrita histórica. El modelo parte de un punto de control preentrenado (`cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`) y se ha afinado dentro de un estudio de curva de aprendizaje con solo 100 líneas de entrenamiento procedentes de 11 escritores.

Su relevancia radica en que evalúa el régimen de datos extremadamente reducido (100 líneas) para reconocimiento de escritura manuscrita, con un esquema de entrenamiento fijo de 70 épocas y sin usar los escritores de desarrollo. Sobre el conjunto de test de 955 líneas obtiene un CER de 0,1194 y un WER de 0,4910 con decodificación greedy y entrada con contraste estirado. El modelo tiene 5.329.926 parámetros, ocupa un repositorio de 0,0 GB y se distribuye con licencia MIT en formato `safetensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, entrada de imagen de linea completa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para reconocimiento de texto en imágenes: cinco bloques convolucionales que extraen características de la imagen de la línea, seguidos de una BiLSTM de tres capas y una cabeza de salida CTC. El estilo de implementación es el de PyLaia. No emplea mecanismos de atención ni transformers, lo que mantiene el número de parámetros en torno a 5,33 millones.

El entrenamiento se realizó sobre el split Option-B de HHD (`cyttic/hhd-optionb-split`), en la ejecución `lc_wgsaug_n100_fixed70_s43` con semilla 43, partiendo del modelo preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. La curva de aprendizaje usa 100 líneas de entrenamiento de 11 escritores mediante subconjuntos anidados de escritores (`SUBSET_SEED 42`), con un calendario fijo de 70 épocas y evaluando el modelo final. Los escritores de desarrollo no se emplearon. La aumentación de datos en tiempo de entrenamiento está activa (`exp42_pinkas/pinkas_augment.py`). No se especifica en la información disponible si hubo fases de RLHF, DPO ni el volumen total de tokens de entrenamiento (al tratarse de un modelo de visión, el concepto de tokens de texto no aplica directamente).

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas (line reader) mediante decodificación CTC.
- Decodificación greedy sobre la salida de la CRNN; no se menciona búsqueda por haz ni modelo de lenguaje externo.
- Procesamiento de entrada con contraste estirado según la evaluación del autor.
- Aumentación de datos activa en entrenamiento (pinkas_augment).
- Capacidades multilingües: no disponibles; el modelo card no detalla el conjunto de caracteres ni los idiomas.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo "thinking".

## Casos de uso

- Digitalización de archivos históricos manuscritos: el modelo está entrenado sobre HHD (escritura manuscrita histórica) y puede transcribir líneas segmentadas de documentos de archivo con un CER de 0,1194 en su conjunto de test, adecuado para pipelines de transcripción asistida con revisión humana.
- Experimentación en aprendizaje con pocos datos (few-shot / learning curves): al haberse entrenado con solo 100 líneas de 11 escritores, sirve como referencia reproducible para investigar el rendimiento de CRNN CTC en regímenes de datos muy reducidos.
- Línea base para reconocimiento de escritura de autores concretos: el particionado por escritores (subconjuntos anidados) permite estudiar la adaptación a estilos de escritura individuales sin contaminación de escritores de desarrollo.
- Investigación sobre aumentación de datos en OCR manuscrito: la inclusión de `pinkas_augment.py` y de la variante "llmgen" en el nombre del preentrenamiento permite comparar el efecto de diferentes esquemas de aumentación y de datos sintéticos generados por LLM.
- Integración en pipelines de OCR de bajo coste computacional: con 5,33 millones de parámetros y pesos en `safetensors`, el modelo puede ejecutarse en CPU o GPU modesta para tareas de transcripción por lotes en entornos sin recursos de GPU de gran memoria.
- Reproducción y auditoría de resultados: el repositorio incluye `results.json`, `test_predictions.tsv` y registros de entrenamiento, lo que facilita verificar las métricas (CER 0,1194 / WER 0,4910) y comparar configuraciones en estudios internos.

## Benchmarks y rendimiento

| Conjunto | Lineas | Decodificacion | CER | WER |
|---|---|---|---|---|
| Test (Option-B, HHD) | 955 | Greedy, entrada con contraste estirado | 0,1194 | 0,4910 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5.329.926 parámetros en precisión completa (FP32) el peso de los parámetros ronda los 21 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) sería más que suficiente.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño de 5,33 millones de parámetros.
- Opciones de despliegue: no se especifican en la model card; el formato `safetensors` sugiere carga mediante librerías de Python (PyTorch) o el entorno PyLaia, aunque no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM y no a CRNN CTC).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Rendimiento |
|---|---|---|---|---|---|
| optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-fixed70-s43 | 5.329.926 | CRNN CTC (5 conv + BiLSTM 3 capas) | no disponible | MIT | CER 0,1194 / WER 0,4910 (test 955 líneas) |
| cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k | no disponible | CRNN CTC (preentrenado base) | no disponible | no disponible | no disponible |
| Otros modelos CRNN/PyLaia para HHD | no disponible | CRNN CTC | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de la misma categoría (modelos CRNN para HHD u OCR manuscrito histórico).

## Limitaciones y advertencias

- El WER de 0,4910 indica que casi la mitad de las palabras se reconocen con error, lo que limita su uso directo en producción sin corrección humana o postprocesado con modelo de lenguaje.
- Entrenado con solo 100 líneas de 11 escritores: la generalización a otros escritores, estilos o dominios distintos de HHD es incierta y probablemente pobre.
- No se detallan sesgos conocidos ni el conjunto de caracteres/idiomas soportados; el modelo card no especifica el alfabeto empleado.
- Riesgo de alucinación en el sentido de transcripciones erróneas (sustituciones, omisiones e inserciones de caracteres) inherente a la decodificación CTC con CER del 11,94 %.
- La evaluación usa entrada con contraste estirado y decodificación greedy; cambiar el preprocesado o la estrategia de decodificación puede degradar los resultados.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las licencias del dataset HHD y del modelo preentrenado subyacente (`exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`), no detalladas aquí.
- Uso en producción: se recomienda validar sobre datos propios y considerar un modelo de lenguaje para corregir errores de reconocimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-fixed70-s43
- Split del dataset: https://huggingface.co/cyttic/hhd-optionb-split
- Modelo preentrenado base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Paper, blogs, repos y demos adicionales: no disponibles en la información proporcionada.
