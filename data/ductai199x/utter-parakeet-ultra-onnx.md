# ductai199x/utter-parakeet-ultra-onnx

## Resumen

Parakeet Ultra (exportación ONNX para Utter) es una conversión a formato ONNX del modelo de reconocimiento automático del habla `moondream/parakeet-ultra`, que a su vez es una versión post-entrenada de `nvidia/parakeet-tdt-0.6b-v3`. El modelo original lo desarrolla NVIDIA sobre su arquitectura FastConformer con decodificador TDT (Token-and-Duration Transducer), con 0,6 mil millones de parámetros, y Moondream lo ha ajustado posteriormente. Esta exportación la publica el autor `ductai199x` para integrarlo en Utter, una aplicación local de dictado por voz escrita en Rust que ejecuta los grafos con onnxruntime.

El modelo resuelve el problema de la transcripción de voz a texto en inglés con un coste computacional moderado y con una latencia muy baja, lo que lo hace adecuado para dictado en tiempo real en hardware de consumo. La exportación no modifica los pesos, sino que reescribe ciertas operaciones (convoluciones puntuales como multiplicaciones matriciales, convoluciones depthwise con relleno fijo a 512 fotogramas, BatchNorm en modo evaluación plegado) para que onnxruntime y cuDNN puedan optimizarlas.

La relevancia actual reside en que ofrece variantes cuantizadas (fp16, w8, i8) con una degradación de WER prácticamente nula, lo que permite desplegar el modelo tanto en GPU dedicadas como en CPU sin tarjeta gráfica. La limitación principal es que solo soporta inglés y que cada pasada admite como máximo unos 41 segundos de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + TDT (Token-and-Duration Transducer, decoder) |
| Parametros totales | 0,6 mil millones (modelo base nvidia/parakeet-tdt-0.6b-v3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como contexto de texto; límite de audio por pasada: 512 fotogramas de encoder (~41 s) |
| Tipos de cuantizacion | float32, fp16, w8 (MatMulNBits 8 bits, bloque 32, simétrico), i8 (cuantización dinámica int8) |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (grafos `encoder.onnx`, `decoder.onnx`, `joint.onnx`, `step.onnx`), más `mel_filters.f32`, `vocab.txt`, `config.json` |

## Arquitectura y entrenamiento

El modelo base es `nvidia/parakeet-tdt-0.6b-v3`, un sistema ASR de NVIDIA que combina un encoder FastConformer con un decodificador TDT. El encoder procesa características mel de 128 bandas y produce fotogramas proyectados de dimensión 640 para el joint. El decodificador es una red de predicción recurrente (con estado h y c de forma `[2, 1, 640]`) que genera un vector de 640 dimensiones por paso. El joint combina los fotogramas del encoder con la salida del decodificador y produce logits de tamaño 8193 + 5: 8193 tokens y 5 duraciones posibles (0 a 4). La decodificación es TDT voraz: en cada fotograma del encoder se toma el argmax de token y duración, se emiten los tokens no vacíos y se avanza según la duración, por 1 en caso de token vacío con duración 0, o por 1 tras 10 tokens en un mismo fotograma.

Sobre el entrenamiento original de NVIDIA, Moondream aplica un post-entrenamiento cuyos detalles no se especifican en la información disponible. La exportación a ONNX no altera los pesos: solo reescribe operaciones. En concreto, las convoluciones puntuales (kernel 1) del encoder pasan a ser multiplicaciones matriciales; cada convolución depthwise se ejecuta sobre una entrada rellenada con ceros hasta 512 fotogramas fijos y luego se recorta (exacto, porque el kernel lee como máximo 4 fotogramas más allá del final); las convoluciones de subsampling se expresan como slices con stride y multiplicaciones matriciales; y la BatchNorm en modo evaluación se pliega en las convoluciones depthwise. La equivalencia se verificó contra Transformers en 70 clips de conjuntos de test públicos, con tokens y texto idénticos en los 70.

El front-end de audio replica `ParakeetFeatureExtractor` de Transformers: 16 kHz mono, pre-énfasis 0,97, STFT centrada con n_fft 512, ventana Hann simétrica de 400 centrada en 512, hop 160, espectro de potencia, filtro mel de Slaney, `ln(x + 2^-24)` y normalización por mel sobre los fotogramas del clip. Los fotogramas válidos son `samples // 160`.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés con salida de texto y marcas de tiempo implícitas por fotograma.
- Dictado de voz local, orientado a aplicaciones de escritorio.
- Decodificación TDT voraz con predicción conjunta de token y duración, lo que reduce el número de pasos frente a un transducer clásico.
- Procesamiento en streaming por fragmentos de hasta 512 fotogramas de encoder (~41 s de audio por pasada).
- Ejecución en GPU (fp16, w8) y en CPU sin tarjeta gráfica (i8), con onnxruntime.
- No soporta tool calling, function calling, agentes, visión, audio de entrada más allá del propio ASR ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Dictado por voz en escritorio: la aplicación Utter ejecuta los grafos ONNX con onnxruntime desde Rust; la variante fp16 (1,2 GB) es la que usa el ajuste Quality y la w8 (650 MB) el ajuste Light, con un consumo de unos 1,3 GB de VRAM en GPU.
- Transcripción de notas de voz y reuniones cortas: al admitir pasadas de hasta ~41 s de audio, encaja en fragmentos de audio divididos previamente, con un WER de 7,3 % en 2.095 clips del Open ASR Leaderboard.
- Subtitulado y post-procesado de audio en inglés: el modelo emite tokens con duraciones, lo que permite alinear texto y tiempo por fotograma del encoder.
- Despliegue en equipos sin GPU: la variante i8 (615 MB) procesa 17,7 ms de encoder por segundo de audio en un Ryzen 9 9900X con 6 hilos, frente a 28,0 ms en float32, lo que la hace viable para transcripción en CPU.
- Integración en pipelines de datos: al ser grafos ONNX independientes (`encoder`, `decoder`, `joint`, `step`), se pueden orquestar desde cualquier runtime compatible con ONNX, incluyendo procesamiento por lotes.
- Aplicaciones de accesibilidad: dictado local sin enviar audio a la nube, con licencia CC-BY-4.0 que permite uso comercial con atribución.
- Evaluación y ajuste de ASR: al ser una exportación fiel del modelo de Moondream, sirve como referencia para comparar implementaciones de inferencia (Transformers frente a onnxruntime) con equivalencia verificada.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| WER inglés, 2.095 clips del Open ASR Leaderboard (float32) | 7,3 % (idéntico a los pesos originales en Transformers) |
| WER inglés, mismos 2.095 clips (fp16) | igual que float32 (−0,02 puntos, dentro del ruido) |
| WER inglés, mismos 2.095 clips (w8) | igual que los pesos originales (+0,00 puntos; IC 95 % −0,04 a +0,04) |
| WER inglés, 500 clips de AMI, Earnings-22, GigaSpeech, LibriSpeech other y VoxPopuli (i8) | 6,29 % (frente a 6,11 % en float32 y 6,09 % en w8) |
| Equivalencia de tokens y texto frente a Transformers | idénticos en 70 clips de test públicos |
| Tiempo de encoder en RTX 3090 Ti (w8) | ~5 ms más por clip que fp16 |
| Tiempo de encoder en Ryzen 9 9900X, 6 hilos (i8) | 17,7 ms por segundo de audio (float32: 28,0 ms; w8: 114,6 ms) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo es exclusivamente de ASR.

## Requisitos de hardware

- VRAM estimada: float32 2,4 GB solo de encoder; fp16 1,2 GB; w8 650 MB; i8 615 MB. Utter ejecuta el ajuste Light (w8) en unos 1,3 GB de GPU.
- GPU recomendadas: RTX 3090 Ti (mediciones del autor), cualquier GPU con soporte cuDNN y suficiente memoria; A100 o H100 no están medidas en la información disponible.
- Cabe en GPU de consumo: sí, con las variantes fp16, w8 e i8; la w8 está pensada explícitamente para GPUs con poca memoria.
- CPU sin GPU: la variante i8 con cuantización dinámica usa AVX-512 VNNI o AVX-VNNI cuando el procesador los soporta; medida en Ryzen 9 9900X con 6 hilos.
- Opciones de despliegue: onnxruntime (Rust en Utter); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo ASR.
- Latencia y throughput: encoder i8 a 17,7 ms por segundo de audio en CPU; w8 añade ~5 ms por clip frente a fp16 en RTX 3090 Ti; decodificador y joint permanecen en float32 en todas las variantes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / limite | WER inglés | Licencia | Formato |
|---|---|---|---|---|---|
| Parakeet Ultra ONNX (este) | 0,6 B | ~41 s de audio por pasada | 7,3 % (Open ASR Leaderboard) | CC-BY-4.0 | ONNX |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6 B | no disponible | no disponible en esta ficha | CC-BY-4.0 | safetensors (Transformers) |
| moondream/parakeet-ultra | 0,6 B | no disponible | no disponible en esta ficha | CC-BY-4.0 | safetensors (Transformers) |
| Whisper large-v3 | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas de la misma categoría (por ejemplo, modelos Whisper de OpenAI) no está disponible en la información proporcionada; los datos de WER de este modelo son los declarados por el autor para los conjuntos del Open ASR Leaderboard.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Límite duro de una pasada: 512 fotogramas de encoder, aproximadamente 41 s de audio; audios más largos requieren segmentación previa.
- El modelo es exclusivamente ASR: no genera texto libre, no razona, no hace tool calling ni procesa visión.
- Riesgo de alucinación inherente a los sistemas ASR: posibles sustituciones o inserciones de palabras, especialmente en audio ruidoso o con acentos no representados en el entrenamiento.
- La variante i8 degrada ligeramente el WER (6,29 % frente a 6,11 % en float32) en el subconjunto de 500 clips evaluado.
- La variante w8 ejecutada en CPU es notablemente más lenta (114,6 ms por segundo de audio) porque los pesos de 8 bits y el grafo en media precisión se dequantizan en el procesador.
- Licencia CC-BY-4.0: permite uso comercial con atribución a Moondream, NVIDIA y el autor de la exportación; es necesario conservar los avisos de atribución.
- El repositorio tiene un tamaño de 5,1 GB y muy pocas descargas (13) y likes (0), lo que indica poca validación comunitaria independiente.
- No se han publicado detalles del post-entrenamiento de Moondream ni de la composición del dataset original de NVIDIA en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ductai199x/utter-parakeet-ultra-onnx
- Modelo base post-entrenado: https://huggingface.co/moondream/parakeet-ultra
- Modelo base original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Aplicación Utter: https://github.com/ductai199x/utter
