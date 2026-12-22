# ArifiLabs/VoxLock-GGUF

## Resumen

VoxLock-GGUF es la conversión a formato GGUF del modelo de extracción de hablante objetivo (target speaker extraction, TSE) VoxLock, desarrollado originalmente por arbazsiddiqui y empaquetado por ArifiLabs para su uso con el runtime nativo llama-voice.cpp. El modelo aísla la voz de un hablante concreto (previamente enrolado mediante una muestra de referencia) dentro de una grabación con voces superpuestas o audio de televisión, resolviendo el problema de la separación de fuentes en condiciones de solapamiento real.

La arquitectura subyacente es TSE_BSRNN, una red RNN con band-split causal de 24 ms de latencia, con aproximadamente 23,5 millones de parámetros. El paquete GGUF incluye dos cuantizaciones: F16 (47,0 MiB) y Q8_0 (27,0 MiB, recomendada por el autor). Todo el cómputo se ejecuta en CPU sin consumo de VRAM, lo que lo hace adecuado para despliegues en dispositivos sin GPU.

Su relevancia actual radica en que ofrece una solución de separación de voz en tiempo real (3,63x a 4,13x tiempo real en CPU) con integración directa en un runtime C++20 sin dependencias de Python, orientada a pipelines de reconocimiento de voz donde el solapamiento de hablantes degrada gravemente la precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TSE_BSRNN (band-split RNN causal, 24 ms de latencia) |
| Parametros totales | 23.482.650 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | F16, Q8_0 |
| Idiomas soportados | No disponible (independiente del idioma; opera sobre señal de audio) |
| Licencia | Apache-2.0 (pesos); runtime MITNC-1.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo original es TSE_BSRNN, una red neuronal recurrente con separación por bandas (band-split RNN) de carácter causal con una ventana de procesamiento de 24 ms. Está diseñada para la extracción de un hablante objetivo a partir de una señal mixta, usando una muestra de referencia del hablante a aislar. La conversión a GGUF mantiene la arquitectura intacta y solo cambia el formato de almacenamiento y la precisión numérica (F16 y Q8_0).

No se dispone en la información proporcionada de datos sobre el volumen de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. El modelo base arbazsiddiqui/voxlock se distribuye bajo Apache-2.0. La innovación destacable del paquete es el runtime nativo en C++20 que ejecuta la inferencia completamente en CPU con un modo `--wake-voxlock auto` que evita el coste computacional cuando no hay solapamiento de hablantes (0 ms de sobrecarga en turnos de un solo hablante).

## Capacidades

- Extracción de hablante objetivo (target speaker extraction) a partir de una muestra de referencia en WAV.
- Separación de voz en presencia de voces superpuestas o audio de fondo de televisión/vídeo.
- Procesamiento causal con latencia de 24 ms, apto para aplicaciones en tiempo real.
- Ejecución íntegra en CPU sin consumo de VRAM (0 MiB GPU).
- Integración con el runtime llama-voice.cpp mediante CLI (`--voxlock`, `--ref-wav`, `--in`, `--out`).
- Modo automático (`--wake-voxlock auto`) que activa la separación solo cuando detecta solapamiento real.
- Compatibilidad con el modelo hermano DPDFNet-GGUF para escenarios de ruido de un solo hablante (reverb, ventilador).
- No es un modelo de generación de texto ni de razonamiento; su dominio es exclusivamente audio-a-audio.

## Casos de uso

- Reconocimiento de voz en entornos con solapamiento: el modelo reduce la tasa de error de palabras (WER) de hablantes competidores de 18,3% a 1,1%, por lo que se puede anteponer a un pipeline ASR para mejorar la transcripción cuando dos personas hablan a la vez.
- Extracción de voz en grabaciones de televisión o vídeo: dado un clip de referencia del hablante de interés, el modelo aísla su voz del audio mezclado con música, locución y otros participantes.
- Asistentes de voz con activación por hablante: integrado en llama-voice.cpp con `--wake-voxlock auto`, se activa solo cuando hay solapamiento, evitando procesar turnos limpios de un único hablante.
- Videoconferencias y reuniones grabadas: separar la intervención de un participante concreto a partir de una muestra de su voz para generar actas o transcripciones por hablante.
- Dispositivos de borde sin GPU: al ejecutarse en CPU con 27 MiB de pesos Q8_0, es viable en Raspberry Pi, mini-PC o portátiles sin acelerador gráfico.
- Postproducción de audio y podcasting: limpiar grabaciones donde un invitado habla por encima de otro o de una fuente de fondo, usando una referencia del hablante a preservar.
- Sistemas de vigilancia o monitoreo de audio: aislar la voz de un operador o persona de interés en entornos con múltiples fuentes sonoras.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Velocidad en CPU (Q8_0) | 3,63x a 4,13x tiempo real |
| Rendimiento batch (llama-voice.cpp v0.7.3) | 15,5x batch / 20,9x Pack16 CPU |
| WER con hablante competidor | 18,3% -> 1,1% |
| Mejora SI-SDR | +10,8 dB |
| Tamaño Q8_0 | 27,0 MiB |
| Tamaño F16 | 47,0 MiB (51,9 MiB según model card) |
| VRAM GPU | 0 MiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al tratarse de un modelo de audio.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 MiB (ejecución completa en CPU).
- GPU recomendadas: no requiere GPU; el runtime es CPU-only por diseño.
- Cabe en cualquier CPU moderna; el peso Q8_0 ocupa 27,0 MiB en disco y en memoria.
- Opciones de despliegue: llama-voice.cpp v0.7.3 (runtime nativo C++20), CLI `llama-voice-cli`. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 24 ms de ventana causal; throughput de 3,63x a 4,13x tiempo real en CPU y hasta 20,9x en modo Pack16.
- Descarga directa con `llama-voice-cli --download voxlock --models-dir models` (sin Python).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxLock-GGUF (este) | 23,5 M | No aplica (audio) | 3,63-4,13x RT CPU, +10,8 dB SI-SDR | Apache-2.0 (pesos), MITNC-1.0 (runtime) | GGUF en HF, runtime C++ |
| arbazsiddiqui/voxlock (original) | 23,5 M | No aplica (audio) | Referencia upstream | Apache-2.0 | Pesos originales en HF |
| DPDFNet-GGUF (hermano) | No disponible | No aplica (audio) | No disponible | No disponible | GGUF en HF, mismo runtime |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- No debe forzarse el modo `always` en escenarios de un solo hablante con reverb de campo lejano o ruido de ventilador; el autor recomienda usar `--wake-voxlock auto` junto a DPDFNet-GGUF para que VoxLock solo se active con solapamiento real.
- Requiere una muestra de referencia del hablante objetivo; no funciona sin enrolamiento previo.
- Es un modelo de audio-audio: no genera texto, no razona y no soporta tool calling ni agentes.
- No se dispone de información sobre sesgos, idiomas ni comportamiento en condiciones acústicas extremas.
- La licencia de los pesos es Apache-2.0, pero el runtime llama-voice.cpp se distribuye bajo MITNC-1.0, una licencia propia de Arifi Labs cuyos términos conviene revisar antes de uso comercial.
- El repo tiene 0 likes y 751 descargas en el momento de la consulta; es un proyecto reciente (creado en diciembre de 2026) sin validación comunitaria amplia.
- No hay datos publicados sobre alucinación, robustez multilingüe ni evaluación en datasets estándar de separación de hablantes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/VoxLock-GGUF
- Modelo base original: https://huggingface.co/arbazsiddiqui/voxlock
- Runtime llama-voice.cpp (v0.7.3): https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space de demostración: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Colección de GGUFs de voz: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
