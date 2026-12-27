# marcosremar2/parakeet-ultra-onnx

## Resumen

parakeet-ultra-onnx es una redistribucion en formato ONNX con cuantizacion dinamica int8 del modelo de reconocimiento automatico del habla parakeet-tdt-0.6b-v3-ultra, un fine-tune de moondream sobre NVIDIA Parakeet-TDT-0.6B-v3. Publicado por el usuario marcosremar2, su objetivo es la transcripcion local en equipos modestos: la aplicacion de escritorio ucast.me lo usa en su modo "Local mode Light" para funcionar en PCs lentos sin GPU dedicada. El paquete pesa 2,3 GB e incluye encoder, decoder joint, vocabulario y configuracion para ONNX Runtime.

La relevancia practica reside en que ofrece una alternativa de 0,6 mil millones de parametros, multilingue en 25 idiomas europeos, con un encoder de 840 MB en int8 y una variante comprimida (`q8/`) de 614 MB que reduce el uso de memoria. Segun las mediciones del autor, iguala o supera en WER a Canary-1B-v2 y a Parakeet-TDT-0.6B-v3 con la misma receta de cuantizacion en CPU sin instrucciones VNNI, con menor tiempo por clip y menor RAM pico.

El modelo resuelve transcripcion de voz a texto con puntuacion y mayusculas, sin deteccion de idioma, y se integra en pipelines mediante las interfaces estandar de ONNX Runtime. Es relevante para desarrolladores que necesitan ASR offline, privado y ligero en portatiles o servidores de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer-TDT (transducer con token-and-duration), exportado a ONNX (`nemo-conformer-tdt`) |
| Parametros totales | 0,6 mil millones (modelo base Parakeet-TDT-0.6B-v3) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | no disponible (ventana de audio; no se especifica longitud maxima en la informacion) |
| Tipos de cuantizacion | int8 dinamico (MatMul a MatMulInteger per-channel UINT8); variante `q8/` con 48 convoluciones pointwise tambien en 8 bits; equivalentes fp32 en `split/` |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`.onnx` y `.onnx.data` en `split/`), config `onnx-asr` con 128 caracteristicas mel y subsampling 8, vocabulario de 8193 tokens (blank = 8192) |

## Arquitectura y entrenamiento

El modelo es un NeMo Conformer-TDT de 0,6 mil millones de parametros, es decir, un encoder Conformer combinado con un decoder joint y un predictor de duracion (TDT), que predice simultaneamente tokens y su duracion para reducir el numero de pasos de decodificacion. La exportacion a ONNX usa 128 caracteristicas mel y un factor de subsampling de 8; el vocabulario contiene 8193 tokens con el blank en 8192. El modelo base es un fine-tune de moondream sobre el checkpoint oficial de NVIDIA, y el paquete ONNX se deriva del repositorio de Olicorne.

No se aportan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La innovacion destacable de esta version es la receta de cuantizacion del encoder: `quantize_dynamic` con `per_channel=True`, `QuantType.QUInt8` y `op_types_to_quantize=["MatMul"]`, de modo que solo las multiplicaciones de matrices pasan a MatMulInteger mientras las convoluciones permanecen en fp32. Esta eleccion produce el mismo WER que el encoder int8 original (MatMulNBits) pero corre aproximadamente 1,5 veces mas rapido en CPUs sin VNNI. Ademas, la carpeta `split/` separa los pesos en `.onnx.data` para que ONNX Runtime los mapee en memoria y reduzca la memoria privada de 1170 a 651 MB tras transcribir en Linux con 2 hilos y ONNX Runtime 1.22.

## Capacidades

- Reconocimiento automatico del habla multilingue en 25 idiomas europeos.
- Generacion de puntuacion y mayusculas directamente por el modelo.
- Transcripcion por lotes de clips de audio mediante ONNX Runtime en CPU.
- Inferencia local sin conexion ni GPU dedicada, con modos de menor consumo de memoria (`q8/` y `split/`).
- No reporta el idioma hablado detectado.
- No se documenta soporte de tool calling, agentes, vision, audio bidireccional ni modo de razonamiento; la informacion disponible no lo menciona.
- No se documenta funcionalidad de diarizacion, marcas de tiempo ni separacion de hablantes.

## Casos de uso

- Transcripcion de voz en aplicaciones de escritorio: ucast.me lo integra para dictado y toma de notas offline en PCs con CPU modestas, donde el encoder de 840 MB en int8 corre con unos 894 ms por clip de 10,8 s a 4 nucleos.
- Subtitulado y transcripcion de reuniones multilingues: cubre 25 idiomas europeos, lo que permite procesar politicas de transcripcion sin depender de servicios en la nube.
- Atendimiento de voz a texto en centros sanitarios o legales: la ejecucion 100 % local evita enviar audio sensible a terceros y la licencia CC-BY-4.0 permite uso comercial con atribucion.
- Difusion y periodismo: transcripcion de entrevistas en finlandes, estonio, croata o esloveno, idiomas poco cubiertos por ASR comerciales, con la misma pila ONNX.
- Sistema de accesibilidad en lineas de atencion: conversion de grabaciones de clientes a texto en servidores de CPU sin GPU; la variante `split/` reduce la memoria residente a ~651 MB por proceso.
- Pipeline de moderacion de contenido en audio: transcripcion por lotes de grabaciones moderadamente largas en un servidor con Xeon E5-2650 v4, comparando su WER de 4,46 en ingles y 3,53 en espanol con 100 clips FLEURS por idioma.
- Investigacion en ASR lightweight: base para experimentos de cuantizacion o benchmarking en CPU sin VNNI, con una receta reproducible de dynamic quantization.

## Benchmarks y rendimiento

Datos medidos en FLEURS test, 100 clips por idioma (salvo indicacion), ONNX Runtime 1.22 en CPU, Xeon E5-2650 v4 sin VNNI, sesiones sin CPU arena:

| Modelo | WER en / fr / pt | WER es / de | ms por clip p50, 2 / 4 nucleos | RAM pico |
|---|---|---|---|---|
| parakeet-ultra-onnx (este) | 4,46 / 4,73 / 5,32 | 3,53 / 4,75 | 1433 / 894 | 1,45–1,50 GB |
| Canary-1B-v2 (uint8 per channel) | 5,07 / 5,18 / 5,80 | 3,33 / 3,60 | 2512 / 1596 | 1,91–1,94 GB |
| Parakeet-TDT-0.6B-v3 (misma receta) | 4,83 / 5,02 / 6,02 | 3,61 / 5,61 | 1381 / 854 | 1,34–1,42 GB |

Comparativa de la variante `q8/` frente a la principal: mismo WER en ingles, espanol, italiano y portugues (100 clips cada uno); 4,46 % de WER en frances frente a 3,79 % con 50 clips, es decir, 0,67 puntos peor. No se midio en aleman, neerlandes, polaco ni ruso, ni en grabaciones largas. Los clips promedian 10,8 s. El modelo no reporta el idioma hablado.

## Requisitos de hardware

- VRAM/ RAM: no usa GPU; requiere CPU. RAM pico de 1,45–1,50 GB con el encoder principal de 840 MB; la variante `q8/` lee 608,7 + 5,6 MB (614 MB totales) y los ficheros `split/` reducen la memoria privada a 651 MB tras transcribir.
- GPU recomendadas: ninguna en la informacion; el uso esta orientado a CPU. Se puede ejecutar en hilos de CPU x86; el autor menciona que la receta int8 evita la penalizacion de velocidad en CPUs sin VNNI.
- Cabe en cualquier PC actual: con 1,5 GB de RAM disponible y 840 MB de disco para el encoder principal (menos con `q8/`).
- Opciones de despliegue: ONNX Runtime 1.22 (referencia del autor), cualquier runtime ONNX compatible; carpetas `split/` con `.onnx.data` para mapear pesos en memoria; el repositorio `ucast-engine` incluye scripts para separar pesos.
- Latencia y throughput: 1433 ms por clip p50 a 2 nucleos y 894 ms a 4 nucleos (clips de 10,8 s, Xeon E5-2650 v4), lo que supone aproximadamente 1,3–2,4 veces tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER en / es / fr / pt | Formato | Licencia |
|---|---|---|---|---|---|
| parakeet-ultra-onnx | 0,6 B | 25 | 4,46 / 3,53 / 4,73 / 5,32 | ONNX int8 | CC-BY-4.0 |
| Parakeet-TDT-0.6B-v3 | 0,6 B | 25 | 4,83 / 3,61 / 5,02 / 6,02 | ONNX (misma receta) | CC-BY-4.0 |
| Canary-1B-v2 (uint8) | ~1 B | no detallado en la informacion | 5,07 / 3,33 / 5,18 / 5,80 | ONNX int8 | no detallada en la informacion |

Frente a Parakeet-TDT-0.6B-v3, este paquete gana en WER con el mismo coste computacional. Frente a Canary-1B-v2, gana en ingles, frances y portugues pero pierde ligeramente en espanol y aleman, ademas de ser mas rapido y consumir menos RAM.

## Limitaciones y advertencias

- Riesgo de alucinacion en audio con ruido, silencios o numeros; no se aportan tasas de error para esos escenarios.
- No detecta el idioma hablado: el usuario debe indicar el idioma o fijar un idioma esperado.
- La cuantizacion `q8/` empeora el frances en 0,67 puntos de WER y no esta medida en aleman, neerlandes, polaco, ruso ni grabaciones largas.
- La cuantizacion de convoluciones en `q8/` es una desviacion respecto a la receta principal; usar `q8/` solo con `decoder_joint-model.int8.onnx` y `vocab.txt` en la misma carpeta.
- La licencia CC-BY-4.0 exige atribucion a NVIDIA por el modelo base y a moondream, Olicorne y el autor de esta redistribucion; en productos comerciales hay que aplicar los avisos de atribucion.
- No se documenta el maximo de duracion de audio ni protocolos de chunking para grabaciones largas; usar ventanas de audio.
- La medicion de memoria y latencia proviene de un unico Xeon E5-2650 v4; el rendimiento en ARM, moviles o macOS no esta verificado.
- El autor indica que el modelo no reporta el idioma hablado ni contiene diarizacion; no usarlo para tareas que requieran identidad del hablante.
- Tamaño del repo de 2,3 GB y formato ONNX con carpetas redundantes; seleccionar una sola variante (`int8/`, `q8/` o `split/`) para despliegues productivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marcosremar2/parakeet-ultra-onnx
- Modelo base: https://huggingface.co/moondream/parakeet-tdt-0.6b-v3-ultra
- Exportacion ONNX original: https://huggingface.co/Olicorne/parakeet-tdt-0.6b-v3-ultra-onnx
- Parakeet-TDT-0.6B-v3 de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio del motor (scripts de cuantizacion y separacion de pesos): https://github.com/marcosremar/ucast-engine
- Aplicacion ucast.me (uso de este modelo): https://ucast.me
