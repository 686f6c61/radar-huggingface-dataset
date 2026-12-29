# csukuangfj/sherpa-onnx-nemo-haas-ja-v1.5-int2

## Resumen

`csukuangfj/sherpa-onnx-nemo-haas-ja-v1.5-int2` es un paquete ONNX preparado por el mantenedor de sherpa-onnx (csukuangfj) para reconocimiento automatico del habla (ASR) offline en japones. Deriva del checkpoint original `third-intelligence/Haas-ja-v1.5`, un modelo NeMo de tipo transducer con decodificacion TDT (Token-and-Duration Transducer), y lo exporta a grafos ONNX listos para su uso con la libreria sherpa-onnx sin necesidad de dependencias de NeMo ni de GPU.

Lo distintivo de este paquete es el encoder cuantizado en ternario de 2 bits: 264 matrices del encoder (cuatro feed-forward, cinco de atencion y dos convoluciones pointwise por cada una de las 24 capas del encoder) se almacenan con codigos -1, 0 y 1 agrupados en bloques de 32 pesos, mientras que decoder y joiner se mantienen en INT8. El resultado es un paquete de 0,3 GB de repositorio orientado a despliegue ligero en dispositivos con recursos limitados, con licencia Apache 2.0 y soporte exclusivo de japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo transducer con decodificacion TDT (encoder-decoder-joiner); 24 capas en el encoder |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (ASR offline; depende de la grabacion de entrada) |
| Tipos de cuantizacion | Ternario INT2 en 264 matrices del encoder (grupos de 32, codigos -1/0/1); INT8 en decoder, joiner y proyeccion de salida del subsampling del encoder |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con datos externos (`encoder.int2.onnx` + `encoder.int2.weights`; `decoder.int8.onnx`; `joiner.int8.onnx`; `tokens.txt`; `bpe.vocab`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema transducer de NeMo: un encoder que procesa la senal acustica, un predictor/decoder que modela el historial de tokens y un joiner que combina ambos. La decodificacion es TDT, lo que permite emitir tokens junto con duraciones, reduciendo pasos de decodificacion en inferencia. El encoder tiene 24 capas y una fase de subsampling con proyeccion de salida (`encoder.pre_encode.out.weight`), cuantizada en INT8 en este paquete.

En la exportacion se aplico cuantizacion ternaria de 2 bits a 264 matrices del encoder (cuatro feed-forward, cinco de atencion y dos convoluciones pointwise por capa en las 24 capas); las convoluciones pointwise elegibles se convierten en transposiciones y operaciones `MatMulNBits` con `bits=2`. Las escalas se redondean a FP16 y se almacenan como FP32 para los operadores ONNX. El decoder y el joiner usan INT8 completo, igual que en el paquete INT8. La aritmetica y el empaquetado ternario se adaptan del script `packing.py` de `StudioYebisu-ship-it/Haas-ja-v1.5-Ternary-4bit` (Apache 2.0), aunque el formato ONNX empaqueta cuatro codigos ternarios por byte, frente al empaquetado en base 3 (cinco codigos por byte) de la referencia. No se dispone de informacion sobre volumen de tokens, composicion del dataset ni procesos de RLHF en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla offline en japones (pipeline `automatic-speech-recognition`).
- Dos modos de transcripcion por stream: `verbatim` (por defecto) e `intended`, seleccionables mediante un `mode ID` en el grafo del decoder (0 y 1 respectivamente).
- Ejecucion con sherpa-onnx en C++, Python, C y otros bindings que expongan opciones de stream offline.
- Inferencia en CPU mediante ONNX Runtime, sin dependencia de NeMo en tiempo de ejecucion.
- Paquete INT8 completo como alternativa (encoder, decoder y joiner en INT8) y paquete FP32 como referencia.
- Incluye archivos WAV de prueba en japones (`test_wavs/`).
- No se exportan en este paquete la inscripcion de hablante (speaker enrollment) ni el streaming con buffer.

## Casos de uso

- Subtitulado offline de video en japones: se procesan pistas de audio completas con sherpa-onnx, seleccionando `verbatim` para transcripcion fiel o `intended` para transcripcion corregida de contenido.
- Transcripcion de reuniones en dispositivos sin GPU: el encoder ternario de 2 bits reduce el tamano del paquete a un repositorio de 0,3 GB, lo que permite ejecutarlo en portatiles y equipos de sobremesa solo con CPU.
- Procesado por lotes de archivos de audio japoneses en servidores: la API offline de sherpa-onnx permite iterar sobre un directorio de WAV, con una opcion de modo por stream para adaptar la salida al caso de uso.
- Integracion embebida en aplicaciones C++: la herramienta de linea de comandos `sherpa-onnx-offline` y la opcion `--mode=intended` permiten invocar la transcripcion desde scripts o desde un binario nativo en el borde.
- Transcripcion de entrevistas o llamadas de atencion al cliente en japones para analisis posterior: el paquete produce texto sin sistema de reconocimiento en la nube, lo que facilita cumplir requisitos de privacidad de datos.
- Prototipado rapido con Python y ONNX Runtime: el script `scripts/nemo/haas-ja-v1.5/test_onnx.py` permite validar la salida con los WAV incluidos y comparar modos y cuantizaciones antes de desplegar.
- Evaluacion comparativa de cuantizacion: al existir los paquetes FP32, INT8 y INT2 del encoder en el mismo exportador, se puede medir el impacto de la cuantizacion ternaria en precision y tiempo de ejecucion sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que CI imprime los tamanos reales de los archivos del encoder ternario y del decoder y joiner INT8, pero no se proporcionan numeros concretos de WER ni de latencia en la informacion facilitada.

## Requisitos de hardware

- Repositorio de 0,3 GB; el encoder ternario de 2 bits es la parte mas ligera, mientras que decoder y joiner se mantienen en INT8.
- Inferencia pensada para CPU con ONNX Runtime vía sherpa-onnx; no requiere GPU, aunque no se detallan requisitos de VRAM al no haber inferencia en GPU descrita en la informacion proporcionada.
- Cabe en cualquier equipo de consumo; se desconoce el hardware minimo especifico y las latencias concretas.
- Opciones de despliegue: sherpa-onnx (binario `sherpa-onnx-offline` para C++, bindings de Python, C y otros lenguajes con opciones de stream offline) y ejecucion directa de los grafos ONNX mediante Python ONNX Runtime (`test_onnx.py`).
- No se ofrecen datos de throughput ni de latencia por segundo de audio en la informacion disponible.
- Existen variantes FP32 e INT8 del mismo exportador para entornos donde la precision sea mas critica que el tamano del paquete.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-nemo-haas-ja-v1.5-int2 (este) | Transducer TDT, ONNX | Encoder ternario INT2, decoder y joiner INT8 | Japones | Apache 2.0 | Paquete de 0,3 GB, offline con sherpa-onnx |
| csukuangfj/sherpa-onnx-nemo-haas-ja-v1.5 (FP32) | Transducer TDT, ONNX | FP32 | Japones | Apache 2.0 | Misma base, sin cuantizacion de pesos |
| csukuangfj/sherpa-onnx-nemo-haas-ja-v1.5-int8 | Transducer TDT, ONNX | INT8 en encoder, decoder y joiner | Japones | Apache 2.0 | Compromiso intermedio de precision y tamano |
| StudioYebisu-ship-it/Haas-ja-v1.5-Ternary-4bit | Transducer TDT | Ternario en base 3 (5 codigos por byte) | Japones | Apache 2.0 | Referencia de cuantizacion; empaquetado distinto y tamanos no comparables |
| third-intelligence/Haas-ja-v1.5 | Transducer TDT (formato original NeMo) | FP32/BF16 en checkpoint | Japones | no disponible | Modelo base del que derivan los paquetes ONNX |

## Limitaciones y advertencias

- Solo soporta japones; no esta preparado para otros idiomas.
- La cuantizacion ternaria del encoder es una eleccion de almacenamiento de pesos: el autor advierte explicitamente de que no implica que toda la computacion sea entera, ya que las activaciones y parte de los calculos siguen en punto flotante.
- El paquete INT2 no es directamente comparable con el modelo ternario de referencia de Studio Yebisu: el empaquetado ONNX (cuatro codigos por byte) y el almacenamiento de escalas difieren, por lo que los tamanos de archivo y la precision reportada no coinciden.
- Requiere mantener `encoder.int2.weights` junto a `encoder.int2.onnx`; si falta el archivo de datos externos la carga falla.
- El modo se selecciona por stream antes de decodificar; en el grafo con entrada `mode`, cualquier valor distinto de 0 o 1 genera un aviso y cae a `verbatim`. Los grafos NeMo antiguos sin entrada `mode` ignoran la opcion.
- No se exportan inscripcion de hablante ni streaming con buffer, por lo que no sirve para casos que requieran identificar locutores o transcripcion en tiempo real continua.
- Riesgo de alucinacion y sesgos del modelo base: no se han documentado en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, pero exige conservar avisos de licencia y el archivo de cambios; el script adaptado de Studio Yebisu tambien es Apache 2.0.
- El modelo base (`third-intelligence/Haas-ja-v1.5`) no tiene licencia especificada en la informacion disponible; conviene verificarla antes de un despliegue en produccion.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-haas-ja-v1.5-int2
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- Referencia de cuantizacion ternaria: https://huggingface.co/StudioYebisu-ship-it/Haas-ja-v1.5-Ternary-4bit/blob/main/packing.py
- Script de prueba mencionado en la model card: `scripts/nemo/haas-ja-v1.5/run.sh` y `scripts/nemo/haas-ja-v1.5/test_onnx.py` (dentro del repositorio de sherpa-onnx)
