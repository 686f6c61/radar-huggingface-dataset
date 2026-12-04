# aefadfecx/bitwise-2b-v1-q8

## Resumen

bitwise-2b-v1 (Q8) es un modelo de lenguaje de 2.013.440.000 parámetros desarrollado por el usuario aefadfecx, entrenado a nivel de bit sobre ficheros ejecutables de Windows (PE). A diferencia de los modelos convencionales, su vocabulario se reduce a dos símbolos —los bits 0 y 1—, de modo que lee y escribe ficheros crudos bit a bit en lugar de tokens de texto. La arquitectura es un transformer de 40 capas, anchura 2.048 y 32 cabezas, con RMSNorm, RoPE, MLP con GELU y atención de ventana deslizante sobre los últimos 4.096 bits (512 bytes).

El modelo se entrenó durante 8.500 pasos en bf16 sobre 4 GPU NVIDIA H100 en paralelo de datos, con 16 secuencias por paso y un total de aproximadamente 6 días y 6,5 horas. Los datos de entrenamiento son exclusivamente ficheros PE crudos (`.exe`, `.dll`, `.pyd`) interpretados como flujos de bits; no se incluyó texto ni datos de conversación. La validación final reporta 0,1076 nats/bit en cuerpos de fichero (aproximadamente 1,24 bits por byte) y 0,0760 nats/bit en cabeceras.

Este repositorio publica una copia cuantizada a 8 bits (Q8) de los pesos en el paso 8.500, junto con el runtime local: un scorer, un continuador de ficheros y una pequeña aplicación de chat. Es relevante como caso poco habitual de modelado generativo a nivel de bit aplicado a binarios, una línea de investigación distinta del modelado de lenguaje sobre texto y con aplicaciones potenciales en análisis de ejecutables, compresión y generación de código máquina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RMSNorm, RoPE, MLP con GELU y atención de ventana deslizante |
| Parametros totales | 2.013.440.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de atención directa de 4.096 bits (512 bytes); secuencia de entrenamiento de 131.072 bits (16 KiB) |
| Tipos de cuantizacion | Q8 (int8 con escala float32 por fila de salida, absmax/127); modos de ejecución int8 y w8a8 |
| Idiomas soportados | no disponible (el modelo no procesa lenguaje natural; su vocabulario es {0, 1}) |
| Licencia | no disponible |
| Formato de pesos | `weights_q8.pt` (formato `bitwise-q8-v1`, PyTorch); también definición del modelo en `bitwise_llm.py` |
| Capas / anchura / cabezas | 40 / 2.048 / 32 |
| Vocabulario | {0, 1} |
| Tamaño del repositorio | 2,0 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 40 capas con anchura 2.048 y 32 cabezas de atención. Emplea RMSNorm, codificación posicional rotatoria (RoPE) y un MLP con activación GELU. La innovación principal es el nivel de representación: el vocabulario consta únicamente de los bits 0 y 1, y la atención opera mediante una ventana deslizante sobre los últimos 4.096 bits (512 bytes). La secuencia de entrenamiento es de 131.072 bits (16 KiB), muy superior a la ventana de atención directa, lo que implica que el modelo solo atiende directamente a los últimos 512 bytes del contexto.

El entrenamiento se realizó durante 8.500 pasos en bf16 sobre 4 GPU NVIDIA H100 en paralelo de datos, con 16 secuencias por paso, tasa de aprendizaje 2e-4 y semilla 1337, durante aproximadamente 6 días y 6,5 horas. Los datos son exclusivamente ficheros PE de Windows (`.exe`, `.dll`, `.pyd`) alimentados como flujos de bits, sin texto ni conversación. No se menciona RLHF, DPO ni ajuste por instrucciones. La validación final reporta 0,1076 nats/bit en cuerpos de fichero (aproximadamente 1,24 bits por byte) y 0,0760 nats/bit en cabeceras.

La cuantización Q8 almacena las cuatro capas lineales de cada bloque (`qkv`, `proj`, `fc1`, `fc2`) como int8 con una escala float32 por fila de salida (absmax/127), mientras que el embedding, las normas y la cabeza de salida de dos vías se conservan en bf16. El autor indica que la carga de este fichero produce predicciones idénticas a cuantizar los pesos bf16 en tiempo de carga, verificado en CPU y CUDA. El runtime incluye inferencia bit a bit en streaming con caché rotatoria de 8 bits y CUDA graphs.

## Capacidades

- Modelado y puntuación de ficheros binarios PE a nivel de bit: calcula bits por byte sobre fragmentos de ejecutables.
- Continuación de ficheros: dado un prefijo binario, genera los siguientes bytes de forma autoregresiva.
- Reproducción de código máquina x86-64: en la prueba con `find.exe` reprodujo exactamente los siguientes 8 bytes dentro de código máquina y continuó generando x86-64 válido aunque distinto del original.
- Modelado de cabeceras PE: ha memorizado estructuras comunes de cabecera.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de texto: su vocabulario es {0, 1}.
- No soporta chat: el formato de conversación (`<|user|>` … `<|end|>`) nunca estuvo en entrenamiento y las respuestas vuelven vacías o como marcadores sueltos.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Análisis de malware y binarios: el modelo puntúa ficheros PE byte a byte y puede señalar regiones anómalas comparando los bits por byte con los de binarios legítimos, gracias a su entrenamiento exclusivo sobre ejecutables de Windows.
- Detección de anomalías en cabeceras PE: al haber memorizado layouts habituales de cabecera, puede emplearse para medir la verosimilitud de cabeceras y detectar manipulaciones o packing.
- Compresión específica de ejecutables: el modelo alcanza 1,19 bits/byte en una porción de `find.exe` frente a 2,25 de xz sobre los mismos bytes, por lo que puede servir como modelo de compresión para binarios PE.
- Generación y completado de código máquina: partiendo de un prefijo, continúa generando instrucciones x86-64, útil en investigación de fuzzing y generación de entradas para pruebas de desensambladores.
- Investigación en modelado a nivel de bit: sirve como referencia para estudiar representaciones de bajo nivel, ventanas de atención sobre bits y cuantización int8 en dominios no textuales.
- Docencia y experimentación con runtimes de inferencia: el repositorio incluye engine, scorer, continuador y app web, lo que permite reproducir el pipeline completo en CPU o CUDA con un único comando.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), ya que el modelo no procesa texto. Los datos de rendimiento disponibles son los siguientes:

| Metrica | Valor |
|---|---|
| Validacion, cuerpos de fichero | 0,1076 nats/bit (aprox. 1,24 bits/byte) |
| Validacion, cabeceras de fichero | 0,0760 nats/bit |
| Diferencia frente a fp32, modo int8 | +0,0006 bits/byte |
| Diferencia frente a fp32, modo w8a8 | +0,0036 bits/byte |
| Velocidad de generacion, int8 (RTX 500 laptop, 4 GB) | 6,7 bits/s |
| Velocidad de generacion, w8a8 (RTX 500 laptop, 4 GB) | 11,4 bits/s (aprox. 1,4 bytes/s) |
| Puntuacion de fichero completo | cientos de bits por segundo |
| Pico de memoria en la prueba | 2,65 GiB |

Prueba cualitativa sobre los primeros 8 KB de `find.exe` (fuera del conjunto de entrenamiento):

| Parte del fichero | Modelo | xz sobre los mismos bytes |
|---|---|---|
| Porcion completa | 1,19 bits/byte | 2,25 bits/byte |
| Codigo maquina (`.text`) | 2,05 bits/byte | 3,84 bits/byte |

## Requisitos de hardware

- VRAM estimada: los pesos Q8 ocupan aproximadamente 2,0 GB; la prueba del autor registró un pico de 2,65 GiB en una GPU de portátil con 4 GB.
- GPU recomendadas: cualquier GPU CUDA con al menos 4 GB para el modo w8a8; el modo int8 funciona también en CPU.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (el autor lo probó en una RTX 500 laptop).
- Opciones de despliegue: runtime propio incluido en el repositorio (`chat/app.py`, `chat/engine.py`, `chat/analyze.py`) sobre PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 6,7 bits/s en modo int8 y 11,4 bits/s en w8a8 sobre RTX 500 laptop; la puntuación de ficheros completos alcanza cientos de bits por segundo.
- Requisitos de software: Python 3.10+ y PyTorch; CUDA necesario para w8a8.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de modelado a nivel de bit sobre ejecutables en la documentación proporcionada. Como referencia de compresión se incluye la comparación con xz sobre los mismos bytes, ya recogida en la sección de benchmarks.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bitwise-2b-v1 (Q8) | 2.013.440.000 | 4.096 bits de atención directa; 131.072 bits de entrenamiento | 1,19 bits/byte en `find.exe` (porción) | no disponible | Hugging Face |
| xz (referencia de compresión) | no aplica | no aplica | 2,25 bits/byte en la misma porción | no disponible | no aplica |

## Limitaciones y advertencias

- No soporta chat: el formato de conversación nunca estuvo en entrenamiento y las respuestas vuelven vacías o como marcadores sueltos.
- Vista directa corta: solo atiende a los últimos 512 bytes; tras relleno largo de ceros tiende a seguir escribiendo ceros.
- Memorización: ha memorizado layouts comunes de cabecera y posiblemente partes de ficheros del conjunto de entrenamiento, con riesgo de reproducir contenido visto.
- Nunca ejecutar lo que genera: los bytes producidos deben tratarse como no confiables; el runtime no los ejecuta en el host.
- Sesgos conocidos: no disponibles; el modelo no procesa lenguaje natural, por lo que los sesgos sociales habituales no aplican, pero sí puede heredar sesgos de la distribución de binarios PE de Windows.
- Riesgo de alucinación: presente en forma de generación de código máquina plausible pero incorrecto, como el propio autor documenta al continuar más allá de los 8 bytes exactos.
- Restricciones de licencia: la licencia no está disponible, por lo que no puede confirmarse el uso comercial.
- Limitaciones de idioma: no aplica, ya que el vocabulario es {0, 1}; no procesa texto en ningún idioma.
- Caveat para producción: el modelo está entrenado solo sobre PE de Windows, por lo que su comportamiento sobre otros formatos (ELF, Mach-O) no está caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/aefadfecx/bitwise-2b-v1-q8
