# mlboydaisuke/EmbeddingGemma-2-Transcribe-LiteRT

## Resumen

EmbeddingGemma 2 Transcribe — LiteRT es una conversión a LiteRT/TFLite del codificador de audio del modelo google/embeddinggemma-2, junto con un lector (reader) entrenado específicamente para transcripción de voz en inglés. El proyecto lo publica el usuario mlboydaisuke y está orientado a reconocimiento automático de voz (ASR) totalmente en dispositivo (on-device) en teléfonos Android, sin enviar audio ni transcripciones a la nube.

Técnicamente, el codificador se mantiene congelado y transforma cada 40 ms de audio en un vector de 512 dimensiones; el lector, un transformer de 6 capas y 19,6 M de parámetros entrenado con CTC sobre LibriSpeech (960 h), clasifica cada vector entre 200.000 palabras inglesas o un token en blanco. El paquete se distribuye como grafos TFLite de ~589 MB (encoder) y ~387 MB (reader) más un vocabulario de 200.000 palabras, con un total de repo de 2,7 GB.

Su relevancia actual radica en que demuestra que un modelo de embeddings multimodal de Google puede reconvertirse en un pipeline ASR competitivo (WER del 3,792 % en una grabación de 54 minutos) ejecutándose íntegramente en un móvil con GPU/NPU, con latencias de 156,7 ms por ventana de 30 s en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio de EmbeddingGemma 2 (transformer con capas convolucionales y fully connected) + reader transformer de 6 capas con CTC y tabla de embeddings de palabras |
| Parametros totales | Reader: 19,6 M; encoder: no disponible (pesos en fp16, ~589 MB por grafo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas fijas de 30 s (750 tokens) o 10 s (250 tokens); solapamiento de 96 tokens (3,84 s) a la izquierda y 1 token a la derecha |
| Tipos de cuantizacion | Pesos de capas fully connected y convolucionales en float16; RMSNorm reescalado para rango float16; reader en float32; ejecución en CPU/GPU en fp32 o fp16 y NPU en fp16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite / LiteRT (`.tflite`) + `vocab.txt` |

## Arquitectura y entrenamiento

El pipeline consta de dos piezas. El codificador es la torre de audio y la capa `embed_audio` de google/embeddinggemma-2 (revisión `914f7f89`), exportado con litert-torch 0.10.0 para LiteRT 2.2.0 `CompiledModel`. Recibe un espectrograma log-mel de 128 bins (16 kHz, frame de 20 ms cada 10 ms, extractor `Gemma4AudioFeatureExtractor` de transformers) con máscara de frames válidos, y produce un vector de 512 dimensiones cada 40 ms. Cada RMSNorm se reescala para que sus sumas permanezcan en rango float16 (requisito de GPU fp16 y NPU); en fp32 el grafo reescalado produce resultados idénticos bit a bit. Existen dos variantes de ventana: 30 s (F = 3.000, 750 tokens) para CPU/GPU y 10 s (F = 1.000, 250 tokens) para NPU.

El lector (reader v2) es un transformer de 6 capas y 19,6 M de parámetros entrenado con CTC sobre los tres conjuntos de entrenamiento de LibriSpeech (960 h, de las cuales 890 h tras descartar enunciados con palabras fuera del vocabulario). El grafo incluye además la tabla de 200.000 palabras (cada una como embedding de texto de EmbeddingGemma 2 en float16) y una operación argmax. Por cada token emite `ids` (mejor palabra), `best` (puntuación = 216,351 × coseno con el embedding de la palabra) y `blank`; si el blanco puntúa más, se descarta el token, y las repeticiones consecutivas se colapsan. La decodificación usa ventanas deslizantes con solapamiento, lo que supone 750/653 = 1,149× el coste de una pasada única. Existe una versión previa (reader v1, 4 capas, 13,3 M de parámetros, entrenado con train-clean-100) en la revisión `54d0e902`.

## Capacidades

- Transcripción de voz a texto en inglés (ASR) con salida de palabras y marcas de tiempo implícitas por token (40 ms).
- Ejecución completamente en dispositivo en Android mediante LiteRT: el audio, el modelo y la transcripción permanecen en el teléfono.
- Procesamiento por ventanas de 30 s (750 tokens) o 10 s (250 tokens) con solapamiento para grabaciones largas (probado con una grabación de 54 minutos).
- Aceleración por GPU (fp16 y fp32), CPU (fp32) y NPU (ventana de 10 s).
- Vocabulario cerrado de 200.000 palabras inglesas; las palabras fuera de vocabulario no pueden emitirse.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio de salida ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de reuniones y notas de voz en el móvil: la app eg2-transcribe procesa grabaciones largas por ventanas de 30 s con solapamiento de 3,84 s, manteniendo todo el audio en el dispositivo, lo que resulta adecuado para contenido sensible que no debe salir del teléfono.
- Dictado offline en aplicaciones Android: el encoder consume 156,7 ms por ventana de 30 s en GPU (Galaxy S26), lo que permite transcripción casi en tiempo real sin conexión de red.
- Subtitulado de grabaciones existentes: el pipeline acepta audio de hasta 54 minutos (probado con WER del 3,792 %) y genera transcripciones con marcas temporales derivadas de la cadencia de 40 ms por token.
- Asistentes de voz locales sin nube: al no requerir red, encaja en escenarios de privacidad estricta (sanidad, legal, entornos industriales) donde el audio no puede transmitirse.
- Indexación y búsqueda de audio archivado: las transcripciones generadas en dispositivo pueden alimentar índices de texto locales para búsqueda sobre grabaciones históricas.
- Evaluación de ASR en dispositivos de gama alta: el proyecto sirve como referencia reproducible para medir latencia y WER de LiteRT en GPU/NPU de Android (comparativa fp16 frente a fp32: 156,7 ms frente a 344,6 ms por ventana).

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| WER (reader v2, fp32) | 3,792 % | Grabación de 54 minutos, Galaxy S26, encoder fp16 GPU |
| WER (reader v2, fp32) | 3,812 % | Misma grabación, comparativa del 2026-10-31 |
| Latencia encoder (30 s) | 156,7 ms | GPU, precisión por defecto (fp16) |
| Latencia encoder (30 s) | 344,6 ms | GPU, fp32 |
| Factor de trabajo por solapamiento | 1,149× | 750/653 tokens por ventana |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, LibriSpeech test-clean/test-other) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: encoder ~589 MB por archivo `.tflite`; reader ~387 MB; vocabulario ~1,7 MB; repo completo 2,7 GB.
- GPU recomendadas: no se especifican modelos de escritorio; el proyecto está orientado a GPU integradas de Android (probado en Galaxy S26). En escritorio, cualquier GPU con soporte LiteRT GPU delegate puede ejecutar los grafos.
- Consumer GPU: no hay datos de ejecución en RTX 4090 u otras GPU de escritorio; el formato TFLite/LiteRT no es el habitual en esos entornos.
- Despliegue: LiteRT 2.2.0 `CompiledModel` en Android (app eg2-transcribe); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje generativo.
- Latencia y throughput: 156,7 ms por ventana de 30 s en GPU fp16 (Galaxy S26); 344,6 ms en fp32; ventana de 10 s para NPU (153 tokens nuevos de 250 por ventana).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmbeddingGemma 2 Transcribe LiteRT (este) | Reader 19,6 M + encoder congelado | Ventanas de 30 s / 10 s | WER 3,792 % (54 min, Galaxy S26) | Apache 2.0 | Hugging Face + app Android |
| Reader v1 (revisión 54d0e902) | 13,3 M (4 capas) | Igual | No disponible | Apache 2.0 | Hugging Face |
| Whisper (variantes pequeñas) | No disponible en la información | No disponible | No disponible | No disponible | No disponible |
| Otros ASR on-device LiteRT | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos con otros sistemas ASR en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo no soporta otros idiomas.
- Vocabulario cerrado de 200.000 palabras: las palabras fuera de vocabulario no pueden transcribirse; durante el entrenamiento se descartaron enunciados con palabras fuera del vocabulario (960 h → 890 h).
- Los tokens al inicio de cada ventana salen incorrectos porque el encoder no ve audio anterior al inicio de la ventana; se mitiga con 96 tokens (3,84 s) de solapamiento a la izquierda.
- El log-mel debe calcularse sobre la grabación completa y recortar ventanas de sus frames; una ventana exacta de 30 s (480.000 muestras) daría 2.999 frames y el último token perdería su último frame.
- El lector asume ventanas de 750 o 250 tokens; no es un modelo generativo y no admite prompts ni instrucciones.
- Riesgo de alucinación: no aplica como en modelos generativos, pero el argmax sobre la tabla de palabras puede forzar palabras del vocabulario cuando el audio es ambiguo o ruidoso.
- Restricciones de licencia: Apache 2.0 permite uso comercial; el proyecto es independiente y no está afiliado a Google.
- No se documentan sesgos específicos ni evaluación en acentos no nativos o audio con ruido.
- La demo web (Space) no ejecuta los archivos LiteRT, sino los modelos PyTorch float32 originales en GPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/EmbeddingGemma-2-Transcribe-LiteRT
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Reader (pesos, entrenamiento y evaluación): https://huggingface.co/mlboydaisuke/EmbeddingGemma-2-Transcribe-Reader
- App Android: https://github.com/john-rocky/eg2-transcribe
- Demo en navegador: https://huggingface.co/spaces/mlboydaisuke/embeddinggemma-2-transcribe
