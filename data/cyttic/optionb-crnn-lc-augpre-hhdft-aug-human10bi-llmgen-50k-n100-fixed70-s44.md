# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-fixed70-s44

## Resumen
El modelo `optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-fixed70-s44`, publicado por el usuario `cyttic`, es un reconocedor de texto manuscrito (HTR) de tipo CRNN con decodificación CTC, orientado a la lectura de líneas completas. Se construye con cinco bloques convolucionales seguidos de una BiLSTM de tres capas, en estilo PyLaia, y se ha entrenado sobre el particionado HHD Option-B (`cyttic/hhd-optionb-split`) en el experimento `lc_wgsaug_n100_fixed70_s44` con semilla 44.

El modelo parte del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y corresponde a un punto de una curva de aprendizaje con solo 100 líneas de entrenamiento procedentes de 11 escritores (subconjuntos anidados de escritores, SUBSET_SEED 42). El entrenamiento fija un schedule de 70 épocas y entrega el modelo final, sin usar los escritores de desarrollo. En el conjunto de test (955 líneas, decodificación voraz y entrada con contraste estirado) alcanza un CER de 0,1185 y un WER de 0,4919.

Su relevancia es acotada y experimental: sirve para estudiar el comportamiento de un CRNN CTC en régimen de muy pocos datos (few-shot por escritor) y como referencia reproducible de la curva de aprendizaje del pipeline HHD, más que como un sistema listo para producción. El repo pesa 0,0 GB, no registra descargas ni likes y tiene licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 (según metadatos de pesos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lectura de líneas, no de secuencia larga con atención) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni formatos cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento
Se trata de una red neuronal convolucional recurrente (CRNN) con salida CTC, compuesta por cinco bloques convolucionales que extraen características visuales de la imagen de la línea de texto y una BiLSTM de tres capas que modela la secuencia antes de la capa de clasificación CTC. El diseño sigue la convención de PyLaia, un marco habitual en reconocimiento de escritura manuscrita histórica.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se ejecuta sobre el split HHD Option-B con 100 líneas de entrenamiento de 11 escritores, mediante subconjuntos anidados de escritores (SUBSET_SEED 42), sin usar los escritores de desarrollo. Se emplea un schedule fijo de 70 épocas y se toma el modelo final. La aumentación de datos está activada durante el entrenamiento (`exp42_pinkas/pinkas_augment.py`). No se documentan en la information disponible detalles sobre número total de tokens, composición del dataset más allá de la partición HHD, ni uso de RLHF o DPO (no aplica a un modelo discriminativo de reconocimiento de texto).

## Capacidades
- Reconocimiento de texto manuscrito a nivel de línea mediante decodificación CTC voraz; en test con entrada de contraste estirado obtiene CER 0,1185 y WER 0,4919.
- Lectura de imágenes de líneas de texto con escritores incluidos en el conjunto de entrenamiento (11 escritores) y generalización limitada a escritores no vistos.
- Aumentación de datos aplicada en entrenamiento (pipeline `pinkas_augment.py`), no como capacidad de inferencia.
- No se documentan capacidades de tool calling, agentes, razonamiento multistep, visión general, audio ni modo de razonamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Investigación en reconocimiento de escritura histórica con muy pocos datos: sirve como punto de referencia de una curva de aprendizaje (100 líneas, 11 escritores) para comparar métodos de preentrenamiento y aumentación en el particionado HHD.
- Transcripción de líneas de documentos digitalizados en proyectos de humanidades digitales: el modelo puede procesar imágenes de líneas y devolver transcripciones con un CER medible (0,1185 en test), útil para pipelines internos de digitalización.
- Evaluación reproducible de decodificación CTC: el repo incluye `test_predictions.tsv` y `results.json`, lo que permite auditar la salida del modelo línea a línea frente a las referencias.
- Estudio de sensibilidad al preprocesamiento: el resultado de test se obtuvo con entrada de contraste estirado y decodificación voraz, por lo que el modelo permite experimentar con variantes de preprocesado y decodificación.
- Base para fine-tuning con más escritores: al ser un checkpoint intermedio de una curva de aprendizaje, puede usarse como inicialización para entrenar con un número mayor de líneas o escritores.
- Análisis de errores por escritor y por línea: WER 0,4919 y CER 0,1185 permiten caracterizar dónde falla el modelo en un conjunto de 955 líneas, útil para diseñar estrategias de aumentación o de segmentación.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Test HHD Option-B (955 líneas, decodificación voraz, contraste estirado) | CER | 0,1185 |
| Test HHD Option-B (955 líneas, decodificación voraz, contraste estirado) | WER | 0,4919 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a un modelo especializado en reconocimiento de texto manuscrito.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 5.329.926 parámetros (unos 21 MB en FP32 y unos 11 MB en FP16), la huella de pesos es mínima y queda dominada por la memoria de activaciones de la imagen de línea.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer reciente es suficiente (el modelo cabe con holgura en GPUs de 4-8 GB).
- Cabe en GPU consumer: sí, según el tamaño de parámetros; no se proporcionan medidas de consumo concretas.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama o TGI no son adecuados para un CRNN con salida CTC; sería necesario un runtime de OCR/HTR compatible con PyLaia, no disponible en la información).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se han incluido modelos comparables en la información disponible. Como referencias cercanas por tipo de tarea se citan los frameworks de HTR PyLaia o modelos CRNN-CTC de Kraken, pero no se dispone de datos de comparación verificados; por tanto, la comparativa se deja como no disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (`cyttic/optionb-crnn-lc-...-s44`) | 5.329.926 | no disponible | MIT | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Entrenamiento con solo 100 líneas de 11 escritores: la generalización a escritores, dominios o tipografías no vistas es muy limitada y no debe asumirse.
- WER de 0,4919 frente a CER de 0,1185 indica que la proporción de palabras con algún error es alta; no es un modelo apto para transcripción automática sin revisión humana.
- Los resultados de test dependen de un preprocesado concreto (contraste estirado) y de decodificación voraz; cambian con otras condiciones de entrada.
- No se documentan idiomas, vocabulario ni alfabeto soportados, lo que impide asegurar su adecuación fuera del conjunto HHD.
- Sesgos conocidos: no disponibles en la información proporcionada; existe riesgo evidente de sesgo hacia los 11 escritores de entrenamiento.
- Riesgo de alucinación en el sentido de transcripciones incorrectas o palabras inexistentes en la imagen, derivado del WER observado.
- Licencia MIT: permite uso comercial y modificación, pero no se documentan avisos sobre datos de entrenamiento ni condiciones adicionales.
- El repo no registra descargas ni likes y el pipeline no está disponible en el Hub; se trata de un artefacto experimental, no de un modelo validado para producción.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-fixed70-s44
- Checkpoint preentrenado de partida: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Particionado de datos: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Artículos, blogs, repos y demos adicionales: no disponibles en la búsqueda web proporcionada.
