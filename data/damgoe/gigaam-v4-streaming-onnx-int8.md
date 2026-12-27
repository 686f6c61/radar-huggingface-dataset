# damgoe/gigaam-v4-streaming-onnx-int8

## Resumen

GigaAM v4 streaming ONNX int8 es una conversion no oficial del modelo de reconocimiento automatico del habla GigaAM v4 (arquitectura RNN-T) de ai-sage, exportada a ONNX en modo streaming y con los pesos reducidos a int8. No se ha reentrenado: es una cuantizacion del checkpoint original realizada por el usuario damgoe, sin revision ni aval de los autores de GigaAM. El paquete ocupa 278 MB repartidos en cinco ficheros (frontend, step, decoder, joint y pieces.txt) y esta pensado para inferencia en CPU con ONNX Runtime.

El modelo resuelve transcripcion de voz en streaming con bloques de 640 ms (64 tramas de features), con un contexto dinamico de 16 tramas y decodificacion greedy RNN-T. Entiende unicamente ruso e ingles; otros idiomas producen texto incorrecto. Su relevancia practica esta en que reduce el coste computacional (matriz de productos en int8 con una escala por bloque de 32 pesos) y permite velocidades de 38 a 46 veces tiempo real en Apple silicon, manteniendo practicamente el mismo resultado que la version en precision completa.

Las mediciones publicadas son limitadas: se hicieron sobre voces sinteticas con el motor de dictado de macOS, y el propio autor advierte que la muestra es demasiado pequena para comparar con otros modelos. La licencia es MIT y el modelo base tambien es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transducer) en modo streaming, exportado a ONNX (opset 17) |
| Parametros totales | No disponible en la informacion (peso base de 486.276.070 bytes en safetensors; step.onnx 269.118.513 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Bloques de 640 ms (64 tramas de features), contexto dinamico de 16 tramas; solo se probo contexto de 640 ms |
| Tipos de cuantizacion | int8 en `step.onnx` (una escala por bloque de 32 pesos, operador MatMulNBits); float16 en parte de `frontend.onnx`; float32 en `decoder.onnx` y `joint.onnx`; convoluciones en float32 |
| Idiomas soportados | Ruso e ingles unicamente |
| Licencia | MIT |
| Formato de pesos | ONNX (frontend.onnx, step.onnx, decoder.onnx, joint.onnx) + pieces.txt |

## Arquitectura y entrenamiento

El modelo es un RNN-T exportado desde el checkpoint `ai-sage/GigaAM-v4` (revision `180301a192bb45bc2b2ca122e0d4aab24ffe7a96`, fichero `model.safetensors` de 486.276.070 bytes) mediante el exportador del codigo oficial de salute-developers/GigaAM (commit `323ca6982c2238f9a7dd728e769dce09e1bcb908`). Se exporto en modo streaming con contexto dinamico y se mantuvo solo la cabeza `e2e`, que produce puntuacion y mayusculas. El modelo no se reentreno en ningun momento.

La cuantizacion afecta a `step.onnx`: los productos matriciales se reducen a int8 con una escala por bloque de 32 pesos, usando el operador `MatMulNBits` de ONNX Runtime, mientras que las convoluciones permanecen en float32. En `frontend.onnx` algunos pesos se almacenan en float16 sin cambio de valor y se convierten a float32 al cargar; `decoder.onnx` y `joint.onnx` se mantienen en float32. El frontend procesa audio de 16 kHz mono con 64 bandas mel HTK de 0 a 8.000 Hz, FFT y ventana Hann de 320 muestras, hop de 160 y logaritmo natural de la potencia acotado a [1e-9, 1e9]. La decodificacion es RNN-T greedy con blank igual a 1024 y un maximo de 10 simbolos por trama; `pieces.txt` contiene el texto de cada simbolo. No se especifican en la informacion disponible los datos de entrenamiento originales (tokens, composicion del dataset, RLHF/DPO) del modelo base.

## Capacidades

- Reconocimiento automatico del habla en ruso e ingles con salida de texto.
- Transcripcion en streaming por bloques de 640 ms con estados recurrentes que se encadenan entre bloques (front_* y cache_*).
- Puntuacion y mayusculas mediante la cabeza `e2e` conservada en la exportacion.
- Manejo de contexto dinamico (16 tramas) y `feature_lengths` para relleno del ultimo bloque.
- Procesamiento de voz sintetica y, segun el autor, tambien de ruido, volumen bajo, eco, cambios de velocidad y pausas anadidas (37 de 105 clips alterados en las pruebas).
- No se documenta tool calling, uso de agentes, vision, audio multilingue ni modo de razonamiento extendido.

## Casos de uso

- Dictado en tiempo real en escritorio: gracias a la decodificacion por bloques de 640 ms y a la velocidad de 38-46 veces tiempo real con int8, se puede integrar en una aplicacion de dictado en CPU sin GPU.
- Transcripcion de audio en ruso e ingles en entornos sin acelerador: el paquete ONNX de 278 MB funciona con ONNX Runtime en CPU (verificado con la version 1.24.4), adecuado para portatiles o servidores modestos.
- Subtitulado o transcripcion en streaming de reuniones: el endpoint puede emitir texto cada 640 ms con la cabeza de puntuacion y mayusculas, aunque conviene aplicar un detector de voz antes de aceptar palabras nuevas del ultimo bloque.
- Procesado por lotes de grabaciones sinteticas o TTS: las mediciones publicadas muestran 3 palabras erroneas de 905 en ingles y 1 de 227 en ruso sobre voces sinteticas, lo que permite usarlo en validacion de locuciones.
- Integracion en pipelines de aplicaciones moviles o de escritorio: al ser ONNX y usar int8 con `MatMulNBits`, se puede desplegar con ONNX Runtime sin dependencia de PyTorch.
- Prototipado de interfaces de voz para idiomas ruso e ingles con licencia MIT, sin coste de licencia para uso comercial.
- Evaluacion comparativa de cuantizacion: el repositorio incluye `scripts/` con conversion, reduccion y comparacion, util para reproducir el proceso de cuantizacion sobre el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER sobre corpus publicos) en la informacion disponible. El autor indica ademas que los benchmarks de la model card oficial no se midieron sobre esta version.

Las unicas metricas disponibles son mediciones propias del autor sobre voces sinteticas, mediante el motor de dictado de una aplicacion de macOS en Apple silicon:

| Prueba | Palabras | Palabras erroneas |
|---|---|---|
| Ingles, 105 clips (34 frases distintas, 37 clips alterados) | 905 | 3 |
| Ruso, 30 frases, una sola voz | 227 | 1 |

Criterio de conteo: palabra erronea es sustitucion, omision o insercion; no cuentan mayusculas, puntuacion, muletillas ni variantes ortograficas. En comparacion con la version de precision completa con el mismo script y criterio, el numero de palabras erroneas coincide en ambos idiomas (4 en ingles y 1 en ruso), y en ingles 6 de 105 textos difieren en puntuacion, mayusculas o numeros escritos en digitos. Fidelidad de la exportacion: sobre 30 audios (13 minutos) la version ONNX de precision completa coincide en texto, simbolos y tiempos con el modelo PyTorch oficial, con una diferencia maxima de 0,00003 en la salida del encoder. Velocidad: 38-46 veces tiempo real con int8 y unas 30 veces con precision completa.

## Requisitos de hardware

- Inferencia en CPU: funcionamiento verificado con ONNX Runtime 1.24.4 en CPU; el paquete completo ocupa 278 MB (repositorio de 0,3 GB).
- VRAM estimada: no disponible; orientativamente, un modelo de ~486 MB en safetensors reducido a 278 MB en ONNX int8 no requiere GPU, y en GPU consumiria menos de 1 GB segun el runtime y las copias en memoria.
- GPU recomendadas: no se especifican en la informacion; el autor solo reporta mediciones en Apple silicon (macOS) y verificacion en CPU.
- Encaje en GPU de consumo: no hay datos publicados de requisitos de VRAM; por tamano, cabe en cualquier GPU de consumo actual con holgura, aunque no se ha probado ni documentado.
- Opciones de despliegue: ONNX Runtime con Python y numpy (script `scripts/direct.py` como ejemplo); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 38-46 veces tiempo real con int8 y unas 30 veces con precision completa en Apple silicon; la latencia por bloque de 640 ms no se detalla mas alla de estas cifras.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros modelos en la informacion proporcionada. La unica referencia disponible es el modelo base del que procede:

| Modelo | Peso / formato | Cuantizacion | Lang | Licencia | Estado |
|---|---|---|---|---|---|
| GigaAM v4 ONNX int8 (este) | 278 MB, ONNX opset 17 | int8 (step) + fp16/fp32 | ru, en | MIT | Conversion no oficial, sin aval de ai-sage |
| GigaAM v4 oficial (ai-sage) | safetensors de 486.276.070 bytes | precision completa | ru, en | MIT (segun el tag de este repo, no verificado) | Modelo base oficial |
| Otros ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Conversion no oficial: GigaAM v4 fue creado por ai-sage; esta version no fue revisada ni avalada por sus autores, que no participaron en la conversion.
- Solo ruso e ingles: otros idiomas como ucraniano o frances producen texto incorrecto.
- Las pruebas se hicieron exclusivamente con voces sinteticas; no se contabilizo ninguna grabacion de personas reales ni ningun hablante nativo de ruso ha revisado los textos.
- Muestra pequena: 105 clips en ingles (solo 34 frases distintas, 37 alterados) y 30 frases en ruso con una unica voz; el propio autor advierte que no sirve para clasificar el modelo frente a otros y que las voces reales pueden dar mas errores.
- Alucinacion en silencio: de 9 audios sin habla, 2 produjeron texto (30 s de silencio digital dieron "Да." y respiracion fuerte genero palabras en ingles); el modelo oficial se comporta igual.
- Inserciones al cerrar el stream: 6 ruidos cortados a 44 longitudes dieron texto como "Okay." o "Да." en 96 de 264 casos; conviene un detector de voz antes de aceptar una palabra nueva en el ultimo bloque.
- Numeros: suele escribirlos en digitos y las secuencias largas como telefonos pueden ser erroneas.
- Solo se probo el contexto de 640 ms; los benchmarks oficiales no se midieron en esta version.
- Los datos de licencia se limitan al tag MIT del repositorio; no se detalla en la informacion si el modelo base impone restricciones adicionales para uso comercial.
- Uso del test: `scripts/mots_faux.py` aplica un criterio mas estricto que la tabla anterior, por lo que sus totales son mayores y no comparables directamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/damgoe/gigaam-v4-streaming-onnx-int8
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Codigo oficial de exportacion: https://github.com/salute-developers/GigaAM
- Utilidad de entorno uv mencionada: https://github.com/astral-sh/uv
