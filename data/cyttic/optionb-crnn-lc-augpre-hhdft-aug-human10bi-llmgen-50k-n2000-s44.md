# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n2000-s44

## Resumen

El modelo `cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n2000-s44` es un reconocedor de lineas de texto manuscrito (line reader) basado en una arquitectura CRNN con capa de salida CTC, entrenado por el usuario `cyttic` sobre el split HHD Option-B (`cyttic/hhd-optionb-split`). Concretamente, se trata de un experimento de curva de aprendizaje (learning curve) con 2.000 lineas de entrenamiento procedentes de 177 escritores, semilla 44 y sin fase 2 de ajuste.

El modelo parte del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y aplica aumentado de datos durante el entrenamiento. Su relevancia es experimental: permite medir como escala la precision (CER/WER) de un CRNN CTC cuando se reduce drasticamente el numero de lineas etiquetadas, un escenario habitual en proyectos de transcripcion de manuscritos historicos con presupuesto limitado de anotacion.

El checkpoint alcanza un CER de 0,0721 y un WER de 0,3108 sobre el conjunto de test de 955 lineas en modo greedy, lo que lo situa como referencia interna para comparar el efecto del tamano del conjunto de entrenamiento dentro de la misma familia de modelos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) con salida CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision/OCR, entrada en imagenes de linea, no secuencial de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La red es una CRNN clasica para reconocimiento de texto en lineas: cinco bloques convolucionales que extraen caracteristicas de la imagen de entrada, seguidos por un BiLSTM de tres capas y una cabeza CTC para decodificacion sin segmentacion a nivel de caracter. El diseno sigue el esquema de PyLaia, habitual en transcripcion de manuscritos historicos.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se ejecuta sobre 2.000 lineas de 177 escritores (subconjuntos anidados con SUBSET_SEED 42) del split HHD Option-B, con aumentado de datos activo (`exp42_pinkas/pinkas_augment.py`). La mejor epoca fue la 53, evaluada sobre el 20 % fijo de escritores de desarrollo, sin fase 2. La decodificacion usada en test (955 lineas) fue greedy, con preprocesado de entrada con estiramiento de contraste (contrast-stretched).

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de linea (OCR offline).
- Transcripcion de lineas completas sin segmentacion previa de caracteres (CTC).
- Aumentado de datos en el pipeline de entrenamiento para robustecer frente a variaciones de estilo.
- No soporta tool calling, ni agentes, ni razonamiento multi-paso.
- No es un modelo multimodal generativo: no genera texto libre ni responde a prompts; produce una secuencia de caracteres a partir de una imagen.
- Capacidades multilingues: no disponibles (no se especifica el alfabeto ni el idioma de entrenamiento).

## Casos de uso

- Transcripcion masiva de manuscritos historicos: el modelo procesa lineas segmentadas de documentos digitalizados y devuelve la transcripcion directamente, idoneo en proyectos de archivo con miles de paginas donde se ha hecho segmentacion previa de lineas.
- Generacion de borradores de transcripcion para revision humana (post-edicion): con un CER del 7,21 % y WER del 31,08 %, la salida sirve como punto de partida para un revisor que corrige errores, reduciendo el coste frente a la transcripcion manual completa.
- Evaluacion de curvas de aprendizaje en proyectos de OCR: el modelo es un punto experimental (2.000 lineas) dentro de la serie del autor, util para estimar cuanto anotar antes de alcanzar un CER objetivo.
- Benchmark interno de tecnicas de aumentado: al compartir arquitectura y preentrenamiento con otros checkpoints de la coleccion `cyttic`, permite comparar directamente variantes de aumento de datos sobre el mismo conjunto de test.
- Linea base para fine-tuning en un dominio concreto: al ser un checkpoint pequeno (5,33 M de parametros) entrenado con pocas lineas, puede ajustarse con anotaciones adicionales de una coleccion local para adaptar el reconocedor a una caligrafia especifica.
- Integracion en pipelines de digitalizacion asistida con OCR existente: puede usarse como componente de segmentacion-de-linea + reconocimiento para adelantar la identificacion de documentos o detectar lineas con baja confianza y priorizar su revision.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card sobre el conjunto de test de 955 lineas (decodificacion greedy, entrada con estiramiento de contraste):

| Metrica | Valor |
|---|---|
| CER (character error rate) | 0,0721 |
| WER (word error rate) | 0,3108 |
| Lineas de entrenamiento | 2.000 (177 escritores) |
| Mejor epoca | 53 |

No se han publicado resultados comparativos frente a otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamano (5,33 M de parametros); cabe holgadamente en GPUs consumer, incluso en CPU para procesamiento por lotes.
- GPU recomendadas: cualquier GPU consumer (RTX 3060 o superior) es suficiente; no se requieren A100 ni H100.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna.
- Opciones de despliegue: inferencia en PyTorch con safetensors; no se han publicado integraciones especificas con vLLM, llama.cpp, Ollama o TGI (no son aplicables a un CRNN de OCR).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Licencia | Contexto / entrada | Resultado |
|---|---|---|---|---|---|
| cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n2000-s44 | 5,33 M | CRNN + BiLSTM + CTC | cc-by-nc-sa-4.0 | Imagen de linea | CER 0,0721 / WER 0,3108 |
| cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k | No disponible | CRNN + BiLSTM + CTC (checkpoint preentrenado) | No disponible | Imagen de linea | No disponible |
| Otros CRNN estilo PyLaia de la comunidad | No disponible | Conv + BiLSTM + CTC | Variable | Imagen de linea | No disponible |

No se dispone de datos publicados de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligatoria la atribucion y la distribucion de derivados bajo la misma licencia.
- El modelo se entrena con solo 2.000 lineas de 177 escritores; el WER del 31,08 % indica que una parte importante de las palabras contienen al menos un error, por lo que requiere revision humana en produccion.
- No se especifican idiomas, alfabeto ni conjunto de caracteres soportados; aplicarlo a un dominio distinto del HHD Option-B sin validacion previa es arriesgado.
- Posible sesgo hacia los estilos caligraficos y escritores presentes en el split HHD Option-B; el rendimiento fuera de ese dominio no esta medido.
- La evaluacion se ha hecho con decodificacion greedy y un preprocesado especifico (contrast-stretched input); cambiar el preprocesado puede alterar los resultados.
- No es un modelo generativo ni soporta prompts, tool calling ni agentes; la etiqueta `pipeline` no esta definida en el Hub.
- El repositorio aparece con 0 GB y 0 descargas; el usuario debe verificar la integridad y la disponibilidad real de los ficheros (`model.safetensors`, `results.json`, `test_predictions.tsv`, logs) antes de integrarlo.
- Los metadatos del Hub indican 5.329.926 parametros totales; no hay informacion sobre cuantizacion publicada.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n2000-s44
- Split HHD Option-B: https://huggingface.co/cyttic/hhd-optionb-split
- Checkpoint preentrenado de partida: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Repositorio de aumentado mencionado en la model card: `exp42_pinkas/pinkas_augment.py` (enlace no disponible)
