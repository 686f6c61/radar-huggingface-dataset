# litert-community/PiVo-1.4M

## Resumen

PiVo-1.4M para LiteRT es una conversión del modelo de síntesis de voz `empero-ai/PiVo-1.4M` al formato LiteRT (TFLite), realizada por la comunidad `litert-community` con litert-torch 0.10.0 sobre LiteRT 2.3.0. Se trata de un modelo TTS en inglés con dos voces (Pi y Vo) que ocupa únicamente 1.401.562 parámetros contando el vocoder, lo que lo hace apto para inferencia en dispositivos móviles y CPUs ARM.

El modelo original no incluía código PyTorch (solo grafos ONNX) ni métricas de velocidad en dispositivos móviles. Esta conversión resuelve ese vacío: reimplementa los cuatro grafos (encoder, decoder, conditioning y vocoder) en PyTorch, carga los pesos ONNX y los convierte a float32 con LiteRT, e incluye un host en Python y un runner en C++ para Android. En una Galaxia S26, con un solo hilo de CPU, genera un segundo de audio en 27,5 ms y 28,6 ms en dos ejecuciones medidas el 2026-11-08.

Es relevante porque demuestra que un TTS neuronal completo con vocoder puede ejecutarse localmente en móvil con latencias por debajo de tiempo real y calidad equivalente al modelo de referencia (correlación de espectrogramas log-mel de 0,9999993 y 0,9999997 entre muestras emparejadas).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico + vocoder derivado de FARGAN; grafos encoder, decoder, conditioning y vocoder convertidos a LiteRT |
| Parametros totales | 1.401.562 (vocoder incluido) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (texto de entrada limitado a 512 tokens, 2.000 caracteres y 30 s por emisión) |
| Tipos de cuantizacion | float32 en la conversión; no se documentan otras cuantizaciones |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT/TFLite (grafos fijos en float32); el modelo base distribuye ONNX |

## Arquitectura y entrenamiento

PiVo-1.4M es un sistema TTS en cascada. El modelo acústico predice cada 10 ms 18 coeficientes cepstrales, el pitch y la correlación del pitch; un vocoder derivado de FARGAN convierte esas predicciones en audio mono a 16 kHz. La implementación LiteRT utiliza cuatro grafos con formas fijas: el encoder (en cinco variantes para hasta 32, 64, 128, 256 y 512 tokens, donde cada token corresponde a fonemas, espacios, puntuación y dos marcadores de frase), el decoder (16 tramas, 160 ms, por llamada), el conditioning y el vocoder (una trama de 10 ms por llamada).

No se dispone de datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada. Tampoco se documenta el proceso de entrenamiento del vocoder. La innovación técnica destacable de esta conversión es la reimplementación en PyTorch de los grafos ONNX originales con pesos transferidos, algo necesario porque los conversores de LiteRT no aceptan ONNX, y la validación numérica frente al modelo de referencia en ONNX Runtime.

## Capacidades

- Síntesis de texto a voz en inglés con dos voces seleccionables (Pi y Vo).
- Frente de texto basado en el diccionario de pronunciación CMU, con soporte para números, importes monetarios, ordinales y fechas ISO.
- Posibilidad de sobrescribir pronunciaciones mediante ARPAbet (por ejemplo, `overrides={"zzvo": ["Z", "IY1", "V", "OW0"]}`).
- Generación de audio a 16 kHz mono, con control de velocidad entre 0,5 y 2,0.
- Salida por emisión (WAV completo), por iterador de tramas de 10 ms o por síntesis devuelta como array float32.
- Verificación automática de fidelidad frente al modelo base mediante la opción `--check`, que compara longitud, relación armónico-ruido, proporción de energía entre 2 y 8 kHz y correlación log-mel.
- Sin soporte de tool calling, agentes, visión ni razonamiento multi-step: es un modelo estrictamente TTS.

## Casos de uso

- Asistentes de voz en Android: el modelo cabe y se ejecuta en CPU con un hilo, por lo que puede integrarse en aplicaciones nativas o en el sistema operativo para leer notificaciones o respuestas sin conexión.
- Lectura de notificaciones y mensajes: la latencia inferior a 30 ms por segundo de audio permite reproducir un mensaje de 5 s en aproximadamente 140 ms, adecuado para avisos en tiempo real.
- Accesibilidad para personas con discapacidad visual: puede integrarse en lectores de pantalla o aplicaciones de lectura de documentos, con selección de voz Pi o Vo según preferencia del usuario.
- Sistemas de navegación o conducción: avisos cortos de giros y distancias, con la ventaja de no requerir red ni enviar texto a servicios externos.
- Dispositivos IoT y hogar conectado: anuncios de estado, alarmas y confirmaciones en altavoces inteligentes con hardware modesto.
- Generación de audio para prototipos y pruebas: útil en pipelines de desarrollo para generar clips de audio de referencia en inglés sin depender de servicios en la nube.
- Aplicaciones educativas de aprendizaje de inglés: lectura de frases y palabras con calidad consistente, usando las dos voces para contrastar.
- Evaluación y benchmarking de runtimes: el runner C++ y el host Python sirven como caso de prueba para medir rendimiento de LiteRT en distintos SoC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos de rendimiento y fidelidad publicados son los siguientes:

| Escenario | Ejecución | Latencia o resultado |
|---|---|---|
| Galaxy S26, CPU 1 hilo | Generación de 1 s de voz | 27,5 ms y 28,6 ms (dos mediciones, 2026-11-08) |
| Galaxy S26, CPU | Correlación log-mel Pi frente a referencia | 0,9999993 |
| Galaxy S26, CPU | Correlación log-mel Vo frente a referencia | 0,9999997 |
| Conjunto de verificación (54 emisiones) | Word error rate frente a referencia | incremento máximo permitido de 1 punto; hasta 3 transcripciones distintas permitidas |
| Conjunto de verificación | Similitud de speaker embedding (ECAPA) | mínimo 0,95 |
| Conjunto de verificación | Correlación log-mel | mínimo 0,99 |
| Apple M4 Max, CPU 1 hilo | Word error rate | 0,73 % (0 transcripciones distintas) |
| Apple M4 Max, CPU 1 hilo | Similitud de speaker (mínima) | 0,99983 |
| Apple M4 Max, CPU 1 hilo | Correlación log-mel (mínima) | 0,99982 |
| Apple M4 Max, CPU 1 hilo | Longitud idéntica a la referencia | 54 de 54 |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el modelo ocupa aproximadamente 6 MB en pesos ONNX de referencia y el repositorio LiteRT se lista con 0,0 GB de tamaño.
- GPU recomendadas: no disponibles; la conversión y las pruebas documentadas se realizaron en CPU. Se menciona una ejecución en Apple M4 Max con GPU Metal (FP32) sin resultados completos en la información disponible.
- Cabe en GPU de consumo: no se documenta, pero por tamaño (1,4 M de parámetros) es esperable que quepa en cualquier GPU moderna; no hay mediciones confirmadas.
- Móviles: validado en Galaxy S26 con un solo hilo de CPU.
- Opciones de despliegue: LiteRT (C API en Android mediante `runner/`), host Python con `host/` y el script `examples/say.py`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tipo).
- Latencia: 27,5-28,6 ms por segundo de audio en Galaxy S26 CPU con un hilo (dos ejecuciones). Throughput estimado en torno a 35-36 segundos de audio por segundo de cómputo en ese dispositivo, derivado de las mediciones citadas.
- No existe todavía aplicación Android empaquetada; el runner C++ se compila manualmente según `runner/README.md`.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables del mismo tamaño o de la misma categoría con datos de parámetros, contexto o rendimiento que permitan una comparativa cuantitativa fiable.

| Modelo | Parámetros | Contexto / límite | Licencia | Disponibilidad |
|---|---|---|---|---|
| PiVo-1.4M para LiteRT | 1.401.562 | 512 tokens, 2.000 caracteres, 30 s | Apache-2.0 | Hugging Face, conversión LiteRT |
| empero-ai/PiVo-1.4M (base) | 1.401.562 | mismos límites | Apache-2.0 | Hugging Face, grafos ONNX |
| Alternativas TTS de tamaño similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo funciona en inglés; no admite otros idiomas.
- Cualquier palabra ausente del diccionario CMU provoca un error, salvo que se dé una pronunciación ARPAbet explícita.
- Límites estrictos por emisión: 2.000 caracteres, 512 tokens y 30 segundos de audio; la velocidad debe estar entre 0,5 y 2,0.
- Los grafos tienen formas fijas: el encoder solo acepta cinco tamaños (32, 64, 128, 256 y 512 tokens), el decoder produce 16 tramas por llamada y el vocoder una trama de 10 ms por llamada. Esto restringe el uso a la ventana de entrada prevista.
- Las mediciones de rendimiento en móvil son de dos ejecuciones en un único dispositivo; el autor indica que la velocidad sigue en ajuste.
- No hay aplicación Android terminada; el despliegue requiere compilar el runner C++ y usar el host Python.
- El aviso de licencia de la model card es Apache-2.0, sin restricciones comerciales explícitas; no obstante, al derivar de un modelo base con la misma licencia y usar el diccionario CMU, conviene revisar las condiciones del proyecto base antes de distribución.
- El conjunto de verificación son 54 emisiones elaboradas por la comunidad; no sustituye a una evaluación perceptual con oyentes humanos.
- No se documentan sesgos del modelo acústico ni del vocoder en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/PiVo-1.4M
- Modelo base: https://huggingface.co/empero-ai/PiVo-1.4M
- Muestras de audio y espectrogramas: samples/pi_litert.wav, samples/pi_reference.wav, samples/vo_litert.wav, samples/vo_reference.wav, samples/spectrogram.png (dentro del repositorio)
- Instrucciones de compilación del runner C++: runner/README.md (dentro del repositorio)
- Script de ejemplo: examples/say.py (dentro del repositorio)
- Speaker embedding de referencia citado: https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb
