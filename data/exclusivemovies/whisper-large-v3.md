# ExclusiveMovies/whisper-large-v3

## Resumen

Whisper large-v3 es un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por OpenAI y distribuido en este repositorio bajo el identificador `ExclusiveMovies/whisper-large-v3`. Se trata de una réplica o espejo comunitario del modelo oficial, publicado por el usuario ExclusiveMovies, con 0 descargas y 0 likes en el momento de la consulta. El modelo resuelve el problema de transcripción y traducción de audio a texto en decenas de idiomas, y es relevante porque la versión large-v3 es la más grande y precisa de la familia Whisper, ampliamente utilizada como referencia en la industria y en la investigación.

La arquitectura es un transformer encoder-decoder de tipo secuencia-a-secuencia entrenado sobre pares audio-texto a gran escala. El repositorio incluye pesos en formato PyTorch, JAX y safetensors, y la etiqueta de licencia declarada en los metadatos es Apache 2.0, aunque el campo de licencia del repositorio aparece como no disponible. El pipeline declarado es `automatic-speech-recognition` y el modelo está asociado al paper arXiv:2212.04356.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq) para audio |
| Parametros totales | 1550 millones (1.55B, segun la familia Whisper large-v3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por chunk |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | 99 idiomas segun las etiquetas del repositorio (en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su) |
| Licencia | Apache 2.0 en los metadatos del repositorio; campo de licencia del repositorio no disponible |
| Formato de pesos | PyTorch, JAX y safetensors |

## Arquitectura y entrenamiento

Whisper large-v3 emplea una arquitectura transformer encoder-decoder. El encoder procesa espectrogramas log-Mel de 80 canales extraídos del audio de entrada, y el decoder genera tokens de texto de forma autorregresiva. El modelo trabaja con ventanas de audio de 30 segundos, que se procesan en chunks independientes en inferencia. Esta arquitectura permite tanto transcripción en el idioma original como traducción al inglés desde cualquiera de los idiomas soportados.

El entrenamiento de la familia Whisper se realizó sobre una gran cantidad de audio etiquetado multilingüe, con datos de miles de horas procedentes de corpus públicos y de grabaciones web. La versión large-v3 incorpora mejoras respecto a large-v2, especialmente en la cobertura de idiomas y en la robustez de la transcripción. No se dispone en la información proporcionada de detalles específicos sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) en 99 idiomas.
- Traducción de audio a texto en inglés desde cualquiera de los idiomas soportados.
- Detección automática del idioma de entrada.
- Segmentación y marcas de tiempo a nivel de segmento y de palabra.
- Manejo de audio con ruido de fondo, acentos y distintas condiciones de grabación.
- Procesamiento de audio en ventanas de 30 segundos, con concatenación de chunks para audios largos.
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades de visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y videollamadas: el modelo puede procesar el audio en chunks de 30 segundos y generar transcripciones con marcas de tiempo, lo que permite integrarlo en herramientas de actas automáticas y búsqueda sobre grabaciones.
- Subtitulado automático de vídeo: la salida con timestamps por segmento y por palabra facilita la generación de archivos SRT o VTT para plataformas de vídeo, con soporte para decenas de idiomas.
- Atención al cliente basada en voz: el modelo puede transcribir llamadas o mensajes de voz entrantes para alimentar un sistema de análisis de sentimiento o de enrutamiento de tickets, aprovechando su cobertura multilingüe.
- Traducción de contenido audiovisual: la capacidad de traducir audio a inglés permite generar versiones en inglés de pódcasts, entrevistas o conferencias en otros idiomas sin un paso intermedio de transcripción manual.
- Accesibilidad y documentación clínica: transcripción de dictados médicos o de notas de voz para personas con discapacidad auditiva, con la ventaja de que el modelo funciona localmente sin enviar audio a servicios externos.
- Análisis de archivos de audio históricos: procesamiento por lotes de grabaciones de archivo, entrevistas etnográficas o materiales de investigación, con la posibilidad de ejecutar el modelo en GPU consumer para volúmenes moderados.
- Generación de datasets de texto a partir de audio: creación de corpus etiquetados para entrenar otros modelos de lenguaje o sistemas de diálogo, aprovechando la salida con timestamps y la detección de idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas propias (WER, BLEU u otras) y no se proporcionan comparativas numéricas en los metadatos consultados.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 6-8 GB para el modelo de 1.55B parámetros, más el overhead de activaciones y del procesamiento de audio.
- VRAM estimada en fp16/bf16: aproximadamente 3-4 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 2 GB.
- GPU recomendadas para producción: A100, H100, L40S o A10G para alto throughput; RTX 4090 o RTX 3090 para uso individual con buena latencia.
- Cabe en GPU consumer: sí, en tarjetas con al menos 4 GB de VRAM en fp16 (por ejemplo, RTX 3060, RTX 4060, RTX 4090). En cuantización de 8 bits puede ejecutarse en GPUs con 2-3 GB.
- Opciones de despliegue: transformers (PyTorch/JAX), faster-whisper (CTranslate2), whisper.cpp, vLLM (soporte experimental para Whisper), WhisperX para alineación de timestamps, y servidores compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Como referencia general de la familia Whisper large, en una RTX 4090 se suele procesar audio en tiempo real o más rápido, pero no se aportan cifras concretas en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper large-v3 (este repositorio) | 1.55B | 30 s por chunk | 99 | Apache 2.0 (metadatos) | Hugging Face, espejo comunitario |
| Whisper large-v2 | 1.55B | 30 s por chunk | 99 | MIT / Apache 2.0 (según distribución) | Hugging Face, modelo oficial de OpenAI |
| Whisper medium | 769M | 30 s por chunk | 99 | MIT / Apache 2.0 | Hugging Face, modelo oficial de OpenAI |
| Wav2Vec2 (large) | ~317M | Variable | Principalmente inglés | Apache 2.0 / MIT según checkpoint | Hugging Face, Meta |

La comparativa se basa en características conocidas de la familia Whisper y de Wav2Vec2; no se dispone en la información proporcionada de métricas de rendimiento comparadas para este repositorio concreto.

## Limitaciones y advertencias

- El repositorio es un espejo comunitario con 0 descargas y 0 likes; no hay garantía de que los pesos sean idénticos a los del modelo oficial de OpenAI ni de que estén actualizados.
- El campo de licencia del repositorio aparece como no disponible, aunque los metadatos incluyen la etiqueta Apache 2.0; conviene verificar la licencia antes de un uso comercial.
- Whisper puede alucinar texto en segmentos de silencio o con ruido extremo, especialmente en audios de baja calidad.
- La ventana de 30 segundos por chunk implica que audios largos requieren segmentación y concatenación, lo que puede introducir errores en los límites entre chunks.
- El rendimiento varía notablemente entre idiomas: los idiomas con menos datos de entrenamiento (por ejemplo, algunos de los 99 listados) presentan tasas de error más altas.
- No soporta tool calling, agentes ni razonamiento multi-paso; es un modelo exclusivamente de audio a texto.
- No se proporcionan datos de sesgos específicos en la información disponible, pero como modelo entrenado con datos web puede reflejar sesgos de acento, género o dialecto.
- Para producción se recomienda validar los pesos contra el repositorio oficial de OpenAI y utilizar formatos optimizados (faster-whisper, whisper.cpp) para reducir latencia y consumo de VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMovies/whisper-large-v3
- Paper de Whisper (arXiv:2212.04356): https://arxiv.org/abs/2212.04356
- Repositorio oficial de OpenAI Whisper en GitHub: no disponible en la información proporcionada
- Modelo oficial whisper-large-v3 en Hugging Face: no disponible en la información proporcionada
