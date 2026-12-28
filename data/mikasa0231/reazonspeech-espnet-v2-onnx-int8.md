# mikasa0231/reazonspeech-espnet-v2-onnx-int8

## Resumen

`reazonspeech-espnet-v2-onnx-int8` es una conversión no oficial a ONNX Runtime con cuantización int8 del modelo japonés de reconocimiento automático del habla `reazon-research/reazonspeech-espnet-v2` (revisión `55332b8a`), un Conformer entrenado con CTC y decoder de atención. La publicación corre a cargo de un usuario particular (`mikasa0231`) y no constituye un artefacto oficial de Reazon Holdings; no se realizó reentrenamiento alguno durante el proceso.

El propósito del modelo es ofrecer inferencia de ASR japonés en CPU sin dependencias de PyTorch ni de ESPnet, con un único repositorio de unos 0,1 GB que contiene encoder y decoder en int8, el fichero de tokens y un script `transcribe.py`. La decodificación combina beam search CTC (10 candidatos) con un rescoring posterior del decoder de atención mediante una puntuación combinada `0.5 * scores + 0.5 * ctc_score`, una estrategia más rápida que la decodificación token a token del modelo original.

Su relevancia es práctica: reduce la barrera de despliegue del ASR japonés en entornos sin GPU, a costa de una fidelidad imperfecta al modelo original (el 99,2 % de los frames conserva el token de mayor probabilidad tras la cuantización). Las limitaciones son estrictas: audio de 16 kHz mono de hasta 40 segundos, idioma exclusivamente japonés y ausencia de joiner, por lo que no es cargable como transducer de sherpa-onnx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con CTC y decoder de atencion (según model card, sin joiner) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; entrada de hasta 40 s a 16 kHz mono) |
| Tipos de cuantizacion | int8 de onnxruntime (quantizacion dinamica, segun los ficheros `encoder.int8.onnx` y `decoder.int8.onnx`; detalle exacto no disponible) |
| Idiomas soportados | japones (`ja`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (int8) |

Otros datos de interes: salida CTC de 5221 tokens (`log_probs` con dimension `[T, 5221]`, id 0 como token en blanco), 48 ms por frame, `memory` de dimension `[1, T, 512]`, tamano del repositorio 0,1 GB.

## Arquitectura y entrenamiento

El modelo es un ASR tipo Conformer: la entrada de audio se convierte a mel logaritmico y se procesa con capas de Conformer que producen, cada 48 ms, una distribucion de probabilidad sobre 5221 tokens mediante CTC. El decoder es un decoder de atencion que puntua secuencias completas. La model card original menciona "Conformer-Transducer", pero los pesos publicados no incluyen joiner, por lo que el modelo se usa aquí como Conformer CTC más decoder de rescoring.

En la conversion se introdujeron dos modificaciones que no alteran el resultado más alla del redondeo en precision real: la STFT (conversion a mel) se integro dentro del encoder como multiplicacion matricial, y la segunda convolucion 5x5 se reescribio como cinco multiplicaciones matriciales para favorecer la cuantizacion int8. La decodificacion propia del modelo original encadena CTC con el decoder token a token (beam 20); esta version genera 10 candidatos CTC por prefix beam search y los puntua todos a la vez con el decoder. No hay datos publicados sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO; el modelo base se corresponde con el descrito como entrenado sobre datos en japones por reazon-research.

## Capacidades

- Reconocimiento de voz en japones a partir de audio WAV de 16 kHz, mono, con un maximo de 40 segundos por pasada.
- Salida CTC (`log_probs`, `[T, 5221]`) con resolucion de 48 ms por frame; permite alineamiento forzado para obtener marcas temporales por caracter, restando los 0,3 s de silencio anadidos.
- Prefix beam search CTC con 10 candidatos y rescoring del decoder de atencion.
- Insercion de puntuacion: produce puntos (句点), pero no comas (読点).
- Booleanos de personalizacion limitados: la model card indica que se puede favorecer vocabulario propio (por ejemplo nombres propios) anadiendo unos 3 puntos por caracter a las secuencias que coincidan dentro del beam search, aunque `transcribe.py` no lo implementa.
- No soporta tool calling, ni capacidad multimodal, ni generacion de texto, ni razonamiento, ni otros idiomas distintos del japones.
- No es un modelo de streaming: la model card aclara que se puede pasar audio parcial al encoder, pero cada vez hay que recalcular desde el inicio de la frase.
- No es cargable como transducer en sherpa-onnx porque los pesos liberados no incluyen joiner.

## Casos de uso

- Transcripcion de reuniones cortas en japones en entornos sin GPU: con el limite de 40 s por pasada, se usa troceando las grabaciones en pausas y procesando los segmentos en CPU, valido para portatiles de desarrollo y pruebas.
- Subtitulado y transcripcion de audio de corta duracion en aplicaciones locales: el script `transcribe.py` procesa un WAV y devuelve texto sin PyTorch ni ESPnet, simplificando la instalacion en escritorios.
- Investigacion reproducible con ONNX Runtime: el repositorio permite reproducir el funcionamiento del Conformer japonés en entornos donde no se puede instalar ESPnet, por ejemplo CI de proyectos que solo aceptan wheels de onnxruntime.
- Prototipado de alineamiento temporal: la salida CTC de 48 ms por frame permite experimentar con alineamientos forzados para extraer tiempos por caracter en frases cortas.
- Integracion en pipelines de datos de ASR en CPU: al correr en CPU y pesar 0,1 GB, puede desplegarse en servidores sin acelerador para procesar lotes pequenos con un coste de computo contenido (aproximadamente 1/35 de la duracion del audio en un Intel Core i7-13700H con 4 hilos).
- Base para personalizar vocabulario en dominios concretos: tecnicamente se puede anadir un bonus en el beam search para nombres propios o terminos tecnicos, aunque habria que implementarlo uno mismo.
- Evaluacion comparativa de cuantizacion: permite cuantificar la degradacion de un ASR Conformer japonés al pasar a int8 frente a la version en PyTorch (99,2 % de frames con el mismo token top-1).

## Benchmarks y rendimiento

Resultados de error de caracter (CER, ignorando puntuacion) publicados en la model card:

| Conjunto | Este repositorio (int8), rescoring | Greedy CTC solo |
|---|---|---|
| FLEURS ja_jp dev, 135 enunciados | 4,9 % | 5,3 % |
| JSUT basic5000, 300 enunciados | 6,1 % | 6,2 % |

Comparacion de fidelidad frente a ESPnet 202304 en 135 enunciados de FLEURS (38.510 frames):

| Metrica | Antes de cuantizar | int8 (este repositorio) |
|---|---|---|
| Numero de frames similares | mismo en los 135 | mismo en los 135 |
| Token top-1 de cada frame identico | 100 % de frames | 99,2 % de frames |
| Diferencia maxima en salida del encoder (valores hasta 1,9) | 0,00004 | no comparado |
| Diferencia maxima en probabilidad CTC | 0,0002 | 1,00 en el peor frame (mediana de peores frames: 0,90) |
| Diferencia maxima en score del decoder de una frase (log) | 0,00002 | 0,47 |

En 24 enunciados de FLEURS, el procedimiento original obtuvo 5,2 % y el de este repositorio 5,4 %. La model card advierte que las muestras son pequenas y que diferencias de unas decimas de punto no son significativas.

Rendimiento: `transcribe.py` tarda alrededor de 1/35 de la duracion del audio en un Intel Core i7-13700H con 4 hilos (solo CPU). No se publican medidas de throughput en GPU.

## Requisitos de hardware

- Inferencia exclusivamente en CPU segun la model card: no se usa GPU.
- Almacenamiento: 0,1 GB de repositorio; la RAM necesaria para inferencia no esta documentada.
- CPU de referencia: Intel Core i7-13700H, 4 hilos, con latencia aproximada de 1/35 de la duracion del audio.
- Opciones de despliegue: `onnxruntime` con Python, `numpy` y `soundfile`; el fichero `transcribe.py` incluido. No es compatible con vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje). No se puede cargar en sherpa-onnx como transducer por la ausencia de joiner.
- Preprocesado requerido: audio WAV a 16 kHz mono, rango -1..1, con 0,3 s de silencio antes y despues; si no se anade silencio el error aumenta (con 0,1 s el CER en JSUT empeora 1 punto; 0,3 s no presenta diferencias relevantes frente a 1 s y 0,5 s).
- GPU recomendada: no disponible; no se documenta soporte GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion de entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mikasa0231/reazonspeech-espnet-v2-onnx-int8` (este) | no disponible | hasta 40 s por pasada, CPU | CER FLEURS 4,9 %; JSUT 6,1 % (muestras pequenas) | Apache-2.0 | Hugging Face, 0 descargas, 0 likes en el momento de la ficha |
| `reazon-research/reazonspeech-espnet-v2` (modelo base) | no disponible | no disponible | CER FLEURS 5,2 % en 24 enunciados (algoritmo original) | Apache-2.0 | Hugging Face (repositorio oficial) |
| sherpa-onnx como runtime transducer | no aplica | no aplica | no compatible | Apache-2.0 (herramienta) | este modelo no es cargable como transducer |

No se dispone de datos comparativos con otros modelos ASR japoneses (Whisper, etc.) dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no es una publicacion de Reazon Holdings; el mantenimiento y la reproducibilidad dependen de un autor individual.
- Audio restringido a 16 kHz mono y 40 s como maximo; grabaciones mas largas deben trocearse en pausas.
- Necesita 0,3 s de silencio al inicio y al final; sin ese relleno empeora el CER.
- La cuantizacion int8 degrada la salida: el token top-1 cambia en el 0,8 % de los frames y hay frames donde la probabilidad CTC llega a moverse hasta 1,00; el score del decoder puede diferir hasta 0,47 en log.
- Solo japones; no hay soporte de ingles ni de otros idiomas.
- No incluye joiner; no cumple el contrato de transducer de sherpa-onnx aunque la model card original hable de Conformer-Transducer.
- No adecuado para streaming real: aunque se puede pasar audio parcial, cada transcripcion recalcula desde el principio de la frase.
- Puntuacion parcial: solo puntos, sin comas.
- Las cifras de CER proceden de 135 y 300 enunciados respectivamente, muestras pequenas segun la propia model card.
- Riesgo de errores en nombres propios y vocabulario especifico; el mecanismo de bonus por caracter existe pero no esta implementado en `transcribe.py`.
- No se han documentado sesgos, y el script no se ha convertido desde un entrenamiento independiente: la model card advierte que no sirve para pesos entrenados por separado con ESPnet.
- Uso comercial permitido por Apache-2.0, con las obligaciones de este (conservar `LICENSE` y `NOTICE` segun la model card).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mikasa0231/reazonspeech-espnet-v2-onnx-int8
- Modelo base: https://huggingface.co/reazon-research/reazonspeech-espnet-v2
- Referencia de revision citada en la model card: `55332b8a`
