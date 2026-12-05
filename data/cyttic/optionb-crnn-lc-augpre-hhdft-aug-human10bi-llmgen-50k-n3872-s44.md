# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n3872-s44

## Resumen

El modelo `optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n3872-s44`, desarrollado por el autor `cyttic`, es un sistema de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) orientado a la lectura de líneas de texto. Se trata de una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, construida al estilo PyLaia: cinco bloques convolucionales seguidos de una BiLSTM de tres capas. No es un modelo de lenguaje generativo, sino un modelo de visión especializado en transcribir imágenes de líneas manuscritas a secuencias de caracteres.

El modelo forma parte de un experimento de curva de aprendizaje (*learning curve*) sobre el split HHD Option-B del autor (`cyttic/hhd-optionb-split`), en la ejecución `lc_wgsaug_n3872_s44` con semilla 44. Se inicializa a partir del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se entrena sobre un subconjunto anidado de 3872 líneas pertenecientes a 343 escritores, con el objetivo de medir cómo escala el rendimiento con el volumen de datos de entrenamiento.

Su relevancia es metodológica y de nicho: sirve como punto de referencia reproducible para estudiar el efecto del tamaño del conjunto de entrenamiento en HTR, y ofrece métricas de test concretas (CER 0,0655 y WER 0,2853 sobre 955 líneas) con aumento de datos activado en tiempo de entrenamiento. Con 5.329.926 parámetros totales, es un modelo ligero pensado para investigación en transcripción de manuscritos, no para despliegue generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de transcripción de líneas, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (acompañado de results.json, test_predictions.tsv y logs de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para HTR: cinco bloques convolucionales que extraen características visuales de la imagen de la línea manuscrita, seguidos de una BiLSTM de tres capas que modela la secuencia temporal y una cabeza de salida CTC para alinear la secuencia de caracteres sin segmentación explícita. Es el esquema habitual de PyLaia, orientado a líneas de texto y no a documentos completos.

El entrenamiento se realizó sobre el split HHD Option-B (`cyttic/hhd-optionb-split`), en la ejecución `lc_wgsaug_n3872_s44` con semilla 44, partiendo del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. El conjunto de entrenamiento consta de 3872 líneas de 343 escritores, seleccionadas mediante subconjuntos anidados de escritores (SUBSET_SEED 42), con una partición fija de desarrollo del 20 % de escritores. La mejor época fue la 72 y no se aplicó una segunda fase de entrenamiento. Se activó aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`. No se dispone de información sobre el número total de tokens ni sobre el uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Transcripción de líneas de escritura manuscrita a texto mediante decodificación CTC voraz (*greedy*).
- Reconocimiento sobre imágenes con contraste estirado (*contrast-stretched input*), tal y como se evaluó en test.
- Robustez parcial a variabilidad de escritura gracias al aumento de datos de entrenamiento.
- No soporta *tool calling* ni *function calling*.
- No está orientado a razonamiento multi-paso ni a comportamiento agente.
- Capacidades multilingües: no disponible.
- No dispone de modo de razonamiento (*thinking*), visión general, audio ni otras capacidades especiales más allá de la transcripción de líneas.

## Casos de uso

- Investigación en curvas de aprendizaje de HTR: el modelo sirve como punto de medida concreto (3872 líneas, 343 escritores) para estudiar cómo varía el CER/WER al aumentar el volumen de datos de entrenamiento en la misma arquitectura.
- Transcripción de líneas manuscritas en colecciones históricas digitalizadas: puede procesar recortes de línea y devolver la secuencia de caracteres, integrándose en un pipeline previo de segmentación de documentos.
- Reproducibilidad de experimentos: al publicarse junto con `results.json`, `test_predictions.tsv` y los logs de entrenamiento, permite verificar y comparar resultados de forma exacta.
- Generación de transcripciones de referencia para anotación asistida: sus predicciones sobre test pueden usarse como preanotación que revisores humanos corrigen después.
- Evaluación comparativa de aumentos de datos: al haberse entrenado con `pinkas_augment.py` activo, sirve de base para comparar contra variantes sin aumento o con otros esquemas.
- Prototipado de sistemas de lectura de manuscritos en entornos con recursos limitados: con 5,3 millones de parámetros, el coste de inferencia es bajo y cabe en hardware modesto para pruebas.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,0655 | Test de 955 líneas, decodificación greedy, entrada con contraste estirado |
| WER | 0,2853 | Test de 955 líneas, decodificación greedy, entrada con contraste estirado |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) ni métricas adicionales de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 millones de parámetros el modelo ocupa del orden de decenas de MB en precisión completa, aunque no se dispone de una cifra oficial.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso GPUs de gama baja bastan para inferencia.
- Cabe en GPU de consumo: sí, con amplio margen, dado el reducido número de parámetros.
- Opciones de despliegue: no se documentan en la información disponible; al ser un modelo PyLaia-style, el despliegue habitual sería mediante el propio framework PyLaia o una implementación equivalente en PyTorch. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros modelos comparables (parámetros, contexto, rendimiento, licencia y disponibilidad) para establecer una comparativa fiable. Se indica, por tanto, como no disponible.

## Limitaciones y advertencias

- Modelo de nicho: solo transcribe líneas manuscritas; no es un modelo de lenguaje y no debe emplearse para generación de texto, código o razonamiento.
- Sesgos conocidos: no documentados; al entrenarse con 343 escritores, puede generalizar peor a estilos de escritura no representados.
- Riesgo de error en la transcripción: el CER de 0,0655 y el WER de 0,2853 implican un porcentaje no despreciable de caracteres y palabras incorrectos, por lo que se recomienda revisión humana en producción.
- Limitaciones de idioma: no se especifica qué idioma o idiomas cubre el conjunto de entrenamiento.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; conviene verificar los términos de los datos de entrenamiento originales.
- Caveats para producción: las métricas se obtuvieron con decodificación greedy y entrada con contraste estirado; cambios en el preprocesado pueden alterar el rendimiento. No se documentan cuantizaciones ni formatos alternativos de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n3872-s44
- Split de datos: https://huggingface.co/cyttic/hhd-optionb-split
- Checkpoint preentrenado de partida: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios o demos.
