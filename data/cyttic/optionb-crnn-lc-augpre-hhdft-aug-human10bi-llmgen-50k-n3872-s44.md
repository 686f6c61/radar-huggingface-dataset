# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n3872-s44

## Resumen

`optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n3872-s44` es un modelo de reconocimiento de escritura manuscrita (HTR, *Handwritten Text Recognition*) publicado por el usuario **cyttic** en Hugging Face. Se trata de un lector de lineas de texto basado en una CRNN con decodificacion CTC: cinco bloques convolucionales seguidos de una BiLSTM de tres capas, con un diseno inspirado en PyLaia. Con 5,3 millones de parametros, es un modelo muy compacto orientado a la transcripcion de lineas manuscritas, no un modelo de lenguaje generativo pese a las siglas `llmgen` de su nombre (que hacen referencia al preentrenamiento del que parte).

El modelo forma parte de una curva de aprendizaje (*learning curve*) sobre el split HHD Option-B (`cyttic/hhd-optionb-split`). En concreto, esta variante se entrena con 3872 lineas de 343 escritores distintos y semilla 44, partiendo del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. Sobre el conjunto de test de 955 lineas obtiene un CER de 0,0655 y un WER de 0,2853 con decodificacion voraz y entrada con contraste estirado, lo que lo hace relevante como referencia reproducible para estudiar el efecto del volumen de datos y el preentrenamiento en HTR historica.

Su interes practico radica en la combinacion de bajo coste computacional (cabe en cualquier GPU de consumo, e incluso en CPU para lotes pequenos) con un rendimiento razonable en transcripcion manuscrita, ademas de servir como punto de comparacion dentro de una serie de experimentos abiertos con semillas y tamanos de entrenamiento controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC: 5 bloques convolucionales + BiLSTM de 3 capas (estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de lineas de imagen, no de texto; procesa una linea manuscrita por inferencia) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (entrenado sobre el corpus HHD; el idioma del corpus no se explicita en la model card) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors (`model.safetensors`), acompanado de `results.json`, `test_predictions.tsv` y logs de entrenamiento |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal convolucional recurrente clasica para HTR: cinco bloques convolucionales que extraen caracteristicas de la imagen de la linea manuscrita, seguidos de una BiLSTM de tres capas que modela la secuencia y una cabeza de salida con perdida CTC para decodificar caracteres sin necesidad de segmentacion previa. El diseno sigue la tradicion de PyLaia, ampliamente usada en transcripcion de documentos historicos.

El entrenamiento parte del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se realiza sobre 3872 lineas de entrenamiento procedentes de 343 escritores, seleccionados mediante subconjuntos anidados de escritores con `SUBSET_SEED 42`. Se aplica aumento de datos en tiempo de entrenamiento (script `exp42_pinkas/pinkas_augment.py`) y no se ejecuta fase 2 de ajuste. La mejor epoca fue la 72, evaluada sobre el 20 % fijo de escritores de desarrollo. La evaluacion en test (955 lineas) emplea decodificacion voraz y entrada con contraste estirado, obteniendo CER 0,0655 y WER 0,2853.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de linea: convierte imagenes de lineas manuscritas en transcripciones de caracteres mediante decodificacion CTC.
- Decodificacion voraz de secuencias de caracteres; no se documenta uso de decodificador de lenguaje externo ni beam search en los resultados publicados.
- Robustez parcial a variaciones visuales gracias al aumento de datos aplicado durante el entrenamiento.
- Capacidad de servir como punto de una curva de aprendizaje: permite estudiar el efecto del numero de lineas y escritores en el rendimiento.
- No dispone de tool calling, razonamiento multi-paso, capacidad multimodal generativa, ni modo de pensamiento (etiquetas think): es un modelo discriminativo de transcripcion, no un LLM.

## Casos de uso

- Digitalizacion de archivos historicos: transcribir lineas manuscritas escaneadas a texto plano para su posterior indexacion y busqueda. Su bajo coste permite procesar lotes grandes en hardware modesto.
- Extraccion de texto en proyectos de humanidades digitales: integrarlo en pipelines de transcripcion asistida donde un humano revisa las salidas, aprovechando su CER de 0,0655 como base de partida.
- Linea base en investigacion sobre HTR: al acompanarse de `results.json`, `test_predictions.tsv` y logs, sirve para reproducir experimentos sobre el split HHD Option-B y comparar tecnicas de aumento de datos o preentrenamiento.
- Prototipado rapido en entornos sin GPU de gama alta: con 5,3 millones de parametros puede ejecutarse en CPU o en GPU de consumo para validar ideas de transcripcion antes de escalar a modelos mayores.
- Estudio de curvas de aprendizaje: este checkpoint (n=3872, semilla 44) permite analizar como varian CER y WER con el volumen de datos y los escritores de entrenamiento.
- Clasificacion y transcription de formularios manuscritos en entornos de bajo recurso: al ser una CRNN compacta, es viable desplegarla en dispositivos con poca memoria para tareas acotadas de lectura de lineas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split HHD Option-B (test de 955 lineas, decodificacion voraz, entrada con contraste estirado):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,0655 |
| WER (Word Error Rate) | 0,2853 |
| Epoca mejor | 72 (sobre el 20 % fijo de escritores de desarrollo) |
| Lineas de entrenamiento | 3872 (343 escritores) |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: minimos, dado que el modelo tiene 5,3 millones de parametros (en torno a decenas de MB en pesos en precision estandar); no se documentan valores exactos en la model card.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU de consumo moderna (RTX 3060/4060 o superior) es mas que suficiente, e incluso CPU para lotes pequenos.
- Cabe en GPU de consumo: si, con amplio margen; tambien en CPU y entornos embebidos.
- Opciones de despliegue: no se documentan en la model card; el formato safetensors sugiere carga con PyTorch, y el estilo PyLaia es compatible con los flujos de entrenamiento/inferencia de esa libreria. No se publican artefactos GGUF, Ollama ni integracion con vLLM/TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion disponible. Como referencia del mismo autor y familia, existe el checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y el split `cyttic/hhd-optionb-split`, pero no se ofrecen metricas comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `optionb-crnn-lc-...-n3872-s44` (este) | 5.329.926 | no disponible (nivel linea) | cc-by-nc-sa-4.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial; las obras derivadas deben compartirse con la misma licencia y reconocer la autoria. Esto descarta su uso en productos o servicios comerciales sin permiso expreso.
- Modelo de nicho y baja adopcion: 0 descargas y 0 likes en el Hub en el momento de la consulta, sin revisiones comunitarias ni validacion independiente.
- No es un LLM ni un asistente conversacional: pese a las siglas `llmgen` del identificador, es una CRNN de reconocimiento de lineas; no genera texto libre ni razona.
- Idioma y dominio no explicitados: la model card no indica el idioma del corpus HHD ni el tipo de escritura mas alla de "manuscrita"; el rendimiento fuera de ese dominio es incierto.
- Riesgo de error de transcripcion: con WER 0,2853 y CER 0,0655, aproximadamente una de cada cuatro palabras presenta algun error; no es apto para transcripcion sin revision humana en usos criticos.
- Dependencia del preprocesado: los resultados se obtuvieron con entrada con contraste estirado y decodificacion voraz; cambiar el preprocesado o el decodificador puede alterar las metricas.
- Ausencia de informacion sobre sesgos, cuantizacion y despliegue en produccion: no se documentan sesgos conocidos ni guias de despliegue.
- Tamano del repo reportado como 0.0 GB en los metadatos del Hub, aunque existen `model.safetensors` y otros ficheros; no se listan tamanos exactos.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n3872-s44
- Checkpoint preentrenado de partida: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Split de datos: https://huggingface.co/cyttic/hhd-optionb-split
