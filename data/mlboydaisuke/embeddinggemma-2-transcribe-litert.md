# mlboydaisuke/EmbeddingGemma-2-Transcribe-LiteRT

## Resumen

EmbeddingGemma 2 Transcribe — LiteRT es una conversión a LiteRT (TFLite) del codificador de audio de google/embeddinggemma-2 junto con un pequeño lector entrenado, orientada a reconocimiento automático de voz en inglés directamente en dispositivos Android. Lo desarrolla el usuario independiente mlboydaisuke y no está afiliado a Google. El modelo resuelve el problema de transcribir audio a texto sin salir del teléfono: el audio, los pesos y la transcripción permanecen en el dispositivo.

La arquitectura combina dos piezas: un codificador de audio congelado que convierte cada 40 ms de audio en un vector de 512 dimensiones, y un lector v2 (transformer de 6 capas y 19,6 M de parámetros entrenado con CTC sobre LibriSpeech) que asigna a cada vector una de 200.000 palabras inglesas o un token en blanco. El repositorio ocupa 2,7 GB y contiene cuatro ficheros TFLite (dos codificadores para ventanas de 30 s y 10 s, y dos lectores) más un vocabulario de 200.000 palabras.

Es relevante ahora porque demuestra un pipeline completo de ASR on-device con cuantización mixta (pesos en float16, cómputo en float32 en CPU/GPU) y aceleración por GPU y NPU en hardware móvil reciente, con una tasa de error de palabra del 3,792 % en una grabación de 54 minutos según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio de EmbeddingGemma 2 (congelado) + lector transformer de 6 capas con CTC |
| Parametros totales | Lector v2: 19,6 M; codificador: no disponible (derivado de google/embeddinggemma-2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas fijas de 30 s (750 tokens) o 10 s (250 tokens) |
| Tipos de cuantizacion | Pesos float16 con recálculo a float32 en el grafo; exportación f16-safe para GPU/NPU; sin GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (LiteRT), con vocabulario en vocab.txt |

## Arquitectura y entrenamiento

El codificador es la torre de audio y la proyección `embed_audio` de google/embeddinggemma-2 (revisión 914f7f89), exportada con litert-torch 0.10.0 para LiteRT 2.2.0. Recibe un espectrograma log-mel de 128 bins (audio a 16 kHz, trama de 20 ms cada 10 ms) y produce un vector de 512 dimensiones por cada 40 ms de audio, junto con una máscara. Las RMSNorm se reescalan para que sus sumas queden dentro del rango de float16, requisito de la GPU en float16 y de la NPU; en float32 el grafo reescalado produce los mismos números bit a bit. Los pesos de capas fully connected y convolucionales se almacenan en float16 y se convierten a float32 dentro del grafo.

El lector v2 es un transformer de 6 capas y 19,6 M de parámetros entrenado con CTC sobre los tres conjuntos de entrenamiento de LibriSpeech (960 h, de las que 890 h quedan tras descartar enunciados con palabras fuera del vocabulario). Integra en un solo grafo la tabla de palabras (el embedding de texto de EmbeddingGemma 2 de cada una de las 200.000 palabras, en float16) y un argmax. La decodificación compara la puntuación de la mejor palabra (216,351 × el coseno con el embedding de texto de la palabra) con la del token en blanco; las repeticiones consecutivas se colapsan y los blancos se descartan. La versión v1 (4 capas, 13,3 M de parámetros, entrenada solo con train-clean-100) está disponible en la revisión 54d0e902 del repositorio.

## Capacidades

- Reconocimiento automático de voz en inglés con salida de texto plano.
- Procesamiento por ventanas fijas de 30 s (750 tokens) o 10 s (250 tokens), con solapamiento de 96 tokens a la izquierda y 1 a la derecha.
- Ejecución completamente on-device: audio, pesos y transcripción no salen del teléfono.
- Aceleración por GPU (ventana de 30 s) y NPU (ventana de 10 s) en Android mediante LiteRT CompiledModel.
- Vocabulario cerrado de 200.000 palabras inglesas; las palabras fuera de vocabulario no se generan.
- No soporta tool calling, function calling, agentes, visión, audio de entrada más allá del ASR ni modo de razonamiento.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Transcripción de notas de voz en Android: el codificador y el lector caben en el almacenamiento del teléfono y procesan ventanas de 30 s con 156,7 ms por ventana en GPU, lo que permite transcribir grabaciones largas sin conexión.
- Subtitulado local de reuniones o clases: la ventana de 30 s con solapamiento de 96 tokens evita cortes en las fronteras entre ventanas, adecuado para audio continuo de hasta 54 minutos como el evaluado en la model card.
- Aplicaciones de accesibilidad para personas con discapacidad auditiva: la transcripción en tiempo real en el dispositivo evita enviar audio personal a servidores externos.
- Dictado por voz en entornos sin conectividad: al no requerir red, es apto para trabajo de campo, aviación o zonas rurales.
- Preprocesado de audio para pipelines de datos: la salida de vectores de 512 dimensiones cada 40 ms puede alimentar tareas posteriores de búsqueda o alineación, aunque el lector ya entrega texto.
- Prototipado de ASR embebido: los ficheros TFLite y el grafo único del lector facilitan integrar el pipeline en apps Android mediante el proyecto eg2-transcribe.
- Evaluación de cuantización en móvil: sirve como referencia para medir el impacto de float16 frente a float32 (344,6 ms frente a 156,7 ms por ventana de 30 s en GPU).

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| WER en grabación de 54 min (lector fp32) | 3,792 % | Salida del codificador en GPU, lector a fp32 |
| WER en grabación de 54 min (referencia) | 3,812 % | Configuración comparada en la model card |
| Latencia del codificador, ventana de 30 s | 156,7 ms | GPU, precisión por defecto, Galaxy S26 |
| Latencia del codificador, ventana de 30 s | 344,6 ms | GPU, fp32, Galaxy S26 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, LibriSpeech test-clean/test-other) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecución en dispositivo móvil, no en GPU de escritorio.
- GPU recomendadas: no aplica en servidor; en móvil se ha validado en Galaxy S26 con GPU y NPU.
- Cabe en consumer GPU: no disponible; los ficheros TFLite están orientados a Android y LiteRT, no a CUDA.
- Opciones de despliegue: LiteRT 2.2.0 CompiledModel en Android mediante la app eg2-transcribe; la demo web ejecuta los modelos PyTorch float32 originales, no los ficheros LiteRT.
- Latencia y throughput: 156,7 ms por ventana de 30 s en GPU (precisión por defecto) y 344,6 ms en fp32; el codificador realiza 750/653 = 1,149× el trabajo de una pasada por el solapamiento; las ventanas de 10 s en NPU conservan 153 tokens nuevos de 250.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Despliegue |
|---|---|---|---|---|---|
| EmbeddingGemma 2 Transcribe — LiteRT | Lector 19,6 M + codificador no disponible | Ventanas de 30 s / 10 s | Ingles | Apache 2.0 | LiteRT en Android |
| Whisper (variantes small/base) | 39 M – 244 M | 30 s | Multilingue | MIT | PyTorch, ONNX, whisper.cpp |
| wav2vec 2.0 base | 95 M | Audio variable | Ingles (fine-tunes) | MIT / Apache 2.0 segun variante | PyTorch, ONNX |
| EmbeddingGemma 2 Transcribe Reader v1 | 13,3 M | Ventanas de 30 s | Ingles | Apache 2.0 | LiteRT en Android |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe ni de otros idiomas.
- El vocabulario está cerrado a 200.000 palabras: las palabras fuera de vocabulario nunca se generan y se descartan 70 h de LibriSpeech durante el entrenamiento por este motivo.
- El codificador ve ventanas fijas y no tiene contexto anterior al inicio de cada ventana, por lo que los tokens iniciales de una ventana salen mal; el solapamiento de 96 tokens mitiga el problema pero no lo elimina.
- El lector v2 se entrenó únicamente con LibriSpeech (lectura de audiolibros), lo que puede degradar el rendimiento en audio espontáneo, ruidoso o con acentos no representados.
- Riesgo de alucinación y de errores en nombres propios, siglas y términos técnicos fuera del vocabulario.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto es independiente y no está afiliado a Google; conviene verificar la licencia del modelo base google/embeddinggemma-2 para usos derivados.
- La demo web no ejecuta estos ficheros LiteRT sino los modelos PyTorch float32, por lo que sus resultados no reflejan el comportamiento exacto en dispositivo.
- No hay datos publicados de sesgos demográficos ni de robustez frente a audio adversario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/EmbeddingGemma-2-Transcribe-LiteRT
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Repositorio del lector: https://huggingface.co/mlboydaisuke/EmbeddingGemma-2-Transcribe-Reader
- Demo web (Space): https://huggingface.co/spaces/mlboydaisuke/embeddinggemma-2-transcribe
- App Android eg2-transcribe: https://github.com/john-rocky/eg2-transcribe
