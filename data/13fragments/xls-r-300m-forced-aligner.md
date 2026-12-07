# 13fragments/xls-r-300m-forced-aligner

## Resumen

El modelo `13fragments/xls-r-300m-forced-aligner` es un alineador forzado (forced aligner) basado en CTC que asigna a cada palabra de una transcripcion su tiempo de inicio y fin dentro del audio. Lo desarrolla el usuario 13fragments y se distribuye como reemplazo directo del modelo por defecto de la herramienta `ctc-forced-aligner`, que tiene licencia CC BY-NC 4.0 y por tanto no permite uso comercial. Este modelo, en cambio, se publica bajo Apache 2.0.

Tecnicamente es un ajuste fino de `facebook/wav2vec2-xls-r-300m` (315.469.471 parametros) sobre 94,2 horas de Common Voice Scripted Speech 27.0 en diez idiomas, con transcripciones romanizadas mediante `uroman`. Se ofrece en formato safetensors para transformers y en ONNX para ONNX Runtime y transformers.js, lo que permite ejecutarlo tambien en el navegador.

Su relevancia es practica: cubre un hueco de licencia en un pipeline muy usado (subtitulado, transcripcion con timestamps, datasets de habla) sin obligar a cambiar de interfaz. El coste es una precision inferior a la de alternativas como FuseAlign, con un error mediano de frontera de palabra de 27,0 ms frente a 19,0 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (transformer convolucional + atencion), cabeza CTC para alineamiento forzado |
| Parametros totales | 315.469.471 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo opera por ventanas de audio; la model card no especifica limite) |
| Tipos de cuantizacion | ONNX int8 (demo en navegador, no incluida en el release); safetensors en precision original |
| Idiomas soportados | entrenado en 10 idiomas: swahili, cabilio, euskera, tamil, hungaro, vietnamita, turco, mongol, indonesio e ingles; evaluado en 25 idiomas de DoReCo 2.0 |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (`onnx/model.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de XLS-R 300M de Meta, un wav2vec2 preentrenado de forma autosupervisada sobre unas 436.000 horas de audio en 128 idiomas (VoxPopuli, Multilingual LibriSpeech, Common Voice, VoxLingua107 y BABEL). Sobre esa base se realiza un ajuste fino supervisado con cabeza CTC para la tarea de alineamiento forzado: dado un audio y su transcripcion, el modelo produce una matriz de emisiones por frame (grid de 20 ms) que la herramienta `ctc-forced-aligner` convierte en tiempos de inicio y fin por palabra.

Los datos de entrenamiento propios son exclusivamente Common Voice Scripted Speech 27.0 (CC0): 71.011 clips, 94,2 horas, en diez idiomas, excluyendo hablantes de los splits `dev` y `test`. Las transcripciones se romanizan con `uroman`, lo que condiciona el alcance linguistico del modelo (se excluyeron chino y japones por este motivo). Se entrenaron tres semillas; la publicada es la semilla 2, elegida sobre tres idiomas de desarrollo (22,0 ms frente a 23,0 ms y 23,0 ms). No se menciona RLHF ni DPO: es un ajuste supervisado con CTC.

## Capacidades

- Alineamiento forzado palabra a palabra: genera un segmento por palabra con tiempos de inicio y fin sobre una rejilla de 20 ms.
- Integracion directa con `ctc-forced-aligner` como sustituto del modelo por defecto mediante el parametro `--alignment_model` o `model_path`.
- Soporte multilingue en los diez idiomas de entrenamiento, con evaluacion cruzada en 25 idiomas de DoReCo 2.0.
- Ejecucion en CPU y GPU a traves de transformers; inferencia en navegador via ONNX Runtime y transformers.js (copia int8 separada del release).
- Salida en JSON con un segmento por palabra, apta para pipelines de subtitulado y anotacion.
- No es un modelo de reconocimiento de voz general: requiere la transcripcion como entrada, no transcribe audio libre.
- No soporta tool calling, agentes ni razonamiento multi-paso; es un componente especializado de un pipeline.

## Casos de uso

- Subtitulado automatico con timestamps por palabra: se transcribe el audio con un ASR y se pasa el texto resultante junto al audio al alineador para obtener subtitulos sincronizados palabra a palabra, utiles en formatos tipo karaoke o SRT con marcas finas.
- Anotacion de corpus linguisticos: para proyectos de documentacion de lenguas, el modelo permite anadir fronteras de palabra a grabaciones ya transcritas, con la ventaja de una licencia Apache 2.0 compatible con publicacion de derivados.
- Sincronizacion de audiolibros y podcasts con su texto: dado el texto de origen y el audio, se generan marcas temporales que permiten resaltar la frase en curso en un lector o reproductor.
- Evaluacion de sistemas ASR: las marcas de referencia permiten calcular tasas de error a nivel de palabra y comparar sistemas con metricas temporales, no solo textuales.
- Pipelines de datos para entrenamiento de modelos de habla: el alineamiento por palabra sirve para segmentar audio en unidades cortas y construir datasets con etiquetas temporales.
- Edicion y doblaje: localizar con precision donde empieza y acaba cada palabra facilita el corte, la sustitucion o el ajuste de duracion en tareas de postproduccion.
- Despliegue en navegador o en entornos sin GPU: la version ONNX int8 permite ejecutar el alineamiento en el cliente con transformers.js, util para aplicaciones web de transcripcion que no envian audio a un servidor.

## Benchmarks y rendimiento

Error de frontera de palabra sobre 25 idiomas de DoReCo 2.0 no incluidos en entrenamiento; se reporta la mediana entre idiomas de la mediana de cada idioma. Menor es mejor.

| Modelo | Semillas de entrenamiento | Error mediano | Fronteras con error > 100 ms | Palabras perdidas |
|---|---|---|---|---|
| Este modelo (semilla 2) | 1 | 27,0 ms | 17,5 % | 1,7 % |
| Media de las semillas entrenadas | 3 | 27,0 ms | 17,3 % | 1,7 % |
| FuseAlign (Apache 2.0) | modelo publicado | 19,0 ms | 16,7 % | 1,8 % |
| Modelo por defecto de `ctc-forced-aligner` | modelo publicado | no medido | no disponible | no disponible |

El intervalo del 95 % para la diferencia entre la media de semillas y FuseAlign es de 7,0 a 12,0 ms. El modelo por defecto no se evaluo porque su licencia no permite uso comercial.

## Requisitos de hardware

- VRAM estimada para inferencia en precision original: aproximadamente 1,3 GB solo para pesos (315 M de parametros en fp32), mas activaciones y buffers de audio; en la practica cabe en GPUs de 4 GB o menos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, T4, L4); para lotes grandes o audio largo, A10G o A100 no aportan ventaja significativa por el tamano reducido del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de escritorio o portatil, y tambien en CPU para audios de duracion moderada.
- Opciones de despliegue: transformers (con `ctc-forced-aligner`), ONNX Runtime 1.32.0 para `onnx/model.onnx`, transformers.js para navegador con la copia int8.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / rejilla temporal | Error mediano (DoReCo 2.0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 315 M | rejilla de 20 ms | 27,0 ms | Apache 2.0 | Hugging Face, ONNX |
| FuseAlign | no disponible en la informacion | no disponible | 19,0 ms | Apache 2.0 | modelo publicado |
| Modelo por defecto de `ctc-forced-aligner` | no disponible en la informacion | no disponible | no medido | CC BY-NC 4.0 | Hugging Face |
| XLS-R 300M base (Meta) | 315 M | no aplica (preentrenamiento) | no aplica | Apache 2.0 | Hugging Face |

FuseAlign es mas preciso en los 25 idiomas evaluados. La ventaja de este modelo es la compatibilidad con la interfaz de `ctc-forced-aligner` manteniendo una licencia permisiva.

## Limitaciones y advertencias

- Menos preciso que FuseAlign en todos los idiomas de prueba; la diferencia supera los 15 ms en 7 idiomas y es maxima en arapaho (59,0 ms frente a 20,0 ms).
- No se comparo con el modelo por defecto de `ctc-forced-aligner`, por lo que no hay una referencia directa frente a la alternativa mas extendida.
- El criterio de publicacion permitia una diferencia de hasta 10 ms frente a la referencia; el 64 % de los remuestreos bootstrap quedan dentro de ese margen, lo que indica cierta incertidumbre en la estimacion.
- Los tiempos se emiten en una rejilla de 20 ms, lo que limita la resolucion temporal.
- Evaluado sobre unidades de anotacion, no sobre grabaciones completas; el comportamiento en audios largos no esta caracterizado en la model card.
- El texto debe romanizarse bien con `uroman`; el chino y el japones quedaron fuera del entrenamiento por este motivo, y otros sistemas de escritura no latinos pueden degradar el alineamiento.
- Probado con `ctc-forced-aligner` en el commit `7c66b95` y con `transformers` 4.57.3 y 5.24.0; versiones distintas pueden no ser compatibles.
- La licencia Apache 2.0 cubre el modelo, pero los pesos base de XLS-R arrastran condiciones de terceros: los videos de VoxLingua107 conservan su copyright y los terminos de BABEL restringen el uso comercial a no miembros del Linguistic Data Consortium. Conviene revisar `NOTICE` antes de un despliegue comercial.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de desalineacion: palabras perdidas en el 1,7 % de los casos y fronteras erroneas en un porcentaje relevante de palabras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/13fragments/xls-r-300m-forced-aligner
- Demo en Spaces: https://huggingface.co/spaces/13fragments/xls-r-300m-forced-aligner-demo
- Resultados detallados por idioma y semilla: https://huggingface.co/13fragments/xls-r-300m-forced-aligner/blob/main/eval/RESULTS.md
- Repositorio de `ctc-forced-aligner`: https://github.com/MahmoudAshraf97/ctc-forced-aligner
- Modelo base XLS-R 300M: https://huggingface.co/facebook/wav2vec2-xls-r-300m
