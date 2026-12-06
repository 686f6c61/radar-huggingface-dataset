# ExclusiveMoviesOfficial/whisper-base

## Resumen

Whisper-base es un modelo de reconocimiento automático del habla (ASR) y traducción de voz desarrollado originalmente por OpenAI, publicado en el artículo "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022). Esta ficha corresponde a la réplica alojada por el usuario ExclusiveMoviesOfficial en Hugging Face, que reproduce el checkpoint base multilingüe de la familia Whisper. Se trata de un transformer encoder-decoder de tipo secuencia-a-secuencia entrenado sobre 680.000 horas de audio etiquetado mediante supervisión débil a gran escala.

El modelo resuelve dos tareas principales: transcripción de audio a texto en el mismo idioma y traducción de voz a texto en otro idioma. Su relevancia radica en la capacidad de generalizar a dominios y conjuntos de datos no vistos sin necesidad de ajuste fino, gracias a un entrenamiento masivo y diverso. Con 72,6 millones de parámetros, es la segunda variante más pequeña de la familia, lo que lo hace adecuado para despliegues con recursos limitados o para tareas de transcripción en tiempo real.

El checkpoint declarado soporta más de 90 idiomas, lo que lo convierte en una opción versátil para aplicaciones multilingües. No obstante, conviene señalar que el rendimiento en idiomas distintos del inglés es notablemente inferior, como refleja el WER de 131 en hindi sobre Common Voice 11.0 reportado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (secuencia a secuencia) |
| Parametros totales | 72.593.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos (entrada fija); contexto de texto limitado a 448 tokens en el decoder |
| Tipos de cuantizacion | No especificados en la informacion disponible; compatible con cuantizacion via herramientas externas (por ejemplo, GGML/GGUF en whisper.cpp) |
| Idiomas soportados | Mas de 90 idiomas, incluyendo en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, PyTorch, TensorFlow, JAX |

## Arquitectura y entrenamiento

Whisper-base emplea una arquitectura transformer encoder-decoder clásica. El encoder procesa espectrogramas log-Mel de 80 canales extraídos de ventanas de audio de 30 segundos, mientras que el decoder genera la transcripción token a token de forma autorregresiva. El modelo se entrena con una combinación de tareas de reconocimiento del habla y traducción de voz, controladas mediante tokens de contexto especiales que se anteponen al decoder: token de inicio de transcripción, token de idioma, token de tarea (transcribir o traducir) y token de ausencia de marcas de tiempo.

El entrenamiento se realizó sobre 680.000 horas de audio etiquetado recopilado de internet y anotado mediante supervisión débil a gran escala, sin un proceso explícito de ajuste fino supervisado ni de RLHF/DPO documentado en la información disponible. Esta estrategia de entrenamiento masivo y diverso es la que confiere al modelo su capacidad de generalización a dominios no vistos. La variante base multilingüe fue entrenada conjuntamente en reconocimiento y traducción para todos los idiomas soportados. No se detalla en la información proporcionada la composición exacta del dataset ni el número total de tokens de entrenamiento.

## Capacidades

- Reconocimiento automático del habla (ASR) en el mismo idioma del audio, con salida de texto plano.
- Traducción de voz a texto: transcribe audio en un idioma y genera la salida en otro idioma distinto.
- Predicción de marcas de tiempo a nivel de segmento (timestamps), activable o desactivable mediante el token correspondiente.
- Detección automática del idioma del audio a través del token de idioma.
- Soporte multilingüe amplio: más de 90 idiomas declarados en la model card.
- Procesamiento de audio de hasta 30 segundos por ventana; para audios más largos se requiere segmentación externa.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo especializado exclusivamente en voz.
- No dispone de modo de razonamiento (thinking mode), visión ni audio de salida.

## Casos de uso

- Transcripción de reuniones y videollamadas: el modelo convierte el audio de sesiones grabadas en texto, y su ventana de 30 segundos permite procesar intervenciones segmentadas con precisión razonable en inglés y aceptable en otros idiomas.
- Generación de subtítulos automáticos: integrado en pipelines de vídeo, el modelo produce transcripciones con marcas de tiempo que pueden sincronizarse con la pista de vídeo para subtitulado.
- Atención al cliente basada en voz: transcripción de llamadas grabadas para su posterior análisis, indexación o cumplimiento normativo, aprovechando el soporte multilingüe para entornos con clientes de distintos idiomas.
- Traducción de contenido audiovisual: conversión de audio en un idioma a texto en otro, útil para localización de pódcast, entrevistas o material formativo.
- Accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva en aplicaciones de vídeo o streaming, siempre que se gestione la segmentación por ventanas.
- Análisis de encuestas o entrevistas cualitativas: transcripción masiva de grabaciones para su procesamiento posterior con técnicas de procesamiento del lenguaje natural (análisis de sentimiento, extracción de temas).
- Despliegue en dispositivos con recursos limitados: con 72,6 millones de parámetros, el modelo puede ejecutarse en CPU o GPU de gama baja mediante cuantización, lo que lo hace apto para aplicaciones de escritorio o embedded.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card (no verificados) son los siguientes:

| Conjunto de datos | Idioma | Metrica | Valor |
|---|---|---|---|
| LibriSpeech (clean), test | en | WER | 5,01 % |
| LibriSpeech (other), test | en | WER | 12,85 % |
| Common Voice 11.0, test | hi | WER | 131 % |

El WER de 131 en hindi sobre Common Voice 11.0 indica un rendimiento muy deficiente en ese idioma, coherente con la menor representación de idiomas no ingleses en el entrenamiento de la variante base. No se han publicado en la información disponible resultados de benchmarks para otros idiomas ni comparaciones directas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 300 MB para los pesos (72,6 M de parámetros × 4 bytes), más overhead de activaciones y buffers; en la práctica, menos de 1 GB.
- VRAM estimada en fp16: aproximadamente 150 MB para los pesos, con un consumo total inferior a 500 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tarjetas como NVIDIA GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas, aunque las de gama alta no aportan ventajas significativas por el pequeño tamaño del modelo.
- Cabe holgadamente en GPU de consumo: sí, en cualquier GPU consumer con 2 GB o más de VRAM, e incluso en CPU.
- Opciones de despliegue: Hugging Face Transformers (con WhisperProcessor), whisper.cpp (con cuantización GGML/GGUF), faster-whisper (implementación optimizada con CTranslate2), vLLM no soporta ASR de forma nativa, Ollama no está orientado a este tipo de modelo, TGI no es la opción habitual para Whisper.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y de la implementación. En CPU, la transcripción de 30 segundos de audio puede tardar varios segundos; en GPU, el procesamiento es considerablemente más rápido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper-base (esta ficha) | 72,6 M | 30 s por ventana | Mas de 90 | Apache 2.0 | Hugging Face |
| Whisper-tiny | 39 M | 30 s por ventana | Mas de 90 (multilingue) / solo en (variante .en) | Apache 2.0 | Hugging Face |
| Whisper-small | 244 M | 30 s por ventana | Mas de 90 (multilingue) / solo en (variante .en) | Apache 2.0 | Hugging Face |
| Whisper-medium | 769 M | 30 s por ventana | Mas de 90 (multilingue) / solo en (variante .en) | Apache 2.0 | Hugging Face |

La comparativa se limita a la propia familia Whisper, ya que no se dispone de información sobre otros modelos comparables en la documentación proporcionada. A medida que aumenta el tamaño (tiny → base → small → medium), mejora la precisión del reconocimiento, especialmente en idiomas distintos del inglés, a costa de mayores requisitos de cómputo.

## Limitaciones y advertencias

- Rendimiento muy desigual entre idiomas: el WER de 131 en hindi sobre Common Voice 11.0 evidencia que el modelo base no es fiable para muchos idiomas no ingleses; se recomienda validar el rendimiento en el idioma objetivo antes de usarlo en producción.
- Riesgo de alucinación: como todo modelo generativo, puede producir transcripciones plausibles pero incorrectas, especialmente con audio ruidoso, acentos marcados o vocabulario técnico.
- Ventana de audio fija de 30 segundos: requiere segmentación externa para audios más largos, lo que puede introducir errores en las fronteras entre segmentos.
- Sesgos: el entrenamiento con datos de internet puede incorporar sesgos de género, acento, origen geográfico y registro lingüístico; no se documentan en la información disponible análisis específicos de sesgo.
- Limitaciones de contexto: el decoder tiene un límite de 448 tokens, insuficiente para transcripciones muy extensas en una sola pasada.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se conserve el aviso de copyright y la licencia. No obstante, al tratarse de una réplica alojada por un tercero (ExclusiveMoviesOfficial), conviene verificar la procedencia de los pesos.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y los resultados de benchmarks no están verificados; se recomienda contrastar con el checkpoint oficial de OpenAI antes de desplegarlo.
- No soporta tool calling, agentes ni razonamiento multi-paso; su uso está acotado a tareas de voz.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/whisper-base
- Checkpoint oficial de OpenAI en Hugging Face: https://huggingface.co/openai/whisper-base
- Artículo original: https://arxiv.org/abs/2212.04356
- Repositorio de código original: https://github.com/openai/whisper
- Documentación de WhisperProcessor en Transformers: https://huggingface.co/docs/transformers/model_doc/whisper#transformers.WhisperProcessor
- Listado de checkpoints Whisper en Hugging Face: https://huggingface.co/models?search=openai/whisper
