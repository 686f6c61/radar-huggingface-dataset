# ArifiLabs/Whisper-Tiny-GGUF

## Resumen

Whisper-Tiny-GGUF es una conversión a formato GGUF del checkpoint `openai/whisper-tiny` (37,8 millones de parámetros), el modelo de reconocimiento automático de voz multilingüe más pequeño de la familia Whisper de OpenAI. Lo publica ArifiLabs como artefacto listo para su runtime nativo en C++20 `llama-voice.cpp`, con el objetivo de ofrecer transcripción de audio en máquinas de 2 a 4 GB (SBC, VMs y pruebas de humo en CI) sin dependencias de Python ni ffmpeg.

El repositorio incluye tres variantes de pesos: `Q5_0` (36,9 MiB, recomendada por el autor como opción por defecto), `Q8_0` (42,8 MiB) y `F16` (75,4 MiB). El modelo base es un transformer encoder-decoder de OpenAI entrenado para ASR multilingüe, con soporte declarado para 12 idiomas en los metadatos del Hub (el autor menciona 99 idiomas en la model card). La licencia de los pesos es MIT.

Su relevancia actual es acotada pero clara: es una pieza de infraestructura para prototipado y despliegue en el borde, no un modelo de producción. El propio autor advierte de que `llama-voice.cpp` será sustituido por un motor Vulkan llamado Sada, que moverá los modelos pequeños a pesos F16/F32 sin pérdida, y que estos ficheros Q5_0/Q8_0 quedarán como archivo histórico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper de OpenAI) |
| Parametros totales | 37.776.720 (37,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper, no confirmada en la ficha) |
| Tipos de cuantizacion | Q5_0, Q8_0, F16 |
| Idiomas soportados | en, es, fr, de, it, pt, zh, ja, ko, ar, hi, ru (12 en metadatos del Hub; el autor declara 99) |
| Licencia | MIT (pesos); runtime y scripts de conversión: MITNC-1.0 |
| Formato de pesos | GGUF |

| Fichero | Tamano | Uso recomendado por el autor |
|---|---|---|
| `whisper-tiny-f16.gguf` | 75,4 MiB | Referencia completa en FP16 |
| `whisper-tiny-q5_0.gguf` | 36,9 MiB | Opción por defecto para equipos muy pequeños |
| `whisper-tiny-q8_0.gguf` | 42,8 MiB | Cuantización equilibrada |

## Arquitectura y entrenamiento

El modelo subyacente es `openai/whisper-tiny`, un transformer encoder-decoder con 37,8 millones de parámetros orientado a transcripción de voz multilingüe. ArifiLabs no entrena el modelo: únicamente lo convierte a GGUF en tres precisiones (F16, Q8_0 y Q5_0) para su ejecución en `llama-voice.cpp`, un runtime nativo en C++20. No se proporcionan datos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO; esa información corresponde a la ficha original de OpenAI y no aparece en esta conversión.

La innovación relevante de este repositorio no está en la arquitectura sino en el empaquetado: pesos GGUF autocontenidos, con checksums SHA-256 publicados en `SHA256SUMS.txt`, pensados para descargarse y ejecutarse sin Python ni ffmpeg. El autor reporta una verificación en `llama-voice.cpp v0.7.3` con 33,2x de tiempo real sobre CPU (130,6 ms para 4,34 s de audio) y 0,0 % de WER en la prueba concreta que documenta. Es un dato de una sola muestra, no un benchmark general.

## Capacidades

- Reconocimiento automático de voz (ASR) y transcripción de audio a texto.
- Soporte multilingüe: 12 idiomas declarados en los metadatos (`en, es, fr, de, it, pt, zh, ja, ko, ar, hi, ru`); el autor menciona 99 idiomas en la model card.
- Ejecución en CPU y entornos sin Python ni ffmpeg mediante `llama-voice-cli`.
- Integración con el runtime `llama-voice.cpp` v0.7.3 y su flujo `--download starter-pack`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni modo "thinking".
- No hay modo de decodificación especulativa ni atención lineal documentados.

## Casos de uso

- Pruebas de humo en CI/CD: usar `whisper-tiny-q5_0.gguf` (36,9 MiB) como dependencia ligera para verificar que un pipeline de audio transcribe sin instalar Python ni ffmpeg, con tan solo el binario `llama-voice-cli`.
- Prototipado rápido en SBC de 2 a 4 GB: transcripción local de notas de voz en Raspberry Pi o similar, donde no cabe nada más grande y el objetivo es validar la viabilidad del flujo antes de invertir en un modelo mayor.
- Transcripción de comandos de voz en asistentes embebidos: por su tamaño reducido, encaja en dispositivos con restricciones de memoria donde se necesita reconocer órdenes cortas en varios idiomas.
- Subtitulado ligero de clips cortos en entornos de escritorio sin GPU: los 130,6 ms para 4,34 s de audio reportados sugieren viabilidad en tiempo real sobre CPU, aunque con precisión limitada.
- Extracción de texto de grabaciones en entornos air-gapped: al no requerir Python ni servicios externos, la cadena de ejecución es sencilla de auditar y de empaquetar en contenedores mínimos.
- Benchmark de referencia para desarrolladores de runtimes: el par `F16`/`Q8_0`/`Q5_0` permite medir el impacto de la cuantización en un modelo lo bastante pequeño como para repetir el experimento muchas veces.

## Benchmarks y rendimiento

Las especificaciones siguientes provienen de la verificación declarada por el autor en `llama-voice.cpp v0.7.3` sobre CPU:

| Metrica | Valor |
|---|---|
| Velocidad relativa | 33,2x tiempo real (CPU) |
| Latencia | 130,6 ms para 4,34 s de audio |
| WER | 0,0 % (en la muestra documentada) |
| Tamano Q5_0 | 36,9 MiB |
| Tamano Q8_0 | 42,8 MiB |

No se han publicado resultados de benchmarks en la informacion disponible (no hay tablas de WER sobre LibriSpeech, Common Voice, FLEURS ni comparativas sistemáticas con otros modelos).

## Requisitos de hardware

- Memoria: el fichero Q5_0 ocupa 36,9 MiB y el Q8_0 42,8 MiB; la huella total en ejecución no está documentada, pero es compatible con máquinas de 2 a 4 GB de RAM.
- GPU: no se requiere. El autor reporta ejecución en CPU a 33,2x tiempo real. No hay datos de ejecución en GPU (A100, H100, RTX 4090) porque el runtime `llama-voice.cpp` es la vía soportada y no se documenta backend CUDA.
- GPU de consumo: no aplica; el modelo está pensado para CPU y SBC. El futuro motor Sada utilizará Vulkan, pero aún no está publicado.
- Opciones de despliegue: `llama-voice.cpp` v0.7.3 (runtime de referencia), `llama-voice-cli --download whisper-tiny-q5_0 --models-dir models` para descarga, y `llama-voice-cli --whisper models/whisper-tiny-q5_0.gguf --in audio.wav` para transcripción. No se documenta compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: única medición publicada, 130,6 ms / 4,34 s de audio en CPU (33,2x tiempo real).

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano tipico | Licencia | Notas |
|---|---|---|---|---|---|
| Whisper-Tiny-GGUF (este) | 37,8 M | GGUF | 36,9 MiB (Q5_0) | MIT | Pensado para SBC y CI |
| Cohere-Transcribe-2.0-Nano-GGUF | no disponible | GGUF | 273 MiB | no disponible | Recomendado por el autor como paso siguiente para producción |
| Whisper-Large-v3-Turbo-GGUF | no disponible | GGUF | 582 MiB | no disponible | Recomendado por el autor para precisión de producción |
| openai/whisper-tiny (original) | 37,8 M | PyTorch / safetensors | no disponible | MIT | Modelo base en formato original |

Los dos modelos GGUF comparables son los que el propio autor cita como hermanos del catálogo de ArifiLabs; no se aportan métricas de WER ni de latencia que permitan comparar rendimiento real. La ficha original `openai/whisper-tiny` es el punto de partida en formato PyTorch.

## Limitaciones y advertencias

- Precisión limitada: 37,8 millones de parámetros es el tamaño más pequeño de la familia Whisper; el propio autor recomienda subir a modelos de 273 MiB o 582 MiB para producción.
- El 0,0 % de WER reportado corresponde a una muestra concreta y muy probablemente limpia; no debe extrapolarse a audio real con ruido, acentos o solapamiento de hablantes.
- Alucinación conocida de Whisper en silencios, ruido y segmentos musicales; no se documenta mitigación específica en esta conversión.
- Cobertura de idiomas inconsistente entre fuentes: los metadatos del Hub listan 12 idiomas y la model card menciona 99; el rendimiento real por idioma no está medido.
- Restricción de licencia: los pesos son MIT, pero el runtime `llama-voice.cpp` y los scripts de conversión de ArifiLabs usan `MITNC-1.0`, una licencia con restricción no comercial; hay que revisarla antes de desplegar en producción comercial.
- Obsolescencia anunciada: el autor advierte de que `llama-voice.cpp` será reemplazado por Sada y que los ficheros Q5_0/Q8_0 quedarán como archivo histórico; conviene prever la migración a pesos F16/F32.
- No necesita cuantización según el autor (los modelos por debajo de 300 MB se moverán a F16/F32 sin pérdida), lo que implica que el Q5_0 es una optimización de tamaño, no de fidelidad.
- Solo se soporta el runtime `llama-voice.cpp`; no hay conversión documentada para llama.cpp, Whisper.cpp, vLLM ni Ollama.
- Sin datos sobre sesgos por idioma, género o acento; al ser el checkpoint más pequeño de Whisper, la sensibilidad a dominios alejados del entrenamiento es alta.

## Enlaces

- [Hugging Face: ArifiLabs/Whisper-Tiny-GGUF](https://huggingface.co/ArifiLabs/Whisper-Tiny-GGUF)
- [Modelo base: openai/whisper-tiny](https://huggingface.co/openai/whisper-tiny)
- [Runtime: ArifiLabs/llama-voice.cpp v0.7.3](https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3)
- [Comparador de audio en vivo (benchmarks)](https://arifilabs.com/llama-voice-cpp/benchmarks.html)
- [Space interactivo: ArifiLabs/llama-voice-showcase](https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase)
- [Colección: ArifiLabs Local Voice AI (GGUF)](https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723)
- [Product hub: arifilabs.com/llama-voice-cpp](https://arifilabs.com/llama-voice-cpp/)
