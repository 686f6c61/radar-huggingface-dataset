# cyttic/optionb-crnn-hhdft-aug-human10bi-llmgen-50k-s43

## Resumen

`cyttic/optionb-crnn-hhdft-aug-human10bi-llmgen-50k-s43` es un modelo de reconocimiento optico de caracteres (OCR) de linea de texto manuscrito, desarrollado por el autor `cyttic`. Se trata de una red neuronal convolucional recurrente (CRNN) con cabecera CTC, entrenada al estilo PyLaia, que combina cinco bloques convolucionales con una BiLSTM de tres capas para transcribir imagenes de lineas manuscritas a texto. No es un modelo de lenguaje generativo: es un sistema de vision especializado en lectura de escritura manual.

El modelo parte de un preentrenamiento (`cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`) y se afina en dos fases sobre el split HHD Option-B (`cyttic/hhd-optionb-split`). La primera fase entrena con el 80% de los escritores del conjunto de entrenamiento, seleccionando la mejor epoca sobre el 20% restante (epoca 82); la segunda fase entrena durante 82 epocas sobre la totalidad de las 4821 lineas de entrenamiento. El resultado en test (955 lineas, decodificacion greedy, entrada con contraste estirado) es un CER de 0,0650 y un WER de 0,2794.

Su relevancia es acotada pero concreta: es un checkpoint reproducible (semilla 43) para tareas de transcripcion de manuscritos dentro de un pipeline de investigacion, con licencia MIT y pesos en safetensors de apenas 5,3 millones de parametros. Resulta util como referencia o punto de partida para experimentos de OCR historico o de escritura manual, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con cabecera CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, procesa lineas de imagen, no secuencias de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clasica para OCR de lineas: una pila de cinco bloques convolucionales extrae caracteristicas visuales de la imagen de la linea, que se alimentan a una BiLSTM de tres capas para modelar la secuencia temporal. La salida se decodifica con una cabecera CTC, lo que permite alinear imagenes y transcripciones sin segmentacion previa a nivel de caracter. El diseno sigue el esquema de PyLaia, una herramienta consolidada en OCR de manuscritos.

El entrenamiento se realizo en dos fases sobre el split HHD Option-B. En la fase 1 se uso el 80% de los escritores de entrenamiento y se selecciono la mejor epoca (82) evaluando sobre el 20% restante, lo que separa escritores entre train y validacion para medir generalizacion a manos no vistas. En la fase 2 se entrenaron 82 epocas sobre las 4821 lineas completas de entrenamiento. Se aplico aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`. La semilla fue 43. No se especifica el numero de tokens ni la composicion detallada del dataset, ni si hubo RLHF o DPO (no aplica a un modelo de OCR).

## Capacidades

- Transcripcion de lineas de texto manuscrito a texto plano (OCR de linea completa).
- Reconocimiento de escritura manual con separacion por escritores en validacion, orientado a generalizar a manos no vistas.
- Decodificacion CTC con estrategia greedy.
- Funciona sobre imagenes de linea con preprocesado de contraste estirado (contrast stretching) en entrada.
- Entrenado con aumento de datos, lo que aporta cierta robustez a variaciones de trazo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision general, audio ni capacidades multimodales mas alla de la lectura de imagen de linea.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Digitalizacion de manuscritos historicos: el modelo transcribe lineas completas de documentos escaneados, adecuado por su arquitectura CRNN+CTC pensada para lineas de escritura manual y por su CER de 0,0650 en el conjunto de test.
- Investigacion en OCR de escritura manual: sirve como checkpoint de referencia reproducible (semilla 43, dos fases documentadas) para comparar variantes de aumento de datos o de arquitectura sobre el split HHD Option-B.
- Construccion de pipelines de transcripcion asistida: integrado tras un detector de lineas, el modelo convierte cada recorte en texto, con la ventaja de sus 5,3 millones de parametros, que permiten inferencia en CPU o GPU modesta.
- Prototipado rapido en entornos con recursos limitados: su tamano reducido y su licencia MIT permiten desplegarlo en contenedores ligeros o en dispositivos de borde para pruebas de concepto de lectura de formularios manuscritos.
- Extraccion de texto de formularios y notas manuscritas: con preprocesado de contraste estirado, puede aplicarse a digitalizacion de registros y apuntes donde la escritura es relativamente legible.
- Benchmark interno de calidad OCR: su `results.json` y `test_predictions.tsv` permiten usar el modelo como linea base (CER 0,0650, WER 0,2794) frente a nuevos modelos en la misma tarea.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,0650 | Test de 955 lineas, decodificacion greedy, entrada con contraste estirado |
| WER | 0,2794 | Test de 955 lineas, decodificacion greedy, entrada con contraste estirado |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) por tratarse de un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 millones de parametros, el modelo ocupa del orden de decenas de MB en precision completa, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) es mas que suficiente; tambien puede ejecutarse en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente todas; incluso en CPU con latencias aceptables para procesamiento por lotes.
- Opciones de despliegue: al ser un modelo PyLaia-style con pesos safetensors, el despliegue habitual es mediante la propia libreria PyLaia o un wrapper de PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/optionb-crnn-hhdft-aug-human10bi-llmgen-50k-s43 | 5,3 M | no disponible | CER 0,0650 / WER 0,2794 (test HHD Option-B) | MIT | Hugging Face |
| Otros modelos CRNN+CTC estilo PyLaia | no disponible | no disponible | no disponible | variable | no disponible |
| Modelos OCR transformer (p. ej. TrOCR) | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos comparativos verificables en la informacion proporcionada; la comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- Modelo especializado en OCR de lineas manuscritas: no sirve para generacion de texto, razonamiento ni tareas de lenguaje general.
- El rendimiento reportado (CER 0,0650, WER 0,2794) corresponde a un unico conjunto de test de 955 lineas del split HHD Option-B; no hay garantia de que se mantenga en otros dominios, idiomas o estilos de escritura.
- Requiere preprocesado especifico (contraste estirado) para reproducir los resultados; sin el, el rendimiento puede degradarse.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre un corpus concreto de escritores, puede tener peor desempeno en manos, idiomas o caligrafias fuera de distribucion.
- Riesgo de alucinacion: en OCR, el equivalente son errores de sustitucion, insercion y omision de caracteres; el WER de 0,2794 indica que aproximadamente una de cada cuatro palabras presenta algun error en test.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; no obstante, conviene verificar las condiciones de los datos de entrenamiento originales.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingue.
- No se documentan limitaciones de contexto en el sentido de ventana de tokens, al no ser un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-hhdft-aug-human10bi-llmgen-50k-s43
- Split de datos: https://huggingface.co/cyttic/hhd-optionb-split
- Checkpoint de preentrenamiento: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
