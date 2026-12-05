# JaiJaya/zipformer-asr

## Resumen

zipformer-asr es un checkpoint experimental de reconocimiento automático del habla (ASR) desarrollado por el usuario JaiJaya. Se trata de un Zipformer no streaming con arquitectura U-Net de 6 escalas y 20,15 millones de parámetros, entrenado desde cero con un objetivo CTC regularizado por consistencia (Consistency-Regularized CTC) a una resolución de salida de 50 Hz. El modelo transcribe audio en inglés a texto ASCII en minúsculas y se distribuye bajo licencia Apache 2.0.

El modelo resuelve la tarea de transcripción de voz a texto para inglés, pero lo hace con un rendimiento modesto: 12,27 % de WER en LibriSpeech test-clean y 24,67 % en test-other con decodificación beam-25 y léxico de 45k palabras. El propio autor lo archiva como hito experimental y documenta que pivotó posteriormente a Whisper-Tiny, lo que sitúa a este checkpoint como una pieza de interés para investigación y reproducción de arquitecturas Zipformer, más que como una opción de producción.

Su relevancia actual es limitada pero concreta: demuestra una implementación funcional de Zipformer con CTC regularizado por consistencia en PyTorch puro, entrenada en una única RTX 3060 de 12 GB en BF16, y publica curvas de entrenamiento y comparativas v1/v2 que documentan el proceso. El repositorio pesa 0,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NonStreamingZipformerCRCTC (Zipformer U-Net no streaming, 6 escalas [1, 2, 4, 8, 4, 2], atencion multi-cabeza con reutilizacion de pesos de atencion no lineal) |
| Parametros totales | 20.147.892 (20,15 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo no streaming; resolucion de salida 50 Hz) |
| Tipos de cuantizacion | no disponible (checkpoint en FP32/BF16; no se documentan variantes GGUF ni INT8) |
| Idiomas soportados | Ingles (vocabulario ASCII de 29 tokens: blank, espacio, a-z, apostrofo) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`best_wer_model.pt`, 231,39 MB) |

## Arquitectura y entrenamiento

El modelo es un Zipformer no streaming con estructura U-Net de seis escalas con factores [1, 2, 4, 8, 4, 2], fusión multi-escala con interpolación lineal y resolución de salida de 50 Hz. Cada capa del encoder combina `nn.MultiheadAttention` con reutilización de pesos de atención no lineal, normalización `BiasNorm` protegida en FP32 y funciones de activación `SwooshL`/`SwooshR`. La cabeza de salida es CTC sobre un vocabulario de 29 tokens ASCII (índice 0 para blank, 1 para espacio, 2-27 para a-z y 28 para apóstrofo).

El entrenamiento emplea un objetivo CTC regularizado por consistencia: `0.5 * (CTC_1 + CTC_2) + 0.20 * KL simétrica` sobre dos vistas independientes de SpecAugment. El checkpoint incluido (`best_wer_model.pt`) se guardó en el paso 76.000, tras 7.151,7 horas acumuladas de audio procesadas en una RTX 3060 de 12 GB en BF16. Los datasets declarados incluyen LibriSpeech, GAPS, GAPS-nptel, AMI y earnings21. El autor documenta dos fallos de entrenamiento relevantes: una carpeta `data/noise_rir` vacía que impidió la aumentación con ruido y RIR, y la duplicación de shards de LibriSpeech; además, la capa `ZipformerEncoderLayer` de la v2 carece de codificación posicional explícita.

## Capacidades

- Transcripción de voz a texto en inglés con salida en minúsculas ASCII (sin mayúsculas, sin puntuación salvo apóstrofos).
- Reconocimiento de habla no streaming: procesa el audio completo de una utterance, no en tiempo real por fragmentos.
- Decodificación greedy o beam search (beam-25 documentado) con integración opcional de léxico externo de 45k palabras.
- Manejo de habla limpia con WER en torno al 12 % en LibriSpeech clean.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta otros idiomas distintos del inglés; el alfabeto ASCII de 29 clases no puede representar escrituras índicas (telugu, hindi) ni caracteres acentuados.
- No incluye modo thinking, visión ni audio más allá de la propia entrada de voz.

## Casos de uso

- Reproducción de investigación en arquitecturas Zipformer: el repositorio incluye el código de entrenamiento y las curvas v1/v2, lo que permite reproducir el pipeline CR-CTC en una GPU de consumo y estudiar el efecto de la regularización por consistencia.
- Prototipado de transcripción de audio en inglés en entornos con recursos muy limitados: con 20,15 M de parámetros y un checkpoint de 231 MB, cabe en cualquier GPU consumer e incluso en CPU para audios cortos.
- Benchmark de referencia para comparar variantes de CTC: sus métricas WER/CER publicadas sobre las cuatro particiones de LibriSpeech sirven como línea base para experimentos con decodificación beam y léxico.
- Transcripción de reuniones y audio limpio de dominio académico: los datasets AMI y earnings21 están en el entrenamiento, lo que lo hace adecuado para probar en grabaciones de reuniones y llamadas de resultados con habla clara.
- Análisis de acentos como caso de estudio de degradación: la evaluación sobre `WillHeld/india_accent_cv` (52,91 % WER) documenta el comportamiento del modelo ante acento índico y sirve para estudiar los límites de los modelos CTC sin LM.
- Docencia y demostración de ASR en PyTorch: el script `infer.py` permite ejecutar inferencia en CPU con un solo comando, lo que facilita su uso en cursos y talleres sobre reconocimiento de voz.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), decodificación beam-25 con léxico de 45k palabras:

| Split | Utterances | v1 Greedy WER / CER | v2 Greedy WER / CER | v2 Beam-25 + Lex WER / CER |
|---|---|---|---|---|
| LibriSpeech dev-clean | 2.513 | 29,47 % / 9,38 % | 12,83 % / 3,90 % | 12,23 % / 3,75 % |
| LibriSpeech test-clean | 2.382 | 29,42 % / 9,33 % | 12,79 % / 3,93 % | 12,27 % / 3,78 % |
| LibriSpeech dev-other | 2.718 | 49,00 % / 20,00 % | 24,73 % / 9,27 % | 23,78 % / 8,96 % |
| LibriSpeech test-other | 2.768 | 50,37 % / 20,58 % | 25,68 % / 9,60 % | 24,67 % / 9,24 % |
| WillHeld/india_accent_cv | 250 | 59,52 % / 23,21 % | 53,59 % / 24,26 % | 52,91 % / 23,46 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al tratarse de un modelo de ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el checkpoint de 231 MB; en la práctica cabe en cualquier GPU con 2 GB o más.
- GPU recomendadas: RTX 3060 12 GB (la usada en el entrenamiento), RTX 4090, A100 o H100; el modelo es tan pequeño que la GPU no es el cuello de botella.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU para audios cortos (el README muestra `--device cpu`).
- Opciones de despliegue: el repositorio oficial con `infer.py` y PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo CTC de ASR.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zipformer-asr (este modelo) | 20,15 M | Audio no streaming, salida 50 Hz | 12,27 % (beam-25 + lex) | Apache 2.0 | Hugging Face + GitHub |
| Whisper-Tiny | 39 M | Audio de hasta 30 s, multilingue | no disponible en esta ficha | MIT | OpenAI / Hugging Face |
| Modelos Zipformer de Icefall (referencia) | Variable (decenas de M) | Audio streaming y no streaming | no disponible en esta ficha | Apache 2.0 | GitHub icefall |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada; la comparativa se limita a parámetros, licencia y disponibilidad. El propio autor indica que pivotó a Whisper-Tiny (51.865 tokens BPE multilingües) por las limitaciones del vocabulario ASCII y del CTC puro.

## Limitaciones y advertencias

- Estado experimental y archivado: el autor lo marca explícitamente como "Experimental / Archived" y documenta el abandono en favor de Whisper.
- Techo de ruido y acento: 24,67 % de WER en test-other y 52,91 % en acento índico, agravado por una carpeta `data/noise_rir` vacía durante el entrenamiento y por la duplicación de shards de LibriSpeech.
- Sin codificación posicional explícita en la capa `ZipformerEncoderLayer` de la v2, lo que el autor señala como causa de degradación.
- Homófonos en CTC puro: sin modelo de lenguaje autorregresivo, no desambigua homófonos contextuales (por ejemplo, "gilt" frente a "guilt").
- Solo inglés y solo minúsculas ASCII: no representa escrituras índicas ni caracteres acentuados, y no genera mayúsculas ni puntuación.
- Riesgo de alucinación: en ASR CTC el riesgo se manifiesta como sustituciones y omisiones de palabras, especialmente en habla ruidosa o con acento.
- Sesgos: no se documentan análisis de sesgo demográfico; el entrenamiento se apoya en LibriSpeech y datasets académicos, con posible sesgo hacia habla de lectura y dominio académico.
- Licencia Apache 2.0: permite uso comercial, pero el estado archivado y el rendimiento limitado desaconsejan su uso en producción sin una evaluación propia.
- Sin soporte documentado de cuantización a GGUF/INT8 ni de despliegue en servidores de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/JaiJaya/zipformer-asr
- Repositorio GitHub: https://github.com/Jaya325/zipformer-asr
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset GAPS: https://huggingface.co/datasets/warisqr007/GAPS
- Dataset GAPS-nptel: https://huggingface.co/datasets/warisqr007/GAPS-nptel
- Dataset AMI: https://huggingface.co/datasets/edinburghcstr/ami
- Dataset earnings21: https://huggingface.co/datasets/distil-whisper/earnings21
- Dataset de acentos índicos: https://huggingface.co/datasets/WillHeld/india_accent_cv
