# cyttic/exp44-crnn-mishneh-ft-selftrain-f1-seed43

## Resumen

`exp44-crnn-mishneh-ft-selftrain-f1-seed43` es un modelo de reconocimiento de texto manuscrito (HTR) basado en una red neuronal convolucional recurrente (CRNN) con decodificacion CTC, desarrollado por el usuario `cyttic` y publicado en Hugging Face con licencia MIT. Se trata de un experimento de ajuste fino (`finetune`) a partir del checkpoint `cyttic/exp44-crnn-mishneh-pre-k2-f1-seed43`, entrenado con semilla 43 sobre el pliegue 1 del manuscrito *Mishneh Torah* (British Library, Or. 10037, siglo XV, escritura sefardi).

El modelo resuelve un problema concreto de investigacion aplicada en humanidades digitales: entrenar un lector de lineas manuscritas a partir de un conjunto reducido de lineas transcritas manualmente (153 lineas de 2 paginas) y ampliar el conjunto con pseudo-etiquetas generadas por el propio modelo sobre otras 265 lineas sin anotar (metodo de autoentrenamiento o `selftrain`). Es relevante porque demuestra un flujo de trabajo reproducible para manuscritos con muy pocos datos etiquetados.

El modelo tiene 5.329.926 parametros totales segun los metadatos del Hub y se publica en formato `safetensors` con un tamano de repo de 0,0 GB (no se ha subido el directorio completo de pesos). No se dispone de datos sobre pipeline, idiomas soportados ni arquitectura interna detallada (numero de capas, dimensión de embedding, mecanismo de atencion), por lo que estos apartados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC; detalle de capas no disponible |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa lineas de imagen; dimension de secuencia no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a escritura hebrea/ssefardi manuscrita, segun el manuscrito fuente) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,0 GB |
| Pipeline | no disponible |
| Fecha de creacion | 2026-12-29 |
| Fecha de actualizacion | 2026-12-29 |

## Arquitectura y entrenamiento

La model card indica que el modelo es un "CRNN CTC reader", es decir, una red convolucional que extrae características de la imagen de cada linea manuscrita y una red recurrente que modela la secuencia, con decodificacion CTC (Connectionist Temporal Classification) para alinear la secuencia de caracteres sin necesidad de segmentacion previa. No se especifican el numero de capas convolucionales, el tipo de capa recurrente (LSTM, GRU), la dimension oculta ni el esquema de pooling temporal, de modo que estos detalles se consideran no disponibles.

El entrenamiento parte del checkpoint `cyttic/exp44-crnn-mishneh-pre-k2-f1-seed43` (mismo autor, semilla 43, fold 1) y se ejecuta como ajuste fino sobre un conjunto mixto: 153 lineas transcritas manualmente de 2 paginas plus 265 lineas de otras paginas etiquetadas automaticamente por un modelo previo entrenado con esas mismas 2 paginas. Esta combinacion corresponde al metodo de "unlabelled-pages" descrito en la card, orientado a aprovechar paginas sin transcripcion humana mediante autoentrenamiento. La semilla utilizada es 43 y el pliegue 1; no hay informacion sobre hiperparametros, funcion de perdida (aparte de CTC), numero de epocas ni composicion lingüistica del corpus. Las imagenes de linea y los conjuntos sinteticos no son publicos.

Las transcripciones proceden del HTR Winter School 2025, grupo de hebreo (liderado por Bianca Plattner), repositorio `HTR-School-Vienna/2025-hebrew`, bajo licencia CC BY-SA 4.0. Las imagenes pertenecen a The British Library / The National Library of Israel, proyecto "Ktiv".

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea sobre imagenes del manuscrito *Mishneh Torah* (Or. 10037, escritura sefardi, siglo XV).
- Decodificacion greedy (la card reporta metricas con decodificacion greedy) sobre las imagenes de linea de entrada.
- Ajuste fino y autoentrenamiento sobre paginas no anotadas: el metodo permite incorporar lineas sin transcripcion humana generando pseudo-etiquetas con un modelo base.
- Evaluacion cuantitativa de la calidad de transcripcion mediante CER (Character Error Rate) y WER (Word Error Rate).
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, vision general, tool calling, agentes ni modos de razonamiento; el modelo es un lector HTR especifico de dominio.
- No hay informacion sobre capacidades multilingues ni sobre el manejo de alfabetos distintos del hebreo.

## Casos de uso

- Transcripcion asistida de manuscritos hebreos medievales: el modelo convierte imagenes de linea en transcripciones que un paleografo revisa, reduciendo el tiempo de transcripcion manual frente a escribir todo desde cero.
- Autoconstruccion de conjuntos de entrenamiento con paginas no anotadas: como la card describe un flujo de autoentrenamiento, se puede reutilizar para etiquetar paginas adicionales del mismo manuscrito y reentrenar iterativamente (proceso al que se refiere el nombre `selftrain`).
- Evaluacion de modelos HTR en humanidades digitales: sus metricas CER 0,0372 y WER 0,1766 sobre las 2 paginas de desarrollo (152 lineas, greedy) sirven como linea base reproducible para comparar con otros lectores (por ejemplo, Kraken o modelos Transformer de reconocimiento de escritura).
- Investigacion reproducibility: al estar asociado a un experimento (exp44, seed 43, fold 1) y a un conjunto de transcripciones publico, puede usarse para replicar el experimento descrito en la card o variar semilla y pliegue.
- Indexacion y busqueda de contenido en bibliotecas digitales: las transcripciones generadas pueden alimentar un indice textual sobre el manuscrito, permitiendo buscar palabras o frases en las paginas digitalizadas.
- Integracion en pipelines de digitalizacion: al estar en `safetensors` y MIT, puede cargarse en un script de procesamiento por lotes que reciba imagenes de linea y devuelva texto, como paso previo a una revision humana.
- Estudio de sesgos y errores en escritura sefardi: el WER de 0,1766 indica que aproximadamente uno de cada seis tokens difiere de la transcripcion de referencia, lo que permite analizar patrones de error (letras similares, abreviaturas) y reforzar la revision humana en pasajes críticos.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los reportados en la model card para las 2 paginas de desarrollo (152 lineas, decodificacion greedy):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,0372 | Development pages (2 paginas, 152 lineas, greedy) |
| WER | 0,1766 | Development pages (2 paginas, 152 lineas, greedy) |

No se publican resultados en otros benchmarks (MMLU, HumanEval, GSM8K, etc.) por tratarse de un modelo de reconocimiento de escritura manuscrita y no de un modelo de lenguaje generico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; con 5.329.926 parametros en punto flotante de 32 bits el peso en memoria ronda los 21 MB, y en 16 bits alrededor de 10,7 MB, pero la huella real depende del grafo CRNN y de la longitud de la imagen de entrada, que no se detallan.
- GPU recomendadas: no se especifican en la card; por tamano, un modelo de 5,3 M de parametros es compatible con GPU consumer (por ejemplo, RTX 3060, RTX 4070 o RTX 4090) y previsiblemente con CPU para lotes pequenos.
- Cabe en GPU consumer: si, por el orden de magnitud de los parametros, aunque no hay una medicion publicada de memoria pico.
- Opciones de despliegue: no se documentan en la card (no se menciona vLLM, llama.cpp, Ollama ni TGI; para CRNN CTC lo habitual seria PyTorch o un export ONNX, pero no esta indicado por el autor).
- Latencia y throughput: no disponibles. No hay datos de tiempo por linea ni de lineas por segundo.

## Comparativa con modelos similares

No se ha proporcionado informacion sobre modelos comparables en la documentacion disponible. A titulo orientativo, en HTR de manuscritos hebreos se utilizan habitualmente herramientas como las de la familia Kraken o modelos basados en Transformer, pero no hay datos en la informacion suministrada que permitan comparar parametros, contexto, rendimiento ni licencia frente a `exp44-crnn-mishneh-ft-selftrain-f1-seed43`.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo esta entrenado sobre un manuscrito concreto (*Mishneh Torah*, Or. 10037, escritura sefardi del siglo XV); su rendimiento fuera de ese corpus no esta medido.
- El WER de 0,1766 (decodificacion greedy) implica una tasa de error significativa a nivel de palabra; el uso en produccion exige revision humana.
- El CER de 0,0372 y el WER de 0,1766 se han medido sobre solo 2 paginas y 152 lineas, por lo que la varianza estadistica es alta y las metricas no deben extrapolarse a todo el manuscrito.
- No se publican imagenes de linea ni conjuntos sinteticos en el repositorio, lo que limita la reproducibilidad completa del experimento declarado en la card.
- No se especifica la arquitectura interna ni la configuracion exacta de entrenamiento (capas, hiperparametros, epocas), de modo que no se puede reconstruir el modelo sin el checkpoint preentrenado.
- El tamano del repo es de 0,0 GB y no se detalla en la informacion si los pesos completos estan efectivamente accesibles; conviene verificar la descarga antes de asumir disponibilidad.
- No hay informacion sobre sesgos, comportamiento con imagenes fuera de dominio ni con otras escrituras.
- Licencia MIT: permite uso comercial y modificacion, siempre que se conserve el aviso de copyright; sin embargo, las transcripciones de origen estan bajo CC BY-SA 4.0 y las imagenes pertenecen a la British Library y a la National Library of Israel, por lo que los derechos sobre los datos fuente deben revisarse por separado.
- No se han documentado advertencias sobre uso etico, privacidad ni seguridad; al generar transcripciones de manuscritos, los errores pueden pasar desapercibidos sin una revision humana sistematica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-selftrain-f1-seed43
- Checkpoint base citado en la card: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k2-f1-seed43
- Transcripciones (HTR Winter School 2025, grupo de hebreo, CC BY-SA 4.0): https://github.com/HTR-School-Vienna/2025-hebrew
- Imagenes del manuscrito: proyecto "Ktiv", The British Library / The National Library of Israel (no se proporciono URL directa en la informacion disponible)
