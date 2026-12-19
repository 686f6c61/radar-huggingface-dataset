# kelexine/moonshine-streaming-tiny-q8

## Resumen

`kelexine/moonshine-streaming-tiny-q8` es un empaquetado en formato GGUF v3 con cuantización Q8_0 del modelo `moonshine-ai/moonshine-streaming-tiny`, un sistema de reconocimiento automático del habla (ASR) en inglés orientado a streaming y a inferencia local en CPU. Lo publica el usuario kelexine como conversión pre-cuantizada del modelo original de Moonshine AI / Useful Sensors, con 44,05 millones de parámetros y un fichero de pesos de 83,61 MB frente a los 169 MB del safetensors F32 original.

El problema que resuelve es doble: por un lado, ofrecer transcripción de voz en tiempo real sin depender de la nube; por otro, reducir a la mitad el espacio en disco y el ancho de banda de memoria para ejecución en dispositivos con recursos limitados. La relevancia actual radica en que el ecosistema de ASR en abierto se está desplazando hacia modelos pequeños, cuantizados y ejecutables en CPU, y este repositorio facilita ese flujo para el runtime `phonon-tts` / `xn`.

Es importante señalar que no se trata de un modelo de lenguaje decoder-only: usa un layout de tensores específico (`moonshine_streaming`) y no es ejecutable con `llama-cli` ni con el resto del ecosistema llama.cpp estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Moonshine streaming ASR (layout de tensores `moonshine_streaming`; no decoder-only LLM) |
| Parametros totales | 44.054.721 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (block size 32); pesos 2D Linear cuantizados, resto en F32 |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | GGUF v3 (`model.q8.gguf`), 83,61 MB |

Detalles adicionales de la cuantización: se cuantizan 97 de los 161 tensores (las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `fc1`, `fc2` y `proj_out` cuya dimensión de entrada es divisible por 32). Se mantienen en F32 `embed_tokens`, `pos_emb`, `embedder.linear` (forma `[320, 80]`), `conv1`, `conv2`, pesos y gammas de LayerNorm, sesgos y `comp.log_k` (promovido de `[]` a `[1]` por compatibilidad con GGUF v3).

## Arquitectura y entrenamiento

El modelo subyacente es un sistema de reconocimiento automático del habla diseñado para operar en modo streaming, con componentes convolucionales (`conv1`, `conv2`), embeddings posicionales (`pos_emb`) y bloques con atención multi-cabeza (`q_proj`, `k_proj`, `v_proj`, `o_proj`) más capas feed-forward (`fc1`, `fc2`) y una proyección de salida (`proj_out`). La presencia de `comp.log_k` sugiere algún mecanismo de compresión o decodificación específico del pipeline de Moonshine, aunque la model card no detalla su función.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. La model card del repositorio cuantizado no documenta innovaciones técnicas más allá de la propia cuantización Q8_0 y de la promoción de `comp.log_k` para compatibilidad con GGUF v3. Tampoco se indica si el modelo emplea decodificación especulativa, atención lineal u otras optimizaciones.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en inglés.
- Transcripción en modo streaming, pensada para audio incremental y micrófono en vivo.
- Procesamiento de ficheros de audio en formatos WAV, MP3, FLAC, OGG y M4A según la documentación de uso de `phonon-tts`.
- Ejecución en CPU local mediante el runtime `xn` y la herramienta `phonon-tts`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del audio de entrada.
- No se documentan capacidades multilingües: el modelo está etiquetado únicamente para inglés.

## Casos de uso

- Transcripción en vivo de reuniones y videollamadas: el modo streaming del modelo permite alimentar audio por fragmentos y obtener texto conforme se habla, sin necesidad de subir el audio a un servicio externo.
- Subtitulado local de vídeo y podcasts: la herramienta `phonon-tts transcribe` acepta MP3, WAV, FLAC, OGG y M4A, de modo que se puede generar una transcripción por lotes en una máquina sin GPU.
- Asistentes de voz en dispositivos embebidos: con 44 millones de parámetros y 83,61 MB en Q8_0, el modelo cabe en dispositivos con poca memoria y puede ejecutarse en CPU, lo que lo hace adecuado para Raspberry Pi o equipos similares.
- Dictado por voz en aplicaciones de escritorio: el modo `--mic` de `phonon-tts` permite integrar dictado continuo en herramientas de productividad sin conexión.
- Indexación y búsqueda de archivos de audio: transcribir grabaciones archivadas para hacerlas buscables por texto, aprovechando que el modelo no requiere GPU.
- Pipelines de accesibilidad: generación de subtítulos automáticos para contenido en inglés en entornos con requisitos de privacidad, ya que todo el procesamiento ocurre localmente.
- Prototipado de sistemas de atención al cliente con entrada de voz: útil como primer eslabón de un pipeline ASR + LLM, siempre que el idioma de entrada sea inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero de pesos ocupa 83,61 MB en Q8_0; con overhead del runtime, el consumo de memoria debería situarse en el orden de unos pocos cientos de MB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible; el modelo está diseñado explícitamente para inferencia en CPU local.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con más de 1 GB de VRAM, aunque no es el escenario objetivo.
- Opciones de despliegue: `phonon-tts` con el runtime `xn` (comandos `phonon-tts download stt`, `phonon-tts transcribe --stt-quant q8` y `phonon-tts transcribe --mic --stt-quant q8`). No es compatible con `llama-cli` ni con el ecosistema llama.cpp estándar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `kelexine/moonshine-streaming-tiny-q8` | 44,05 M | no disponible | en | MIT | GGUF v3 (Q8_0) | Cuantizado para CPU, runtime `phonon-tts` |
| `moonshine-ai/moonshine-streaming-tiny` | 44,05 M | no disponible | en | MIT | Safetensors (F32) | Modelo base, 169 MB |
| Whisper tiny (OpenAI) | ~39 M | 30 s de audio | multilingüe | MIT | Safetensors, GGUF | Ecosistema más amplio, no streaming nativo |
| Whisper base (OpenAI) | ~74 M | 30 s de audio | multilingüe | MIT | Safetensors, GGUF | Mayor tamaño, soporte multilingüe |

La comparativa con Whisper se ofrece como referencia de categoría (ASR pequeño en abierto); no se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- No es un modelo de lenguaje: no genera texto libre, no hace tool calling ni razonamiento; su única función es la transcripción.
- El formato GGUF empleado usa el layout `moonshine_streaming`, incompatible con `llama.cpp` estándar; requiere `phonon-tts` o el runtime `xn`.
- La cuantización Q8_0 introduce una pérdida de precisión respecto al F32 original, aunque en Q8_0 suele ser mínima; no se documentan métricas de degradación (WER u otras).
- No se han publicado benchmarks ni evaluaciones de calidad en la información disponible, por lo que no se puede verificar su precisión frente a alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversión reciente y poco validada por la comunidad.
- Riesgo de alucinación en transcripción: como todo modelo ASR, puede producir texto plausible pero incorrecto en audio con ruido, acentos marcados o vocabulario técnico.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base y del runtime `phonon-tts` por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kelexine/moonshine-streaming-tiny-q8
- Modelo base: https://huggingface.co/moonshine-ai/moonshine-streaming-tiny
- Runtime `phonon-tts`: https://github.com/kelexine/phonon-tts
