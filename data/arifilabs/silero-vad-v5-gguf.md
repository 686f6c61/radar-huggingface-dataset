# ArifiLabs/Silero-VAD-v5-GGUF

## Resumen

Silero VAD v5 (GGUF) es una conversión a formato GGUF del detector de actividad de voz (VAD) Silero VAD v5, desarrollado originalmente por el equipo Silero (snakers4). El modelo original es un detector de voz extremadamente ligero que normalmente se ejecuta mediante PyTorch TorchScript u ONNX Runtime; esta versión lo empaqueta en un único archivo GGUF de apenas 1,18 MiB para ejecutarse en C++20 puro sin dependencias externas de runtime.

La relevancia de esta conversión reside en su eficiencia: según el autor, alcanza 1.819 veces el tiempo real en CPU con 0 MiB de VRAM en GPU, lo que lo hace adecuado para pipelines de voz en servidor donde el coste computacional y la latencia importan. Se integra con el runtime llama-voice.cpp de ArifiLabs, que también ofrece modelos STT y TTS en GGUF.

El modelo no es un LLM: es un clasificador binario de voz/no voz con 309.633 parámetros de pesos, pensado para segmentar audio y detectar turnos de habla en aplicaciones de reconocimiento y síntesis de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ligera para deteccion de actividad de voz (VAD), originalmente TorchScript/ONNX, convertida a GGUF |
| Parametros totales | 309.633 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas de audio, no texto) |
| Tipos de cuantizacion | no disponible (el repo contiene un unico GGUF de 1,18 MiB) |
| Idiomas soportados | en (segun metadatos del Hub; el VAD es independiente del idioma en la practica) |
| Licencia | MIT (pesos originales); runtime y conversores bajo MITNC-1.0 |
| Formato de pesos | GGUF (`silero-vad-v5.gguf`, 1,18 MiB) |

## Arquitectura y entrenamiento

El modelo original Silero VAD v5 es una red neuronal pequeña (309.633 parámetros) diseñada para clasificar fragmentos de audio como voz o no voz. Se ejecuta tradicionalmente mediante PyTorch TorchScript u ONNX Runtime. Esta versión GGUF es una conversión directa de esos pesos, ejecutable en C++20 con ggml sin dependencias de Python ni de runtimes externos.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens de audio, ni si hubo ajuste fino con RLHF/DPO; estos datos corresponden al modelo original de Silero y no se detallan en la model card de esta conversión. La innovación destacable de esta versión es el empaquetado GGUF y el runtime nativo, junto con "Schmitt-trigger speech-preserving trim bounds" para recortar audio preservando el habla.

## Capacidades

- Detección de actividad de voz (VAD) binaria: distingue voz de no voz en flujos de audio.
- Segmentación de audio para pipelines de STT/TTS.
- Ejecución en CPU pura a 1.819x tiempo real, sin VRAM.
- Integración con llama-voice.cpp mediante `llama-voice-server --vad`.
- Recorte de audio con límites de disparo Schmitt para preservar el habla.
- No soporta generación de texto, razonamiento, código, visión ni tool calling (no es un LLM).

## Casos de uso

- Segmentación previa a reconocimiento de voz: el modelo detecta tramos con voz en un flujo de audio para enviar solo esos fragmentos al motor STT, reduciendo coste y latencia gracias a su ejecución a 1.819x tiempo real en CPU.
- Servidor de voz unificado: integrado en `llama-voice-server` junto a un modelo STT GGUF (por ejemplo `cohere-transcribe-2.0-nano-q5_0.gguf`) para gestionar detección de voz y transcripción en un único proceso C++ sin Python.
- Detección de turnos de habla en asistentes conversacionales: el VAD marca cuándo empieza y termina la intervención del usuario, habilitando lógica de turn-taking en sistemas de diálogo.
- Filtrado de silencio en grabaciones: recortar automáticamente los tramos sin voz de archivos de audio antes de almacenarlos o procesarlos, con límites de recorte que preservan el habla.
- Puerta de activación en dispositivos de borde: al ocupar 1,18 MiB y 0 MiB de VRAM, cabe en sistemas embebidos y CPUs modestas para activar el pipeline de voz solo cuando hay habla.
- Telefonía y atención al cliente: detectar voz en llamadas en tiempo real para segmentar conversaciones y alimentar sistemas de transcripción o análisis.
- Preprocesado en pipelines de subtitulado: identificar regiones con voz para alinear transcripciones y generar subtítulos con marcas temporales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado por el autor es 1.819x tiempo real en CPU con 0 MiB de VRAM.

## Requisitos de hardware

- VRAM estimada: 0 MiB (ejecución en CPU).
- GPU recomendadas: no aplica; el modelo está pensado para CPU.
- Cabe en cualquier CPU consumer y en sistemas embebidos (1,18 MiB de pesos).
- Opciones de despliegue: llama-voice.cpp (`llama-voice-cli`, `llama-voice-server`), runtime C++20 con ggml.
- Latencia y throughput: 1.819x tiempo real en CPU según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| Silero VAD v5 (GGUF) | 309.633 | GGUF | MIT | 1,18 MiB, 1.819x RT CPU, 0 MiB VRAM |
| Silero VAD v5 original | 309.633 | TorchScript/ONNX | MIT | Requiere PyTorch u ONNX Runtime |
| SAVA-GGUF | no disponible | GGUF | no disponible | Sibling del autor; inmunidad a ruido de ventilador/agua y cierre de turno prosódico de 224 ms |

## Limitaciones y advertencias

- Es un detector de voz, no un modelo generativo: no produce texto ni responde preguntas.
- Los metadatos declaran solo inglés (`en`), aunque el VAD suele ser independiente del idioma; no hay confirmación explícita de cobertura multilingüe.
- El autor recomienda añadir SAVA-GGUF si se necesita inmunidad a ruido de ventilador o agua y cierre de turno prosódico; Silero VAD v5 prioriza huella mínima.
- Riesgo de falsos positivos/negativos en audio con ruido de fondo o música; no se detallan métricas de precisión/recall en la información disponible.
- La licencia de los pesos es MIT, pero el runtime y los conversores de ArifiLabs usan MITNC-1.0 (MIT + exclusión de uso por Anthropic/Claude); equipos con escáneres de cumplimiento deben solicitar confirmación por correo.
- No se dispone de información sobre cuantizaciones alternativas ni sobre el proceso de entrenamiento del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/Silero-VAD-v5-GGUF
- Modelo original: https://github.com/snakers4/silero-vad
- Runtime C++20: https://github.com/ArifiLabs/llama-voice.cpp
- Colección de voz GGUF: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
- Licencia del runtime: https://github.com/ArifiLabs/llama-voice.cpp/blob/main/LICENSE
