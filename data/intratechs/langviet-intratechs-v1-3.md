# intratechs/langviet-intratechs-v1.3

## Resumen

LangViet Intratechs v1.3 es un sistema de síntesis de voz (TTS) para vietnamita desarrollado por intratechs (Phuong Pham Van), empaquetado en ONNX Runtime y disenado para ejecutarse en dispositivo (telefono o portatil) sin enviar texto ni audio a servidores externos. El modelo deriva de dos modelos base: pnnbao-ump/VieNeu-TTS-v3-Turbo (generador de codigos de audio) y OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX (decodificador de audio).

El paquete consta de nueve ficheros de modelo con pesos cuantizados a 8 bits que suman aproximadamente 263 MB, y produce audio mono a 48 kHz. El sistema admite 14 etiquetas de emocion (por ejemplo `[vui]`, `[khoc]`, `[thi tham]`) colocadas al inicio de cada frase, y ofrece tres modos de uso: 42 voces en la web, un paquete de escritorio/servidor con 25 voces (587 MB) y un conjunto minimo para movil que sintetiza voz a partir de una muestra de audio de 5 a 15 segundos proporcionada por el usuario.

La relevancia actual radica en la combinacion de licencia y despliegue: cuantizacion int8 en ONNX con latencias de 0,35 a 0,6 segundos por frase en un iPhone 15 Pro Max, pero bajo licencia CC BY-NC 4.0, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal en dos etapas: generador autorregresivo de codigos de audio (grafos prefill/step/frame con atencion por capas, tensores past_k/past_v de 12 capas) mas decodificador de codigos a audio; empaquetado en ONNX Runtime |
| Parametros totales | no disponible (pesos int8 de unos 263 MB repartidos en 9 ficheros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 300 tramas (24 segundos de audio por frase como maximo) |
| Tipos de cuantizacion | int8 (pesos de los grafos ONNX); heads.bin en float16 |
| Idiomas soportados | vietnamita (vi) |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | ONNX (prefill.onnx, step.onnx, frame.onnx, decoder.onnx, speaker.onnx), binarios .data y heads.bin, words.bin, files.json |

## Arquitectura y entrenamiento

El modelo se organiza en dos etapas. Primero, un generador toma fonemas (obtenidos via g2p con el paquete `sea-g2p` o el diccionario `words.bin`) y produce codigos de audio: `speaker.onnx` extrae un vector de voz de 192 dimensiones a partir de caracteristicas fbank de 16 kHz; `prefill.onnx` procesa la secuencia de entrada (768 dimensiones) y devuelve los estados KV de 12 capas (4 cabezas, 64 dimensiones por cabeza); cada trama de 80 ms invoca `frame.onnx` 16 veces (8 cabezas, 96 dimensiones) y `step.onnx` una vez. Segundo, `decoder.onnx` convierte los codigos de audio (16 codigos por trama) en forma de onda a 48 kHz.

`heads.bin` contiene seis tablas float16 concatenadas: embeddings de caracteres (419x768), embeddings de audio (16x1024x768), proyeccion de voz (768x192 y 768) y dos tablas de LayerNorm (768 y 768), lo que fija el vocabulario de caracteres en 419 entradas y el de audio en 16x1024. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. El tokenizador es compartido con VieNeu-TTS v3 Turbo.

## Capacidades

- Sintesis de voz en vietnamita con salida mono a 48 kHz.
- 14 etiquetas de emocion aplicadas al inicio de frase: `[thi tham]`, `[tho dai]`, `[cuoi]`, `[khoc]`, `[gian]`, `[buon]`, `[phan khich]`, `[het]`, `[ngac nhien]`, `[vui]`, `[nghiem trong]`, `[lo lang]`, `[to mo]`, `[mia mai]`. Las etiquetas desconocidas se ignoran en lugar de leerse como texto.
- Cambio de voz por clonacion con una muestra de audio de 5 a 15 segundos (voz unica, bajo ruido).
- Ejecucion en dispositivo mediante ONNX Runtime, sin dependencia de red.
- Paquete de servidor con API HTTP y exportacion a MP3 o cambio de velocidad (requiere `ffmpeg`).
- No soporta tool calling, agentes, vision, razonamiento multipaso ni otros idiomas distintos del vietnamita.

## Casos de uso

- Lectura de articulos o libros en aplicaciones moviles sin conexion: el paquete de 9 ficheros (263 MB) funciona en iPhone y Android y no necesita subir texto a la nube, lo que resulta adecuado para contenido confidencial o para regiones con conectividad irregular.
- Audiolibros y narrativa larga: las 25 voces del paquete de escritorio (587 MB) permiten sintetizar volumenes largos por lotes; la limitacion de 300 tramas (24 s) obliga a segmentar el texto en frases, tarea sencilla con procesado por lotes.
- Asistentes de voz integrados en aplicaciones: el cambio de voz por muestra de audio permite dar identidad propia a la app sin depender de voces empaquetadas, con latencias de 0,35 a 0,6 s por frase en un iPhone 15 Pro Max.
- Sistemas de avisos y atencion al cliente en vietnamita: el paquete de servidor expone una API HTTP y puede generar mensajes con marca emocional (`[vui]`, `[nghiem trong]`), util en notificaciones y contestadores.
- Prototipado de accesibilidad para personas con discapacidad visual en vietnamita: la ejecucion local con 599 a 768 MB de memoria pico cabe en moviles de gama media-alta (Galaxy S20 Ultra: 1,1 a 2,0 s por frase).
- Investigacion comparativa sobre TTS cuantizado en int8: al publicar grafos ONNX individuales con formas de entrada documentadas, el modelo sirve como referencia reproducible para medir calidad y latencia de cuantizacion en movil.
- Generacion de doblaje con emociones para contenido corto: las etiquetas `[tho dai]` y `[khoc]` son efectivas en las 25 voces del paquete (ralentizan la frase entre 8 y 39 %), lo que permite variar la prosodia de forma controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MOS, WER ni similares) en la informacion disponible. El autor si aporta mediciones de latencia y memoria:

| Plataforma | Tiempo por frase de 2 a 3,5 s | Memoria pico |
|---|---|---|
| iPhone 15 Pro Max | 0,35 a 0,6 s | 599 MB |
| Galaxy S20 Ultra | 1,1 a 2,0 s | 768 MB |

Efectos medidos de las etiquetas sobre tres voces clonadas y 25 voces empaquetadas:

| Etiqueta | Voz clonada (3 muestras) | 25 voces del paquete |
|---|---|---|
| `[thi tham]` | Practicamente sin cambio | Clara solo en algunas voces (Hai Dang, My Duyen) |
| `[tho dai]` y `[khoc]` | Ralentizan la frase 11 a 26 % | Efectivas en las 25 voces, ralentizan 8 a 39 % |

## Requisitos de hardware

- Inferencia en movil: 263 MB de pesos int8, 599 MB de memoria pico en iPhone 15 Pro Max y 768 MB en Galaxy S20 Ultra.
- Inferencia en escritorio/servidor: el paquete de 1.3.4 (587 MB) requiere Python 3.10 a 3.12 y macOS o Linux; `ffmpeg` solo para MP3 o cambio de velocidad; el primer arranque descarga unos 90 MB adicionales de decodificador de voz.
- GPU: no se especifican GPU recomendadas; la ejecucion es via ONNX Runtime (CPU o aceleracion disponible en la plataforma).
- Opciones de despliegue: ONNX Runtime, paquete CLI/server del tar.gz, despliegue en apps moviles copiando los 9 ficheros. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este modelo).
- Latencia: 0,35 a 0,6 s por frase de 2 a 3,5 s en iPhone 15 Pro Max; 1,1 a 2,0 s en Galaxy S20 Ultra. No se indica throughput agregado.
- Texto de entrada: maximo 300 tramas (24 segundos) por frase; las frases largas deben dividirse.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Notas |
|---|---|---|---|---|
| LangViet Intratechs v1.3 | TTS vietnamita ONNX int8 | 263 MB (9 ficheros); paquete PC 587 MB | CC BY-NC 4.0 | 14 etiquetas de emocion, clonacion con 5-15 s de audio, ejecucion en dispositivo |
| VieNeu-TTS v3 Turbo (pnnbao-ump) | TTS vietnamita (modelo base) | no disponible | Apache 2.0 | Origen del tokenizador y de las 25 voces del paquete; sin cuantizacion int8 declarada |
| MOSS-Audio-Tokenizer-Nano-ONNX (OpenMOSS-Team) | Tokenizer de audio | no disponible | no disponible | Modelo base del decodificador de audio |

No se dispone de datos de benchmarks que permitan comparar calidad entre estos modelos; la comparacion anterior se limita a tamano, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin permiso expreso del autor; ademas, el paquete incluye derivados de VieNeu-TTS v3 Turbo (Apache 2.0) y nuevas cuantizaciones de MOSS-Audio-Tokenizer-Nano-ONNX, por lo que conviene revisar las condiciones de ambos modelos base.
- Solo vietnamita: leer parrafos en ingles funciona mal, segun el propio autor.
- Limite de 24 segundos (300 tramas) por frase; la model card queda truncada en este punto y no detalla el comportamiento mas alla de ese limite.
- Las etiquetas de emocion pierden intensidad con voces clonadas desde muestra: `[thi tham]` casi no produce efecto y `[tho dai]` o `[khoc]` basicamente ralentizan la frase.
- Las 42 voces solo estan disponibles en la web (langviet.intratechs.net/studio); el paquete de escritorio incluye 25 voces y el conjunto movil ninguna voz propia.
- La voz clonada requiere una grabacion de un solo hablante y poco ruido; no se documenta robustez ante ruido o multiples hablantes.
- Riesgo de alucinacion: no aplica en el sentido de texto generativo, pero existe riesgo de prosodia o fonemas incorrectos en palabras fuera del diccionario `words.bin` o con el g2p `sea-g2p`.
- Sin soporte documentado de tool calling, agentes ni multimodalidad; no es un modelo de proposito general.
- No se han publicado evaluaciones objetivas de calidad (MOS, inteligibilidad); solo latencias y memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/intratechs/langviet-intratechs-v1.3
- Ficheros y versiones: https://huggingface.co/intratechs/langviet-intratechs-v1.3/tree/main
- Paquete de escritorio/servidor (1.3.4, 25 voces): https://huggingface.co/intratechs/langviet-intratechs-v1.3/resolve/main/langviet-1.3.4-25-giong.tar.gz
- Modelo base del generador: https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo
- Tokenizador del modelo base: https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo/blob/main/onnx_int8/tokenizer.json
- Modelo base del decodificador: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX
- Perfil del autor: https://huggingface.co/intratechs
- Studio web (42 voces): https://langviet.intratechs.net/studio
- Demo web: https://langviet.intratechs.net/
