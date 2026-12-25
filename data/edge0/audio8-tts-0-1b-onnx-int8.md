# Edge0/audio8-TTS-0.1B-ONNX-INT8

## Resumen

Audio8 TTS Preview 0.1B ONNX INT8 es la versión cuantizada a INT8 y empaquetada en ONNX Runtime del modelo de síntesis de voz Audio8 TTS Preview 0.1B, desarrollado por el equipo Audio8 (distribuido en este repositorio por Edge0). Resuelve un problema muy concreto: ofrecer text-to-speech multilingüe con clonación de voz zero-shot en un entorno de inferencia puramente CPU, sin dependencias de PyTorch ni CUDA y con un consumo de memoria en torno a 0,6 GB.

El modelo base tiene aproximadamente 100 millones de parámetros (excluyendo el códec de audio) y emplea una arquitectura DualAR inspirada en Fish Audio S2 Pro: un slow AR híbrido Falcon-H1 (atención + Mamba) que predice un token semántico por frame de audio, y un fast AR de 4 capas que predice los codebooks del códec condicionado por el estado oculto del slow AR. El códec neuronal opera a 44,1 kHz con 2.048 muestras por frame (unas 21,5 frames/s) y 10 codebooks de 4.096 entradas cada uno.

Su relevancia ahora radica en que demuestra que un TTS de calidad con clonación de voz puede desplegarse en hardware modesto (CPU, incluso dispositivos tipo Jetson o portátiles), con una latencia declarada de unos 19 ms por token del slow AR y 8 ms por frame del fast AR en un host de 8 hilos. Soporta 11 idiomas (cantonés, chino, neerlandés, inglés, francés, alemán, italiano, japonés, coreano, polaco y español) y se distribuye bajo la licencia comunitaria Audio8 Community License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DualAR (slow AR híbrido Falcon-H1 con atención + Mamba; fast AR de 4 capas) + códec neuronal |
| Parametros totales | ~100 M (excluyendo el códec) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 2.048 posiciones empaquetadas de texto/audio |
| Tipos de cuantizacion | INT8 (slow/fast AR, cuantización dinámica de activaciones con `MatMulInteger`); códec en FP16; salida de waveform en FP32 |
| Idiomas soportados | yue (cantonés), zh, nl, en, fr, de, it, ja, ko, pl, es |
| Licencia | Audio8 Community License v1.0 (`audio8-community-license-v1.0`) |
| Formato de pesos | ONNX (runtime: onnxruntime, `CPUExecutionProvider`) |
| Pipeline | text-to-speech |
| Modelo base | Audio8/Audio8-TTS-Preview-0.1b |
| Tamano del repo | ~0,9 GB (modelo online ~0,6 GB; repo completo ~1,0 GB con el encoder de registro de voces) |
| Muestreo de audio | 44,1 kHz mono, FP32 |

## Arquitectura y entrenamiento

Audio8 TTS usa una arquitectura DualAR inspirada en Fish Audio S2 Pro. El slow AR es un modelo híbrido Falcon-H1 de 24 capas y anchura 512, con 8 cabezas de atención, 2 KV heads y Mamba con `d_state` 64; predice un token semántico por frame de audio. El fast AR, de 4 capas y anchura 512, predice los codebooks del códec (10 codebooks de 4.096 entradas) condicionado por el estado oculto del slow AR y los codebooks previos. El códec neuronal trabaja a 44,1 kHz con 2.048 muestras por frame (~21,5 frames/s).

La exportación a ONNX se organiza como grafo recurrente por token (slow AR) con los estados de atención y Mamba pasados explícitamente, lo que reduce el coste computacional en CPU. La cuantización INT8 usa cuantización dinámica de activaciones (`MatMulInteger`). El diseño de exportación por token (interfaz recurrente apilada, atención de prefijo válido) y la estrategia de cuantización INT8 se adaptaron de la conversión comunitaria `Masterx/Audio8-TTS-Preview-0.1B-ONNX-INT8`, aunque los grafos y el tooling son producidos de forma independiente por el equipo Audio8 a partir del checkpoint oficial.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) multilingüe en 11 idiomas: cantonés, chino, neerlandés, inglés, francés, alemán, italiano, japonés, coreano, polaco y español.
- Clonación de voz zero-shot mediante un encoder FP16 incluido para registrar voces de referencia y reutilizarlas como perfiles locales.
- Inferencia nativa en CPU con ONNX Runtime (`CPUExecutionProvider`), sin requisito de CUDA.
- Runtime ligero: sin dependencias de PyTorch, Transformers ni Hugging Face Hub tras la descarga.
- Servicio local: CLI, interfaz web, API HTTP, streaming PCM y endpoint compatible con OpenAI.
- Salida de audio a 44,1 kHz mono en FP32.
- Códec neuronal con 10 codebooks de 4.096 entradas por frame.
- No se mencionan capacidades de tool calling, agentes, visión ni audio de entrada (ASR); el modelo es exclusivamente TTS.

## Casos de uso

- Atención al cliente automatizada: generación de respuestas de voz en tiempo real en varios idiomas con una voz de marca consistente, usando la clonación zero-shot para registrar una voz corporativa y el endpoint compatible con OpenAI para integrarlo en el backend existente.
- Audiolibros y narración de contenidos: conversión de texto largo a voz natural a 44,1 kHz con voces personalizadas; la ventana de 2.048 posiciones empaquetadas de texto/audio permite procesar fragmentos de narración sin fragmentar en exceso.
- Asistentes de voz en dispositivos edge: despliegue en CPU (portátiles, Jetson, Raspberry Pi de gama alta) gracias a los ~0,6 GB de memoria en runtime y la latencia de ~19 ms por token del slow AR, sin GPU ni CUDA.
- Accesibilidad: lectura en voz alta de contenido web o documentos para usuarios con discapacidad visual, con soporte multilingüe para comunidades con varios idiomas (incluido cantonés y chino).
- Doblaje y localización de vídeo: generación de pistas de voz en 11 idiomas con clonación de la voz del hablante original para mantener la identidad vocal en cada idioma.
- Sistemas de megafonía y avisos automatizados: anuncios dinámicos en transporte, comercio o industria, donde el bajo consumo de memoria y la inferencia en CPU permiten ejecutar el TTS en el propio dispositivo sin depender de la nube.
- Prototipado de interfaces conversacionales: integración rápida en demos y pruebas de concepto mediante el streaming PCM y la API HTTP incluidos, sin montar infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados son de latencia en CPU (host de 8 hilos): aproximadamente 19 ms por token del slow AR, 8 ms por frame del fast AR y ~19 ms por token de prompt en el prefill inicial. La memoria en runtime es de unos 0,6 GB tras cargar las sesiones online.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU con ONNX Runtime `CPUExecutionProvider`.
- Memoria RAM: ~0,6 GB en runtime con las sesiones online (slow AR, fast AR y decoder del códec); el repositorio completo con el encoder de registro de voces ocupa ~1,0 GB.
- GPU: no requerida. No se documenta soporte GPU en esta versión.
- CPU: el rendimiento de referencia se midió en un host de 8 hilos; se recomienda una CPU multinúcleo moderna.
- Plataformas probadas: macOS arm64 y Linux x86_64. En dispositivos como Jetson pueden ser necesarios wheels específicos de ONNX Runtime.
- Despliegue: ONNX Runtime (Python 3.10 o superior), con CLI, interfaz web, API HTTP, streaming PCM y endpoint compatible con OpenAI incluidos en el repositorio `Audio8_TTS/onnx_runtime_0_1b_int8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~19 ms por token del slow AR, ~8 ms por frame del fast AR y ~19 ms por token de prompt en el prefill (host de 8 hilos).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Audio8 TTS Preview 0.1B ONNX INT8 | ~100 M (sin códec) | 2.048 posiciones texto/audio | TTS multilingüe + clonación zero-shot, CPU ONNX | Audio8 Community License v1.0 | Hugging Face (este repo) |
| Audio8 TTS Preview 0.1B (base) | ~100 M (sin códec) | 2.048 posiciones texto/audio | TTS multilingüe + clonación zero-shot, checkpoint original | Audio8 Community License v1.0 | Hugging Face (`Audio8/Audio8-TTS-Preview-0.1b`) |
| Masterx/Audio8-TTS-Preview-0.1B-ONNX-INT8 | ~100 M (sin códec) | no disponible | Conversión comunitaria a ONNX INT8 del 0.1B | no disponible | Hugging Face (conversión comunitaria) |
| Fish Audio S2 Pro | no disponible | no disponible | TTS con arquitectura DualAR (referencia de diseño) | no disponible | GitHub (`fishaudio/fish-speech`) |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Estado preview: la cobertura de idiomas es intencionadamente limitada en esta versión; se recomienda usar uno de los 11 idiomas soportados. La cobertura multilingüe más amplia y los dialectos chinos están planificados para versiones futuras.
- La licencia es la Audio8 Community License v1.0 (no es Apache 2.0 ni MIT); deben revisarse sus términos antes de cualquier uso comercial.
- El repositorio contiene solo los archivos del modelo: la inferencia, el servicio de streaming y el código de registro de voces viven en el repositorio de GitHub `Audio8_TTS/onnx_runtime_0_1b_int8`. El directorio antiguo `onnx_runtime/` apunta a grafos INT4 de 0.6B incompatibles y no debe usarse con este modelo.
- La exportación ONNX y la cuantización INT8 se adaptaron de una conversión comunitaria (`Masterx/Audio8-TTS-Preview-0.1B-ONNX-INT8`); los grafos son producidos de forma independiente, pero conviene verificar compatibilidad si se mezclan artefactos.
- El consumo real de memoria varía según la plataforma y el comportamiento del allocator.
- Solo se ha probado en macOS arm64 y Linux x86_64; en otras plataformas (Jetson, Windows) pueden requerirse wheels específicos de ONNX Runtime.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluación de calidad de voz en la información disponible.
- El modelo es solo TTS (texto a audio); no incluye reconocimiento de voz ni capacidades multimodales de entrada.
- El contexto está limitado a 2.048 posiciones empaquetadas de texto/audio, lo que condiciona la longitud máxima de síntesis por pasada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Edge0/audio8-TTS-0.1B-ONNX-INT8
- Modelo base: https://huggingface.co/Audio8/Audio8-TTS-Preview-0.1b
- Licencia: https://huggingface.co/Edge0/audio8-TTS-0.1B-ONNX-INT8/blob/main/LICENSE
- Repositorio GitHub (código de inferencia ONNX Runtime 0.1B INT8): https://github.com/Audio8-AI/Audio8_TTS/tree/master/onnx_runtime_0_1b_int8
- Repositorio GitHub principal: https://github.com/Audio8-AI/Audio8_TTS
- Demo: https://audio8-ai.github.io/Audio8_TTS/0.1B/
- Web de Edge0: https://edge0.ai/
- ONNX Runtime: https://onnxruntime.ai/
- Conversión comunitaria de referencia: https://huggingface.co/Masterx/Audio8-TTS-Preview-0.1B-ONNX-INT8
- Fish Audio S2 Pro (arquitectura de referencia): https://github.com/fishaudio/fish-speech
