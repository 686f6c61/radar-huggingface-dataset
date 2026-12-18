# altalt-org/cohere-transcribe-2.0-nano-coreml

## Resumen

`altalt-org/cohere-transcribe-2.0-nano-coreml` es una conversión a Core ML del encoder del modelo de reconocimiento automático del habla (ASR) `CohereLabs/cohere-transcribe-2.0-nano`, realizada por el usuario `altalt-org`. El paquete contiene únicamente el encoder compilado como programa Core ML para iOS 18, con cuantización de pesos int8 por canal, y está pensado para ejecutarse en dispositivos Apple (iPhone, iPad, Mac con Neural Engine). El decoder, la cabeza CTC y la cabeza de límites de palabra (word boundary) no se incluyen: los debe aportar el cliente por separado.

El modelo base es un sistema ASR de Cohere Labs de la familia "transcribe 2.0" en variante "nano", con arquitectura de encoder transformer con RoPE y salidas auxiliares CTC y de word boundaries. La conversión fija la función `t3512`, que acepta un espectrograma mel con padding de forma `[1, 3512, 128]` y una máscara de prefijo `[1, 3512]`, y devuelve tres tensores (`enc`, `h_ctc`, `h_wb`) de forma `[1, 439, 768]`.

Su relevancia es práctica: permite ejecutar un encoder ASR de 768 dimensiones de forma local y sin conexión en hardware Apple, con cuantización int8 y sin dependencia de frameworks de servidor. El repositorio ocupa 0,3 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer con RoPE (modelo base Cohere Transcribe 2.0 Nano); empaquetado como programa Core ML |
| Parametros totales | no disponible (el repo pesa 0,3 GB con cuantizacion int8 por canal) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; entrada fija de 3512 frames mel y salida de 439 posiciones |
| Tipos de cuantizacion | int8 por canal (per-channel) en pesos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`nano-encoder-3512-v1.mlmodelc.zip`), libreria `coreml` |
| Dimension de embedding | 768 |
| Entrada | `mel` `[1, 3512, 128]` con padding + `prefix_mask` `[1, 3512]` |
| Salidas | `enc`, `h_ctc`, `h_wb`, cada una `[1, 439, 768]` |
| Funcion Core ML | `t3512` |
| Plataforma objetivo | iOS 18 (Core ML) |
| SHA-256 del zip | `975783a226d860a02c4f5100908256b47a1c4dbe644077d78403745a81c4cde6` |

## Arquitectura y entrenamiento

El componente distribuido es el encoder del modelo base `CohereLabs/cohere-transcribe-2.0-nano`, un encoder transformer con Rotary Positional Embeddings (RoPE) que procesa espectrogramas mel y produce representaciones de 768 dimensiones. La conversión a Core ML aplica máscara explícita sobre el padding, usa tablas RoPE fijas y acota el epsilon de normalización para evitar problemas en precisión media (half precision). La cuantización es int8 por canal.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF, DPO u otras técnicas de alineación. Tampoco se detalla el mecanismo de decodificación del sistema completo (el decoder se suministra aparte). Las salidas `h_ctc` y `h_wb` sugieren que el sistema base emplea una cabeza CTC y una cabeza auxiliar de detección de límites de palabra para segmentación temporal, pero su implementación no forma parte de este repositorio.

## Capacidades

- Reconocimiento automático del habla (ASR) a través del encoder; la transcripción completa requiere aportar el decoder y las cabezas por separado.
- Extracción de representaciones de audio (`enc`) de 768 dimensiones para 439 posiciones temporales.
- Salida CTC (`h_ctc`) para alineamiento y decodificación sin atención.
- Salida de word boundaries (`h_wb`) para segmentación temporal a nivel de palabra.
- Ejecución local en dispositivos Apple mediante Core ML y Neural Engine, sin conexión a red.
- Entrada de longitud fija (3512 frames mel); no se documenta soporte de audio de duración variable sin troceado previo.
- No se documenta soporte de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción offline en iOS: integrar el encoder en una app de notas de voz que ejecute el modelo en el Neural Engine y aporte un decoder propio para generar texto sin enviar audio a la nube.
- Subtitulado en tiempo casi real en dispositivos Apple: trocear el audio en ventanas compatibles con 3512 frames mel, ejecutar el encoder y usar `h_wb` para alinear los límites de palabra con los subtítulos.
- Dictado por voz en apps de productividad: el encoder proporciona representaciones y alineamiento CTC que un decoder ligero convierte en texto, manteniendo los datos en el dispositivo.
- Anonimización y análisis de llamadas: procesar grabaciones localmente para obtener transcripciones y marcas temporales por palabra antes de aplicar redacción de datos sensibles.
- Indexación de archivos de audio en macOS: generar transcripciones y segmentos con timestamps para búsqueda full-text sobre grabaciones almacenadas localmente.
- Prototipado de investigación en ASR: usar el encoder cuantizado int8 como extractor de características para experimentar con decoders propios o cabezas CTC alternativas sin depender de GPUs.
- Evaluación de despliegue en edge: medir latencia y consumo del encoder en iPhone/iPad antes de decidir si se adopta el modelo base completo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la forma de entrada/salida, la función Core ML (`t3512`), la cuantización int8 por canal y el hash SHA-256 del archivo; no incluye métricas de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio pesa 0,3 GB; con pesos int8 el encoder debería ocupar del orden de cientos de MB en memoria, aunque no se publica una cifra exacta.
- GPU recomendadas: no aplica GPU de escritorio; el destino es el Neural Engine de Apple (iPhone, iPad, Mac con chip Apple Silicon) bajo iOS 18 o superior.
- Compatibilidad con GPU consumer: no está pensado para GPUs NVIDIA/AMD; requiere el runtime de Core ML.
- Opciones de despliegue: Core ML en iOS 18/macOS; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al ser un encoder ASR empaquetado en formato `.mlmodelc`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `altalt-org/cohere-transcribe-2.0-nano-coreml` | Encoder ASR (Core ML) | no disponible (repo 0,3 GB, int8) | 3512 frames mel fijos | Apache 2.0 | Core ML | Solo encoder; decoder y cabezas aparte |
| `CohereLabs/cohere-transcribe-2.0-nano` | Modelo ASR completo | no disponible | no disponible | no disponible en esta ficha | no disponible | Modelo base del que deriva la conversión |
| Whisper (OpenAI) | ASR encoder-decoder | 39M–1,55B según variante | 30 s de audio (1500 frames) | MIT | PyTorch, GGUF, Core ML (comunidad) | Referencia habitual de ASR open source; no comparable directamente en parámetros con este encoder |

La comparación con alternativas concretas queda limitada porque no se dispone de especificaciones del modelo base ni de métricas de rendimiento de esta conversión.

## Limitaciones y advertencias

- El repositorio contiene solo el encoder; sin decoder, cabeza CTC y cabeza de word boundaries aportados por el cliente no se pueden generar transcripciones.
- La entrada es de longitud fija (3512 frames mel) con máscara de padding; audios más largos requieren troceado y gestión manual de solapamientos.
- La cuantización int8 por canal puede introducir una degradación de precisión frente al modelo base en punto flotante; no se publican métricas que la cuantifiquen.
- La conversión usa precisión media con epsilon de normalización acotado; pueden existir diferencias numéricas respecto al modelo original.
- No se documentan idiomas soportados ni sesgos conocidos del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `CohereLabs/cohere-transcribe-2.0-nano` antes de distribuirlo.
- Requiere iOS 18 o superior; no funciona en versiones anteriores del sistema.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/altalt-org/cohere-transcribe-2.0-nano-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Revisión concreta del modelo base citada en la model card: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/d99838e261282b5198596c33d7a106ca66230ff0
