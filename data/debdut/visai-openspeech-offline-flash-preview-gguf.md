# debdut/visai-openspeech-offline-flash-preview-gguf

## Resumen

VISAI OpenSpeech Offline Flash Preview (GGUF F16) es una conversión a formato GGUF en precisión F16 del modelo original VISAI-AI/visai-openspeech-offline-flash-preview, un sistema de reconocimiento automático del habla (ASR) de tipo FastConformer con decodificación CTC. El modelo está orientado a la transcripción offline de audio en tres idiomas: tailandés (th), inglés (en) y chino (zh). Lo publica el usuario debdut en Hugging Face como conversión del modelo de VISAI-AI.

El modelo cuenta con aproximadamente 263 millones de parámetros de pesos completos, un encoder de 18 capas con dimensión oculta de 768, 12 cabezas de atención y subsampling de factor 8, lo que reduce la longitud temporal de la entrada antes de la capa CTC. Su rasgo diferencial es la capacidad de generar marcas de tiempo con resolución de 80 ms por token, algo útil para alineación y subtitulado. No soporta streaming: es un modelo puramente offline.

La relevancia de esta ficha radica en que el formato GGUF facilita el despliegue en entornos con recursos limitados, aunque el autor advierte de que el runtime transcribe-cpp todavía no implementa la arquitectura `visai-openspeech`, por lo que la inferencia con este GGUF aún no está disponible en esa herramienta. El repositorio ocupa 0,5 GB y contiene 842 tensores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder transformer con convoluciones) + cabeza CTC |
| Parametros totales | 263.364.872 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR offline; resolución temporal de token de 80 ms) |
| Tipos de cuantizacion | F16 (sin cuantizar; el repo solo incluye F16 GGUF) |
| Idiomas soportados | tailandés (th), inglés (en), chino (zh) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (F16), 842 tensores, 528,40 MB |

Datos adicionales de la arquitectura extraídos de los metadatos del GGUF:

| Parametro | Valor |
|---|---|
| d_model | 768 |
| n_layers | 18 |
| n_heads | 12 |
| ffn_hidden | 2048 |
| conv_kernel | 9 |
| subsampling | 8 |
| rope_base | 10000.0 |
| qk_norm | true |
| xscaling | true |
| Frecuencia de muestreo | 16000 Hz |
| n_fft | 512 |
| win_length | 400 |
| hop_length | 160 |
| n_mels | 80 |
| preemph | 0.97 |
| mel_norm | slaney |
| Tokenizador | SentencePiece, 21.885 tokens |
| CTC blank_id | 0 |
| CTC text0_id | 888 |
| Timestamps | sí, resolución de 80 ms |
| Streaming | no (offline) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer, una variante del Conformer que combina bloques de atención multi-cabeza con convoluciones depthwise y aplica subsampling de factor 8 al frente de la red para reducir la secuencia temporal. El encoder tiene 18 capas, dimensión de modelo 768, 12 cabezas de atención, FFN de 2048 y kernel convolucional de 9. Incorpora RoPE con base 10000, normalización QK (`qk_norm=true`) y `xscaling=true`. El frontend de audio extrae 80 mel-espectrogramas con ventana de 400 muestras, hop de 160 muestras, FFT de 512 y preénfasis de 0,97, a 16 kHz.

La cabeza de salida es CTC (Connectionist Temporal Classification) con blank_id 0 y text0_id 888 sobre un vocabulario SentencePiece de 21.885 tokens compartido entre los tres idiomas. El modelo es offline: no hay modo streaming. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO; esos datos no están disponibles en la model card proporcionada.

## Capacidades

- Reconocimiento automático del habla offline en tailandés, inglés y chino.
- Generación de marcas de tiempo con resolución de 80 ms por token, útil para alineación palabra-audio y subtitulado.
- Decodificación CTC, adecuada para transcripción rápida sin necesidad de un decodificador autorregresivo.
- Tokenizador SentencePiece multilingüe compartido (21.885 tokens).
- No soporta streaming (procesamiento offline por diseño).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido; no disponibles.

## Casos de uso

- Subtitulado y transcripción de vídeo en tailandés, inglés o chino: las marcas de tiempo de 80 ms permiten generar subtítulos alineados con el audio sin post-procesado adicional de alineación forzada.
- Atención al cliente en centros de contacto multilingües: transcripción offline de grabaciones de llamadas en los tres idiomas soportados para análisis de calidad y generación de actas.
- Indexación y búsqueda de archivos de audio: convertir grabaciones (reuniones, podcasts, clases) en texto buscable en tailandés, inglés o chino.
- Extracción de datos en entornos sin conectividad: al ser un modelo offline y de tamaño moderado (263 M de parámetros en F16, ~528 MB), puede desplegarse en dispositivos con recursos limitados para transcribir en local.
- Análisis de contenido audiovisual para moderación o cumplimiento: transcripción por lotes de material en los idiomas soportados para revisiones automáticas.
- Pipeline de datos para entrenamiento de modelos de lenguaje: generación de corpus transcritos a partir de audio en tailandés, inglés y chino con marcas temporales para alineación.
- Investigación en ASR multilingüe: modelo base para experimentos de fine-tuning o comparación de arquitecturas FastConformer con CTC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en F16: aproximadamente 0,5-1 GB para los pesos (528,40 MB) más memoria para activaciones y buffers de audio; el consumo total dependerá del runtime y de la longitud del audio.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no requiere GPU de datacenter. En CPU es viable por el tamaño reducido del modelo, aunque la latencia no está documentada.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, GTX 1650, RTX 3060, RTX 4090) e incluso en hardware integrado con suficiente memoria.
- Opciones de despliegue: el formato es GGUF, pero el autor advierte de que `transcribe-cpp` todavía no implementa la arquitectura `visai-openspeech` (`load failed: unsupported architecture`), por lo que la inferencia con este GGUF no está disponible en esa herramienta. No se documentan otras opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el modelo se sitúa en la categoría de ASR FastConformer-CTC de ~260 M de parámetros, comparable en tamaño a modelos ASR de rango medio, pero no se dispone de cifras de rendimiento para establecer una comparación cuantitativa con alternativas concretas.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VISAI OpenSpeech Offline Flash Preview (GGUF F16) | 263.364.872 | no disponible (ASR offline, 80 ms/token) | th, en, zh | CC-BY-SA-4.0 | GGUF en Hugging Face; runtime transcribe-cpp aún no soportado |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El runtime `transcribe-cpp` no implementa la arquitectura `visai-openspeech`, por lo que este GGUF no puede cargarse todavía en esa herramienta; la inferencia con GGUF no está disponible en ese entorno.
- Modelo offline sin soporte de streaming: no es adecuado para transcripción en tiempo real.
- Solo cubre tres idiomas (tailandés, inglés, chino); el rendimiento fuera de esos idiomas no está documentado.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de precisión (WER) en los idiomas soportados.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución y obliga a compartir obras derivadas bajo la misma licencia; hay que revisar las implicaciones de la cláusula ShareAlike en productos propietarios.
- Riesgo de alucinación y errores de transcripción inherente a los modelos CTC, especialmente en audio con ruido, acentos o solapamiento de hablantes; no hay datos publicados sobre tasas de error.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversión reciente y poco validada por la comunidad.
- No se documentan sesgos conocidos ni limitaciones específicas de contexto; no disponible.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/debdut/visai-openspeech-offline-flash-preview-gguf
- Modelo original: https://huggingface.co/VISAI-AI/visai-openspeech-offline-flash-preview
