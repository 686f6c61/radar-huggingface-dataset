# ghostwriter-app/canary-1b-flash-gguf

## Resumen

Canary 1B Flash es un modelo de reconocimiento automático del habla (ASR) y traducción de voz multilingüe desarrollado originalmente por NVIDIA dentro de la familia NeMo Canary. La ficha que nos ocupa, publicada por el usuario `ghostwriter-app`, es una conversión a formato GGUF del modelo base `nvidia/canary-1b-flash` para su uso con el runtime `transcribe.cpp`. El modelo resuelve dos tareas: transcripción de audio en inglés, alemán, español y francés, y traducción bidireccional entre inglés y las otras tres lenguas. Con 890 millones de parámetros, está pensado para despliegue en local con requisitos de hardware modestos.

La arquitectura es un modelo multitarea de tipo AED (attention encoder-decoder): un codificador FastConformer de 32 capas y un decodificador Transformer de 4 capas. El modelo base reporta más de 1000 RTFx en los conjuntos del open-asr-leaderboard, lo que lo sitúa como una opción muy rápida para transcripción offline. La versión GGUF mantiene esa filosofía: conversión cuantizada, ejecución en CPU o GPU sin dependencias de NeMo, y compatibilidad con backends como Metal o Vulkan.

La relevancia de esta conversión radica en que permite ejecutar un modelo de ASR de calidad producción en hardware de consumo, sin necesidad de infraestructura NVIDIA ni del ecosistema NeMo. La licencia CC-BY-4.0 del modelo base se hereda, lo que habilita el uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder multitarea (AED): FastConformer de 32 capas + Transformer de 4 capas |
| Parametros totales | 890.042.496 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto; ventana de audio no especificada) |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en, de, es, fr (ASR); traduccion bidireccional EN↔{DE, ES, FR} |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Canary descrita en el paper arXiv:2409.13523. El codificador es un FastConformer de 32 capas, una variante eficiente del Conformer con atención por bloques que reduce el coste computacional en secuencias de audio largas. El decodificador es un Transformer de 4 capas que genera la transcripción o traducción de forma autorregresiva. El modelo es multitarea: la tarea concreta (ASR o traducción a un idioma destino) se controla mediante tokens de tarea en la entrada del decodificador.

El modelo base fue entrenado por NVIDIA con datos multilingües no especificados en la información disponible. La model card original menciona soporte de PnC (puntuación y mayúsculas) opcional y una función experimental de timestamps a nivel de palabra y segmento. No se detalla en la información proporcionada el número de horas de audio, la composición del dataset ni si hubo etapas de RLHF o ajuste fino supervisado adicional. La conversión GGUF fue validada contra la referencia NeMo en el commit `db53eda` de transcribe.cpp, con fecha 2026-05-08, y portada desde el commit `a9a55e0` del modelo base.

La innovación técnica destacable es la eficiencia: el modelo base reporta más de 1000 RTFx, y la conversión GGUF mantiene un WER idéntico al F32 en Q8_0 (1,62% en LibriSpeech test-clean), lo que indica que la cuantización a 8 bits no degrada la calidad de transcripción en ese conjunto.

## Capacidades

- Transcripción de voz (ASR) en inglés, alemán, español y francés.
- Traducción bidireccional entre inglés y alemán, español y francés.
- Soporte opcional de puntuación y mayúsculas (PnC) en la salida.
- Timestamps a nivel de palabra y segmento: función experimental en el modelo upstream, no expuesta en el port v1 de transcribe.cpp.
- Entrada de audio: WAV mono a 16 kHz.
- No es un modelo de streaming: procesa el audio completo de forma offline.
- No incluye detección automática de idioma (`lang_detect: false` en la metadata de transcribe.cpp).
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje generativo de propósito general).

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo convierte grabaciones de audio en texto con un WER de 1,62% en LibriSpeech test-clean (Q8_0), suficiente para actas y notas internas. Al ser offline, no requiere enviar audio a servicios externos.
- Subtitulado de vídeo multilingüe: dado que soporta ASR en cuatro idiomas y traducción EN↔{DE, ES, FR}, se puede usar para generar subtítulos en el idioma original y traducidos en un solo paso, sin pipeline separado de traducción.
- Atención al cliente con transcripción de llamadas: el modelo puede transcribir grabaciones de llamadas en inglés, alemán, español o francés para su análisis posterior, cumpliendo requisitos de privacidad al ejecutarse en local.
- Investigación en lingüística y corpus orales: la conversión GGUF permite ejecutar el modelo en clústeres de CPU o GPU de consumo, facilitando la transcripción masiva de corpus sin depender de infraestructura NVIDIA.
- Aplicaciones de accesibilidad: transcripción en tiempo casi real (no streaming) de audio pregrabado para personas con discapacidad auditiva, con despliegue en portátiles gracias a los tamaños de 677 MB (Q4_K_M) a 1,05 GB (Q8_0).
- Traducción de contenido audiovisual: traducción de entrevistas o podcasts del inglés al español, alemán o francés, o viceversa, con salida directa de texto y PnC opcional.
- Integración en pipelines de datos: al ser un binario CLI (`transcribe-cli`) con entrada WAV, se puede encadenar con `ffmpeg` para convertir cualquier formato de audio y procesar lotes de ficheros en scripts de automatización.

## Benchmarks y rendimiento

Resultados de WER publicados en la model card de la conversión GGUF:

| Conjunto | F32 | F16 | Q8_0 | Q6_K | Q5_K_M | Q4_K_M |
|---|---:|---:|---:|---:|---:|---:|
| LibriSpeech test-clean | 1,62% | 1,62% | 1,62% | 1,65% | 1,64% | 1,59% |

WER en FLEURS con cuantización Q8_0:

| Idioma | WER Q8_0 |
|---|---:|
| Alemán (de) | 6,13% |
| Inglés (en) | 4,75% |
| Español (es) | 6,73% |
| Francés (fr) | 7,22% |

Rendimiento (RTF, real-time factor) medido en la conversión:

| Plataforma | Backend | RTF |
|---|---|---:|
| Apple M4 Max | CPU | 25,43 |
| Apple M4 Max | Metal | 111,75 |
| AMD Ryzen 4750U | CPU | 8,85 |
| AMD Ryzen 4750U | Vulkan | 15,48 |

NVIDIA reporta 1,48% de WER en LibriSpeech test-clean para el modelo base; la conversión F32 obtiene 1,62%, una diferencia atribuible a la implementación de decodificación greedy sin LM externo. Los valores de RTF indican que el modelo procesa audio entre 8 y 111 veces más rápido que tiempo real según la plataforma.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia según cuantización: Q4_K_M 677 MB, Q5_K_M 770 MB, Q6_K 858 MB, Q8_0 1,05 GB, F16 1,79 GB, F32 3,56 GB.
- Cabe en cualquier GPU de consumo con al menos 2 GB de memoria libre; también funciona íntegramente en CPU.
- GPU recomendadas: cualquier GPU moderna con soporte Metal (Apple Silicon) o Vulkan (AMD, Intel, NVIDIA). No requiere A100 ni H100.
- Opciones de despliegue: `transcribe.cpp` (build desde fuente con CMake), binario CLI `transcribe-cli`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: RTF de 25,43 (CPU M4 Max), 111,75 (Metal M4 Max), 8,85 (CPU Ryzen 4750U) y 15,48 (Vulkan Ryzen 4750U). Un RTF de 25 significa que procesa 25 segundos de audio por segundo de cómputo.
- Requiere audio de entrada en WAV mono a 16 kHz; para otros formatos hay que convertir con `ffmpeg -i input.mp3 -ar 16000 -ac 1 output.wav`.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto audio | Licencia | Formato | WER LibriSpeech test-clean |
|---|---|---|---:|---|---|---:|
| canary-1b-flash (GGUF, esta ficha) | 890 M | en, de, es, fr | no disponible | CC-BY-4.0 | GGUF | 1,62% (F32/Q8_0) |
| nvidia/canary-1b-flash (original) | 883 M | en, de, es, fr | no disponible | CC-BY-4.0 | NeMo (.nemo) | 1,48% (reportado) |
| nvidia/canary-1b-v2 | no disponible | 25 lenguas europeas | no disponible | no disponible | NeMo | no disponible |
| Whisper large-v3 | 1.550 M | multilingüe (~99) | 30 s | MIT | múltiples | ~1,8-2,0% (referencia aproximada) |

La comparación con Whisper large-v3 se basa en datos públicos generales y no en una evaluación directa en la información proporcionada; se incluye como referencia de categoría. Canary 1B Flash ofrece menos idiomas que Whisper pero incluye traducción bidireccional integrada y un tamaño menor (890 M frente a 1.550 M), lo que reduce los requisitos de hardware.

## Limitaciones y advertencias

- No es un modelo de streaming: requiere el audio completo antes de transcribir.
- No incluye detección automática de idioma; el idioma debe especificarse o inferirse externamente.
- Los timestamps a nivel de palabra y segmento son experimentales en el modelo upstream y no están expuestos en el port v1 de transcribe.cpp.
- Solo cuatro idiomas (en, de, es, fr); no cubre otras lenguas.
- El WER en FLEURS para francés (7,22%) y español (6,73%) es notablemente superior al de inglés (4,75%), lo que indica menor robustez en esas lenguas.
- Riesgo de alucinación en segmentos de audio con ruido, silencios largos o habla solapada, común en modelos encoder-decoder de ASR.
- La licencia CC-BY-4.0 permite uso comercial pero exige atribución; hay que conservar el aviso de licencia y el NOTICE del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-06; es una conversión reciente y poco validada por la comunidad.
- La validación numérica se hizo contra NeMo en un commit concreto; cambios posteriores en transcribe.cpp podrían alterar los resultados.
- El modelo base tiene una versión más reciente (canary-1b-v2) con 25 idiomas europeos y mejor predicción de timestamps; para nuevos proyectos conviene evaluar esa alternativa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ghostwriter-app/canary-1b-flash-gguf
- Modelo base: https://huggingface.co/nvidia/canary-1b-flash
- Modelo base v2: https://huggingface.co/nvidia/canary-1b-v2
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Documentación del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/canary-1b-flash.md
- Commit de validación en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/db53eda
- Commit del modelo base portado: https://huggingface.co/nvidia/canary-1b-flash/commit/a9a55e0
- Paper Canary (arXiv:2409.13523): https://arxiv.org/abs/2409.13523
- Paper FastConformer (arXiv:2305.05084, referenciado como 2104.02821 en los tags): https://arxiv.org/abs/2104.02821
- Paper attention is all you need (arXiv:1706.03762): https://arxiv.org/abs/1706.03762
- Paper relacionado (arXiv:2503.05931): https://arxiv.org/abs/2503.05931
- Portal NVIDIA Developer: https://developer.nvidia.com/
