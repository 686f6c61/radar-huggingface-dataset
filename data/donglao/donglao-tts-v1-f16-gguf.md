# DongLao/DongLao-TTS-v1-f16-gguf

## Resumen

DongLao-TTS v1 (variante GGUF f16) es un modelo de síntesis de voz (text-to-speech) con clonación de voz zero-shot desarrollado por DongLao. A partir de un fragmento de audio de referencia de unos 5 segundos, reproduce texto con la voz de cualquier hablante sin necesidad de reentrenamiento. Soporta vietnamita, inglés y frases con cambio de idioma (code-switching) dentro de la misma oración.

El modelo emplea una arquitectura de tipo student-teacher: la variante student, con 28,6 millones de parámetros activos, prioriza velocidad y ligereza, mientras que la teacher ofrece la máxima calidad. Esta ficha corresponde a la cuantización f16 en formato GGUF (77 MiB), pensada para ejecutarse en CPU mediante un runtime en C++ sin dependencias de Python ni PyTorch en tiempo de inferencia.

Su relevancia actual radica en combinar clonación de voz zero-shot, soporte de code-switching vi-en y un despliegue extremadamente ligero (menos de 200 MiB de RAM en GGUF), lo que permite síntesis de voz en tiempo real en hardware sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Student-teacher TTS (arquitectura base no detallada en la informacion disponible) |
| Parametros totales | 39.750.594 (metadatos del Hub); student: 28,6 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la referencia de voz se limita a ~5 s de audio) |
| Tipos de cuantizacion | f16 (GGUF); el modelo base dispone tambien de versiones f32 y ONNX |
| Idiomas soportados | Vietnamita (vi), ingles (en), y mezcla vi-en |
| Licencia | MIT |
| Formato de pesos | GGUF (f16); tambien ONNX y PyTorch en el modelo base |
| Frecuencia de salida | 24 kHz por defecto; 48 kHz opcional con DongLao-AudioSR |
| Tamano del repo | 0,1 GB (77 MiB el fichero GGUF) |
| Libreria | donglaotts |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo sigue un esquema student-teacher: el student (28,6 M de parametros) es la variante por defecto, optimizada para inferencia rapida en CPU, mientras que el teacher se reserva para la maxima calidad. La model card no detalla la arquitectura interna (transformer, codec de audio, etc.), por lo que este dato figura como no disponible. La clonacion de voz se realiza mediante un encoder de voz independiente (VoiceEncoder, en ONNX, ~312 MiB) que codifica un audio de referencia de hasta 5 segundos en una matriz de embeddings de forma [num_frames, 64].

El entrenamiento se realizo sobre dos datasets publicados por el autor: DongLaoAudio-Vi-5000h (5000 horas de vietnamita) y DongLaoAudio-Vi-En-2000h (2000 horas de vietnamita-ingles). No se especifica en la informacion disponible el numero total de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card referencia varios articulos de arXiv (2509.06926, 2306.06546, 2505.18825, 2406.11838, 2104.09864, 2505.16932, 2506.04152) que probablemente documentan los componentes tecnicos, aunque no se detalla su correspondencia con cada modulo.

## Capacidades

- Sintesis de texto a voz en vietnamita, ingles y frases mixtas vi-en (code-switching).
- Clonacion de voz zero-shot a partir de un audio de referencia de 3-10 segundos (se usa hasta 5 s, cortado en el ultimo silencio).
- Streaming con tiempo hasta el primer audio (TTFA) inferior a 50 ms.
- Inferencia en CPU sin GPU, con runtime C++ nativo (sin Python en ejecucion).
- 655 voces sinteticas predefinidas incluidas en el paquete `donglaotts`, sin necesidad de grabar muestras.
- Salida a 24 kHz por defecto y 48 kHz opcional mediante DongLao-AudioSR.
- Soporte de formatos de entrada de audio wav, flac, ogg y mp3 para la referencia de voz.
- API Python (`CppTTS`), CLI (`dtts_cli`), REST API y interfaz web en el repositorio del proyecto.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de vision o audio de entrada mas alla de la referencia de voz.

## Casos de uso

- Atencion al cliente automatizada en vietnamita e ingles: el modelo puede generar respuestas habladas con una voz corporativa clonada a partir de una muestra de 5 segundos, manteniendo coherencia de timbre en conversaciones multi-turno y gestionando frases mixtas vi-en frecuentes en entornos bilingues.
- Audiolibros y narracion de contenidos: con 655 voces predefinidas y clonacion zero-shot, permite narrar textos largos con una voz consistente sin entrenamiento adicional, y el modo streaming con TTFA < 50 ms facilita la reproduccion progresiva.
- Asistentes de voz embebidos en dispositivos sin GPU: al ejecutarse en CPU con 87-178 MiB de RAM en GGUF, es adecuado para raspberry pi, routers o dispositivos IoT que necesiten TTS local sin conexion.
- Generacion de locuciones para videojuegos y aplicaciones: la clonacion de voz permite asignar timbres distintos a personajes a partir de muestras cortas, y el code-switching vi-en cubre dialogos con prestamos del ingles.
- Accesibilidad y lectura de pantalla: integrado en aplicaciones de lectura para personas con discapacidad visual, con latencia baja y consumo de memoria reducido que no compite con el resto de procesos del sistema.
- Prototipado rapido de interfaces de voz: la API REST y la interfaz web del repositorio permiten montar un servicio TTS en local en minutos, util para validar productos de voz antes de invertir en infraestructura GPU.
- Doblaje y localizacion de contenido vi-en: la capacidad de mantener la voz del hablante original mientras se cambia el idioma de la frase resulta util en material formativo o corporativo bilingue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye mediciones de velocidad y consumo, resumidas a continuacion:

| Metrica | Valor |
|---|---|
| Parametros del student | 28,6 M |
| TTFA en streaming | < 50 ms |
| Velocidad en CPU (4 hilos) | ~18-28x tiempo real |
| RAM en GGUF | 87-178 MiB |
| RAM en ONNX | ~430 MiB |
| Tamano del fichero GGUF f16 | 77 MiB |
| Tiempo de codificacion de voz | ~0,55 s |

No se aportan metricas de calidad subjetiva (MOS) ni comparativas numericas con otros sistemas TTS.

## Requisitos de hardware

- VRAM: no requiere GPU; en CPU consume 87-178 MiB de RAM con GGUF y ~430 MiB con ONNX.
- GPU recomendadas: no aplica para la variante GGUF; el modelo base admite ejecucion en GPU, pero no se especifican modelos concretos.
- Cabe en cualquier GPU consumer y en CPU de gama baja; el cuello de botella es el numero de hilos de CPU (las mediciones usan 4 hilos).
- Opciones de despliegue: runtime C++ nativo `libdtts_c.so` (compilado con cmake y C++17), paquete `donglaotts[onnx]`, CLI `dtts_cli`, API REST y interfaz web del repositorio.
- Latencia y throughput: TTFA < 50 ms en streaming y 18-28x tiempo real en CPU con 4 hilos, segun las mediciones del autor.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. La siguiente tabla recoge solo los datos conocidos de este modelo; el resto de celdas figura como no disponible.

| Modelo | Parametros | Contexto/referencia | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DongLao-TTS v1 (GGUF f16) | 28,6 M (student) / 39,75 M totales | ~5 s de audio de referencia | vi, en, vi-en | MIT | Hugging Face + GitHub |
| Alternativas TTS zero-shot | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al entrenarse sobre 7000 horas de audio vi-en, es probable que el rendimiento fuera de esos idiomas sea deficiente, aunque no se cuantifica.
- Riesgo de alucinacion en TTS: no se aportan metricas de fidelidad textual ni de inteligibilidad; la calidad depende en gran medida de la muestra de referencia.
- La muestra de referencia debe ser limpia (un solo hablante, sin ruido ni reverb); el ruido de la muestra se transfiere a la voz generada.
- La referencia se limita a unos 5 segundos; no se especifica comportamiento con voces muy distintas a las del entrenamiento.
- La licencia MIT permite uso comercial, pero el autor advierte de usar unicamente voces de personas que hayan dado su consentimiento; no se detallan restricciones adicionales de uso responsable.
- El encoder de voz no esta incluido en el fichero GGUF: para clonar voces propias hay que descargar los 3 ficheros ONNX del encoder (~312 MiB) y usar `donglaotts[onnx]`.
- La variante GGUF f16 requiere compilar el runtime C++ antes de usarla; no es un simple `pip install` para inferencia nativa.
- El modelo no dispone de tool calling, agentes ni capacidades multimodales; es exclusivamente TTS.

## Enlaces

- Hugging Face: https://huggingface.co/DongLao/DongLao-TTS-v1-f16-gguf
- Modelo base: https://huggingface.co/DongLao/DongLao-TTS-v1
- Variante ONNX: https://huggingface.co/DongLao/DongLao-TTS-v1-onnx
- Repositorio GitHub: https://github.com/DongLaoAI/donglao-tts
- Dataset vietnamita: https://huggingface.co/datasets/DongLao/DongLaoAudio-Vi-5000h
- Dataset vi-en: https://huggingface.co/datasets/DongLao/DongLaoAudio-Vi-En-2000h
- Articulos referenciados: arXiv 2509.06926, 2306.06546, 2505.18825, 2406.11838, 2104.09864, 2505.16932, 2506.04152
