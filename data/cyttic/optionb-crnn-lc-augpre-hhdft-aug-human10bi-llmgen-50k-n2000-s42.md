# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n2000-s42

## Resumen

`optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n2000-s42` es un modelo de reconocimiento de escritura manuscrita a nivel de linea, desarrollado por el usuario `cyttic`, que implementa un lector CRNN con salida CTC. La arquitectura sigue el esquema de PyLaia: cinco bloques convolucionales seguidos de una red recurrente bidireccional de tres capas (BiLSTM), entrenada sobre el split HHD Option-B (`cyttic/hhd-optionb-split`) con 2000 lineas de entrenamiento procedentes de 177 escritores dentro de una curva de aprendizaje. El modelo parte del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`.

El modelo esta pensado para transcripcion automatica de lineas manuscritas sobre el dataset HHD (Handwritten Historical Documents). Con 5.329.926 parametros es un modelo pequeno, disenado para tareas de reconocimiento de texto en imagen (HWR/HTR) mas que para generacion de lenguaje general. Su interes practico reside en que documenta una curva de aprendizaje concreta: 2000 lineas de entrenamiento, 82 epocas optimas sobre el conjunto de desarrollo fijo de escritores (20 %) y un resultado de test de CER 0,0720 y WER 0,3095 sobre 955 lineas con decodificacion greedy y entrada con estiramiento de contraste.

La ficha se construye exclusivamente con los metadatos del Hub y la model card; cualquier dato no publicado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN CTC: 5 bloques convolucionales + 3 capas BiLSTM (estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplicable (no es MoE) |
| Longitud de contexto | No disponible (modelo de reconocimiento de imagen, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrenado sobre el split HHD Option-B; idioma de los manuscritos no especificado) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un reconocedor de lineas de texto manuscrito de tipo CRNN con funcion de perdida CTC (Connectionist Temporal Classification), siguiendo el diseno tipico de PyLaia: una torre convolucional de cinco bloques extrae caracteristicas visuales de la imagen de la linea, y una pila de tres capas BiLSTM modela la secuencia antes de la cabeza de clasificacion por caracter. El checkpoint es el resultado de un experimento de curva de aprendizaje (`lc_wgsaug_n2000_s42`, semilla 42) sobre el split HHD Option-B, con 2000 lineas de entrenamiento procedentes de 177 escritores seleccionados mediante subconjuntos anidados de escritores (SUBSET_SEED 42).

El punto de partida es el modelo preentrenado `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. El entrenamiento se realizo con aumento de datos activado (`exp42_pinkas/pinkas_augment.py`) y sin fase 2. La mejor epoca fue la 82, evaluada sobre un conjunto de desarrollo fijo de escritores (20 %). No se menciona uso de RLHF, DPO ni otras tecnicas de alineacion, algo esperable en un modelo de reconocimiento con salida CTC. La decodificacion empleada en la evaluacion es greedy, con entrada sometida a estiramiento de contraste.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea (imagen a transcripcion) mediante CRNN + CTC.
- Entrenado especificamente sobre el split HHD Option-B para transcripcion de documentos historicos.
- Trabaja con imagenes de linea como entrada, no con prompts de texto.
- Decodificacion greedy sobre la salida CTC.
- Aumento de datos durante el entrenamiento (script `pinkas_augment.py`).
- No se documenta soporte de tool calling, agentes, multi-step reasoning, vision generativa, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Transcripcion masiva de documentos historicos: el modelo clasifica cada linea manuscrita en una secuencia de caracteres mediante CTC, lo que permite digitalizar fondos archivisticos linea a linea con una tasa de error de caracter del 7,2 % en el split de test evaluado.
- Linea base de investigacion en HTR: al estar entrenado con solo 2000 lineas y publicar la curva de aprendizaje, sirve como referencia para medir cuanto mejora otro enfoque con el mismo presupuesto de datos.
- Pipelines de OCR historico combinados con segmentacion previa: integrable como etapa de reconocimiento tras un modulo de deteccion y segmentacion de lineas, ya que su entrada es una imagen de linea aislada.
- Reentrenamiento con datos propios en dominios cercanos: el checkpoint y los scripts de aumento permiten continuar el entrenamiento con nuevos escritores o colecciones, siempre que el uso sea no comercial por la licencia.
- Evaluacion comparativa de arquitecturas CRNN: con 5,3 M de parametros y resultados publicados (CER 0,0720, WER 0,3095) es un punto de comparacion util frente a modelos transformer de reconocimiento de texto en imagen.
- Reproduccion de experimentos academicos: la semilla 42, la seleccion anidada de escritores y los ficheros `results.json`, `test_predictions.tsv` y logs de entrenamiento permiten reproducir la curva de aprendizaje del estudio.
- Analisis de errores por escritor y por linea: el fichero de predicciones de test facilita auditoria cualitativa de fallos en documentos concretos antes de decidir si se escala el modelo a mas datos.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del split de test de la model card:

| Metrica | Valor | Conjunto | Modo de decodificacion |
|---|---|---|---|
| CER | 0,0720 | Test: 955 lineas | Greedy, entrada con estiramiento de contraste |
| WER | 0,3095 | Test: 955 lineas | Greedy, entrada con estiramiento de contraste |

No se han publicado resultados de benchmarks adicionales ni comparaciones oficiales con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,3 M de parametros los pesos en FP32 ocupan aproximadamente 21 MB, por lo que el modelo cabe con holgura en cualquier GPU de consumo, en CPU y probablemente en dispositivos embebidos; la memoria real dependera del tamano de las imagenes de linea y del batch.
- GPU recomendadas: no hay recomendacion del autor; dado el tamano, cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU es suficiente en principio.
- Cabe en GPU consumer: si, por el reducido numero de parametros.
- Opciones de despliegue: no disponible en la informacion proporcionada (no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de vision para HTR, lo habitual seria PyTorch o PyLaia).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Como referencia de categoria, el propio autor indica que el modelo sigue el estilo PyLaia (CRNN + CTC con BiLSTM) y lo compara implicitamente con su checkpoint base `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, del que deriva.

| Modelo | Parametros | Contexto | CER (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n2000-s42 | 5,33 M | No aplicable | 0,0720 | CC-BY-NC-SA-4.0 | Hugging Face (`cyttic`) |
| Otros modelos HTR de la misma categoria | No disponible | No aplicable | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obligatorio compartir igual (ShareAlike) cualquier obra derivada, lo que condiciona su integracion en productos.
- Entrenado con solo 2000 lineas de 177 escritores: el rendimiento fuera de ese dominio de escritores y de la coleccion HHD puede degradarse considerablemente.
- El WER de 0,3095 es alto en terminos de palabras, aunque el CER sea bajo; conviene revisar si las lineas contienen palabras largas o abreviaturas historicas.
- Entrada de imagen de linea aislada: requiere un pipeline de segmentacion previo; errores de segmentacion degradan directamente la transcripcion.
- No es un modelo de lenguaje: no admite prompts, tool calling, conversacion multi-turno ni generacion de texto libre; los intentos de usarlo fuera de tareas HTR no tienen sentido tecnico.
- Sesgos y alucinacion: no hay informacion publicada sobre sesgos por escriba, epoca o tipo de documento; en modelos CTC los errores suelen manifestarse como sustituciones y omisiones de caracteres, no como texto inventado, pero no esta cuantificado.
- Idiomas soportados no declarados en el Hub: no se puede asumir cobertura multilingue.
- El repositorio figura como 0,0 GB en el Hub: verificar la descarga real de `model.safetensors` y los ficheros auxiliares (`results.json`, `test_predictions.tsv`, logs) antes de usarlo en produccion.
- Sin datos de benchmarks publicados fuera de test; sin documentacion de cuantizacion ni de despliegue en servidores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n2000-s42
- Split de datos HHD Option-B: https://huggingface.co/cyttic/hhd-optionb-split
- Checkpoint preentrenado base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
