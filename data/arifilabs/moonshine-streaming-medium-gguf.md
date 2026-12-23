# ArifiLabs/Moonshine-Streaming-Medium-GGUF

## Resumen

Moonshine-Streaming-Medium-GGUF es la conversion a formato GGUF del modelo de reconocimiento automatico del habla (ASR) moonshine-ai/moonshine-streaming-medium, desarrollado originalmente por Useful Sensors / Moonshine AI y quantizado por ArifiLabs. Se trata de un modelo de 265.898.113 parametros (~266M) especializado en transcripcion de audio en ingles con capacidad de streaming, pensado para ejecutarse en local mediante el runtime nativo en C++20 llama-voice.cpp con backend ggml-vulkan.

El modelo resuelve el problema de la transcripcion de voz en tiempo real en dispositivos sin dependencia de Python ni de infraestructura cloud: los ficheros GGUF ocupan entre 199,9 MiB (Q5_0) y 282,1 MiB (Q8_0), lo que permite desplegarlo en equipos consumer con GPU integrada o discreta. La relevancia actual radica en su licencia MIT sobre los pesos y en el rendimiento reportado por el autor de la conversion: entre 30,4x y 36,3x tiempo real en Vulkan sobre un SER7, con paridad exacta de 0,00% de WER respecto al baseline C++ de referencia.

La arquitectura subyacente es un encoder Conformer con ventana deslizante y un decoder Transformer con partial-RoPE. El modelo esta restringido al idioma ingles y su pipeline en el Hub es automatic-speech-recognition.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Conformer con ventana deslizante + decoder Transformer con partial-RoPE |
| Parametros totales | 265.898.113 (~266M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (282,1 MiB) y Q5_0 (199,9 MiB) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (pesos); runtime y scripts de conversion MITNC-1.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo original es un sistema ASR de tipo encoder-decoder: un encoder Conformer con atencion de ventana deslizante que procesa el audio de forma incremental, adecuado para transcripcion en streaming, y un decoder Transformer con partial-RoPE que genera la secuencia de texto. La conversion de ArifiLabs preserva esta arquitectura en pesos GGUF compatibles con ggml-vulkan, con dos niveles de cuantizacion (Q8_0 y Q5_0) que segun el autor mantienen paridad de 0,00% de WER frente al baseline C++ de referencia.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo original empleo RLHF, DPO u otras tecnicas de alineacion. La innovacion destacable de esta publicacion es de ingenieria de runtime: implementacion nativa en C++20 sobre ggml-vulkan con decodificacion en streaming, reportada como 1,12x a 1,48x mas rapida que el baseline C++ de referencia (30,4x a 36,3x tiempo real en Vulkan sobre SER7) y 39,3x tiempo real en llama-voice.cpp v0.7.3 (110,2 ms para 4,34 s de audio, 0,0% WER).

## Capacidades

- Reconocimiento automatico del habla en ingles, con soporte de streaming (procesamiento incremental del audio).
- Transcripcion de ficheros de audio WAV mediante la CLI de llama-voice.cpp.
- Inferencia local en C++20 sin dependencias de Python.
- Aceleracion GPU via backend ggml-vulkan.
- No se reportan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes: es un modelo exclusivamente ASR.
- Capacidad multilingue: no disponible; el modelo solo soporta ingles.

## Casos de uso

- Subtitulado en tiempo real en local: el modelo procesa audio en streaming con arquitectura Conformer de ventana deslizante y alcanza entre 30,4x y 36,3x tiempo real en Vulkan, lo que permite generar subtitulos con margen amplio incluso en hardware consumer.
- Transcripcion de reuniones y notas de voz en escritorio: con 282,1 MiB en Q8_0 cabe en cualquier equipo y se ejecuta sin Python mediante llama-voice-cli, adecuado para entornos donde no se quiere enviar audio a la nube.
- Dictado por voz en aplicaciones de escritorio: la latencia de 110,2 ms para 4,34 s de audio en llama-voice.cpp v0.7.3 permite integrar dictado en editores y herramientas ofimaticas.
- Pipelines de accesibilidad para personas con discapacidad auditiva: transcripcion continua de audio en ingles con licencia MIT, sin coste por minuto ni dependencia de API externas.
- Procesamiento por lotes de grabaciones en ingles: el rendimiento de 30x-36x tiempo real reduce el tiempo de transcripcion de horas de audio a minutos en un solo equipo.
- Integracion en dispositivos embebidos o mini-PC con GPU integrada (el autor reporta pruebas sobre un SER7): el fichero Q5_0 de 199,9 MiB es viable en equipos de baja capacidad de memoria.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son los reportados por el autor de la conversion:

| Metrica | Valor | Condiciones |
|---|---|---|
| Velocidad relativa vs baseline C++ | 1,12x a 1,48x mas rapido | Runtime propio C++20 / ggml-vulkan |
| Throughput | 30,4x a 36,3x tiempo real | SER7, Vulkan |
| Throughput en llama-voice.cpp v0.7.3 | 39,3x tiempo real (110,2 ms / 4,34 s de audio) | GPU, +9% vs v0.7.2 |
| Paridad de WER | 0,00% | Frente al baseline C++ de referencia |
| WER en v0.7.3 | 0,0% | Memoria: 283 MiB Q8_0 con F16 KV cache |

No se han publicado resultados de benchmarks estandar (MLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se reportan valores absolutos de WER sobre corpus de referencia (LibriSpeech, etc.).

## Requisitos de hardware

- VRAM estimada: aproximadamente 283 MiB para el fichero Q8_0 con KV cache en F16 (dato del autor); el Q5_0 de 199,9 MiB requiere menos memoria.
- GPU recomendadas: el autor reporta pruebas en un mini-PC SER7 con GPU integrada y backend Vulkan; por el tamano, cualquier GPU con soporte Vulkan o CPU moderna es suficiente, incluidas RTX 4090, A100 o H100 sin aprovechar su capacidad.
- Cabe en cualquier GPU consumer, incluida GPU integrada, dado que el modelo completo ocupa menos de 300 MiB.
- Opciones de despliegue: llama-voice.cpp (runtime nativo C++20/ggml-vulkan, version verificada v0.7.3). No se menciona soporte en la informacion disponible para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 110,2 ms para 4,34 s de audio (39,3x tiempo real) en llama-voice.cpp v0.7.3 sobre GPU; 30,4x-36,3x tiempo real en Vulkan sobre SER7.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Throughput reportado | Notas |
|---|---|---|---|---|---|
| Moonshine-Streaming-Medium-GGUF | ~266M | Ingles | MIT | 30,4x-36,3x RT (Vulkan SER7); 39,3x RT (v0.7.3) | Streaming Conformer, 200-282 MiB |
| Cohere-Transcribe-2.0-Nano-GGUF | no disponible | 14 | no disponible | 56x-177x RT | Mas rapido y robusto en ruido lejano, segun el autor |

El autor de la conversion recomienda Moonshine-Streaming-Medium-GGUF cuando se necesita especificamente un Conformer en streaming en ingles con licencia MIT de 200-282 MiB, y Cohere-Transcribe-2.0-Nano-GGUF cuando priman la velocidad, el multilingue (14 idiomas) y la robustez frente a ruido de campo lejano. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para transcripcion multilingue.
- Es un modelo exclusivamente ASR: no genera texto libre, no hace razonamiento ni soporta tool calling.
- El autor indica que Cohere-Transcribe-2.0-Nano-GGUF es mas robusto frente a ruido de campo lejano; Moonshine Streaming Medium puede degradarse en esas condiciones, aunque no se aportan metricas concretas.
- Riesgo de alucinacion en transcripcion: no se reportan tasas de insercion de texto o errores en audio no verbal; deben validarse en el dominio de uso.
- Los pesos son MIT, pero el runtime llama-voice.cpp y los scripts de conversion son MITNC-1.0, con condiciones adicionales que deben revisarse antes de uso comercial del runtime.
- No se documenta la longitud de contexto ni la ventana maxima de audio procesable de forma continua.
- La cuantizacion Q5_0 reduce el tamano un 29% respecto a Q8_0, pero no se proporcionan datos de WER especificos para Q5_0 mas alla de la mencion de paridad del autor.
- El modelo tiene 0 likes y 1.130 descargas en el Hub en el momento de la consulta: es una publicacion reciente (creada el 2026-12-17) con validacion limitada por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/Moonshine-Streaming-Medium-GGUF
- Modelo base: https://huggingface.co/moonshine-ai/moonshine-streaming-medium
- Runtime llama-voice.cpp v0.7.3: https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space de demostracion: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Coleccion de GGUFs de voz: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
