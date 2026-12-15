# istupakov/whisper-base-onnx

## Resumen

`istupakov/whisper-base-onnx` es una exportación a formato ONNX Runtime del modelo de reconocimiento automático del habla (ASR) `openai/whisper-base`, publicada por el desarrollador istupakov para su uso con la librería `onnx-asr`. El modelo original de OpenAI es un transformer encoder-decoder de 74 millones de parámetros entrenado para transcribir audio en 99 idiomas con detección automática de idioma. Esta versión ONNX conserva la arquitectura y los pesos, pero sustituye el backend de PyTorch por ONNX Runtime, lo que permite ejecución en CPU, CUDA, TensorRT, WebGPU, MLX y otras plataformas de aceleración.

La relevancia de esta ficha radica en que `whisper-base` es uno de los modelos ASR más ligeros y multilingües disponibles bajo licencia Apache 2.0, y su exportación a ONNX facilita el despliegue en entornos de producción sin dependencias de PyTorch, incluyendo dispositivos de borde y servidores con hardware heterogéneo. El repositorio ocupa aproximadamente 1,0 GB e incluye variantes en FP32 (por defecto) e INT8 pre-cuantizada, además de soporte para VAD (detección de actividad de voz) que permite transcribir grabaciones de más de 30 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 74 millones (modelo base original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento (480.000 muestras a 16 kHz) |
| Tipos de cuantizacion | FP32 (por defecto) e INT8 pre-cuantizado |
| Idiomas soportados | 99 idiomas, incluyendo espanol, ingles, chino, aleman, frances, portugues, italiano, ruso, japones, coreano, arabe, hindi, turco, polaco, catalan, neerlandes, sueco, indonesio, finlandes, vietnamita, hebreo, ucraniano, griego, malayo, checo, rumano, danes, hungaro, tamil, noruego, tailandes, urdu, croata, bulgaro, lituano, latin, maori, malayalam, gales, eslovaco, telugu, persa, letras, bengali, serbio, azerbaiyano, esloveno, kannada, estonio, macedonio, breton, euskera, islandes, armenio, nepalí, mongol, bosnio, kazajo, albanes, swahili, gallego, marathi, punjabi, cingales, jemer, shona, yoruba, somali, afrikaans, occitano, georgiano, bielorruso, tayiko, sindhi, gujarati, amharico, yiddish, lao, uzbeco, feroes, criollo haitiano, pashto, turcomano, nynorsk, maltes, sanscrito, luxemburgues, birmano, tibetano, tagalo, malgache, asamés, tatar, hawaiano, lingala, hausa, baskir, javanes, sundanés |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con tokenizador asociado) |

## Arquitectura y entrenamiento

El modelo subyacente es `openai/whisper-base`, un transformer encoder-decoder con 74 millones de parámetros. El encoder procesa espectrogramas log-Mel de 80 canales extraídos de audio a 16 kHz, y el decoder genera tokens de texto de forma autorregresiva. Whisper fue entrenado por OpenAI con 680.000 horas de audio etiquetado de forma débil procedente de múltiples fuentes, con una combinación de datos multilingües y tareas auxiliares (detección de idioma, traducción, marcas de tiempo). No se dispone de información detallada sobre el proceso de entrenamiento específico de esta exportación ONNX, que consiste únicamente en la conversión del modelo original.

La innovación técnica de esta ficha no está en el entrenamiento sino en la exportación: el autor ha generado un grafo ONNX con búsqueda beam y `forced decoder input IDs`, junto con los archivos de tokenizador correspondientes, para que `onnx-asr` pueda ejecutar la inferencia sin PyTorch. El paquete admite cuantización INT8 pre-calculada y la integración con Silero VAD para segmentar grabaciones largas en fragmentos de hasta 30 segundos.

## Capacidades

- Transcripción automática de voz a texto en 99 idiomas.
- Detección automática del idioma del audio (sin especificar `language`).
- Forzado del idioma de transcripción mediante el parámetro `language`.
- Procesamiento de segmentos de audio de hasta 30 segundos (480.000 muestras a 16 kHz).
- Integración con VAD (Silero VAD) para transcribir grabaciones largas y obtener marcas de tiempo de inicio y fin por segmento.
- Ejecución en CPU por defecto y aceleración opcional mediante CUDA, TensorRT, WebGPU, MLX y otros backends de ONNX Runtime.
- Carga de variante cuantizada INT8 mediante `quantization="int8"`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo exclusivamente ASR.
- No incluye capacidades de visión, audio generativo ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo puede transcribir audio en tiempo casi real en CPU gracias a su tamaño reducido (74 M de parámetros) y a la exportación ONNX; para grabaciones de más de 30 segundos se combina con Silero VAD para segmentar y obtener marcas temporales.
- Subtitulado automático multilingüe: con detección automática de idioma y soporte para 99 lenguas, es adecuado para generar subtítulos en vídeos o podcasts sin configurar el idioma manualmente.
- Atención al cliente basada en voz: integrado en pipelines de telefonía o VoIP, transcribe las llamadas en el idioma del cliente y alimenta sistemas de análisis de sentimiento o búsqueda posterior.
- Procesamiento en dispositivos de borde: al ejecutarse con ONNX Runtime en CPU, WebGPU o MLX, permite transcripción local en portátiles, móviles o dispositivos embebidos sin conexión a la nube.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de grabaciones archivadas para construir índices de texto searchable, aprovechando la cuantización INT8 para reducir el consumo de memoria.
- Accesibilidad y dictado: integración en aplicaciones de escritorio o navegador para dictado por voz y generación de actas, con la ventaja de no requerir GPU dedicada.
- Análisis de contenido audiovisual: extracción de transcripciones con marcas de tiempo para pipelines de moderación, resumen o clasificación de vídeos y pódcast.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en FP32 ocupa aproximadamente 290 MB de pesos (74 M de parámetros); en INT8 se reduce a unos 75 MB. El consumo real de memoria incluye buffers de activación y el grafo ONNX, por lo que en CPU el uso de RAM es del orden de cientos de MB.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (CUDA o TensorRT), incluyendo NVIDIA A100, H100, RTX 4090, RTX 3090 y GPUs de gama media; también se puede ejecutar en Apple Silicon mediante MLX y en navegadores con WebGPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con unos pocos cientos de MB de VRAM libres, incluidas GTX 1060, RTX 2060, RTX 3060 y superiores.
- Opciones de despliegue: `onnx-asr` (librería principal), ONNX Runtime (CPU, CUDA, TensorRT, WebGPU, MLX), y cualquier runtime compatible con grafos ONNX. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, ya que son herramientas orientadas a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| istupakov/whisper-base-onnx | 74 M | 30 s por segmento | 99 | Apache 2.0 | ONNX |
| openai/whisper-base | 74 M | 30 s por segmento | 99 | Apache 2.0 | PyTorch (safetensors/bin) |
| openai/whisper-small | 244 M | 30 s por segmento | 99 | Apache 2.0 | PyTorch |
| Whisper-Base (Qualcomm AI Hub) | 74 M | 30 s por segmento | 99 | Apache 2.0 | Optimizado para edge (Qualcomm) |

La diferencia principal frente a `openai/whisper-base` es el formato y el runtime: la versión ONNX elimina la dependencia de PyTorch y habilita aceleración multiplataforma. Frente a `whisper-small`, esta ficha ofrece menor precisión pero menor huella de memoria y mayor velocidad en CPU. La versión de Qualcomm AI Hub está optimizada para dispositivos con NPU de Qualcomm, mientras que esta exportación es genérica para ONNX Runtime.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo original `openai/whisper-base`, entrenado con datos web débilmente etiquetados; puede presentar peor rendimiento en acentos, dialectos o audio con ruido de fondo.
- Riesgo de alucinación: Whisper puede generar texto plausible en segmentos de silencio o audio ininteligible; se recomienda usar VAD para filtrar segmentos sin voz.
- Limitaciones de contexto: solo procesa 30 segundos por segmento; para grabaciones largas es obligatorio segmentar con VAD o dividir el audio manualmente.
- Limitaciones de idioma: aunque soporta 99 idiomas, la precisión varía considerablemente entre lenguas; los idiomas con menos datos de entrenamiento (por ejemplo, maorí, hawaiiano o yiddish) tienen menor calidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales conocidas.
- Caveats para producción: el modelo base es el de menor tamaño de la familia Whisper; para aplicaciones con requisitos altos de precisión conviene evaluar `whisper-small`, `whisper-medium` o `whisper-large`. La cuantización INT8 reduce memoria pero puede degradar ligeramente la precisión; conviene validar en el dominio concreto.
- No es un modelo de lenguaje: no admite instrucciones, tool calling ni razonamiento; su única función es la transcripción de audio.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/whisper-base-onnx
- Modelo base: https://huggingface.co/openai/whisper-base
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Guía de instalación y aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Guía de conversión a ONNX: https://istupakov.github.io/onnx-asr/conversion/#openai-whisper-with-onnxruntime-export
- Whisper-Base en Qualcomm AI Hub: https://aihub.qualcomm.com/compute/models/whisper_base
- README en Hugging Face: https://huggingface.co/istupakov/whisper-base-onnx/blob/main/README.md
- Estadísticas del modelo: https://openmodelstats.com/models/istupakov/whisper-base-onnx
- Ficha en free2aitools: https://free2aitools.com/model/istupakov/whisper-base-onnx
