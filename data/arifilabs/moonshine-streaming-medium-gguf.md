# ArifiLabs/Moonshine-Streaming-Medium-GGUF

## Resumen

Moonshine Streaming Medium (GGUF) es una cuantización en formato GGUF del modelo de reconocimiento automático de voz `moonshine-ai/moonshine-streaming-medium`, publicada por ArifiLabs. El modelo original, desarrollado por Useful Sensors / Moonshine AI, es un sistema de speech-to-text en inglés de aproximadamente 266 millones de parámetros con una arquitectura de codificador Conformer de ventana deslizante y decodificador Transformer con RoPE parcial, diseñado específicamente para transcripción en streaming con baja latencia.

El problema que resuelve es ofrecer ASR de alta precisión en inglés ejecutable en hardware modesto y sin dependencias de Python, gracias a la conversión a GGUF y al runtime nativo en C++20 `llama-voice.cpp` de ArifiLabs, que utiliza `ggml-vulkan` para aceleración por GPU. La relevancia actual radica en que permite desplegar transcripción en tiempo real en dispositivos de borde, portátiles o servidores sin GPU dedicada, con pesos de apenas 200-282 MiB y velocidades de 30x a 36x tiempo real en una GPU integrada.

El repositorio incluye dos cuantizaciones: `Q8_0` (282,1 MiB, recomendada por precisión) y `Q5_0` (199,9 MiB, más compacta), ambas con paridad exacta de WER (0,00%) respecto a la línea base en C++ de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador Conformer de ventana deslizante + decodificador Transformer con RoPE parcial |
| Parametros totales | 265.898.113 (~266 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de streaming por ventana deslizante) |
| Tipos de cuantizacion | Q8_0 (282,1 MiB) y Q5_0 (199,9 MiB) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT (pesos upstream); runtime y conversores bajo MITNC-1.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo original emplea un codificador Conformer de ventana deslizante, una variante del Transformer que combina auto-atención con convoluciones para capturar dependencias locales y globales en audio, optimizada para procesamiento incremental de flujo de audio. El decodificador es un Transformer con RoPE parcial (rotary position embeddings aplicados solo a una fracción de las dimensiones), lo que reduce el coste computacional manteniendo la modelización posicional. El conjunto suma unos 266 millones de parámetros.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La cuantización a GGUF fue realizada por ArifiLabs mediante scripts de conversión propios y recetas de cuantización documentadas en su repositorio `llama-voice.cpp`. La innovación destacable de esta ficha es la integración con el runtime nativo C++20 `llama-voice.cpp` con backend `ggml-vulkan`, que reporta una aceleración de 1,12x a 1,48x frente a la línea base C++ de referencia, alcanzando de 30,4x a 36,3x tiempo real en un SER7 con Vulkan, con paridad exacta de WER (0,00%).

## Capacidades

- Reconocimiento automático de voz (ASR) en inglés con soporte de streaming (procesamiento incremental de audio).
- Transcripción de audio a texto con precisión equivalente a la línea base en C++ (0,00% de diferencia de WER).
- Ejecución sin Python mediante CLI nativa (`llama-voice-cli`) en C++20.
- Aceleración por GPU vía `ggml-vulkan`.
- Descarga integrada de modelos verificados mediante checksums SHA-256.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de salida (es un modelo puramente ASR).

## Casos de uso

- Transcripción en tiempo real en dispositivos de borde: el modelo procesa audio en streaming con ventana deslizante y pesos de 200-282 MiB, lo que permite ejecutarlo en mini-PC, Raspberry Pi con GPU integrada o portátiles sin GPU dedicada para subtitulado en directo o dictado.
- Atención al cliente con voz: integrado en pipelines de telefonía o VoIP, transcribe llamadas en inglés con baja latencia (30x-36x tiempo real en hardware modesto) para alimentar sistemas de análisis de sentimiento o resumen posterior.
- Subtitulado automático de vídeo en inglés: el runtime C++20 sin dependencias de Python facilita su despliegue en servidores de transcodificación o en pipelines de edición de vídeo para generar subtítulos con marcas de tiempo.
- Dictado por voz en aplicaciones de escritorio: al ser un binario nativo con CLI, puede embeberse en herramientas de productividad o entornos de escritorio Linux/Windows sin instalar el stack de Python ni PyTorch.
- Transcripción de reuniones y notas: el soporte de streaming permite transcribir audio de micrófono en directo con consumo reducido de memoria (menos de 300 MiB de pesos), adecuado para aplicaciones de actas automáticas en inglés.
- Procesamiento por lotes en servidores sin GPU: con cuantización Q5_0 (199,9 MiB) y ejecución en CPU vía `ggml`, es viable transcribir archivos de audio en servidores de bajo coste o contenedores ligeros.
- Integración en sistemas de accesibilidad: transcripción en tiempo real para personas con discapacidad auditiva en entornos con hardware limitado, aprovechando la licencia MIT y la ausencia de dependencias pesadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento aportados por el autor son métricas de velocidad y paridad de precisión del runtime:

| Metrica | Valor |
|---|---|
| Aceleración vs. línea base C++ | 1,12x a 1,48x |
| Velocidad en SER7 con Vulkan | 30,4x a 36,3x tiempo real |
| Paridad de WER vs. referencia | 0,00% |
| Tamaño Q8_0 | 282,1 MiB |
| Tamaño Q5_0 | 199,9 MiB |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los pesos ocupan 282,1 MiB (Q8_0) o 199,9 MiB (Q5_0), más buffers de activación y contexto de audio.
- GPU recomendadas: cualquier GPU compatible con Vulkan, incluidas integradas (el autor reporta 30,4x-36,3x tiempo real en un SER7 con GPU integrada Vulkan). No se requieren A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con soporte Vulkan; también es viable en CPU pura mediante `ggml`.
- Opciones de despliegue: `llama-voice-cli` (runtime nativo C++20 de ArifiLabs con backend `ggml-vulkan`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al tratarse de un modelo ASR y no de un LLM.
- Latencia y throughput estimados: 30,4x a 36,3x tiempo real en SER7 con Vulkan (según el autor); no se proporcionan cifras de latencia absoluta en milisegundos ni throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|---|
| Moonshine Streaming Medium (GGUF) | ~266 M | No disponible (streaming) | Inglés | MIT | GGUF | 30,4x-36,3x RT en SER7 Vulkan; 0,00% WER parity |
| Cohere-Transcribe-2.0-Nano-GGUF (citado por el autor) | No disponible | No disponible | 14 idiomas | No disponible | GGUF | 56x-177x RT; mayor robustez a ruido lejano |
| moonshine-ai/moonshine-streaming-medium (original) | ~266 M | No disponible (streaming) | Inglés | MIT | No disponible (pesos originales) | Línea base C++ de referencia |

El propio autor recomienda elegir este modelo si se necesita un Conformer de streaming en inglés con licencia MIT y tamaño de 200-282 MiB, y sugiere `Cohere-Transcribe-2.0-Nano-GGUF` si se prioriza velocidad (56x-177x RT), cobertura de 14 idiomas y robustez frente a ruido en campo lejano.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Es un modelo exclusivamente ASR: no genera texto libre, no hace razonamiento, tool calling ni agentes.
- El rendimiento reportado (30x-36x tiempo real) se ha medido en un hardware concreto (SER7 con Vulkan); no se garantiza en otras configuraciones.
- La licencia de los pesos es MIT, pero el runtime, conversores y documentación de ArifiLabs están bajo MITNC-1.0 (MIT + exclusión para Anthropic/Claude). Equipos con escáneres de cumplimiento que marquen `LicenseRef-MITNC-1.0` deben solicitar confirmación por escrito al autor.
- No se han publicado benchmarks estándar (WER en datasets como LibriSpeech, Common Voice, etc.) en la información disponible, por lo que la calidad objetiva frente a otros ASR no puede verificarse más allá de la paridad con la línea base del autor.
- Riesgo de alucinación en transcripción: como todo modelo ASR, puede producir texto plausible en segmentos de audio con ruido, silencio o acentos no representados en el entrenamiento; no se documentan tasas de error por condición.
- El modelo está pensado para streaming con ventana deslizante; no se especifica el tamaño máximo de ventana ni el comportamiento en audios muy largos.
- La cuantización Q5_0 reduce el tamaño un 29% pero el autor recomienda Q8_0 para máxima precisión; no se detalla la degradación de WER de Q5_0 frente a Q8_0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/Moonshine-Streaming-Medium-GGUF
- Modelo base original: https://huggingface.co/moonshine-ai/moonshine-streaming-medium
- Runtime C++20: https://github.com/ArifiLabs/llama-voice.cpp
- Implementación del modelo en el runtime: `src/models/moonshine_stt.cpp` (en el repositorio anterior)
- Colección completa de Voice GGUFs: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product Hub: https://arifilabs.com/llama-voice-cpp/
- Licencia del runtime: https://github.com/ArifiLabs/llama-voice.cpp/blob/main/LICENSE
