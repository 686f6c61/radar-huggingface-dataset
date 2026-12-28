# cstr/parakeet-tdt-0.6b-ja-GGUF

## Resumen

Parakeet TDT-CTC 0.6B (japonés) en formato GGUF es una conversión cuantizada del modelo de reconocimiento automático del habla `nvidia/parakeet-tdt_ctc-0.6b-ja` de NVIDIA, publicada por el usuario cstr para su uso con la herramienta de línea de comandos `crispasr` del proyecto CrispASR. El modelo original es un sistema ASR de unos 600 millones de parámetros especializado en japonés, con puntuación y marcas de tiempo a nivel de palabra, que combina un codificador FastConformer de 24 capas con un decodificador híbrido TDT (Token-and-Duration Transducer) y una cabeza CTC alternativa.

La relevancia de esta conversión reside en que permite ejecutar un modelo ASR japonés de calidad cercana al pipeline oficial de NeMo en entornos ligeros basados en ggml, sin dependencias de PyTorch ni de CUDA, con archivos de entre 408 MB y 1,25 GB. El modelo consigue un 6,4 % de CER en el conjunto JSUT basic5000 y ofrece marcas de tiempo por token de forma gratuita gracias a la cabeza de duración del decodificador TDT, con una resolución de 80 ms por fotograma.

La ficha se centra en la versión GGUF distribuida por cstr, que incluye tanto el decodificador TDT como la cabeza CTC (añadida en julio de 2026) y cuya variante Q4_K fue corregida el 28 de diciembre de 2026 para eliminar un bucle de repetición en el decodificador TDT que afectaba a la versión anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida FastConformer (24 capas, d=1024) + decodificador TDT con cabeza CTC opcional |
| Parametros totales | 622.538.855 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Encoder numerico hasta ~12 s por pasada; audio > 30 s segmentado por VAD en tramos de 12 s en CrispASR v0.8.8+ |
| Tipos de cuantizacion | F16, Q8_0, Q4_K |
| Idiomas soportados | Japones (ja) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (ggml) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Parakeet TDT-CTC de NVIDIA: un codificador FastConformer de 24 capas con dimensión 1024, 8 cabezas de atención de dimensión 128, FFN de 4096 y kernel de convolución 9. El subsampling se realiza con una pila Conv2d dw_striding con factor temporal de 8× (de 50 a 12,5 fps). El predictor es un LSTM de 2 capas con estado oculto de 640 y embeddings de 3073 × 640, y la cabeza conjunta proyecta enc(1024 → 640) + pred(640 → 640), aplica ReLU y termina en una capa lineal de 640 → 3078. El vocabulario consta de 3072 tokens SentencePiece en japonés con puntuación. La entrada de audio es mono a 16 kHz con 80 bins mel, n_fft=512, hop=160 y ventana de 400.

Un detalle arquitectónico clave frente al modelo multilingüe v3 es `xscaling=True`, que multiplica la entrada por √d_model = 32 antes del primer bloque; el modelo `nvidia/parakeet-tdt-0.6b-v3` usa `xscaling=False`. Ambos ajustes se almacenan en los metadatos GGUF (`parakeet.xscaling`) y el runtime los lee, de modo que el mismo código sirve para ambas variantes. La conversión a GGUF extrae los hiperparámetros del `model_config.yaml` del checkpoint `.nemo`, remapea las claves del state-dict de NeMo a nombres compatibles con ggml, escribe los tensores de matmul en F16 y las normas, sesgos y filtro mel en F32, y añade un sesgo sintético nulo `conv.dw.bias` por capa cuando el checkpoint no lo incluye. El filtro mel y la ventana Hann quedan embebidos en el GGUF. La inferencia se implementa en `src/parakeet.{h,cpp}` con el codificador FastConformer como un único grafo ggml, con la normalización por lotes plegada en los pesos de la convolución depthwise en tiempo de carga.

No se dispone de información sobre el entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) en la documentación proporcionada.

## Capacidades

- Reconocimiento automático del habla en japonés con salida puntuada.
- Decodificación TDT por defecto y decodificación CTC seleccionable en tiempo de ejecución con `--parakeet-decoder ctc`.
- Marcas de tiempo a nivel de palabra y de token derivadas de la cabeza de duración del TDT, con una resolución de 80 ms por fotograma, sin necesidad de un modelo de alineamiento separado.
- Procesamiento de audio largo mediante segmentación VAD automática en CrispASR v0.8.8+ (tramos de 12 s con segunda pasada de relleno de huecos).
- Inferencia en CPU o GPU mediante el runtime ggml de CrispASR, sin dependencias de PyTorch.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y entrevistas en japonés: el modelo procesa audio largo mediante la segmentación VAD de CrispASR, con una recuperación de contenido del 95,9 % a 300 s frente a whisper-large-v3-turbo, lo que lo hace adecuado para actas automáticas.
- Subtitulado y generación de transcripciones con marcas de tiempo: la cabeza de duración del TDT proporciona timestamps por token a 80 ms de resolución, suficiente para alinear subtítulos sin un modelo de forced alignment adicional.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: la variante Q8_0 (674 MB) o Q4_K (408 MB) permite transcribir horas de audio en infraestructura CPU con el binario `crispasr`.
- Integración en pipelines de atención al cliente: el modelo transcribe grabaciones de llamadas en japonés con puntuación incluida, lo que facilita el análisis posterior de sentimiento o la indexación de conversaciones.
- Herramientas de accesibilidad en tiempo casi real: la decodificación local sin red y con archivos de menos de 1,3 GB permite integrar transcripción en aplicaciones de escritorio o dispositivos con recursos limitados.
- Investigación en ASR japonés: el F16 reproduce de forma bit-exacta la salida del pipeline oficial de NeMo en JSUT, lo que lo convierte en una referencia ligera para comparar experimentos sin instalar el stack completo de NVIDIA.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| CER en JSUT basic5000 | 6,4 % | Dato de la model card |
| Caracteres erroneos en FLEURS (12 grabaciones, ja_jp), Q4_K actual | 6,2 % | Decodificador TDT |
| Caracteres erroneos en FLEURS (12 grabaciones, ja_jp), Q8_0 | 5,9 % | Decodificador TDT |
| Caracteres erroneos en FLEURS (12 grabaciones, ja_jp), Q4_K anterior | 133,6 % | Bucle de repeticion, corregido el 2026-12-28 |
| Recall de contenido audio largo (60 s / 120 s / 300 s) | 97,2 % / 96,9 % / 95,9 % | Bigramas foneticos vs whisper-large-v3-turbo |
| Equivalencia F16 vs NeMo | Identica | Transcripcion identica en muestra de JSUT basic5000 |

La comparaci6n de la equivalencia F16 se verificó con la frase "水をマレーシアから買わなくてはならないのです。", que produce la misma transcripción tanto en NeMo (PyTorch) como en crispasr con el GGUF F16.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,3 GB para F16, 674 MB para Q8_0 y 408 MB para Q4_K, más el espacio de trabajo del runtime ggml.
- GPU recomendadas: no se especifican GPU concretas en la documentación; el runtime ggml de CrispASR es compatible con CPU y GPU, y por el tamaño del modelo cabe en cualquier GPU consumer con más de 2 GB de memoria.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna con al menos 2 GB de VRAM; también se ejecuta en CPU con `-t 8` hilos según el ejemplo de la model card.
- Opciones de despliegue: el runtime `crispasr` del proyecto CrispStrobe/CrispASR es el único soporte documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cstr/parakeet-tdt-0.6b-ja-GGUF | 622,5 M | Segmentacion VAD a 12 s (CrispASR) | 6,4 % CER en JSUT; 5,9-6,2 % en FLEURS (caracteres err.) | CC-BY-4.0 | Hugging Face, formato GGUF |
| nvidia/parakeet-tdt_ctc-0.6b-ja | ~600 M | No documentado en la informacion | Referencia del GGUF F16 (identico) | CC-BY-4.0 (modelo base) | Hugging Face, formato NeMo |
| nvidia/parakeet-tdt-0.6b-v3 | ~600 M | No documentado en la informacion | No disponible en la informacion; usa xscaling=False | No disponible en la informacion | Hugging Face |
| whisper-large-v3-turbo (referencia de comparacion) | No disponible en la informacion | No disponible en la informacion | Usado como referencia de recall en audio largo (95,9-97,2 %) | No disponible en la informacion | Uso como referencia por CrispASR |

No se dispone de resultados comparativos directos entre el parakeet japonés y modelos como Whisper o SenseVoice en los benchmarks citados, salvo la comparación de recall en audio largo realizada por CrispASR.

## Limitaciones y advertencias

- El encoder es numéricamente frágil pasados unos 12 s de contexto en habla real: la decodificación en una sola pasada de audio largo descarta contenido de forma silenciosa. CrispASR lo mitiga con segmentación VAD, pero otros runtimes podrían no hacerlo.
- El modelo solo soporta japonés; no está pensado para otros idiomas.
- La variante Q4_K anterior (descargada antes del 2026-12-28) presentaba un bucle de repetición infinito en el decodificador TDT tras unas pocas palabras; es necesario descargar de nuevo el archivo corregido.
- Las cargas anteriores a julio de 2026 carecían de los tensores de la cabeza CTC, por lo que `--parakeet-decoder ctc` volvía a TDT de forma silenciosa.
- La licencia CC-BY-4.0 exige atribución al autor y al modelo base; conviene revisar las condiciones antes de uso comercial.
- No se documentan sesgos concretos ni tasas de alucinación más allá de los datos de CER y caracteres erróneos.
- El modelo requiere compilar el runtime `crispasr` desde fuente; no hay paquetes precompilados documentados.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/cstr/parakeet-tdt-0.6b-ja-GGUF
- Modelo base en Hugging Face: https://huggingface.co/nvidia/parakeet-tdt_ctc-0.6b-ja
- Repositorio CrispASR: https://github.com/CrispStrobe/CrispASR
