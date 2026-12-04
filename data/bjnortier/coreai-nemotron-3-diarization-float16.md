# bjnortier/coreai-nemotron-3-diarization-float16

## Resumen

Este repositorio contiene una exportación del modelo Nemotron-3-Diarization de NVIDIA al formato Core AI de Apple, realizada por el usuario bjnortier. No se trata de pesos PyTorch ni de un modelo entrenado desde cero: es una conversión de serialización que empaqueta los pesos originales en un archivo `.aimodel` ejecutable mediante el runtime Core AI de Apple en macOS 27 / iOS 27 o posterior. El modelo resuelve el problema de la diarización de hablantes en streaming ("quién habla y cuándo"), identificando hasta 8 hablantes ordenados por orden de aparición, con salida cada 10 ms.

La arquitectura subyacente es un encoder Transformer con RoPE de 31 capas y anchura 512, rematado por una cabeza Sortformer, con 99 millones de parámetros en precisión float16. El bundle completo ocupa unos 154 MB y agrupa las cuatro modalidades de latencia (ultra_low_latency, very_low_latency, low_latency y offline) como funciones separadas que comparten una única copia de los pesos, lo que lo hace aproximadamente 4 veces más pequeño que la exportación dividida heredada (~619 MB).

Su relevancia radica en que permite ejecutar diarización de hablantes en local sobre silicio Apple, sin dependencia de servicios en la nube ni de frameworks de Python, con latencias de paso de 8,7 a 10,6 ms en un Apple M5 Pro. Está pensado para integración en aplicaciones nativas de macOS e iOS mediante el paquete Swift `CoreAIDiarization`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder con RoPE de 31 capas (anchura 512) + cabeza Sortformer |
| Parámetros totales | 99M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana estática por modo: 532, 536, 541 y 684 frames de 80 ms) |
| Tipos de cuantización | float16 (única precisión del export) |
| Idiomas soportados | no disponible (procesa audio; no depende de idioma declarado) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | `.aimodel` (Core AI de Apple), empaquetado en ZIP de ~154 MB |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer con embeddings posicionales rotatorios (RoPE) de 31 capas y dimensión oculta 512, al que se añade una cabeza Sortformer que produce logits de hablante cada 10 ms sobre toda la ventana. La entrada de audio es mono a 16 kHz en float32, con 128 bins mel y un factor de subsampling de 8×. Cada paso computa sobre una ventana estática que combina una caché de hablante (264 frames) más una cola FIFO, con relleno a la izquierda de los embeddings cacheados y a la derecha de las features del chunk.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada; la model card remite explícitamente a la model card upstream de NVIDIA para datos de entrenamiento y evaluación. La innovación técnica destacable de esta exportación es la política Arrival-Order Speaker Cache, que se ejecuta en el host guiado por `metadata.json`, y la especialización por dispositivo de cada función en el primer uso, sin compilación ahead-of-time. Las cuatro modalidades comparten una única copia de los pesos y se diferencian solo en la ventana estática y el look-ahead.

## Capacidades

- Diarización de hablantes en streaming, identificando hasta 8 hablantes ordenados por orden de aparición.
- Salida de actividad de hablante cada 10 ms, con segmentos de turno de palabra.
- Cuatro modalidades de latencia seleccionables: ultra_low_latency (0,32 s), very_low_latency (0,64 s), low_latency (1,04 s) y offline (30,4 s).
- Procesamiento de audio mono a 16 kHz con extracción de features log-mel de 128 bins.
- Ejecución on-device en silicio Apple mediante el runtime Core AI (macOS 27 / iOS 27 o posterior).
- Gestión de caché de hablante y cola FIFO en el host, con política de caché configurable.
- No soporta tool calling, function calling, agentes ni generación de texto: es un modelo puramente de audio.
- Capacidades multilingües: no disponibles como dato declarado; al operar sobre features acústicas, no depende de un idioma concreto.

## Casos de uso

- Transcripción con atribución de hablante en apps de notas de reuniones: el modelo etiqueta cada turno con su hablante cada 10 ms, lo que permite alinear la transcripción de un motor ASR con quién habló en cada momento; la modalidad offline (ventana de 30,4 s) es adecuada para procesar grabaciones completas.
- Subtitulado y actas de reuniones en directo: con `low_latency` (1,04 s) la app puede mostrar en pantalla quién está hablando en tiempo casi real, con pasos de 8,8 ms en M5 Pro.
- Asistentes de voz y agentes conversacionales en iOS: la modalidad `ultra_low_latency` (0,32 s) permite reaccionar a cambios de hablante con mínima espera, útil en interfaces de voz que deben distinguir al usuario de otras personas.
- Análisis de llamadas de atención al cliente: la modalidad offline permite segmentar conversaciones de agente y cliente para métricas de tiempo de habla, silencios y alternancia de turnos.
- Investigación en lingüística y ciencias sociales: procesamiento local de corpus de audio entrevistas sin enviar datos a la nube, aprovechando que todo el cómputo ocurre on-device.
- Herramientas de accesibilidad: identificación de hablantes en tiempo real para personas con dificultades auditivas, mostrando quién habla en cada momento con baja latencia.
- Edición de pódcast y vídeo: la modalidad offline facilita el corte y etiquetado automático por hablante de grabaciones largas antes de la edición.

## Benchmarks y rendimiento

Los datos publicados miden la concordancia con el modelo fuente (no DER contra ground truth), sobre `diarization_example.mp3` (97,6 s, 7 hablantes) en un Apple M5 Pro:

| Modo | Pasos | PSNR de logits | Frames con decisión distinta | Hablantes encontrados (HF / Core AI) | Mediana por paso |
|---|---:|---:|---:|---|---:|
| `low_latency` | 136 | 54,7 dB | 0,09% | 7 / 7 | 8,8 ms |
| `very_low_latency` | 203 | 44,9 dB | 0,91% | 7 / 7 | 8,7 ms |
| `ultra_low_latency` | 407 | 48,9 dB | 0,45% | 7 / 7 | 8,8 ms |
| `offline` | 4 | 45,5 dB | 0,03% | 6 / 6 | 10,6 ms |

No se han publicado resultados de benchmarks estándar (DER, MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el bundle pesa ~154 MB y el `.aimodel` ocupa 191 MB en float16, por lo que cabe holgadamente en memoria unificada de cualquier dispositivo Apple moderno.
- GPU recomendadas: silicio Apple con soporte de Core AI (macOS 27 / iOS 27 o posterior); las mediciones se hicieron en un Apple M5 Pro.
- Cabe en GPU de consumo: sí, en cualquier Mac o dispositivo iOS compatible con Core AI; no está pensado para GPU NVIDIA ni AMD.
- Opciones de despliegue: runtime Core AI de Apple mediante el paquete Swift `CoreAIDiarization` de `apple/coreai-models`; no es compatible con vLLM, llama.cpp, Ollama ni TGI, ni con `transformers` o NeMo.
- Latencia y throughput: mediana por paso de 8,7 a 10,6 ms según modo en M5 Pro; latencia de audio por paso de 0,32 a 30,4 s según modalidad (excluyendo cómputo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coreai-nemotron-3-diarization-float16 (este) | 99M | ventana estática 532-684 frames | `.aimodel` (Core AI) | OpenMDW 1.1 | Hugging Face, on-device Apple |
| coreai-ht5-nemotron-3-diarization-float16-split | 99M (4 copias de pesos) | misma geometría por modo | `.aimodel` (Core AI) | OpenMDW 1.1 | Hugging Face, ~619 MB |
| nvidia/Nemotron-3-Diarization (fuente) | 99M | misma arquitectura | PyTorch / NeMo | OpenMDW 1.1 | Hugging Face, requiere `transformers`/NeMo |

No se dispone de datos de otros modelos de diarización comparables en la información proporcionada.

## Limitaciones y advertencias

- No son pesos PyTorch: el repositorio no carga con `transformers` ni NeMo; solo funciona con el runtime Core AI de Apple en macOS 27 / iOS 27 o posterior.
- Solo float16: no hay variantes cuantizadas a int8/int4 en este repositorio.
- Máximo de 8 hablantes; en el modo offline del ejemplo se detectaron 6 frente a 7 en streaming, lo que sugiere variabilidad según la modalidad.
- Las métricas publicadas miden concordancia con el modelo fuente, no DER contra verdad de referencia; no deben interpretarse como precisión absoluta.
- Sesgos conocidos: no disponibles en la información proporcionada; dependen del dataset de entrenamiento original de NVIDIA.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí puede asignar mal hablantes en audio con solapamientos, ruido o hablantes similares.
- Restricciones de licencia: OpenMDW 1.1, la misma del modelo fuente; conviene revisar los términos para uso comercial en la model card upstream de NVIDIA.
- Dependencia de plataforma: atado al ecosistema Apple; no hay soporte para Linux, Windows ni Android.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en noviembre de 2026; es una exportación reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bjnortier/coreai-nemotron-3-diarization-float16
- Modelo fuente (NVIDIA): https://huggingface.co/nvidia/Nemotron-3-Diarization
- Exportación dividida heredada: https://huggingface.co/bjnortier/coreai-ht5-nemotron-3-diarization-float16-split
- Repositorio Apple Core AI Models: https://github.com/apple/coreai-models
- Documentación de Apple Core AI: https://developer.apple.com
- Licencia OpenMDW 1.1: https://huggingface.co/nvidia/Nemotron-3-Diarization
