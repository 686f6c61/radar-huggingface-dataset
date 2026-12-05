# aufklarer/Qwen3-ForcedAligner-0.6B-CoreML-FP16

## Resumen

Qwen3-ForcedAligner-0.6B-CoreML-FP16 es la conversion a CoreML en precision FP16 del modelo Qwen/Qwen3-ForcedAligner-0.6B, publicada por el usuario aufklarer. El modelo original, desarrollado por el equipo Qwen de Alibaba, es un alineador forzado (forced aligner) de audio y texto: dado un clip de audio y su transcripcion, predice las marcas temporales a nivel de palabra. Esta version concreta empaqueta el modelo para ejecutarse de forma nativa en Apple Silicon (macOS/iOS) mediante CoreML, aprovechando GPU y Neural Engine.

La relevancia de esta conversion es practica: el modelo base es un transformer de aproximadamente 600 millones de parametros que en su forma original requiere PyTorch o infraestructura de servidor, mientras que esta variante permite ejecutar alineacion forzada en local, en un portatil o dispositivo movil Apple, con latencias del orden de cientos de milisegundos por clip de 20 segundos. La inferencia es no autorregresiva: una sola pasada forward sobre un prompt con plantilla de chat que contiene audio y texto, seguida de argmax en las posiciones de timestamp y una correccion de monotonicidad mediante LIS (Longest Increasing Subsequence).

El modelo soporta nueve idiomas (ingles, chino, japones, coreano, aleman, frances, espanol, italiano y ruso) y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 1,8 GB e incluye el encoder de audio, el decoder de texto, la tabla de embeddings en fp16 crudo y los ficheros del tokenizador BPE de Qwen3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder no autorregresivo (encoder de audio de 24 capas con block-attention + decoder de texto de 28 capas con cabeza de clasificacion de 5000 clases) |
| Parametros totales | ~0,6 mil millones (modelo base Qwen3-ForcedAligner-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; entrada de audio fija de 30 s de mel y longitud de texto fija T=768 tokens |
| Tipos de cuantizacion | FP16 (este repo); INT8 paletizado k-means en variante companera; 4bit, 5bit, 8bit y bf16 en variantes MLX |
| Idiomas soportados | en, zh, ja, ko, de, fr, es, it, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreML (.mlmodelc / .mlpackage) + tabla de embeddings fp16 binaria cruda (embed_tokens.fp16.bin) + tokenizador BPE (vocab.json, merges.txt) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno del Qwen3-ForcedAligner original: un encoder de audio de 24 capas con atencion por bloques que procesa una entrada mel fija de 30 segundos y devuelve embeddings de audio junto con la longitud real de salida; y un decoder de texto de 28 capas no autorregresivo con una cabeza de clasificacion de 5000 clases que opera sobre una secuencia fija de T=768 tokens. La inferencia consiste en una unica pasada forward sobre un prompt con plantilla de chat (system + audio + assistant + slots de tipo word y etiquetas de timestamp), seguida de argmax en las posiciones de timestamp y una correccion de monotonicidad mediante LIS. La mascara causal se incrusta en el grafo exportado como constante con relleno finito de -1e4 (no -inf) para evitar NaN en la softmax fp16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La conversion a CoreML preserva los pesos aprendidos y la precision FP16; las modificaciones introducidas son de compatibilidad de grafo: el decoder CPU-compatible usa Float32 en 113 calculos de normalizacion RMS, y el decoder compatible con Neural Engine sustituye pow(x, 2) por mul(x, x) en 113 cadenas de normalizacion RMS para corregir clases de timestamp incorrectas en runtimes antiguos. La tabla de embeddings se sirve como binario fp16 crudo mapeado en memoria por el runtime Swift (coste de ~0,5 ms por alineacion frente a los ~70 ms de un round-trip por mlpackage).

## Capacidades

- Alineacion forzada de audio y texto: predice marcas temporales a nivel de palabra en una sola pasada forward no autorregresiva.
- Procesamiento de audio con entrada mel fija de 30 segundos y devolucion de la longitud real de salida.
- Soporte multilingue en nueve idiomas: ingles, chino, japones, coreano, aleman, frances, espanol, italiano y ruso.
- Salida de timestamps por palabra con correccion de monotonicidad mediante LIS.
- Ejecucion en Apple Silicon con aceleracion por GPU y Neural Engine mediante CoreML.
- Variantes de decoder para CPU exclusiva, GPU y Neural Engine, con bundles versionados.
- Integracion con el runtime Swift speech-swift y CLI (`speech align audio.wav --engine coreml`).
- No es un modelo generativo de texto libre ni un ASR: requiere que se le proporcione la transcripcion junto con el audio.

## Casos de uso

- Subtitulado automatico con sincronizacion precisa: dado un audio y su transcripcion, el modelo genera marcas de inicio y fin por palabra que se pueden exportar a formatos SRT o VTT con precision sub-100 ms, adecuado para pipelines de video bajo demanda.
- Karaoke y resaltado de letras en tiempo real: los timestamps por palabra permiten resaltar la palabra que se esta pronunciando en una app movil iOS, ejecutando el modelo en el dispositivo sin enviar audio a la nube.
- Edicion de audio basada en transcripcion: en herramientas de edicion de podcast o video, los timestamps por palabra permiten cortar, mover o eliminar segmentos seleccionando texto, con la ventaja de que el modelo corre localmente en un Mac.
- Analisis de calidad de locucion y doblaje: comparar la duracion real de cada palabra con la esperada en una locucion para detectar desincronizaciones o ritmos anomalos en produccion audiovisual.
- Datasets de habla para entrenamiento de ASR: alinear transcripciones con audio para generar corpus con etiquetas temporales a nivel de palabra, aprovechando el RTF de 0,015 (unas 67 veces mas rapido que tiempo real en un M2 Max) para procesar grandes volumenes en local.
- Accesibilidad en dispositivos Apple: transcripcion sincronizada en apps de lectura o aprendizaje de idiomas que necesitan resaltar el texto a medida que se reproduce el audio, sin conexion y con baja latencia.
- Investigacion en fonetica y prosodia: extraccion de duraciones por palabra y por idioma en corpus multilingues, con soporte para nueve lenguajes y ejecucion reproducible en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de alineacion (por ejemplo, error medio de frontera en ms) en la informacion disponible. Los unicos datos de rendimiento publicados son mediciones de inferencia en un M2 Max (64 GB, build de debug, clip de 20 s):

| Metrica | Valor |
|---|---|
| RTF (real-time factor) | 0,015 (67x mas rapido que tiempo real) |
| RSS pico | 1071 MB |
| Tiempo mediano de alineacion | ~297 ms |
| Desglose por etapa | mel=150 ms, encoder=90 ms, embedding=0,5 ms, splice=0 ms, decoder=44 ms, argmax=7 ms |

La validacion de release de los bundles CPU versionados (INT8 y FP16) coincide con las 22 fronteras de palabra corregidas en el fixture de referencia sobre macOS 15.8.2 (24H232), con logits finitos y no nulos.

## Requisitos de hardware

- VRAM/RAM estimada: el repo completo ocupa 1,8 GB; el encoder pesa ~605 MB, el decoder ~853 MB y la tabla de embeddings ~297 MB. El RSS pico medido en inferencia es de 1071 MB.
- GPU recomendadas: Apple Silicon (M-series) con aceleracion CoreML; el decoder por defecto usa `.cpuAndGPU` y el encoder `.cpuAndNeuralEngine`.
- Cabe en hardware de consumo: si, en cualquier Mac con Apple Silicon; tambien existen bundles para ejecucion exclusiva en CPU y para Neural Engine.
- Opciones de despliegue: CoreML mediante el runtime Swift speech-swift (libreria Qwen3ASR) o la CLI `speech align audio.wav --engine coreml`; variantes MLX (4bit, 5bit, 8bit, bf16) para rutas sin CoreML.
- Latencia y throughput: RTF de 0,015 y ~297 ms por clip de 20 s en M2 Max (build de debug); el desglose por etapa muestra que el mel (150 ms) y el encoder (90 ms) dominan el coste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Idiomas | Licencia | Formato/plataforma |
|---|---|---|---|---|---|
| Qwen3-ForcedAligner-0.6B-CoreML-FP16 (este) | ~0,6 B | audio 30 s fijo, texto T=768 | 9 | Apache 2.0 | CoreML (Apple Silicon) |
| Qwen/Qwen3-ForcedAligner-0.6B (base) | ~0,6 B | audio 30 s fijo, texto T=768 | 9 | Apache 2.0 | PyTorch/safetensors |
| Qwen3-ForcedAligner-0.6B-CoreML-INT8 (companero) | ~0,6 B | audio 30 s fijo, texto T=768 | 9 | Apache 2.0 | CoreML INT8 paletizado (~880 MB, ~35% menos memoria pico) |
| Variantes MLX 4bit/5bit/8bit/bf16 (misma org) | ~0,6 B | audio 30 s fijo, texto T=768 | 9 | Apache 2.0 | MLX (Apple Silicon, sin CoreML) |

No se dispone de datos de benchmarks comparativos de calidad de alineacion frente a alternativas como WhisperX o Montreal Forced Aligner en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo requiere la transcripcion como entrada; no realiza reconocimiento automatico del habla por si mismo.
- La entrada de audio es fija de 30 segundos de mel y el texto tiene longitud fija de T=768 tokens; clips mas largos requieren segmentacion previa.
- El decoder original puede producir clases de timestamp incorrectas en Neural Engine en runtimes antiguos de macOS; es necesario usar el bundle versionado `text_decoder_ane_v1` para ejecucion en `.cpuAndNeuralEngine` o `.all`.
- El decoder legacy devuelve logits todos a cero con ejecucion exclusiva en CPU en macOS 15.8.2; hay que usar `text_decoder_cpu_v1` para `.cpuOnly`.
- Los bundles versionados no deben modificarse in situ; cambios futuros del grafo requieren una nueva version del bundle.
- La validacion fisica en iPhone queda pendiente y es independiente de las pruebas en macOS.
- Las cifras de rendimiento historicas (RTF 0,015, RSS 1071 MB) son de un M2 Max con build de debug y no describen la ejecucion exclusiva en CPU.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni calidad de alineacion por idioma en la documentacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia y condiciones del modelo base Qwen3-ForcedAligner-0.6B.
- El modelo esta disenado para Apple Silicon; en otras plataformas hay que recurrir al modelo base en PyTorch o a las variantes MLX.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aufklarer/Qwen3-ForcedAligner-0.6B-CoreML-FP16
- Modelo base: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
- Variante INT8 companera: https://huggingface.co/aufklarer/Qwen3-ForcedAligner-0.6B-CoreML-INT8
- Runtime Swift speech-swift: https://github.com/soniqo/speech-swift
- Pull request de reparacion de grafo para Neural Engine: https://github.com/soniqo/speech-swift/pull/553
- Ejecucion de verificacion de release: https://github.com/soniqo/speech-swift/actions/runs/42855833533
