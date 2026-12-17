# geobasinas/cohere-transcribe-2.0-nano-onnx

## Resumen

`geobasinas/cohere-transcribe-2.0-nano-onnx` es una conversión a ONNX del modelo de reconocimiento automático del habla (ASR) `CohereLabs/cohere-transcribe-2.0-nano`, publicado por Cohere Labs bajo licencia Apache 2.0. La conversión la ha realizado el propietario del repositorio a partir de los pesos oficiales, sin pesos de terceros, y está pensada para ejecutarse en CPU mediante `onnxruntime`.

El modelo sigue una arquitectura encoder-decoder: un encoder FastConformer que procesa características de audio de 128 dimensiones y un decoder autorregresivo de 4 capas con un proyector intermedio y una cabeza de logits de 16.384 tokens. El repositorio incluye `encoder.onnx` y `decoder.onnx` separados, además de `config.json`, `tokenizer.json`, `processor_config.json` y `chat_template.jinja` copiados del repositorio oficial.

Su relevancia radica en que permite desplegar transcripción multilingüe (14 idiomas) en entornos sin GPU, con un tamaño de repositorio de 1,8 GB y verificación de paridad exacta entre la salida greedy en ONNX y la salida greedy en PyTorch sobre muestras de prueba en inglés y griego.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder: FastConformer (encoder) + proyector + decoder de 4 capas con cabeza de logits |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso limita la generación a 256 tokens) |
| Tipos de cuantización | No disponible (conversión ONNX en float32 según los tipos de entrada/salida de la model card) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`) |

## Arquitectura y entrenamiento

La conversión mantiene la arquitectura del modelo base: un encoder FastConformer que recibe `input_features` float32 de forma `[B, T, 128]` junto con `attention_mask` int64 `[B, T]`, y produce `last_hidden_state` float32 `[B, S, 768]` y `enc_attention_mask` int32 `[B, S]`. El decoder agrupa proyector, 4 capas de decoder y cabeza de logits, sin KV-cache, y recibe `input_ids` int64 `[B, L]`, `encoder_hidden_states` float32 `[B, S, 768]` y `encoder_attention_mask` int32 `[B, S]`, devolviendo `logits` float32 `[B, L, 16384]`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La innovación destacable de esta conversión es la separación en dos grafos ONNX ejecutables con `onnxruntime` en CPU, con paridad verificada frente a la implementación en PyTorch en modo greedy sobre las muestras `en_us-1671__row_000110.wav` (inglés) y `el_gr-1716__row_000235.wav` (griego).

## Capacidades

- Reconocimiento automático del habla (speech-to-text) multilingüe en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Selección explícita del idioma de transcripción mediante el parámetro `language` del procesador (por ejemplo, `language="el"`).
- Modo de transcripción verbatim mediante `transcript_mode="verbatim"`.
- Procesamiento de audio a 16 kHz mono, con características de 128 dimensiones.
- Decodificación autorregresiva greedy con terminación por token especial (id 3 en el ejemplo de la model card).
- Ejecución en CPU mediante `onnxruntime` con `CPUExecutionProvider`.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de reuniones y llamadas en entornos sin GPU: el modelo puede ejecutarse en CPU con `onnxruntime` y transcribir audio de 16 kHz mono en cualquiera de los 14 idiomas soportados, lo que lo hace adecuado para servidores modestos o estaciones de trabajo sin acelerador.
- Subtitulado y generación de actas en varios idiomas: seleccionando el idioma con el parámetro `language` y el modo `verbatim`, se obtienen transcripciones literales aptas para post-procesado en pipelines de documentación.
- Atención al cliente con transcripción previa al análisis: integrar el encoder y el decoder ONNX en un servicio que convierta audio de llamadas en texto antes de pasarlo a un sistema de análisis de sentimiento o clasificación de tickets.
- Procesamiento por lotes de archivos de audio en servidores CPU: al ser un grafo ONNX ejecutable con `onnxruntime`, se puede desplegar en contenedores sin dependencias de CUDA y procesar colas de grabaciones.
- Aplicaciones de accesibilidad en tiempo casi real: transcripción de voz a texto en herramientas de apoyo para personas con discapacidad auditiva, aprovechando la portabilidad de ONNX entre plataformas.
- Investigación en ASR multilingüe: el repositorio sirve como referencia reproducible para comparar la salida greedy en ONNX con la de PyTorch en los idiomas cubiertos.
- Integración en dispositivos edge con CPU: el tamaño de 1,8 GB del repositorio y la ausencia de requisitos de GPU permiten desplegarlo en equipos con recursos limitados, siempre que se acepte la latencia de la decodificación autorregresiva sin KV-cache.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única verificación reportada es la paridad exacta entre la salida greedy en ONNX y la salida greedy en PyTorch sobre las muestras `en_us-1671__row_000110.wav` (inglés) y `el_gr-1716__row_000235.wav` (griego).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo documentado, que usa `CPUExecutionProvider`; no se proporcionan cifras de memoria para ejecución en GPU.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no documentada; el repositorio está orientado a CPU con `onnxruntime`.
- Opciones de despliegue: `onnxruntime` (CPU) con los grafos `encoder.onnx` y `decoder.onnx`; el procesador se carga con `transformers.AutoProcessor` usando `trust_remote_code=True`.
- Latencia y throughput estimados: no disponibles. El ejemplo de la model card limita la generación a 256 tokens y el decoder no usa KV-cache, lo que implica recálculo completo en cada paso.
- Tamaño del repositorio: 1,8 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| geobasinas/cohere-transcribe-2.0-nano-onnx | No disponible | No disponible | Paridad greedy verificada con PyTorch en inglés y griego | Apache 2.0 | Hugging Face (ONNX) |
| CohereLabs/cohere-transcribe-2.0-nano | No disponible | No disponible | Modelo base de referencia | Apache 2.0 | Hugging Face (pesos originales) |
| Otras alternativas ASR multilingües | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto o rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- El decoder ONNX no incluye KV-cache, por lo que la decodificación autorregresiva recalcula el estado completo en cada token y resulta más lenta que una implementación con caché.
- La paridad con PyTorch solo se ha verificado en modo greedy y sobre dos muestras (inglés y griego); no hay verificación publicada para el resto de idiomas ni para decodificación con búsqueda.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones específicas de contexto o idioma más allá de la lista de 14 idiomas soportados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria publicada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base `CohereLabs/cohere-transcribe-2.0-nano` para confirmar obligaciones de atribución.
- El uso del procesador requiere `trust_remote_code=True`, lo que implica ejecutar código remoto del repositorio oficial.
- No se proporcionan datos de latencia, throughput ni consumo de memoria en CPU, por lo que el dimensionamiento en producción debe medirse empíricamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/geobasinas/cohere-transcribe-2.0-nano-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
