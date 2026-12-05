# cava-reader/cavaalign-v1

## Resumen

CavaAlign v1 es un modelo de alineamiento forzado (forced alignment) desarrollado por el usuario cava-reader. Su funcion es recibir un audio y el texto que se pronuncia en el, y devolver la marca temporal de inicio y fin de cada palabra. No transcribe: alinea. Esto lo hace especialmente util en aplicaciones de lectura sincronizada (read-along), audiolibros con resaltado de texto y sincronizacion de subtitulos, donde se parte del texto conocido.

El modelo destaca por su tamano reducido (16 MB en pesos int8) y su despliegue en CPU mediante ONNX Runtime, lo que permite ejecucion on-device en dispositivos moviles, incluido Android a traves de un wrapper en Kotlin. Cubre 35 idiomas con un unico modelo y procesa audio de cualquier duracion mediante ventanas solapadas, manteniendo un uso de memoria acotado.

La relevancia actual radica en que ofrece precision cercana al estado del arte (88,0% de inicios de palabra dentro de 50 ms en LibriSpeech) con un coste computacional y de almacenamiento muy inferior al de alternativas como wav2vec2, HuBERT o Whisper, que ocupan entre 378 MB y 1,26 GB para resultados similares o peores en esta tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC (modelo acustico exportado a ONNX); detalles de la red no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; audio de cualquier duracion mediante ventanas solapadas |
| Tipos de cuantizacion | pesos int8 (incluidos en el repo) |
| Idiomas soportados | 35: af, be, bs, bg, ca, hr, cs, da, nl, en, et, fi, fr, gl, de, ha, hu, id, it, ky, lv, lt, pl, pt, ro, ru, sr, sk, sl, es, sv, tr, uk, vi, cy |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`cavaalign.onnx`) |

## Arquitectura y entrenamiento

El modelo se distribuye como un grafo ONNX estandar que opera sobre audio mono a 16 kHz y produce emisiones CTC (log-probabilidades por fotograma). El alineamiento se realiza en dos etapas: primero el modelo genera las emisiones acusticas y despues un alineador (implementado en Python y replicado en Kotlin) proyecta el texto sobre esas emisiones para obtener los tiempos de cada palabra. Los fotogramas tienen una resolucion de 20 ms.

Una innovacion destacable es la romanizacion por palabra del texto de entrada: caracteres cirilicos, diacriticos y acentos se convierten a a-z, lo que permite que un unico modelo cubra los 35 idiomas sin cabezas separadas. El alineador tambien gestiona texto que no se pronuncia (front matter, titulos de capitulo, notas al pie no leidas) y anuncios hablados que no aparecen en el texto, sin necesidad de transcribir. No se dispone de informacion sobre el volumen de datos de entrenamiento, su composicion ni si se aplicaron tecnicas de RLHF o DPO (no aplicables de forma tipica en un modelo CTC).

## Capacidades

- Alineamiento forzado palabra a palabra entre audio y texto, con marcas de inicio y fin por palabra.
- Cobertura multilingue de 35 idiomas con un unico conjunto de pesos.
- Manejo de texto no pronunciado (front matter, titulos, notas al pie) y de locuciones no presentes en el texto.
- Lectura de digitos en idiomas distintos del ingles mediante `num2words`.
- Procesamiento de audio de duracion arbitraria con memoria acotada mediante ventanas solapadas.
- Ejecucion on-device en CPU con ONNX Runtime, incluido Android (Kotlin, ONNX Runtime 1.17 o superior).
- Indicador `measured` por palabra para senalar palabras no cubiertas por el audio (heredan el tiempo de la palabra anterior).
- No realiza transcripcion automatica ni generacion de texto; no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Audiolibros con resaltado sincronizado: dado el audio narrado y el texto del libro, el modelo devuelve el tiempo exacto de cada palabra para resaltarla en pantalla mientras suena, gracias a su tolerancia a texto no leido (front matter, notas).
- Aplicaciones de lectura asistida (read-along) en movil: con 16 MB de pesos y ejecucion en CPU via ONNX Runtime, puede integrarse en apps Android sin depender de servidores ni conexion.
- Generacion de subtitulos karaoke a partir de un guion: si se dispone del texto exacto, el alineador produce tiempos por palabra con un 88% de inicios dentro de 50 ms, suficiente para sincronizacion de subtitulos palabra a palabra.
- Sincronizacion de transcripciones en plataformas de video o podcast: partiendo de una transcripcion revisada, se obtienen marcas temporales fiables para navegacion por texto.
- Herramientas de aprendizaje de idiomas: alinear la locucion de un nativo con su transcripcion permite resaltar palabras y practicar pronunciacion con referencia temporal precisa.
- Procesamiento por lotes de corpus de voz en servidores modestos: cinco minutos de audio se alinean en 12 s en una CPU de cuatro nucleos con 0,4 GB de pico de memoria, lo que abarata el etiquetado temporal de grandes colecciones.
- Investigacion en fonetica y corpus linguisticos: la salida por palabra facilita el analisis de duraciones y pausas sin requerir GPU.

## Benchmarks y rendimiento

Evaluacion en ingles sobre 70 hablantes de LibriSpeech test-clean/test-other (unos 60 s cada uno, 12.195 palabras), con alineamiento MFA como referencia. Las palabras sin tiempo cuentan como fallo; se elimina el retardo constante de los sistemas que lo tienen.

| Modelo | Tamano | Inicios dentro de 50 ms | Desviados > 250 ms o sin tiempo |
|---|---:|---:|---:|
| **CavaAlign v1** | 16 MB | **88,0%** | **0,3%** |
| wav2vec2-base (WhisperX) | 378 MB | 84,4% | 0,4% |
| wav2vec2-large | 1,26 GB | 83,9% | 0,3% |
| HuBERT-large | 1,26 GB | 83,9% | 0,3% |
| data2vec-audio-base | 373 MB | 83,8% | 0,4% |
| PocketSphinx | 10 MB | 83,8% | 8,6% |
| Vosk en lgraph | 214 MB | 81,4% | 9,7% |
| Vosk small-en | 71 MB | 80,4% | 12,7% |
| MMS-300m aligner | 1,26 GB | 77,0% | 7,2% |
| NeMo Conformer-CTC S | 46 MB | 67,3% | 5,7% |
| NeMo Conformer-CTC M | 68 MB | 60,5% | 4,8% |
| Zipformer-CTC | 70 MB | 55,2% | 3,9% |
| Whisper small.en | 967 MB | 48,3% | 10,8% |
| Whisper tiny.en | 151 MB | 45,5% | 13,2% |
| NeMo Citrinet-512 | 38 MB | 44,0% | 7,0% |
| Whisper base.en | 290 MB | 42,4% | 19,9% |

Dos alineamientos MFA independientes del mismo audio coinciden en el 89,5% de las palabras dentro de 50 ms, por lo que el benchmark no discrimina por encima de ese umbral. En las palabras donde ambas referencias coinciden, CavaAlign v1 acierta dentro de 50 ms en el 95,1%.

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia en CPU con ONNX Runtime.
- Memoria: 0,4 GB de pico en el ejemplo de referencia (5 minutos de audio).
- CPU: cinco minutos de audio se alinean en 12 s en un portatil de cuatro nucleos; con `numba` instalado, aproximadamente 4x mas rapido en grabaciones largas.
- GPU: no necesaria; no se documenta soporte GPU especifico.
- Dispositivos consumer: cabe en cualquier movil Android moderno (16 MB de pesos); tambien en Raspberry Pi y equipos de gama baja.
- Despliegue: ONNX Runtime (Python y Android); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia: resolucion temporal de fotogramas de 20 ms; throughput de referencia de 12 s por 5 minutos de audio en CPU de 4 nucleos.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Precision (50 ms) | Licencia | Despliegue |
|---|---:|---|---:|---|---|
| CavaAlign v1 | 16 MB | 35 | 88,0% | AGPL-3.0 | ONNX Runtime CPU / Android |
| wav2vec2-base (WhisperX) | 378 MB | principalmente ingles | 84,4% | MIT/Apache (segun variante) | PyTorch, GPU recomendada |
| MMS-300m aligner | 1,26 GB | multilingue amplio | 77,0% | CC-BY-NC (segun variante) | PyTorch |
| Whisper small.en | 967 MB | ingles (variante .en) | 48,3% | MIT | PyTorch, whisper.cpp, etc. |

CavaAlign v1 ofrece la mejor precision de la comparativa con el menor tamano, a costa de una licencia AGPL-3.0 mas restrictiva para uso comercial propietario.

## Limitaciones y advertencias

- Solo alinea; no transcribe. Requiere disponer del texto exacto que se pronuncia.
- El benchmark publicado se limita al ingles (LibriSpeech); no hay datos de precision por idioma para los otros 34.
- El alineador en Python/Kotlin acumula memoria proporcional a la duracion del audio; para libros largos conviene alinear por capitulos o secciones.
- Las palabras no cubiertas por el audio reciben el tiempo de la palabra anterior (`measured = false`), lo que puede generar marcas incorrectas si el texto y el audio no se corresponden.
- Licencia AGPL-3.0: su uso en servicios en red puede obligar a liberar el codigo fuente del servicio; revisar implicaciones antes de uso comercial propietario.
- Riesgo de desalineamiento si el texto contiene errores, omisiones o diferencias sustanciales respecto a lo narrado.
- Sin datos publicados sobre sesgos por idioma, acento o dominio; la romanizacion puede perder informacion fonetica relevante en algunas lenguas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte de la comunidad no verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cava-reader/cavaalign-v1
- Imagen comparativa de benchmarks: https://huggingface.co/cava-reader/cavaalign-v1/resolve/main/assets/compare.png
- Version oscura de la comparativa: https://huggingface.co/cava-reader/cavaalign-v1/resolve/main/assets/compare_dark.png
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
