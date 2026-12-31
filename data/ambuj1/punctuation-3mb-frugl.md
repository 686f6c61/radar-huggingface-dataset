# ambuj1/punctuation-3mb-frugl

## Resumen

`ambuj1/punctuation-3mb-frugl` es un modelo de restauracion de puntuacion y capitalizacion para texto en ingles publicado por el autor Ambuj A. Bajo la etiqueta `punctuation-3mb-frugl` se distribuye un modelo de etiquetado de tokens (token classification) de 2.856.887 parametros que inserta puntos, comas, signos de interrogacion y mayusculas en texto plano sin puntuar. El problema que resuelve es el tipico de subtitulado, transcripcion de dictado y mensajeria: texto generado por ASR o escrito deprisa llega sin puntuacion ni mayusculas, y este modelo lo reconstruye localmente.

Su relevancia practica es el coste: el paquete completo ocupa 2,98 MB (pesos mas lista de palabras) y funciona en CPU sin GPU, sin red y sin coste de API. Frente a modelos de restauracion de puntuacion de cientos de megabytes, la propuesta del autor es un modelo diminuto entrenado sobre un formato propio y exportable a `safetensors`.

Se presenta como un componente de token classification con ventana de contexto no especificada en la informacion disponible, orientado exclusivamente al ingles y publicado bajo licencia CC BY-SA 4.0. El modelo se complementa con reglas fijas en el codigo de inferencia (`punctuate.py`) que restauran apostrofes antes de la pasada del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de etiquetado de tokens (token classification) definido en el formato propio `frugl`; detalles de capas y atencion no disponibles |
| Parametros totales | 2.856.887 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos en 8 bits (tag `8-bit`); no se detallan otros esquemas |
| Idiomas soportados | ingles (`en`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (peso principal); el autor indica tambien un formato propio `.frugl` y checkpoints `.ck` |

## Arquitectura y entrenamiento

La informacion disponible describe un modelo de etiquetado de tokens implementado con la libreria propia `frugl`, del mismo autor, con 2.856.887 parametros y pesos almacenados en 8 bits. No se documentan numero de capas, dimensiones ocultas, mecanismo de atencion ni longitud maxima de secuencia. El modelo trabaja a nivel de piezas de palabra (word pieces) y predice etiquetas de puntuacion y capitalizacion. Las apostrofes no las resuelve el modelo, sino reglas fijas previas en `punctuate.py`, que aplican casos como `im`, `dont` o `thats`, y solo cambian palabras ambiguas como `ill`, `its` o `lets` cuando el contexto inmediato lo justifica.

El entrenamiento se hizo a partir de textos existentes modificados: se cortaron en piezas de palabra y se retiraron su puntuacion y mayusculas para usarlos como entrada, conservando la version original como respuesta. Las fuentes citadas son los libros de LibriSpeech, English Wikipedia (1 de noviembre de 2023), Taskmaster 1, 2 y 3, Topical-Chat, AMI Meeting Corpus y frases de Tatoeba. No se indica numero de tokens de entrenamiento, ni si hubo RLHF, DPO o algun otro ajuste por preferencias. El autor documenta que el modelo puede reentrenarse desde cero con `train/train.sh` y adaptarse a un estilo propio con `train/own.py`.

## Capacidades

- Restauracion de puntuacion: inserta puntos, comas y signos de interrogacion en texto sin puntuar.
- Capitalizacion (truecasing): recubre mayusculas al inicio de frase y en nombres propios detectados por contexto.
- Restauracion de apostrofes mediante reglas fijas en el script de inferencia, no mediante el modelo.
- Procesamiento por lineas: conserva lineas, listas y nombres de hablante, lo que encaja con guiones y transcripciones.
- Inferencia local en CPU, sin GPU y sin conexion de red.
- Exportacion de pesos a `safetensors` y entrenamiento adicional con datos propios.
- Etiquetado de tokens (`pipeline_tag: token-classification`), lo que permite inspeccionar las decisiones por pieza de palabra.

## Casos de uso

- Subtitulado automatico: tras el reconocimiento de voz, el modelo inserta puntuacion y mayusculas linea a linea sin reordenar el texto, manteniendo los cortes y los nombres de hablante que el modelo respeta por diseno.
- Transcripcion de dictado: un dictado en bruto de un procesador de voz se pasa por `punctuate.py` para obtener un texto legible con comas, puntos y apostrofes restaurados por las reglas previas.
- Notas rapidas de mensajeria: mensajes escritos sin puntuacion se normalizan antes de reenviarlos o publicarlos, con un coste de ejecucion nulo en un portatil.
- Postprocesado de salida de ASR en tiempo real: al requerir 2,98 MB y solo CPU, cabe dentro de un proceso de reconocimiento de voz local sin competir por VRAM.
- Limpieza de corpus y metadatos: normalizar transcripciones, foros o chats almacenados sin puntuacion antes de indexarlos o analizarlos.
- Aplicacion de escritorio o movil con privacidad estricta: el modelo corre en el dispositivo, de modo que el texto no sale del equipo, como ejemplifica la demo web del autor.
- Adaptacion a un estilo editorial concreto: usando `train/own.py` con un texto propio bien puntuado se puede ajustar el modelo a las convenciones de una redaccion o de un proyecto.

## Benchmarks y rendimiento

El autor publica la media de F1 para puntos, comas y signos de interrogacion del modelo, medida sin las reglas de apostrofes, sobre conjuntos no vistos durante el entrenamiento:

| Conjunto de prueba | Textos | F1 (media puntos/comas/interrogacion) |
|---|---|---|
| Conversacion cotidiana | 632 | 75,7 |
| Mensajes cortos | 100 | 63,7 |
| Libros | 910 | 71,5 |
| Noticias y viajes | 969 | 70,4 |

De los 632 textos de conversacion cotidiana, 182 son charlas de Taskmaster, coleccion presente en el entrenamiento, segun advierte el propio autor. El autor compara el tamano con `oliverguhr/fullstop-punctuation-multilang-large` (2,24 GB, aproximadamente 750 veces mayor), pero no se ofrecen resultados de ese modelo en la misma tabla. No hay datos publicados de MMLU, HumanEval, GSM8K ni de benchmarks generales, que no aplican a una tarea de etiquetado de tokens.

## Requisitos de hardware

- VRAM: no requiere GPU. Los pesos ocupan 2,856.887 parametros en 8 bits y el paquete completo con lista de palabras son 2,98 MB, por lo que la inferencia cabe en memoria de sistema de cualquier equipo.
- GPU recomendadas: no aplica; el autor indica explicitamente que no hace falta tarjeta grafica.
- GPU de consumo: no es necesario, pero puede ejecutarse en cualquier RTX o iGPU sin problema de memoria.
- Despliegue: script `punctuate.py` con `frugl`, `numpy`, `safetensors` y `huggingface_hub`; el formato `safetensors` es compatible con el ecosistema Hugging Face, aunque no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor solo califica el proceso como rapido y offline.
- Repositorio: tamano de repo indicado como 0,0 GB en metadatos del Hub, coherente con un paquete de pocos megabytes.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Idiomas | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|---|
| `ambuj1/punctuation-3mb-frugl` | 2.856.887 (2,98 MB con lista de palabras) | Ingles | no disponible | CC BY-SA 4.0 | safetensors, `.frugl` | F1 75,7 en conversacion cotidiana; CPU, offline |
| `oliverguhr/fullstop-punctuation-multilang-large` | 2,24 GB | Multilingue (segun su model card) | no disponible | no disponible | no disponible | Citado por el autor como referencia de tamano; sin resultados comparables en la informacion disponible |
| Alternativas de restauracion de puntuacion en token-classification | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- Solo admite ingles; no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- El rendimiento cae en mensajes cortos (F1 63,7 frente a 75,7 en conversacion cotidiana), que es precisamente uno de los usos objetivo.
- Parte de la evaluacion de conversacion cotidiana contiene charlas de Taskmaster, coleccion usada en entrenamiento, lo que puede inflar el resultado de esa fila.
- No se documenta la longitud de contexto ni el comportamiento con entradas muy largas; el procesado es por lineas.
- Las apostrofes dependen de reglas escritas a mano, no del modelo, por lo que su cobertura esta limitada a los patrones implementados en `punctuate.py`.
- Riesgo de alucinacion bajo en sentido generativo, pero el modelo puede insertar puntuacion incorrecta en fragmentos ambiguos o sin contexto suficiente.
- No hay informacion sobre sesgos; el entrenamiento mezcla Wikipedia, libros, charlas de Google, conversaciones de Amazon y Tatoeba, con dominios y estilos desiguales.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a mantener atribucion y a compartir las obras derivadas bajo la misma licencia; si se distribuye un modelo ajustado hay que conservar creditos y licencia.
- El autor advierte de que el modelo se aprendio de textos con licencias propias (LibriSpeech CC BY 4.0, Tatoeba CC BY 2.0 FR, Taskmaster CC BY 4.0, Topical-Chat CDLA-Sharing 1.0, entre otras), lo que conviene revisar antes de un uso comercial.
- Modelo con 0 descargas y 0 likes en el Hub en el momento de la consulta, publicado el mismo dia; no hay historial de mantenimiento ni validacion por terceros.
- Depende de la libreria `frugl` del propio autor; el formato de pesos y los scripts de entrenamiento no estan integrados en los runners estandar.

## Enlaces

- Hugging Face: https://huggingface.co/ambuj1/punctuation-3mb-frugl
- Demo en navegador: https://ambujone.github.io/frugl/punctuation/
- Repositorio de la libreria frugl: https://github.com/ambujone/frugl
- Guia para entrenar un modelo propio: https://ambujone.github.io/frugl/own-your-ai.html
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Dataset English Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- LibriSpeech: https://www.openslr.org/12/
- LibriSpeech-PC (pruebas): https://www.openslr.org/145/
- Taskmaster: https://github.com/google-research-datasets/Taskmaster
- Topical-Chat: https://github.com/alexa/Topical-Chat
- AMI Meeting Corpus: https://groups.inf.ed.ac.uk/ami/corpus/
- Tatoeba: https://tatoeba.org
- BlendedSkillTalk: https://parl.ai/projects/bst/
- chitchat dataset: https://github.com/BYU-PCCL/chitchat-dataset
- Wikinews: https://en.wikinews.org
- Wikivoyage: https://en.wikivoyage.org
- CDLA-Sharing 1.0: https://cdla.dev/sharing-1-0/
- Modelo de referencia citado por el autor: https://huggingface.co/oliverguhr/fullstop-punctuation-multilang-large
