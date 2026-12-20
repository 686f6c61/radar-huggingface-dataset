# DongLao/DongLao-TTS-v1-q8_0-gguf

## Resumen

DongLao-TTS-v1-q8_0-gguf es una cuantización GGUF en formato q8_0 del modelo de síntesis de voz DongLao-TTS-v1, desarrollado por DongLao. Se trata de un sistema text-to-speech con clonación de voz zero-shot: a partir de una grabación de referencia de unos 5 segundos es capaz de sintetizar voz con el timbre de esa persona sin reentrenamiento. Soporta vietnamita, inglés y mezcla de ambos idiomas dentro de una misma frase (code-switching).

La relevancia de esta versión concreta reside en su eficiencia: el modelo student tiene 28,6 millones de parámetros y esta cuantización q8_0 ocupa unos 60 MiB, con un runtime C++ que se ejecuta en CPU sin necesidad de Python ni PyTorch en tiempo de inferencia. El autor reporta un TTFA (time to first audio) inferior a 50 ms en modo streaming y una velocidad de 18 a 28 veces tiempo real sobre 4 hilos de CPU, con un consumo de RAM de entre 87 y 178 MiB.

El modelo está orientado a despliegues ligeros, aplicaciones en tiempo real y entornos sin GPU, y se distribuye bajo licencia MIT. Existe también una variante teacher de mayor calidad y versiones ONNX para quienes prefieran no compilar el runtime C++.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone q8_0 con flow head y decoder en f16 (arquitectura TTS no detallada en la información disponible) |
| Parámetros totales | 39.750.594 (metadatos del Hub); el modelo student se describe con 28,6 M de parámetros |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | q8_0 (backbone), f16 (flow head y decoder) |
| Idiomas soportados | Vietnamita (vi), inglés (en) y code-switching vi-en |
| Licencia | MIT |
| Formato de pesos | GGUF (student-q8_0.gguf) y phonemes.json; el encoder de voz se distribuye aparte en ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del backbone más allá de indicar que se trata de un modelo TTS con backbone cuantizado en q8_0 y flow head y decoder en f16. El modelo se ofrece en dos variantes: student (28,6 M de parámetros, ligero y rápido, usado por defecto) y teacher (mayor calidad). El pipeline incluye un encoder de voz separado (`VoiceEncoder`) que codifica la grabación de referencia en un tensor de forma [nº de frames, 64] y que no está incluido en el archivo GGUF.

El entrenamiento se realizó sobre dos datasets propios: DongLaoAudio-Vi-5000h (5000 horas de vietnamita) y DongLaoAudio-Vi-En-2000h (2000 horas de vietnamita e inglés). La model card referencia varios papers en arXiv (2509.06926, 2306.06546, 2505.18825, 2406.11838, 2104.09864, 2505.16932, 2506.04152), aunque no se especifica en la información disponible qué componente técnico corresponde a cada uno. No se detallan datos sobre RLHF, DPO ni composición exacta del dataset.

## Capacidades

- Síntesis de voz (text-to-speech) en vietnamita e inglés.
- Clonación de voz zero-shot a partir de una grabación de referencia de 3 a 10 segundos (se usan hasta 5 segundos, cortados en el punto de pausa más cercano).
- Code-switching: frases que mezclan vietnamita e inglés dentro de la misma oración.
- Streaming con TTFA inferior a 50 ms.
- 655 voces integradas de fábrica (voces sintéticas, no personas reales), identificadas por id (por ejemplo, `bich-tinh`).
- Salida de audio a 24 kHz por defecto; opción de 48 kHz mediante el módulo adicional DongLao-AudioSR en CPU.
- Ejecución en CPU mediante runtime C++ sin Python ni PyTorch en inferencia, y también en GPU.
- Soporte de formatos de entrada de audio para la referencia: wav, flac, ogg y mp3.
- No se mencionan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Atención al cliente automatizada: el modelo puede generar respuestas habladas en vietnamita e inglés con una voz consistente, usando una de las 655 voces integradas o una voz clonada con consentimiento, y con TTFA inferior a 50 ms para respuestas percibidas como instantáneas.
- Asistentes de voz en dispositivos sin GPU: al ejecutarse en CPU con 87-178 MiB de RAM en GGUF y a 18-28 veces tiempo real, es adecuado para raspberry pi, routers o terminales embebidos donde no hay acelerador.
- Lectura de notificaciones y avisos en aplicaciones móviles o de escritorio: la latencia baja y el tamaño de 60 MiB permiten integrarlo en apps que necesitan leer texto dinámico sin depender de servicios en la nube.
- Contenido educativo y e-learning: generación de locuciones en vietnamita e inglés con una voz concreta para cursos, manteniendo consistencia de timbre mediante un voice prompt guardado en `voice.npy`.
- Doblaje y preproducción de audio: clonación de la voz de un actor o presentador (con su consentimiento) para generar borradores de locución antes de la grabación final.
- Sistemas de megafonía y anuncios en comercios: frases mixtas vi-en como "Xin chào, let's start the meeting at nine" se sintetizan de forma natural, útil en entornos bilingües.
- Integración en pipelines de CI/CD o servidores REST: el repositorio incluye REST API y giao diện web, y el runtime C++ se puede compilar una vez y reutilizar en servicios ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento reportados por el autor son de velocidad y consumo: TTFA inferior a 50 ms en streaming, 18-28 veces tiempo real sobre 4 hilos de CPU, y 87-178 MiB de RAM en GGUF (frente a unos 430 MiB en ONNX). No se proporcionan métricas de calidad como MOS, WER ni comparaciones con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; el modelo GGUF ocupa unos 60 MiB en disco y consume 87-178 MiB de RAM. No se indica VRAM necesaria para ejecución en GPU.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que puede ejecutarse en GPU o CPU.
- Cabe en cualquier GPU consumer y en CPU sin aceleración; el caso de uso principal es CPU.
- Opciones de despliegue: runtime C++ propio (libdtts_c.so, compilado con cmake y C++17), paquete Python `donglaotts` con extra `[onnx]`, CLI `dtts_cli`, REST API y giao diện web incluidos en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFA < 50 ms en streaming; 18-28x tiempo real en 4 hilos de CPU (condiciones de medida detalladas en la sección "Tốc độ" de la model card, no incluidas en la información disponible).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas con otros sistemas TTS en la información proporcionada. Como referencia estructural, los sistemas TTS zero-shot comparables suelen ser de mayor tamaño (cientos de millones de parámetros) y requieren GPU, mientras que este modelo destaca por su tamaño reducido (28,6 M en student) y ejecución en CPU. No se ofrece una tabla comparativa con cifras porque no hay datos verificables en la información disponible.

## Limitaciones y advertencias

- Solo soporta vietnamita e inglés; no hay soporte declarado para otros idiomas.
- La calidad del clonado depende de la grabación de referencia: ruido, reverberación o música de fondo en la muestra se transfieren a la voz generada. Se recomienda grabación cercana al micrófono en sala silenciosa.
- La muestra de referencia debe contener una sola persona hablando y no tener silencios largos al inicio.
- Riesgo de uso indebido de la clonación de voz: el autor indica explícitamente que solo debe usarse la voz de personas que hayan dado su consentimiento. No se describe ningún mecanismo técnico de detección o marcas de agua.
- El encoder de voz no está incluido en el GGUF; para clonar voces propias hay que descargar aparte unos 312 MiB de archivos ONNX del repositorio DongLao/DongLao-TTS-v1-onnx.
- La salida por defecto es de 24 kHz; para 48 kHz se necesita el módulo adicional DongLao-AudioSR.
- No se han publicado métricas objetivas de calidad (MOS, WER) ni benchmarks en la información disponible, por lo que la evaluación de calidad debe hacerse mediante escucha directa.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones de los datasets de entrenamiento (DongLaoAudio-Vi-5000h y DongLaoAudio-Vi-En-2000h), cuyos términos no se detallan en la información disponible.
- El modelo se distribuye con librería propia (`donglaotts`) y runtime C++ propio; no es compatible directamente con ecosistemas estándar como llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/DongLao/DongLao-TTS-v1-q8_0-gguf
- Modelo base: https://huggingface.co/DongLao/DongLao-TTS-v1
- Versión ONNX (encoder de voz): https://huggingface.co/DongLao/DongLao-TTS-v1-onnx
- Repositorio de código: https://github.com/DongLaoAI/donglao-tts
- Dataset vietnamita: https://huggingface.co/datasets/DongLao/DongLaoAudio-Vi-5000h
- Dataset vietnamita-inglés: https://huggingface.co/datasets/DongLao/DongLaoAudio-Vi-En-2000h
- Papers referenciados en la model card: arXiv 2509.06926, 2306.06546, 2505.18825, 2406.11838, 2104.09864, 2505.16932, 2506.04152
