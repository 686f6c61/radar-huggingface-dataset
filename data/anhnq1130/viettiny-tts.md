# anhnq1130/VietTiny-TTS

## Resumen
VietTiny-TTS es un modelo de síntesis de voz (text-to-speech) bilingüe vietnamita-inglés desarrollado por anhnq1130, con tan solo 5,8 millones de parámetros y 6,1 MB en su versión cuantizada. Deriva por ajuste fino de KingNish/Chotu-TTS-v0.3 y está optimizado para ejecutarse sin conexión y únicamente con CPU, lo que lo sitúa en la categoría de TTS de borde (edge).

Su propuesta de valor es el equilibrio entre tamaño mínima y velocidad de síntesis: según los datos del autor, alcanza aproximadamente 70 a 87 veces la velocidad de reproducción en tiempo real en CPU de escritorio, con salida en streaming y una latencia de primer audio de unos 10-11 ms. Incluye 24 voces con acentos del norte, centro y sur de Vietnam, además de soporte para frases que mezclan vietnamita e inglés.

Es relevante ahora porque las alternativas de TTS de calidad suelen requerir GPU y modelos de cientos de megabytes o varios gigabytes, mientras que este modelo cabe en 6,1 MB y se ha validado en tiempo de ejecución variados: Python, C++, Rust, Node.js, WebAssembly, WebGPU, CUDA y sherpa-onnx, incluido un tablet Android con Snapdragon 685 de 4 GB de RAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS neuronal derivado por ajuste fino de KingNish/Chotu-TTS-v0.3 (detalle arquitectónico interno no disponible) |
| Parámetros totales | 5,8 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de TTS, no de texto) |
| Tipos de cuantización | INT8 (por defecto, 4,97 MB), FP32 (19,2 MB) y ONNX combinado para sherpa-onnx (6,22 MB) |
| Idiomas soportados | Vietnamita (vi) e inglés (en), incluido texto mixto vi-en |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8 y fp32), PyTorch (.pt), sherpa-onnx; vocabulario en vocab.json y voces en carpeta voices/ |

## Arquitectura y entrenamiento
El modelo se presenta como un ajuste fino de KingNish/Chotu-TTS-v0.3, un modelo base de TTS. La ficha no detalla la arquitectura interna (por ejemplo, si es un transformer encoder-decoder o un modelo acústico con vocoder separado), ni el número de capas, dimensionalidad o mecanismo de atención. Consta de dos artefactos ONNX: un modelo principal (4,97 MB en INT8, 19,2 MB en FP32) y un modelo de ritmo (viettiny_rhythm.onnx, 1,16 MB) que se describe como obligatorio, lo que indica que la duración y la prosodia se controlan mediante un componente dedicado.

No se ha publicado información sobre el número de tokens o horas de audio de entrenamiento, la composición del corpus, el uso de RLHF o DPO, ni sobre técnicas como decodificación especulativa o atención lineal. La salida es audio mono a 24 kHz en float32, con soporte de síntesis en streaming por fragmentos. Se ofrece un checkpoint PyTorch (viettiny.pt, 23,5 MB) destinado a entrenamiento adicional.

## Capacidades
- Síntesis de voz en vietnamita e inglés, incluyendo oraciones mixtas vietnamita-inglés.
- 24 voces expresivas con acentos del norte, centro y sur de Vietnam; se documentan al menos los identificadores truc_ly, ngoc_huyen, hai_dang, adam_bua, thien_minh, mai_anh y thien_tam_duc.
- Síntesis a 24 kHz, mono, en float32.
- Salida en streaming con reproducción inmediata (método stream que devuelve fragmentos).
- Control de ritmo y duración mediante el modelo de ritmo viettiny_rhythm.onnx.
- Ejecución offline en CPU y también en navegador mediante WebAssembly y WebGPU.
- Integración con sherpa-onnx mediante el paquete combinado.
- No se documenta soporte de clonación de voz, control de emociones granulares, tool calling ni capacidades multimodales.

## Casos de uso
- Lectura por voz en aplicaciones móviles sin conexión: con 6,1 MB en INT8 y 66 ms de latencia de primer audio en un tablet Android con Snapdragon 685, el modelo puede narrar noticias o interfaz de usuario sin consumir datos ni batería de más.
- Asistentes de voz de borde en dispositivos embebidos: con un tamaño de 4,97 MB y ejecución en C++ o Rust a 4 hilos, cabe en microcontroladores de gama alta y Raspberry Pi, permitiendo respuestas habladas en vietnamita con latencia de decenas de milisegundos.
- Aplicaciones web interactivas con reproducción en streaming: mediante WebAssembly (45x tiempo real a 4 hilos) o WebGPU (27x), se puede ofrecer retroalimentación por voz en el navegador sin servidor ni GPU.
- Atención al cliente en vietnamita: las 24 voces con acentos regionales permiten asignar timbres coherentes a perfiles de usuario o regiones, y la velocidad de síntesis (hasta 133x con CUDA) facilita atender llamadas concurrentes en servicios telefónicos.
- Educación de idiomas: la capacidad bilingüe mixta vietnamita-inglés permite generar ejemplos de pronunciación y diálogos de práctica en ambos idiomas desde una sola voz consistente.
- Accesibilidad y lectura de contenido: transcripción de artículos, correos o mensajes en vietnamita e inglés para usuarios con discapacidad visual, impulsada localmente en dispositivos de escritorio o portátiles sin GPU.
- Doblaje y generación de contenido en lote: gracias a la velocidad por encima de 100x tiempo real en CPU y CUDA, se puede sintetizar horas de audio de guiones en pocos minutos, eligiendo entre voces del norte, centro y sur.
- Integración en pipelines de voz sobre sherpa-onnx: el paquete combinado de 6,22 MB se ejecuta a 106x tiempo real en CPU de escritorio a 4 hilos, adecuado para sistemas embebidos de reconocimiento y síntesis de voz.

## Benchmarks y rendimiento
El modelo card incluye mediciones de rendimiento por runtime, no benchmarks de calidad de voz como MOS o CER.

**Escritorio (Intel Core i5-14400F, RTX 4060 Ti):**

| Runtime | Primer audio | 14 s de voz | Velocidad vs. tiempo real |
|---|---:|---:|---:|
| Python, 4 hilos | 10 ms | 161 ms | 87x |
| C++, 4 hilos | 11 ms | 163 ms | 86x |
| Rust, 4 hilos | 11 ms | 164 ms | 85x |
| Node.js, 2 hilos | 10 ms | 206 ms | 68x |
| sherpa-onnx, 4 hilos | 54 ms | 127 ms | 106x |
| WebAssembly, 1 hilo | 27 ms | 752 ms | 19x |
| WebAssembly, 4 hilos | 14 ms | 310 ms | 45x |
| WebGPU | 152 ms | 528 ms | 27x |
| CUDA | 11 ms | 106 ms | 133x |

**Tablet Android (Snapdragon 685, 4 GB RAM):**

| Runtime | Primer audio | 14 s de voz | Velocidad vs. tiempo real |
|---|---:|---:|---:|
| C++, 1 hilo | 76 ms | 2,15 s | 6,5x |
| C++, 2 hilos | 64 ms | 1,38 s | 10x |
| WebAssembly, 1 hilo | 190 ms | 5,75 s | 2,4x |
| WebAssembly, 4 hilos | 95 ms | 2,91 s | 4,8x |

El primer audio se midió sobre un pasaje de 6 segundos; WebAssembly y WebGPU se evaluaron en Chrome. No se han publicado resultados de benchmarks de calidad (por ejemplo, MOS, CMOS o tasas de error de pronunciación) en la información disponible.

## Requisitos de hardware
- VRAM estimada: 0 GB en la mayoría de despliegues, ya que el modelo está diseñado para CPU; con CUDA el uso de GPU es mínimo, pero no se especifica la cifra.
- GPU recomendadas: no se indica una recomendación concreta; el autor midió con RTX 4060 Ti (CUDA a 133x tiempo real), pero el modelo no requiere GPU.
- Cabe en GPU de consumo: sí, aunque no es necesario; también cabe en CPU doméstica y tablet Android.
- Opciones de despliegue: Python, C++, Rust, Node.js, WebAssembly, WebGPU, CUDA y sherpa-onnx; no se documentan vLLM, llama.cpp ni TGI (no son aplicables a TTS).
- Latencia y throughput: primer audio de 10-11 ms en escritorio con Python, C++, Rust o CUDA; 14 s de voz en 106-206 ms según runtime; en tablet Android de gama media, 64-76 ms de primer audio y 1,38-2,15 s para 14 s de voz en C++.
- Almacenamiento: 4,97 MB (INT8) más 1,16 MB (ritmo); 19,2 MB la versión FP32; 6,22 MB el paquete de sherpa-onnx.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Tamaño en disco | Ejecución en CPU |
|---|---|---|---|---|---|
| VietTiny-TTS | 5,8 M | vi, en | Apache 2.0 | 6,1 MB (INT8) | Sí, 68-133x tiempo real |
| KingNish/Chotu-TTS-v0.3 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Piper | no disponible en la información proporcionada | multilingüe (incluye vi) | MIT (habitual en Piper, no verificado en esta ficha) | decenas de MB por voz | Sí |
| Coqui XTTS-v2 | ~470 M | multilingüe | Coqui Public Model License (no comercial para algunos usos) | >1 GB | Sí, pero lento |

La comparación conotros modelos TTS se limita a lo que se puede verificar; VietTiny-TTS destaca por su tamaño (6,1 MB) y su velocidad en CPU, aunque se desconoce su calidad subjetiva frente a Piper o XTTS-v2 por falta de benchmarks publicados.

## Limitaciones y advertencias
- No se publican métricas de calidad de síntesis (MOS, inteligibilidad, naturalidad), por lo que la calidad auditiva no se puede verificar con datos.
- Sesgos: las 24 voces pertenecen a un conjunto limitado de hablantes; no se conoce la diversidad de edad, género o acentos representados más allá de las categorías norte, centro y sur.
- Riesgo de errores de pronunciación o prosodia en nombres propios, siglas, palabras extranjeras fuera de vietnamita e inglés y texto con caracteres especiales; no se documentan evaluaciones de error de pronunciación.
- Limitación de idioma: solo vietnamita e inglés; el uso de otros idiomas no está soportado explícitamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero el modelo base KingNish/Chotu-TTS-v0.3 podría tener condiciones propias que no se detallan; conviene verificar la licencia del modelo base antes de uso comercial.
- En producción: no se documenta soporte de clonación de voz ni control fino de emoción o estilo, lo que limita personalización; las mediciones de rendimiento provienen del autor y no de evaluación independiente.
- El modelo requiere siempre el archivo de ritmo (viettiny_rhythm.onnx); desplegarlo sin él no funcionará.
- La integración con sherpa-onnx y otros runtimes está documentada en vietnamita, lo que puede dificultar su adopción por parte de desarrolladores que no dominen el idioma.

## Enlaces
- Hugging Face: https://huggingface.co/anhnq1130/VietTiny-TTS
- Demo en navegador: https://huggingface.co/spaces/anhnq1130/VietTiny-TTS
- Página con 24 voces de muestra: https://quzanh1130.github.io/VietTiny-TTS/
- Repositorio GitHub: https://github.com/quzanh1130/VietTiny-TTS
- Documentación de integración (en vietnamita): https://github.com/quzanh1130/VietTiny-TTS/blob/main/docs/INTEGRATION.md
- Vídeo de demostración: https://huggingface.co/anhnq1130/VietTiny-TTS/resolve/main/samples/viettiny_v0.6.mp4
- Modelo base: https://huggingface.co/KingNish/Chotu-TTS-v0.3
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
