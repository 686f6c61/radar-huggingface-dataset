# handy-computer/Nemotron-3-Diarization-gguf

## Resumen

Nemotron-3-Diarization es un modelo de diarización de hablantes (identificar "quién habla y cuándo") desarrollado por NVIDIA y publicado como pesos abiertos. Resuelve un problema clásico en procesamiento de audio: segmentar una grabación o un flujo en directo por hablante, con hasta ocho interlocutores simultáneos. No transcribe: su salida son segmentos con inicio, fin e identificador de hablante ordenado por primera aparición.

La versión aquí descrita es una conversión a GGUF realizada por el usuario handy-computer para el runtime transcribe.cpp, derivada del modelo original nvidia/Nemotron-3-Diarization (commit f667ed7, fijado el 24 de septiembre de 2026). El modelo base emplea un encoder Transformer de 31 capas que emite probabilidades de actividad de hablante cada 10 ms, con unos 99,26 millones de parámetros totales y un repositorio de 0,7 GB.

Su relevancia actual radica en que combina diarización offline y en streaming en un único modelo pequeño, con latencias configurables desde 30,4 s hasta 0,32 s, y con degradación mínima tras cuantización a 8 bits (DER de 9,21 % en BF16 frente a 9,22 % en Q8_0 sobre AMI IHM test). Eso lo hace viable en CPU, en GPUs de consumo y en dispositivos Apple con Metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 31 capas con salida de actividad de hablante (estilo Sortformer) |
| Parametros totales | 99.259.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en trozos; presets de latencia de 0,32 s a 30,4 s) |
| Tipos de cuantizacion | BF16, F16, Q8_0 (los K-quants se retiraron por politica de cuantizacion) |
| Idiomas soportados | en (la diarización es independiente del idioma, pero solo se declara inglés) |
| Licencia | OpenMDW License 1.1 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue el enfoque Sortformer: un encoder Transformer de 31 capas que produce, cada 10 ms, probabilidades de actividad por hablante. La permutación de hablantes se resuelve ordenando los canales de salida según la primera llegada de cada voz en el audio de entrada. Para streaming incorpora la Arrival-Order Speaker Cache (AOSC) y una cola FIFO, heredadas de Streaming Sortformer, que conservan información de fragmentos anteriores para mantener estables los identificadores de hablante a lo largo de una reunión completa.

La entrada es audio mono a 16 kHz. El modelo no genera texto ni timestamps de transcripción: solo segmentos de hablante. Los detalles sobre volumen de datos de entrenamiento, composición del dataset y uso de RLHF o DPO no están disponibles en la información proporcionada. La conversión GGUF fue validada numéricamente contra la referencia NeMo en el commit fd75f6e de transcribe.cpp (6 de diciembre de 2026).

## Capacidades

- Diarización de hablantes con hasta 8 interlocutores, con identificadores estables por orden de primera aparición.
- Inferencia offline sobre archivos completos y en streaming sobre audio en directo.
- Presets de latencia seleccionables: 30,4 s (máxima precisión), 1,04 s, 0,64 s y 0,32 s (requiere GPU o CPU rápida).
- Detección de actividad de voz integrada (pipeline voice-activity-detection).
- Salida de segmentos con inicio, fin e identificador de hablante; sin texto.
- API en C con roles de diarización (`transcribe_diarize_run`, `transcribe_diarize_stream_begin`/`_feed`/`_flush`) y bindings en Python, Rust, Swift y TypeScript.
- No soporta traducción ni detección de idioma según los metadatos de transcribe.cpp.

## Casos de uso

- Actas de reuniones: procesar la grabación completa con el preset `very_high_latency` para obtener la secuencia de turnos de palabra y atribuir después una transcripción externa a cada hablante.
- Subtitulado en directo con etiqueta de hablante: usar `low_latency` (1,04 s) o `very_low_latency` (0,64 s) junto a un sistema ASR para mostrar quién habla en cada momento en retransmisiones o webinars.
- Análisis de centros de llamadas: segmentar conversaciones agente-cliente y calcular tiempos de habla, solapamientos y silencios por participante para métricas de calidad.
- Investigación cualitativa: diarizar entrevistas grupales o grupos focales de hasta ocho personas en local, sin enviar audio a servicios en la nube, gracias al tamaño reducido del modelo (109 MB en Q8_0).
- Sistemas de accesibilidad: resaltar visualmente al hablante activo en tiempo real en aplicaciones de videoconferencia, con latencia de 0,32 s en equipos con GPU.
- Indexación de archivos de audio: procesar por lotes grandes volúmenes de grabaciones en CPU con el preset por defecto y almacenar los segmentos para búsqueda posterior por hablante.
- Integración embebida: al ser un GGUF de ~100 MB, puede desplegarse en dispositivos de borde o dentro de aplicaciones de escritorio mediante los bindings de Swift o TypeScript.

## Benchmarks y rendimiento

| Metrica | BF16 | F16 | Q8_0 |
|---|---:|---:|---:|
| DER AMI IHM test (%) | 9,21 | 9,21 | 9,22 |
| DER NOTSOFAR MHM eval (%) | 9,85 | 9,85 | 9,78 |

Condiciones: AMI IHM test completo (16 reuniones), batch size 1, decodificado en CPU, preset `very_high_latency`, collar 0, solapamiento puntuado, onset/offset 0,5 sin filtrado. La referencia NeMo bajo el mismo protocolo obtiene 9,21 % DER y 12,89 % JER.

Rendimiento en tiempo real (RTF, mayor es mejor):

| Plataforma | Backend | RTF |
|---|---|---:|
| Apple M4 Max | CPU | 242,39 |
| Apple M4 Max | Metal | 1078,48 |
| AMD Ryzen 7 4750U | CPU | 64,06 |
| AMD Ryzen 7 4750U | Vulkan | 117,69 |

## Requisitos de hardware

- VRAM: el modelo completo ocupa 199 MB en BF16, 201 MB en F16 y 109 MB en Q8_0; la huella en memoria es mínima y cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU con soporte Metal (Apple Silicon) o Vulkan; para el preset `ultra_low_latency` (0,32 s) se recomienda GPU o una CPU rápida.
- GPU de consumo: sí, cabe en cualquier RTX o en un Mac con Apple Silicon; no requiere A100 ni H100.
- Despliegue: transcribe.cpp (CLI, API C y bindings Python, Rust, Swift y TypeScript). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este runtime.
- Latencia y throughput: RTF de 242 en CPU y 1078 en Metal sobre M4 Max; 64 en CPU y 118 en Vulkan sobre Ryzen 7 4750U. Latencias de salida de 30,4 s, 1,04 s, 0,64 s y 0,32 s según preset.
- Entrada: WAV mono a 16 kHz; para otros formatos hay que convertir con ffmpeg.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | DER AMI IHM test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Diarization (este GGUF) | 99,26 M | Streaming con latencia 0,32-30,4 s | 9,21 % (BF16), 9,22 % (Q8_0) | OpenMDW 1.1 | Hugging Face, transcribe.cpp |
| Referencia NeMo (mismo modelo, runtime original) | 99,26 M | no disponible | 9,21 % | OpenMDW 1.1 | NVIDIA NeMo |
| pyannote (familia) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de alternativas en la información proporcionada; la comparación con la referencia NeMo es la única validada bajo el mismo protocolo.

## Limitaciones y advertencias

- No es un modelo de transcripción: no genera texto, solo segmentos de hablante.
- Máximo de 8 hablantes; por encima de ese número la atribución puede degradarse.
- Solo declara soporte de inglés en los metadatos, aunque la tarea de diarización depende más de características acústicas que del idioma.
- El preset `ultra_low_latency` exige GPU o CPU rápida y presenta mayor DER que el preset por defecto.
- Los K-quants no se distribuyen: la política del proyecto indica que empeoran el DER y son más lentos en CPU que Q8_0.
- Riesgo de confusión entre hablantes con voces similares o en audio con solapamiento intenso y ruido; el protocolo de evaluación puntúa solapamiento, pero no se publican métricas específicas por condición.
- La licencia OpenMDW 1.1 es permisiva y permite uso comercial, modificación y redistribución, con concesión de derechos de patente y bases de datos; al redistribuir hay que incluir los ficheros LICENSE y NOTICE del repositorio.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.
- Requiere audio mono a 16 kHz; el remuestreo y la conversión a mono corren a cargo del usuario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/handy-computer/Nemotron-3-Diarization-gguf
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Commit del modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization/commit/f667ed7
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación: https://github.com/handy-computer/transcribe.cpp/tree/fd75f6e
- Documentación del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/Nemotron-3-Diarization.md
- Blog de NVIDIA sobre diarización: https://huggingface.co/blog/nvidia/nemotron-diarization
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Paper Sortformer (arXiv:2409.06656): https://arxiv.org/abs/2409.06656
- Paper Streaming Sortformer (arXiv:2507.18446): https://arxiv.org/abs/2507.18446
- Referencia arXiv:2605.15442: https://arxiv.org/abs/2605.15442
- Referencia arXiv:2507.09226: https://arxiv.org/abs/2507.09226
- Referencia arXiv:2408.13106: https://arxiv.org/abs/2408.13106
