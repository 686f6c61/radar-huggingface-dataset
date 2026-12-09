# FazonNexus/parakeet-ja-fazon

## Resumen

parakeet-ja-fazon es un ajuste fino del modelo de reconocimiento automático del habla parakeet-tdt_ctc-0.6b-ja de NVIDIA, desarrollado por FazonNexus. Está especializado en japonés coloquial y hablado de forma informal: retransmisiones en directo, colaboraciones entre creadores, comentarios de gameplay y motovlogs, con una presencia notable del dialecto de Kansai. El modelo se distribuye principalmente en formato ONNX para su ejecución sin NeMo ni PyTorch, e incluye una variante que funciona directamente en el navegador mediante WebGPU.

El modelo parte de la arquitectura NeMo Conformer con decodificación TDT (Token-and-Duration Transducer) del modelo base de NVIDIA, de aproximadamente 600 millones de parámetros. FazonNexus realizó tres rondas de ajuste fino sobre el cabezal TDT, el decodificador y las 8 capas superiores de las 24 del codificador, congelando el resto para que el entrenamiento cupiera en una GPU de 12 GB. El resultado es un modelo de 0,6B de parámetros orientado a transcripción de audio japonés espontáneo.

Su relevancia actual radica en dos factores: por un lado, la disponibilidad de pesos en múltiples cuantizaciones (int8, fp16, int4) que permiten desplegarlo desde un navegador hasta un servidor con GPU, y por otro, la especialización en un dominio (habla informal japonesa con dialecto) que los modelos genéricos suelen cubrir peor. El repositorio ocupa 5,1 GB e incluye tanto los grafos ONNX como el checkpoint original en formato NeMo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer con decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | ~600 millones (0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; se recomienda procesar clips de hasta ~30 s y trocear audios largos en puntos de silencio |
| Tipos de cuantizacion | int8 (weight-only, conv en fp16), fp16, int4 |
| Idiomas soportados | Japonés (ja), con cobertura de dialecto de Kansai |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder-model y decoder_joint-model), NeMo (.nemo), ficheros auxiliares float32 (mel filterbank, ventana Hann) |

## Arquitectura y entrenamiento

El modelo es un Conformer de NVIDIA con decodificación TDT, exportado a ONNX con el mismo esquema que utiliza onnx-asr. El codificador procesa características de audio de 16 kHz con pre-énfasis de 0,97, FFT de 512 puntos, ventana Hann de 25 ms, salto de 10 ms, 80 log-mels y normalización por enunciado. La decodificación emplea búsqueda voraz TDT con duraciones de 0 a 4 y un máximo de 10 símbolos por fotograma. El vocabulario consta de 3.072 piezas SentencePiece más el token `<blk>`.

El ajuste fino se realizó en tres rondas sobre el cabezal TDT, el decodificador y las 8 capas superiores de las 24 del codificador, manteniendo congelado el resto. Se utilizaron aproximadamente 180 horas de japonés coloquial extraídas de YouTube (retransmisiones individuales, colaboraciones multijugador, gameplay y motovlogs), etiquetadas con transcripciones de ASR comerciales (Soniox, MAI-Transcribe) y con subtítulos propios de los creadores cuando existían. Al ser etiquetas generadas por máquina, el modelo hereda sus convenciones: escribe muletillas y coletillas (あの, うん), deletrea risas y reproduce las elecciones de kanji y kana de esos motores.

## Capacidades

- Reconocimiento automático del habla en japonés, con especial énfasis en habla espontánea e informal.
- Transcripción de audio de una sola persona (retransmisiones, motovlogs) y de varias personas (colaboraciones, gameplay).
- Cobertura del dialecto de Kansai y de registros coloquiales.
- Generación de subtítulos SRT con marcas de tiempo por línea (mediante `transcribe.py`), además de salida en texto plano y JSON.
- Ejecución en navegador con WebGPU o CPU sin que el audio salga del equipo del usuario.
- Ejecución en Python con onnxruntime, sin necesidad de NeMo ni PyTorch.
- Compatibilidad con el ecosistema NeMo a través del checkpoint `.nemo` original.
- No dispone de tool calling, capacidades de agente ni procesamiento multimodal más allá del audio.

## Casos de uso

- Subtitulado de retransmisiones en directo: el modelo está entrenado específicamente con audio de livestreams de un solo hablante, por lo que genera subtítulos SRT con marcas de tiempo por línea adecuados para publicar en plataformas de vídeo.
- Transcripción de motovlogs: el ajuste incluye vlogs de motocicleta con un único hablante, un escenario con ruido de viento y motor donde el modelo mantiene un CER de kana del 6,8% en el conjunto de prueba del autor.
- Herramienta de transcripción en el navegador: la variante int8 (795 MB) permite ofrecer transcripción local vía WebGPU sin enviar audio a servidores, útil para herramientas de privacidad.
- Procesamiento por lotes en servidor: con onnxruntime-gpu y la variante fp16 (1,24 GB) se puede integrar en pipelines de generación de subtítulos para archivos de vídeo largos, troceando en segmentos de ≤30 s en puntos de silencio.
- Análisis de contenido de creadores: transcripción de colaboraciones multijugador para indexación, búsqueda o resumen posterior; conviene tener en cuenta el CER de ~21% en audio con solapamiento de voces.
- Investigación sobre ASR dialectal: el modelo sirve como base para estudiar el rendimiento en dialecto de Kansai y habla coloquial, y como punto de partida para ajustes posteriores con el checkpoint NeMo.
- Prototipado rápido sin GPU dedicada: la variante int4 (529 MB) permite ejecutar transcripción en CPU o en GPUs de gama baja para pruebas de concepto.

## Benchmarks y rendimiento

El autor publica el error de carácter (CER) en kana, calculado con referencias generadas por máquina, sobre audio reservado:

| Conjunto de prueba | CER (kana) |
|---|---|
| Retransmisión de un solo hablante (3,5 h reservadas) | 4,7% |
| Motovlogs, un único piloto | 6,8% |
| Colaboraciones multijugador con voces solapadas | ~21% |

Comparación de las variantes ONNX frente al modelo NeMo original sobre las mismas 150 clips difíciles de colaboraciones:

| Variante | CER (kana) | Diferencia de caracteres frente a NeMo |
|---|---|---|
| int8 | 21,3% | 0,4% |
| int4 | 21,5% | 7% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el ajuste fino se entrenó en una GPU de 12 GB, y las variantes ONNX van de 529 MB (int4) a 1,24 GB (fp16) más 46 MB del decodificador.
- GPU recomendadas: cualquier GPU compatible con onnxruntime-gpu; para WebGPU se requiere soporte de `shader-f16` si se usa la variante fp16 en navegador.
- Cabe en GPU de consumo: sí; la variante int4 (529 MB) y la int8 (795 MB) son aptas para GPUs de gama media y baja, e incluso para ejecución en CPU.
- Opciones de despliegue: onnxruntime (CPU/GPU), navegador con WebGPU, NeMo (con el checkpoint `.nemo`), y el script `transcribe.py` incluido. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parakeet-ja-fazon | ~0,6B | clips de ~30 s recomendados | 4,7%–21% CER kana según dominio | CC-BY-4.0 | ONNX y NeMo en Hugging Face |
| nvidia/parakeet-tdt_ctc-0.6b-ja (base) | ~0,6B | clips de ~30 s recomendados | referencia del ajuste; el fine-tune difiere en 0,4% (int8) a 7% (int4) de caracteres | CC-BY-4.0 | NeMo en Hugging Face |
| Alternativas ASR japonesas de propósito general | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo base de NVIDIA, del que este es un ajuste fino especializado en habla informal y dialecto de Kansai. No se dispone de datos de otros modelos ASR japoneses en la información proporcionada.

## Limitaciones y advertencias

- Nombres propios y palabras poco frecuentes: son puntos débiles reconocidos por el autor.
- Solapamiento de voces: el CER sube a ~21% en colaboraciones donde varias personas hablan a la vez.
- Música, BGM y ruido de viento degradan la transcripción.
- Alucinación en tramos largos sin habla: puede repetir sílabas (はいはいはい…, ははは…).
- Como cualquier modelo ASR, puede transcribir cosas que no se dijeron; conviene verificar contra el audio cualquier contenido crítico.
- Las etiquetas de entrenamiento son generadas por máquina, por lo que el modelo hereda sus convenciones de muletillas, risas y elección de kanji/kana.
- Idioma limitado al japonés; no soporta otros idiomas.
- Licencia CC-BY-4.0: permite uso comercial con atribución a NVIDIA (modelo base) y a Fazon Nexus (ajuste fino).
- La variante int4 difiere del modelo original en un 7% de caracteres, lo que puede ser relevante en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FazonNexus/parakeet-ja-fazon
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt_ctc-0.6b-ja
- Herramienta de transcripción en navegador: https://fazon.nexus/tools/transcribe/
- Sitio del autor: https://fazon.nexus
- Repositorio onnx-asr (esquema de exportación ONNX): https://github.com/istupakov/onnx-asr
