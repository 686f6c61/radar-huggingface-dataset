# ademasi/fluid-speech-pro-hailo10h

## Resumen

Fluid Speech Pro para Hailo-10H es una compilación del modelo de reconocimiento automático del habla Fluid Speech Pro (un fine-tune de NVIDIA Parakeet TDT 0.6B v3) para ejecutarse íntegramente en el acelerador M.2 Hailo-10H. Lo publica el usuario ademasi y convierte los pesos originales en seis redes HEF (Hailo Executable Format): el front end de subsampling, el FrameCleaner, los 24 bloques FastConformer divididos en tres cadenas de ocho y el paso del decodificador TDT. El host solo calcula el log-mel, toma el argmax de los logits del decodificador y detokeniza.

La relevancia del modelo es su despliegue en el extremo: una orden de voz de 3 segundos se transcribe en unos 500 ms sobre una Raspberry Pi CM5 con tarjeta Hailo-10H, consumiendo unos 0,74 GB de memoria del dispositivo. Esto permite reconocimiento de voz local, sin nube, en hardware de bajo consumo.

El modelo base es un TDT (Token-and-Duration Transducer) con encoder FastConformer de 0,6 mil millones de parámetros, entrenado originalmente por NVIDIA para 25 lenguas europeas, aunque esta compilación solo se ha evaluado en inglés y francés. La licencia es CC-BY-4.0 para los pesos y MIT para el código del runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer encoder + TDT (Token-and-Duration Transducer) decoder; compilado a 6 redes HEF para Hailo-10H |
| Parametros totales | 0,6 mil millones (modelo base Parakeet TDT 0.6B v3) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana fija de 10 s de audio (1000 frames mel, 125 frames de encoder) |
| Tipos de cuantizacion | mixta: activaciones de 16 bits en capas sensibles (residual stream, salidas de bloque, modulo de convolucion), pesos de 8 bits en los modulos feed-forward; front end completo en 16 bits |
| Idiomas soportados | en, fr (evaluados); el modelo base cubre 25 lenguas europeas, no probadas en esta compilacion |
| Licencia | CC-BY-4.0 (pesos y artefactos); MIT (codigo en `runtime/`) |
| Formato de pesos | HEF (Hailo Executable Format), mas `embed.f32`, `mel.f32` y `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base es un TDT de NVIDIA Parakeet TDT 0.6B v3, afinado por FluidVoice-Labs. La arquitectura combina un encoder FastConformer de 24 bloques con un decodificador TDT que predice simultaneamente el token y su duracion. Para la compilacion a Hailo se reescribio el modelo en operaciones nativas de Hailo: atencion de posicion relativa sin `rel_shift` (una base sinusoidal ajustada), mascaras como entradas y una ventana fija de 10 segundos (1000 frames mel, 125 frames de encoder). Esta reescritura es sin perdida en la evaluacion.

El encoder se ejecuta como tres cadenas de ocho bloques, un HEF cada una, con unos 105 ms por cadena. El decodificador TDT tambien corre en el chip: la red de prediccion LSTM y el joint se invocan una vez por token emitido sobre una rebanada de 8 frames de la salida del encoder (6 ms por llamada). El argmax se calcula en el host porque el argmax hardware solo acepta entradas de 8 bits y satura en el indice 255 (el vocabulario tiene 8193 entradas). Se documenta un workaround para un bug del optimizador DFC 5.5 en convoluciones de 16/8 bits con canales nunca positivos en el conjunto de calibracion.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles y frances evaluados, con deteccion automatica del idioma.
- Entrada de audio WAV en PCM o float, cualquier tasa de muestreo y numero de canales (remuestreado a 16 kHz mono en numpy).
- Decodificacion greedy TDT, batch 1, solo texto (sin timestamps en el runner).
- Segmentacion de audio largo en ventanas de 10 s cortadas en pausas, decodificadas de forma independiente.
- Ejecucion integra en el acelerador Hailo-10H, con el host limitado a log-mel, argmax y detokenizacion.
- Runtime Python incluido (`runtime/transcribe.py`) con shim en C sobre HailoRT.

## Casos de uso

- Comandos de voz en dispositivos empotrados: una orden de 3 s se transcribe en unos 500 ms sobre una Raspberry Pi CM5, lo que permite interfaces de voz locales sin dependencia de la nube.
- Asistentes de voz en el borde: el modelo corre integramente en el Hailo-10H, de modo que el audio no sale del dispositivo, adecuado para entornos con requisitos de privacidad.
- Transcripcion de notas de voz en ingles y frances en dispositivos de bajo consumo, aprovechando la deteccion automatica de idioma.
- Automatizacion del hogar o industrial con comandos cortos: la ventana fija de 10 s y la baja latencia encajan con ordenes de duracion corta.
- Procesamiento por lotes de clips cortos en un servidor con varias tarjetas Hailo-10H, ya que cada dispositivo admite hasta 26 grupos de red (este modelo usa 6).
- Prototipado de ASR en hardware Hailo: el manifiesto `parakeet.json` y el runtime sirven de base para portar otros modelos Parakeet o TDT al acelerador.

## Benchmarks y rendimiento

Resultados sobre 400 clips: FLEURS test (100 en, 100 fr), SLURP (100 en) y Speech-MASSIVE (100 fr). WER en %, tras minusculas y eliminacion de puntuacion. Latencia por comando de 3 s en la misma Raspberry Pi CM5.

| Configuracion | Latencia mediana / p90 | WER en | WER fr |
|---|---|---|---|
| Hailo-10H (este repo) | 500 / 578 ms | 9,91 | 6,20 |
| fp32, mismas ventanas de 10 s | no disponible | 9,69 | 5,80 |
| CPU int8 (onnx-asr, 4 hilos), clips completos | ~660 ms | 8,54 | 6,12 |

Notas del autor: la cuantizacion cuesta 0,2 puntos (en) y 0,4 puntos (fr) frente a fp32 con las mismas ventanas; fp32 sobre clips completos obtiene 8,21 / 5,20. SLURP ronda el 18 % de WER en todas las variantes de Parakeet, incluida fp32, por diferencias de formato en numeros y abreviaturas. El runner Python tarda unos 540 ms en un comando de 2,6 s (encoder 370 ms, decoder 160 ms en 18 llamadas).

## Requisitos de hardware

- Acelerador Hailo-10H M.2 con HailoRT 5.5.0 (libreria, cabeceras y firmware); los HEF se compilaron con Dataflow Compiler 5.5.
- Memoria del dispositivo: ~0,74 GB (`hailortcli mem-req`), 6 grupos de red.
- Host de referencia: Raspberry Pi CM5 de 8 GB; host con g++, Python 3.10+, numpy y tokenizers.
- No requiere GPU convencional; la inferencia se ejecuta en el Hailo-10H.
- Despliegue mediante el runtime incluido (`runtime/build.sh` y `runtime/transcribe.py`); no se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~500 ms por comando de 3 s; ~105 ms por cadena de encoder; ~6 ms por llamada del decodificador.
- El runner abre el dispositivo directamente, por lo que hay que detener cualquier otro proceso que use el Hailo-10H.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER en / fr | Licencia | Despliegue |
|---|---|---|---|---|---|
| Este modelo (Hailo-10H) | 0,6 B | ventana 10 s | 9,91 / 6,20 | CC-BY-4.0 + MIT | Hailo-10H |
| Fluid Speech Pro fp32 | 0,6 B | ventana 10 s | 9,69 / 5,80 | CC-BY-4.0 | CPU/GPU |
| Parakeet TDT 0.6B v3 (base) | 0,6 B | no disponible | no disponible | CC-BY-4.0 | CPU/GPU |
| CPU int8 (onnx-asr) | 0,6 B | clips completos | 8,54 / 6,12 | segun modelo base | CPU |

## Limitaciones y advertencias

- Ventana fija de 10 s: el audio mas largo se corta en pausas y cada ventana se decodifica por separado; un comando corto paga el coste completo de una ventana de encoder (~370 ms).
- Solo se han evaluado ingles y frances, y el audio de calibracion tambien era solo en estos idiomas; las otras 23 lenguas del modelo base no estan probadas.
- HailoRT 5.5 admite como maximo 26 grupos de red por dispositivo, compartidos entre procesos; este modelo usa 6.
- Decodificacion greedy, batch 1 y solo texto (sin timestamps en el runner).
- La cuantizacion introduce una perdida de 0,2-0,4 puntos de WER frente a fp32.
- Los resultados del modelo compilado difieren ligeramente de los del modelo original.
- El WER en SLURP ronda el 18 % por diferencias de formato en numeros y abreviaturas, no por errores de reconocimiento.
- Licencia CC-BY-4.0: requiere atribucion al modelo base y a NVIDIA Parakeet; el codigo del runtime es MIT.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ademasi/fluid-speech-pro-hailo10h
- Modelo base Fluid Speech Pro: https://huggingface.co/FluidVoice-Labs/fluid-speech-pro
- Modelo original NVIDIA Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
