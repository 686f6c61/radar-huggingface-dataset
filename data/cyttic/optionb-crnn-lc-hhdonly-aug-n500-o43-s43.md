# cyttic/optionb-crnn-lc-hhdonly-aug-n500-o43-s43

## Resumen

El modelo `cyttic/optionb-crnn-lc-hhdonly-aug-n500-o43` es un lector de lineas basado en una red neuronal recurrente convolucional (CRNN) con decodificacion CTC, entrenado por el autor `cyttic` sobre el split HHD Option-B (`cyttic/hhd-optionb-split`). Estructuralmente sigue el esquema de PyLaia: cinco bloques convolucionales seguidos de una BiLSTM de tres capas, con un total de 5.329.926 parametros. El objetivo es el reconocimiento automatico de texto manuscrito a nivel de linea (HTR, handwritten text recognition), convirtiendo imagenes de lineas de texto en transcripciones.

Se trata de un experimento de curva de aprendizaje ("learning curve"): se ha entrenado desde cero con solo 500 lineas de entrenamiento procedentes de 31 escritores (subconjuntos anidados de escritores, `SUBSET_SEED 43`), y se ha evaluado sobre un conjunto de desarrollo fijo del 20 % de escritores. No hay fase 2 ni ajuste posterior. La relevancia es metodologica: muestra el comportamiento de una arquitectura CRNN clasica cuando se reduce drasticamente el volumen de datos de entrenamiento en un corpus de escritura manuscrita.

El resultado reportado en la model card es un CER de 0,1240 y un WER de 0,4795 sobre 955 lineas de test en decodificacion greedy con entrada contrast-stretched. El modelo se distribuye bajo licencia MIT y esta disponible en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas) con decodificacion CTC, estilo PyLaia |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo secuencial sobre imagen de linea; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura combina un extractor visual convolucional de cinco bloques con una BiLSTM de tres capas que modela la secuencia resultante, y una cabeza CTC para alinear la salida con la transcripcion de texto sin necesidad de segmentacion por caracteres. Es el diseno tipico de PyLaia para reconocimiento de texto manuscrito a nivel de linea.

El entrenamiento se realizo desde cero sobre el split HHD Option-B, run `lc_hhdonly_n500_o43`, con semilla 43 y 500 lineas de entrenamiento pertenecientes a 31 escritores seleccionados mediante subconjuntos anidados de escritores. Se aplico aumentacion de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`). La mejor epoca fue la 99 segun el conjunto de desarrollo (20 % fijo de escritores) y no se ejecuto ninguna fase 2. En test, con 955 lineas, decodificacion greedy y entrada contrast-stretched, se obtuvieron CER 0,1240 y WER 0,4795. No se documenta en la informacion disponible el numero de tokens de entrenamiento (no aplica, al ser datos de imagen) ni el uso de RLHF/DPO.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea: transcribe una imagen de linea a su cadena de texto mediante CTC.
- Decodificacion greedy sobre la salida CTC.
- Tratamiento de entrada con contraste estirado (contrast-stretched) segun la evaluacion reportada.
- Entrenamiento especifico sobre escritores del corpus HHD (Option-B); generalizacion acotada a las condiciones de ese split.
- No se reportan capacidades de generacion de texto libre, razonamiento, codigo, matematicas, vision general ni tool calling.
- No se reporta soporte multilingue explicito ni modo "thinking".

## Casos de uso

- Reconocimiento de lineas de texto manuscrito en corpus historicos o documentales: el modelo convierte recortes de linea en transcripciones, util para digitalizacion de archivos dentro del dominio de escritores y estilo del split HHD.
- Experimentos de investigacion sobre curvas de aprendizaje en HTR: sirve como punto de referencia con 500 lineas y 31 escritores para comparar el efecto del volumen de datos en un CRNN CTC.
- Pipeline de OCR de documentos escaneados con texto manuscrito: puede integrarse como modulo de linea tras un paso previo de segmentacion de paginas en lineas.
- Validacion de tecnicas de aumentacion: al emplear aumentacion de datos en entrenamiento, permite estudiar su impacto a grano fino en CER/WER.
- Prototipado academico de sistemas PyLaia: es un checkpoint reproducible (semilla 43, configuracion documentada) para replicar o extender el experimento.
- Analisis comparativo de semillas y subconjuntos de escritores: el nombre del run (`o43-s43`) facilita la comparacion con otras ejecuciones de la misma serie.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,1240 | Test de 955 lineas, decodificacion greedy, entrada contrast-stretched |
| WER | 0,4795 | Test de 955 lineas, decodificacion greedy, entrada contrast-stretched |
| Mejor epoca | 99 | Conjunto de desarrollo fijo del 20 % de escritores |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje generalista. No se han proporcionado cifras comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5.329.926 parametros en safetensors, el peso en memoria es del orden de decenas de megabytes en punto flotante, aunque no se documenta el tipo de dato desplegado.
- GPU recomendadas: no disponible; por tamano, cualquier GPU con soporte de PyTorch o PyLaia deberia ser suficiente, pero no se confirma en la informacion disponible.
- Cabida en GPU de consumo: no disponible; por numero de parametros es plausible, sin confirmacion documentada.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje); el formato de referencia es PyLaia con pesos safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni cifras de referencia para situar este CRNN frente a otras implementaciones de HTR.

## Limitaciones y advertencias

- Volumen de entrenamiento muy reducido: 500 lineas de 31 escritores, lo que implica una generalizacion limitada fuera del dominio de escritores y estilo del split HHD.
- WER de 0,4795 en test: la tasa de error por palabra es elevada, por lo que la salida puede requerir revision humana en produccion.
- No se documentan sesgos especificos, pero el sesgo de dominio (escritores concretos del split) es una limitacion objetiva.
- Riesgo de alucinacion en la transcripcion: el decodificador CTC puede emitir caracteres incorrectos en imagenes ruidosas o con caligrafia no vista.
- La evaluacion reportada usa decodificacion greedy y entrada contrast-stretched; el rendimiento puede variar con otras condiciones de preprocesado.
- Licencia MIT: permite uso comercial con atribucion y sin restricciones relevantes, siempre que se conserve el aviso de copyright, aunque no se documentan terminos adicionales.
- El modelo es un experimento de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay garantia de mantenimiento ni soporte.
- No se han documentado idiomas soportados ni compatibilidad con otros formatos de peso distintos de safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n500-o43
- Split de referencia: `cyttic/hhd-optionb-split` (referenciado en la model card; sin URL directa en la informacion disponible)
- No se han encontrado otros enlaces (papers, blogs, repositorios, demos) en la informacion disponible.
