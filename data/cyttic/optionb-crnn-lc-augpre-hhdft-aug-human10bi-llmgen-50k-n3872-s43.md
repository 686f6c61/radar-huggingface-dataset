# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n3872-s43

## Resumen
El modelo `optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n3872-s43`, publicado por el usuario cyttic en Hugging Face, es un reconocedor de lineas de escritura manuscrita basado en una CRNN con decodificacion CTC y entrenado sobre el split HHD Option-B (`cyttic/hhd-optionb-split`). Se trata de un experimento de curva de aprendizaje dentro de la familia de modelos HHD de cyttic, derivado por fine-tuning del checkpoint base `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`.

El modelo resuelve el problema de transcripcion automatica de lineas de texto manuscrito (HTR, handwritten text recognition), con un tamano de aproximadamente 5,33 millones de parametros, y es relevante porque documenta de forma reproducible el efecto del numero de lineas de entrenamiento (3872 lineas de 343 escritores) sobre el rendimiento en lectura de lineas: alcanza un CER de 0,0650 y un WER de 0,2808 en la particion de test de 955 lineas.

Es un modelo pequeno, de investigacion, orientado a la evaluacion controlada de escalado de datos en HTR mas que a un uso generalista; su licencia no permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN, estilo PyLaia: 5 bloques convolucionales y BiLSTM de 3 capas, con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de lectura de lineas de imagen; no hay ventana de texto definida) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento
La arquitectura es una CRNN (red neuronal convolucional recurrente) al estilo PyLaia: cinco bloques convolucionales que extraen caracteristicas de la imagen de la linea manuscrita y una BiLSTM de tres capas que modela la secuencia, con decodificacion CTC (greedy) para obtener el texto final. El modelo parte del preentrenamiento `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se ajusta sobre el split HHD Option-B (`cyttic/hhd-optionb-split`) en la ejecucion `lc_wgsaug_n3872_s43` con semilla 43.

El entrenamiento forma parte de una curva de aprendizaje: se seleccionan subconjuntos anidados de escritores (`SUBSET_SEED` 42), y esta ejecucion usa 3872 lineas de entrenamiento procedentes de 343 escritores. El mejor checkpoint corresponde a la epoca 94, evaluado sobre un conjunto fijo de desarrollo del 20% de escritores, sin fase 2. La aumentacion de datos en entrenamiento esta activada mediante el script `pinkas_augment.py` (`exp42_pinkas/pinkas_augment.py`). La inferencia de test usa entrada con estiramiento de contraste y decodificacion greedy.

## Capacidades
- Transcripcion automatica de lineas de escritura manuscrita (HTR) a texto.
- Decodificacion secuencial mediante CTC, sin necesidad de un modelo de lenguaje externo.
- Modelado de secuencias con BiLSTM de tres capas sobre caracteristicas convolucionales.
- Entrenado con aumentacion de datos en tiempo de entrenamiento (script `pinkas_augment.py`).
- El paper y la model card no documentan soporte de tool calling ni function calling.
- No documenta modo de razonamiento (etiquetas think) ni capacidades multimodales generales, de agentes, de audio o de vision mas alla de la lectura de imagenes de lineas.
- Capacidades multilingues: no disponibles explicitamente; el dataset HHD es de escritura manuscrita en alfabeto latino segun la documentacion disponible.

## Casos de uso
- Digitalizacion de archivos manuscritos historicos: el modelo transcribe lineas individuales de documentos escaneados, adecuado para proyectos de preservacion documental con volumen moderado y requisitos de precision aceptables (CER 0,065 en HHD).
- Procesamiento de formularios y registros: integracion en pipelines de lectura de lineas numeradas o campos manuscritos, con segmentacion previa por lineas.
- Investigacion en escalado de datos para HTR: permite replicar experimentos de curva de aprendizaje comparando subconjuntos de escritores con las mismas condiciones.
- Validacion de metodologias de aumentacion: es un punto de comparacion para medir el efecto de `pinkas_augment.py` frente a ejecuciones sin aumentacion.
- Educacion e investigacion doctoral en reconocimiento de escritura: modelo pequeno (5,3 M de parametros) que puede entrenarse y analizarse con recursos academicos limitados.
- Benchmarking de pipelines CTC: permite evaluar decodificacion greedy y preprocesado (contraste) en reconocimiento de lineas, dado que el repositorio incluye `test_predictions.tsv` y `results.json`.
- Prototipage de lectura de notas manuscritas en entornos controlados donde la licencia no comercial (cc-by-nc-sa-4.0) es compatible.

## Benchmarks y rendimiento
Resultados reportados en la model card sobre la particion de test del split HHD Option-B (955 lineas, decodificacion greedy, entrada con contraste estirado):

| Metrica | Valor |
|---|---|
| CER | 0,0650 |
| WER | 0,2808 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones con otros sistemas en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada: no disponible en la informacion; con 5,33 M de parametros, en precision estandar (FP32) ocupa aproximadamente 21 MB de pesos, con lo que la inferencia cabe en cualquier GPU consumer y en muchas CPU.
- GPU recomendadas: no se especifican; modelos A100, H100, RTX 4090 o superiores no son necesarios para un modelo de este tamano.
- Cabe en GPU consumer: si, previsiblemente en GPUs de gama baja (GTX, RTX basicas) y en CPU para inferencia por imagenes; no se detalla soporte CUDA especifico.
- Opciones de despliegue: el formato publicado es safetensors, orientado a PyTorch/PyLaia; no se documentan recetas de despliegue con vLLM, llama.cpp, Ollama o TGI (son herramientas para modelos de lenguaje, no para este tipo de CRNN).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos comparativos publicados en la informacion proporcionada. Se pueden mencionar como alternativas de la misma categoria (HTR basado en CRNN/CTC) modelos como el stack generico de PyLaia (transcriptor por defecto, con arquitectura CRNN + LSTM) o TrOCR de Microsoft, pero los datos concretos de comparacion (parametros, contexto, rendimiento, licencia, disponibilidad) no estan disponibles en la informacion para construir una tabla fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-augpre-hhdft-... | 5.329.926 | no disponible | CER 0,0650 / WER 0,2808 en HHD Option-B test | cc-by-nc-sa-4.0 | Hugging Face (cyttic) |
| Alternativas PyLaia/TrOCR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El modelo esta entrenado sobre el split HHD Option-B con subconjuntos anidados de escritores (343 escritores en esta ejecucion); el rendimiento fuera de ese dominio (otros escritores, idiomas, caligrafias o alfabetos) no esta validado.
- La model card no documenta sesgos; al ser un modelo de transcripcion de escritura manuscrita, su comportamiento puede variar segun genero, estilo caligrafico y calidad de imagen.
- Riesgo de alucinacion no documentado, pero la decodificacion CTC greedy sin modelo de lenguaje puede producir inserciones, sustituciones y borrados, coherentes con el WER de 0,2808.
- Limitaciones de contexto: no hay una ventana de contexto de texto; el modelo trabaja sobre imagenes de lineas y requiere segmentacion previa.
- Licencia cc-by-nc-sa-4.0: restringe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; no se permite un despliegue en produccion comercial sin autorizacion.
- Es un modelo de investigacion con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia publica de uso en produccion.
- No se publican cuantizaciones ni scripts de despliegue alternativos a safetensors.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n3872-s43
- Split HHD Option-B: https://huggingface.co/cyttic/hhd-optionb-split
- Modelo preentrenado base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Script de aumentacion mencionado: `exp42_pinkas/pinkas_augment.py` (no se proporciona URL en la informacion disponible)
- No se proporcionan enlaces a papers, blogs, repositorios de codigo ni demos en la informacion disponible.
