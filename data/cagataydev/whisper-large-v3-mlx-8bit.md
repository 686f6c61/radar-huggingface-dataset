# cagataydev/whisper-large-v3-mlx-8bit

## Resumen

Whisper large v3 MLX 8-bit es una conversión cuantizada a 8 bits del modelo de reconocimiento automático del habla (ASR) openai/whisper-large-v3, empaquetada para el framework MLX de Apple. El autor de la conversión es cagataydev y el modelo original pertenece a OpenAI. El objetivo es ejecutar un ASR de gran calidad en hardware Apple Silicon (Macs con chip M-series, iPhone/iPad) reduciendo el peso del checkpoint de los aproximadamente 6,2 GB del original a 1.645 MB en 8 bits, manteniendo una precisión prácticamente idéntica a la del modelo sin cuantizar.

El modelo resuelve el problema de transcribir audio a texto en entornos locales y con recursos limitados, sin depender de servicios en la nube. Es relevante para desarrolladores que quieren integrar transcripción multilingüe en aplicaciones de escritorio o móviles de Apple, donde MLX aprovecha la memoria unificada y los aceleradores neuronales de forma más eficiente que PyTorch.

La arquitectura subyacente es el transformer encoder-decoder de Whisper large v3, con 1.550 millones de parámetros y una ventana de audio de 30 segundos por segmento. Soporta más de 90 idiomas según los metadatos del modelo. La licencia es Apache 2.0, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large v3) |
| Parametros totales | 1.550 millones (heredados del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos por segmento (caracteristica de Whisper) |
| Tipos de cuantizacion | 8 bits (esta version); existe variante de 4 bits del mismo autor |
| Idiomas soportados | mas de 90 idiomas, entre ellos es, en, zh, de, fr, ja, ru, ko, pt, tr, ar, hi, it, nl, pl, ca, sv, etc. |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Whisper large v3 es un transformer encoder-decoder entrenado por OpenAI sobre 680.000 horas de audio supervisado y 5 millones de horas de audio sin supervisión, con una mezcla multilingüe y multitarea (transcripción, traducción, detección de idioma y marcas temporales). Esta versión concreta no reentrena el modelo: aplica cuantización a 8 bits de los pesos y los convierte al formato MLX, que está optimizado para la memoria unificada de los chips Apple Silicon.

La innovación técnica de esta ficha no está en el entrenamiento sino en la eficiencia de despliegue: la cuantización a 8 bits reduce el tamaño del checkpoint a 1.645 MB y permite la inferencia en dispositivos con memoria limitada, como iPhones o iPads, usando la librería mlx-audio. No se documentan cambios en el vocabulario, el tokenizer ni el proceso de decodificación respecto al original.

## Capacidades

- Transcripción de voz a texto (ASR) en más de 90 idiomas.
- Detección automática del idioma del audio.
- Traducción de voz a texto en inglés (capacidad heredada de Whisper).
- Generación de marcas temporales a nivel de segmento (según las capacidades del modelo base).
- Funcionamiento local sin conexión, adecuado para privacidad de datos.
- Inferencia en dispositivos Apple (Mac, iPhone, iPad) mediante MLX y mlx-audio.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo exclusivamente ASR.
- No soporta visión ni audio como entrada más allá del audio para transcripción.

## Casos de uso

- Transcripción de reuniones en local: una aplicación de escritorio en macOS puede cargar el modelo de 1,6 GB y transcribir grabaciones sin enviar audio a la nube, aprovechando la memoria unificada del chip M-series.
- Subtitulado automático multilingüe: el modelo detecta el idioma y genera texto con marcas temporales, útil para generar subtítulos en vídeos en decenas de idiomas.
- Aplicaciones móviles de notas de voz: en iPhone o iPad, la versión de 8 bits cabe en memoria y permite dictado y transcripción offline dentro de una app nativa.
- Asistentes de accesibilidad: transcripción en tiempo real de conversaciones para personas con dificultades auditivas, ejecutándose en el propio dispositivo.
- Análisis de llamadas de atención al cliente: procesamiento por lotes de grabaciones para extraer texto y alimentar sistemas de analítica, con la ventaja de que los datos no salen del equipo.
- Investigación lingüística: transcripción de corpus de audio en más de 90 idiomas para estudios comparativos, con la posibilidad de usar la variante de 4 bits (878 MB) en equipos con menos memoria.
- Integración en pipelines de podcast: generación automática de transcripciones y búsqueda por texto en archivos de audio de larga duración, segmentando en ventanas de 30 segundos.

## Benchmarks y rendimiento

El autor publica una métrica de precisión propia: porcentaje de palabras erróneas (WER, menor es mejor) sobre los primeros 100 clips de FLEURS, con audio limpio de frases leídas y el idioma detectado por el modelo.

| Version | Turco (WER) | Ingles (WER) |
|---|---|---|
| Original sin cuantizar | 6,1 % | 4,2 % |
| 8 bits (esta version) | 6,4 % | 4,2 % |
| 4 bits | 5,5 % | 4,1 % |

El propio autor advierte que, con solo 100 clips, las diferencias de alrededor de un punto pueden deberse al azar. No se han publicado resultados de benchmarks estándar (LibriSpeech, Common Voice, MMLU, HumanEval) en la información disponible.

## Requisitos de hardware

- Tamaño del checkpoint: 1.645 MB en 8 bits; la variante de 4 bits ocupa 878 MB.
- VRAM/memoria estimada para inferencia: no disponible de forma oficial; el tamaño del repo (1,6 GB) da una referencia del peso en memoria, a la que hay que sumar el estado de activaciones durante la inferencia.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el uso de MLX; también funciona en iPhone e iPad compatibles con MLX.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada; no está pensado para GPUs NVIDIA, ya que el formato es MLX.
- Opciones de despliegue: librería mlx-audio (`mlx_audio.stt.load`), con MLX como runtime. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cagataydev/whisper-large-v3-mlx-8bit | 1.550 M | 30 s por segmento | mas de 90 | Apache 2.0 | MLX (Apple Silicon) |
| openai/whisper-large-v3 (original) | 1.550 M | 30 s por segmento | mas de 90 | Apache 2.0 | PyTorch/safetensors, multiplataforma |
| cagataydev/whisper-large-v3-mlx-4bit | 1.550 M | 30 s por segmento | mas de 90 | Apache 2.0 | MLX, 878 MB |

La comparativa con modelos ASR de otros fabricantes (por ejemplo, family de Wav2Vec2 o modelos comerciales) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo exclusivamente de reconocimiento del habla: no genera texto libre, no razona y no soporta tool calling.
- La cuantización a 8 bits puede introducir pequeñas variaciones de precisión respecto al original; el autor reporta diferencias dentro del margen de error de su evaluación.
- Los benchmarks publicados se limitan a turco e inglés sobre 100 clips de FLEURS con audio limpio; el rendimiento en audio con ruido, acentos o dominios específicos no está documentado.
- La ventana de audio es de 30 segundos por segmento, lo que requiere segmentar audios largos.
- El formato MLX limita el despliegue a hardware Apple; no es directamente usable en GPUs NVIDIA o entornos Linux con CUDA.
- Riesgo de alucinación inherente a Whisper en segmentos con silencio o ruido, que puede producir texto inventado.
- Sesgos heredados del corpus de entrenamiento de OpenAI, no evaluados en esta conversión.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base y citar adecuadamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/whisper-large-v3-mlx-8bit
- Variante de 4 bits: https://huggingface.co/cagataydev/whisper-large-v3-mlx-4bit
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Librería mlx-audio: no disponible en la información proporcionada
- Paper de Whisper: no disponible en la información proporcionada
