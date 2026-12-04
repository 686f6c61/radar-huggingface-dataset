# minpeter/koasr-244m

## Resumen

KoASR-244M es un modelo de reconocimiento automático del habla (ASR) en coreano desarrollado por el usuario minpeter, publicado bajo el identificador `minpeter/koasr-244m`. Se trata de un ajuste fino de `openai/whisper-small` orientado específicamente a despliegue en entornos de borde (edge), CPU y runtimes ligeros como `faster-whisper` o `whisper.cpp`. Forma parte de la colección KoASR Suite, una familia de modelos ASR coreanos que el autor presenta como íntegramente seguros para uso comercial desde el punto de vista de la procedencia de datos.

El modelo resuelve el problema de la transcripción de voz en coreano con requisitos de recursos muy bajos: con 241,7 millones de parámetros y un repositorio de aproximadamente 1 GB, está pensado para ejecutarse en hardware modesto sin renunciar a una precisión competitiva. Su licencia Apache-2.0 y la ausencia declarada de datos del AI Hub coreano lo hacen atractivo para productos comerciales que necesitan ASR coreano sin restricciones de licencia derivadas de los datos de entrenamiento.

La relevancia actual del modelo radica en su posicionamiento como alternativa "commercial-safe" a otros fine-tunes de Whisper para coreano, con métricas verificadas publicadas sobre tres conjuntos de evaluación (Zeroth, Common Voice KO y FLEURS KO) y con un enfoque explícito en despliegue en producción de bajo coste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), ajuste fino de `openai/whisper-small` |
| Parámetros totales | 241.734.912 (241,7 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper-small usa ventanas de audio de 30 s) |
| Tipos de cuantización | no disponible explícitamente; compatible con cuantizaciones de `faster-whisper` y `whisper.cpp` (int8, etc.) por herencia del runtime |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 1,0 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estándar de Whisper en su variante small: un transformer encoder-decoder con atención completa que procesa audio en ventanas de 30 segundos y genera tokens de texto de forma autorregresiva. El ajuste fino se realizó sobre los pesos de `openai/whisper-small` (244 M de parámetros en origen), especializándolo en coreano.

Según la model card, el entrenamiento se realizó sin clips de no-habla (non-speech), lo que constituye una limitación conocida de la versión v1 y motiva la recomendación de emparejar el modelo con un detector de actividad vocal (VAD), en concreto Silero VAD, en segmentos largos con silencio. El autor indica que una versión v2, que incorporará un 4 % de datos de no-habla junto con `Emilia-YODAS KO` y `Google SVQ`, estaba en entrenamiento en el momento de la publicación. La model card destaca que el modelo es "100 % commercial-safe" y "0 % AI Hub", es decir, que no se emplearon datos del AI Hub coreano en su construcción. No se detalla el número total de tokens de audio ni la composición completa del dataset de ajuste fino.

## Capacidades

- Reconocimiento automático del habla en coreano, con salida de transcripción de texto.
- Optimizado para despliegue en entornos de borde, CPU y runtimes ligeros (`faster-whisper`, `whisper.cpp`).
- Ejecución por lotes con buen rendimiento en GPU (hasta 155–263× RTFx con batch size 32 en A100-80GB, según el autor).
- Compatible con decodificación batched y con pipelines estándar de Whisper.
- Capacidad de integrarse con detección de actividad vocal (Silero VAD) para manejar silencios.
- No se declaran capacidades de traducción, diarización, tool calling ni agentes; el modelo es monolingüe coreano y de tarea única (ASR).

## Casos de uso

- Transcripción de reuniones y notas de voz en coreano en dispositivos de borde: el tamaño de 241,7 M permite ejecución en CPU o en GPUs de consumo, con `faster-whisper` o `whisper.cpp`, para transcribir audio local sin enviar datos a la nube.
- Subtitulado automático de vídeo en coreano: el modelo puede generar transcripciones con marcas de tiempo mediante los pipelines estándar de Whisper y alimentar flujos de postproducción o plataformas de vídeo.
- Atención al cliente por voz en coreano: integrado en un pipeline con VAD (Silero) para segmentar llamadas y transcribir turnos de conversación, aprovechando su licencia Apache-2.0 para uso comercial.
- Transcripción de llamadas telefónicas de banda estrecha: la model card reporta un WER del 9,719 % en la prueba de 8 kHz, lo que lo hace adecuado para audio telefónico muestreado a 8 kHz.
- Archivado y búsqueda de audio corporativo: transcripción masiva de grabaciones en servidores con GPU modestas o CPU, usando ejecución por lotes para maximizar el throughput.
- Aplicaciones de accesibilidad: dictado y subtitulado en tiempo real en coreano para usuarios con discapacidad auditiva, ejecutándose localmente en dispositivos de consumo.
- Investigación en ASR de bajo recurso: punto de partida para experimentos de ajuste fino o comparación de técnicas de cuantización en coreano, gracias a su licencia permisiva y su tamaño reducido.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre `TeamUNIVA/ko_asr_benchmarks` (1.395 clips: Zeroth 449, Common Voice KO 564 refinado de CV 26.0, FLEURS KO 382), medidos con `kocer` usando `min(TN, ITN)`:

| Modelo | Zeroth (449) | Common Voice KO (564) | FLEURS KO (382) | Media 3 sets | Teléfono 8 kHz | Velocidad batched (BS=32, A100-80GB) |
|---|---|---|---|---|---|---|
| `minpeter/koasr-244m` (v1) | 5,225 % | 12,795 % | 4,240 % | 6,665 % | 9,719 % | 155–263× RTFx |
| `openai/whisper-small` (base) | 6,951 % | 13,384 % | 4,346 % | 7,533 % | 10,858 % | 155–263× RTFx |

El autor advierte que la cifra de 155–263× RTFx corresponde a throughput por lotes (BS=32) en una NVIDIA A100-80GB, y que la velocidad en single-stream (BS=1), en GPU de consumo o en CPU varía según el runtime (`faster-whisper` / `whisper.cpp`). Las métricas verificadas se encuentran en el archivo `eval_report.json` del repositorio; el autor eliminó un `best_metrics.json` heredado con validación intermedia en `jiwer` crudo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 241,7 M de parámetros, en fp16 el modelo ocupa aproximadamente 0,5 GB de pesos, y en int8 alrededor de 0,25 GB, más el overhead del runtime.
- GPU recomendadas: A100-80GB para el rendimiento batched reportado (155–263× RTFx con BS=32); cualquier GPU con suficiente memoria para los pesos es viable.
- Cabe en GPU de consumo: sí, por tamaño (241,7 M de parámetros), en tarjetas como RTX 3060, RTX 4060, RTX 4090, entre otras; el autor no publica cifras concretas para estas GPU.
- Opciones de despliegue: `faster-whisper`, `whisper.cpp`, y por herencia de la arquitectura Whisper, los pipelines estándar de Hugging Face Transformers; el autor no menciona vLLM ni TGI.
- Latencia y throughput: 155–263× RTFx en A100-80GB con BS=32 según el autor; para BS=1, GPU de consumo y CPU no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento coreano | Disponibilidad |
|---|---|---|---|---|---|---|
| `minpeter/koasr-244m` | 241,7 M | ventana de 30 s (Whisper) | ko | Apache-2.0 | Media 3 sets: 6,665 % WER | Hugging Face |
| `openai/whisper-small` | 244 M | ventana de 30 s | multilingüe | Apache-2.0 (según OpenAI) | Media 3 sets: 7,533 % WER | Hugging Face |
| `openai/whisper-base` | 74 M | ventana de 30 s | multilingüe | Apache-2.0 (según OpenAI) | no disponible en esta ficha | Hugging Face |

La comparación directa disponible en la información proporcionada es con `openai/whisper-small`, del que deriva: KoASR-244M mejora el WER en los tres conjuntos evaluados y en la prueba telefónica de 8 kHz, manteniendo el mismo tamaño y licencia. No se dispone de datos de otros fine-tunes coreanos comparables en la información facilitada.

## Limitaciones y advertencias

- Entrenado sin clips de no-habla: en segmentos largos con silencio puede producir alucinaciones o texto espurio; el autor recomienda emparejarlo con Silero VAD.
- Modelo monolingüe coreano: no se espera buen rendimiento en otros idiomas.
- Riesgo de alucinación inherente a los modelos Whisper, especialmente en audio ruidoso, música o habla solapada.
- No se detalla la composición completa del dataset de entrenamiento ni el número de horas de audio, lo que limita la evaluación de sesgos.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución con atribución; el autor declara además que no se usaron datos del AI Hub coreano.
- La versión v1 es la publicada; la v2 con datos de no-habla estaba en entrenamiento según la model card, por lo que conviene revisar actualizaciones.
- El rendimiento reportado en velocidad corresponde a un escenario batched en A100-80GB; no debe extrapolarse a CPU o GPU de consumo sin medir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minpeter/koasr-244m
- Colección KoASR Suite: https://huggingface.co/collections/minpeter/koasr-commercial-safe-korean-asr-suite
- Dataset de evaluación: https://huggingface.co/datasets/TeamUNIVA/ko_asr_benchmarks
- Modelo base: https://huggingface.co/openai/whisper-small
- Informe de evaluación del autor: `eval_report.json` en el repositorio del modelo
