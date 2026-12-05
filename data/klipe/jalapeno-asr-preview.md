# Klipe/Jalapeno-ASR-preview

## Resumen

Jalapeno-ASR-preview es un modelo de reconocimiento automático del habla (ASR) en inglés, desarrollado por el usuario Klipe, diseñado específicamente para inferencia en streaming de baja latencia. Con solo 56,88 millones de parámetros (~228 MB en FP32), emplea una arquitectura CTC sobre un transformer causal de 16 capas con embeddings posicionales rotatorios (RoPE) y un lookahead de 160 ms (4 frames), lo que permite transcripción incremental sin esperar a la frase completa.

El modelo se entrena sobre un corpus multidominio que abarca habla leída, conversacional, reuniones y acentos diversos (LibriSpeech, AMI, People's Speech y VoxPopuli), con 284.000 pasos de entrenamiento y pérdida CTC. Su propuesta de valor es el rendimiento extremo: alcanza una media de 2.430,84x RTFx en GPU, es decir, procesa aproximadamente un segundo de audio de 16 kHz en 0,41 ms de cómputo, lo que lo sitúa como candidato para despliegues de alto throughput y transcripción en tiempo real.

Es relevante ahora porque demuestra que un modelo de tamaño reducido, con arquitectura puramente causal y sin mecanismos de atención complejos, puede ofrecer velocidades muy superiores a las de modelos ASR grandes tipo Whisper, a costa de una precisión notablemente inferior (WER medio del 37,95% en el conjunto de benchmarks). La ficha refleja el estado de una versión "preview" publicada con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal CTC (16 capas, d_model=512, nhead=8, dim_feedforward=2048) con subsampling convolucional causal 2D y RoPE |
| Parametros totales | 56,88 M (~228 MB en FP32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (streaming con lookahead de 160 ms; RoPE con max_seq_len=4096) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 109,9 GB; el script de inferencia usa pesos PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CTC sobre un encoder transformer causal de 16 capas. La entrada de audio pasa por un subsampling convolucional causal 2D que reduce la dimensión temporal 4x, con un stride de frame de 40 ms. Cada capa del encoder usa atención multi-cabeza con 8 cabezas, dimensión de modelo 512 y feed-forward de 2048, con LayerNorm pre-norm y activación ReLU. Los embeddings posicionales son rotatorios (RoPE) con base 10000 y sin parámetros entrenables, aplicados sobre las proyecciones Q y K. El modelo opera con un lookahead de 4 frames (160 ms), lo que le permite emitir transcripciones de forma incremental manteniendo causalidad estricta.

El entrenamiento se realizó con pérdida CTC durante 284.000 pasos sobre particiones `train` sin fugas de datos, combinando LibriSpeech (clean y other), AMI Meeting Corpus (ihm), People's Speech (clean) y VoxPopuli (en). No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa. La innovación principal es la combinación de causalidad estricta, RoPE y un lookahead reducido para habilitar streaming de baja latencia con un coste computacional mínimo.

## Capacidades

- Reconocimiento automático del habla en inglés con decodificación CTC greedy.
- Transcripción en streaming con lookahead de 160 ms, apta para audio incremental.
- Procesamiento de habla leída (LibriSpeech), conversacional y de reuniones (AMI).
- Manejo de habla con acentos diversos (VoxPopuli, People's Speech).
- Inferencia de alto throughput: 2.430,84x RTFx medio en GPU.
- Vocabulario de caracteres en minúsculas con puntuación básica (apóstrofo, guion, coma, punto).
- No se documentan capacidades de tool calling, agentes, visión, audio adicional ni modo de razonamiento.

## Casos de uso

- Transcripción en tiempo real de reuniones: el modelo procesa audio en chunks con 160 ms de lookahead, lo que permite generar subtítulos incrementales en herramientas de videoconferencia sin esperar al cierre de la frase.
- Subtitulado en directo de retransmisiones: su velocidad de 2.430x RTFx permite alimentar un pipeline de subtítulos con latencia mínima en GPUs modestas, aunque la precisión en audio ruidoso o con acentos fuertes debe validarse.
- Dictado y notas de voz: con 56,88 M de parámetros y ~228 MB en FP32, puede desplegarse en entornos con recursos limitados para transcribir audio de usuario en aplicaciones de productividad.
- Indexación y búsqueda de archivos de audio: el alto throughput permite transcribir grandes volúmenes de grabaciones (podcasts, llamadas) para generar índices de texto y búsqueda semántica.
- Análisis de llamadas de atención al cliente: transcripción por lotes de conversaciones telefónicas para extraer métricas y palabras clave, aprovechando el entrenamiento en dominios conversacionales y de reuniones.
- Prototipado de asistentes de voz embebidos: su tamaño reducido y arquitectura causal facilitan la integración en dispositivos con GPU de gama media para comandos y transcripción continua.
- Investigación en ASR en streaming: sirve como baseline ligero para comparar estrategias de lookahead, RoPE y decodificación CTC en entornos de baja latencia.

## Benchmarks y rendimiento

Evaluación con el normalizador oficial `EnglishTextNormalizer` de Whisper, 100 utterances por split, decodificación CTC greedy y 160 ms de lookahead:

| Benchmark | Split | WER normalizado (%) | RTFx |
|---|---|---|---|
| URGENT24 (LibriSpeech Dev-Clean) | validation | 17,60 | 932,2x |
| Voice Arena (LibriSpeech Test-Clean) | test | 21,20 | 1.249,1x |
| SPGISpeech | test | 37,80 | 2.894,3x |
| GigaSpeech-Cleaned | test | 38,60 | 2.964,0x |
| VoxPopuli-AA-Cleaned | test | 40,80 | 4.049,7x |
| Monsoon (LibriSpeech Test-Other) | test | 41,60 | 812,7x |
| AMI-Cleaned | test | 43,70 | 2.742,7x |
| Earnings22-Cleaned-AA-chunked | test | 62,30 | 3.802,1x |
| Media de las 8 tareas | — | 37,95 | 2.430,84x |

No se han publicado en la información disponible comparaciones directas con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (~228 MB de pesos más activaciones y buffers), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA, incluidas RTX 3060, RTX 4090, A100 y H100; el modelo no requiere memoria alta.
- Cabe en GPU consumer: sí, en todas las GPU consumer modernas e incluso en CPU para aplicaciones de baja concurrencia.
- Opciones de despliegue: el script de inferencia usa PyTorch puro; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (estos motores están orientados a LLM y no a CTC ASR).
- Latencia y throughput: ~0,41 ms de cómputo por segundo de audio de 16 kHz en GPU; RTFx entre 812,7x y 4.049,7x según el benchmark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / lookahead | WER (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jalapeno-ASR-preview | 56,88 M | Streaming, 160 ms lookahead | 37,95% medio en 8 tareas | Apache 2.0 | Hugging Face |
| Whisper large-v3 | ~1.550 M | 30 s ventana, no streaming nativo | no disponible en esta ficha | MIT | Hugging Face / OpenAI |
| Whisper small | ~244 M | 30 s ventana | no disponible en esta ficha | MIT | Hugging Face / OpenAI |
| Wav2Vec 2.0 base | ~95 M | No streaming nativo | no disponible en esta ficha | MIT (fairseq) | Hugging Face / fairseq |

La comparación cuantitativa de WER con estos modelos no está disponible en la información proporcionada; los datos de terceros no deben inferirse. La ventaja diferencial de Jalapeno es su velocidad y su naturaleza streaming, mientras que su precisión es claramente inferior a la de modelos ASR de mayor tamaño.

## Limitaciones y advertencias

- Precisión limitada: WER medio del 37,95% y hasta 62,30% en Earnings22, lo que lo hace inadecuado para transcripción de alta fidelidad sin revisión humana.
- Solo inglés: no soporta otros idiomas; el vocabulario es de caracteres en minúsculas con puntuación mínima.
- Riesgo de alucinación y errores en audio ruidoso, con acentos marcados o solapamiento de hablantes, especialmente en dominios alejados del entrenamiento.
- Naturaleza "preview": es una versión preliminar con 0 descargas y 1 like en el momento de la consulta; no hay garantías de estabilidad ni soporte.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías; conviene revisar los términos de los datasets de entrenamiento (LibriSpeech, AMI, People's Speech, VoxPopuli) para usos derivados.
- No se documentan cuantizaciones ni formatos GGUF/ONNX, lo que limita el despliegue en algunos runtimes.
- El repositorio ocupa 109,9 GB, probablemente por checkpoints intermedios; el peso efectivo del modelo es mucho menor.

## Enlaces

- Hugging Face: https://huggingface.co/Klipe/Jalapeno-ASR-preview
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
