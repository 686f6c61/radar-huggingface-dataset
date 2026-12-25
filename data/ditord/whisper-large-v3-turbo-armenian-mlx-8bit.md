# ditord/whisper-large-v3-turbo-armenian-mlx-8bit

## Resumen

Whisper Large v3 Turbo Armenian MLX 8-bit es una conversión cuantizada a 8 bits en formato MLX del modelo de reconocimiento automático del habla (ASR) Whisper Large v3 Turbo ajustado para armenio. El modelo original fue afinado por Movses Movsesyan (Chillarmo) sobre el checkpoint `whisper-large-v3-turbo` de OpenAI, y esta variante ha sido publicada por ditord para ejecución optimizada en Apple Silicon (M1 y posteriores) mediante el framework MLX.

El problema que resuelve es doble: por un lado, ofrece transcripción de voz en armenio con un modelo Whisper ajustado específicamente para ese idioma; por otro, reduce el peso de 3,1 GB (float32) a 824 MB en 8 bits, manteniendo una precisión cercana al original (CER del 3,9 % frente al 3,3 % en una comprobación con 20 frases de Common Voice 20) y acelerando la inferencia en Apple Silicon (4,2 s frente a 21,8 s para 55 segundos de audio). No añade entrenamiento nuevo: solo cambia formato de almacenamiento y precisión.

Es relevante para desarrolladores que necesitan ASR en armenio en local sobre Mac con GPU, sin depender de servicios en la nube, con requisitos de memoria reducidos y latencia baja. El contexto de audio de Whisper es de ventana fija de 30 segundos, aunque el modelo fue entrenado con frases cortas y requiere segmentación previa para audio largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | no disponible (el repo ocupa 0,9 GB en pesos de 8 bits; el original float32 pesa 3,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s (Whisper); entrenado con frases cortas, recomendado segmentar en piezas de <= 10 s |
| Tipos de cuantizacion | 8-bit (esta variante MLX); existen variantes MLX float16 y 4-bit del mismo autor |
| Idiomas soportados | Armenio (hy) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (biblioteca `mlx` / `mlx-whisper`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper Large v3 Turbo, un modelo encoder-decoder transformer diseñado para reconocimiento automático del habla, con una ventana de entrada de 30 segundos de audio. Sobre esa base, el modelo fue afinado para armenio por Chillarmo usando el dataset `Chillarmo/common_voice_20_armenian` (licencia CC0), compuesto por frases cortas de Common Voice 20. La variante publicada por ditord no introduce entrenamiento adicional: únicamente convierte los pesos del modelo afinado a formato MLX con precisión de 8 bits mediante el script `tools/convert_model.py` del repositorio `ditord/youtube-transcriber`.

No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO en el ajuste. La innovación técnica principal de este repositorio es la cuantización a 8 bits con MLX para ejecución en GPU de Apple Silicon, que reduce el tamaño a 824 MB y acelera la inferencia respecto a transformers sobre MPS, con una pérdida mínima de precisión.

## Capacidades

- Reconocimiento automático del habla (ASR) en armenio (hy).
- Transcripción de audio corto (frases de Common Voice) con alta fidelidad.
- Ejecución optimizada en Apple Silicon (M1 y posteriores) mediante MLX y GPU.
- Inferencia local sin conexión a servicios en la nube.
- Uso mediante `mlx-whisper` con API simple (`transcribe`).
- No se documentan capacidades de traducción, tool calling, agentes, visión ni audio más allá de la transcripción ASR.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de voz en armenio en local sobre Mac: usar `mlx_whisper.transcribe` con `language="hy"` para convertir grabaciones cortas en texto sin enviar datos a la nube, aprovechando la GPU de Apple Silicon.
- Subtitulado de vídeos en armenio: segmentar el audio en pausas (por ejemplo con Silero VAD en faster-whisper) en piezas de <= 10 s y transcribir cada pieza sin timestamps para generar subtítulos, como hace la app `youtube-transcriber`.
- Procesamiento de entrevistas o notas de voz: dividir grabaciones largas en pausas y transcribir cada fragmento; el modelo es adecuado por su bajo consumo de memoria (824 MB) y latencia baja en M-series.
- Aplicaciones de accesibilidad en armenio: dictado y transcripción en tiempo casi real en portátiles Mac con GPU integrada.
- Análisis de datasets de voz armenia: transcribir muestras de Common Voice u otros corpus para etiquetado o validación, con CER cercano al original (3,9 % en la comprobación de 20 frases).
- Integración en pipelines de investigación ASR: comparar variantes 4-bit, 8-bit, float16 y CTranslate2 int8 para elegir el equilibrio precisión/velocidad en un entorno Apple Silicon.
- Prototipado de asistentes de voz en armenio: usar el modelo como componente ASR local dentro de una app de escritorio en macOS.

## Benchmarks y rendimiento

Comprobación con 20 frases de una sola oración del split de test de Common Voice 20 en armenio, comparadas con el modelo original float32:

| Version | Size | CER % | WER % |
|---|---|---|---|
| original (float32, transformers) | 3.1 GB | 3.3 | 22.0 |
| MLX float16 | 1.5 GB | 3.9 | 25.0 |
| MLX 8-bit | 824 MB | 3.9 | 26.2 |
| MLX 4-bit | 442 MB | 4.5 | 25.0 |
| CTranslate2 int8 (faster-whisper) | 780 MB | 3.8 | 24.4 |

Prueba con 55 segundos de voz (8 frases de test de Common Voice concatenadas):

| Setup | CER % | Tiempo de transcripcion (Apple M5) |
|---|---|---|
| original, transformers en MPS, chunks de 30 s | 8.9 | 21.8 s |
| MLX 4-bit, dividido en pausas | 4.7 | 3.5 s |
| MLX 8-bit, dividido en pausas | 5.1 | 4.2 s |
| float16, transformers en MPS, dividido en pausas | 4.5 | 12.4 s |
| CTranslate2 int8, CPU, dividido en pausas | 5.5 | 42.7 s |

Los resultados completos del modelo original están en la model card de `ditord/whisper-large-v3-turbo-armenian`.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 824 MB de pesos en 8 bits; requiere memoria suficiente para el runtime MLX y el audio de entrada (aproximadamente 1-2 GB en total en la práctica, no especificado en la model card).
- GPU recomendadas: Apple Silicon M1 y posteriores (GPU integrada); no está pensado para GPU NVIDIA/AMD.
- Cabe en equipos consumer: sí, en cualquier Mac con Apple Silicon (M1 o superior).
- Opciones de despliegue: `mlx-whisper` (biblioteca MLX); para CPU/x86 se menciona CTranslate2 int8 vía faster-whisper como alternativa, aunque más lenta en CPU (42,7 s para 55 s de audio).
- Latencia y throughput estimados: 4,2 s para 55 s de audio en Apple M5 con MLX 8-bit y segmentación en pausas; 3,5 s con MLX 4-bit; 21,8 s con transformers en MPS sin segmentación.

## Comparativa con modelos similares

| Modelo | Precision/formato | Tamano | CER % (20 frases) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ditord/whisper-large-v3-turbo-armenian-mlx-8bit | 8-bit MLX | 824 MB | 3.9 | Apache 2.0 | Hugging Face |
| ditord/whisper-large-v3-turbo-armenian (original) | float32 transformers | 3.1 GB | 3.3 | Apache 2.0 | Hugging Face |
| MLX float16 (mismo autor) | float16 MLX | 1.5 GB | 3.9 | Apache 2.0 | Hugging Face |
| MLX 4-bit (mismo autor) | 4-bit MLX | 442 MB | 4.5 | Apache 2.0 | Hugging Face |
| CTranslate2 int8 (faster-whisper) | int8 CTranslate2 | 780 MB | 3.8 | Apache 2.0 | Disponible vía conversión |

## Limitaciones y advertencias

- El modelo fue entrenado con frases cortas de Common Voice; con ventanas de 30 s que contienen varias oraciones tiende a transcribir solo la primera y detenerse, perdiendo texto. Es necesario segmentar el audio en pausas (piezas de <= 10 s).
- Solo soporta armenio (hy); no se documentan otros idiomas.
- La cuantización a 8 bits introduce una ligera degradación frente al float32 (CER 3,9 % frente a 3,3 %; WER 26,2 % frente a 22,0 % en la comprobación con 20 frases).
- El WER es relativamente alto (22-26 %), por lo que la precisión a nivel de palabra puede ser limitada en dominios no representados en Common Voice.
- Riesgo de alucinación en audio ruidoso, silencioso o fuera de dominio, típico de modelos Whisper.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `openai/whisper-large-v3-turbo` y del dataset CC0.
- No se han publicado evaluaciones completas del modelo cuantizado; la comprobación de 20 frases es una verificación de integridad de la conversión, no una evaluación exhaustiva.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ditord/whisper-large-v3-turbo-armenian-mlx-8bit
- Modelo original afinado: https://huggingface.co/ditord/whisper-large-v3-turbo-armenian
- Modelo afinado de Chillarmo: https://huggingface.co/Chillarmo/whisper-large-v3-turbo-armenian
- Modelo base OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset: https://huggingface.co/datasets/Chillarmo/common_voice_20_armenian
- Repositorio con script de conversión y app: https://github.com/ditord/youtube-transcriber
- Biblioteca MLX: https://github.com/ml-explore/mlx
