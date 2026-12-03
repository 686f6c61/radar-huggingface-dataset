# Daniel178452/whisper-large-v3-gguf

## Resumen

Whisper Large v3 en formato GGUF es una conversión del modelo de reconocimiento automático de voz (ASR) Whisper Large v3 desarrollado originalmente por OpenAI, empaquetado por handy-computer para el motor transcribe.cpp y redistribuido por Daniel178452 como copia fiel sin modificaciones. El modelo resuelve dos tareas: transcripción de voz a texto en 100 idiomas y traducción de voz de cualquiera de esos idiomas al inglés. Su relevancia radica en que permite ejecutar localmente, sin conexión a internet, uno de los sistemas ASR de código abierto con mayor precisión disponible.

La arquitectura es un transformer encoder-decoder clásico de Whisper, con 1.543.516.688 parámetros (aproximadamente 1,55 mil millones). El repositorio contiene únicamente una cuantización Q8_0 de 1,67 GB, pensada para ejecución en GPU; en CPU el modelo resulta más lento que el tiempo real de la fala. La ventana de contexto de audio es de 30 segundos por segmento, característica heredada del diseño original de Whisper.

El interés actual de esta ficha es doble: por un lado, ofrece una vía práctica de desplegar Whisper Large v3 en local con un motor ligero (transcribe.cpp) y con verificación de integridad mediante SHA-256; por otro, ilustra el patrón de redistribución de pesos cuantizados para garantizar la disponibilidad de un modelo cuando la fuente original puede cambiar o desaparecer. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 1.543.516.688 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento (ventana nativa de Whisper); contexto de texto no disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | 100 idiomas, incluidos es, en, zh, de, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0, 1,67 GB) |
| Modelo base | openai/whisper-large-v3 |
| Motor de inferencia | transcribe.cpp (no compatible con whisper.cpp) |
| Tamano del repositorio | 1,7 GB |
| SHA-256 del archivo | 2fa1a5f179f8a511a53e2108db270aa4af3ce08cd976af4180e2854666bb4ba3 |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper Large v3 de OpenAI, un transformer encoder-decoder entrenado con 680.000 horas de audio supervisado y 117.000 horas de audio multilingüe, según la documentación original de OpenAI (paper arXiv:2212.04356). La entrada es un espectrograma mel de 80 canales calculado sobre ventanas de 30 segundos a 16 kHz; el encoder procesa la representación acústica y el decoder genera tokens de texto de forma autorregresiva, con tokens especiales para idioma, tarea (transcribir o traducir) y marcas de tiempo.

Esta ficha concreta no documenta un proceso de entrenamiento propio: es una conversión de pesos. La conversión a GGUF la realizó handy-computer para su motor transcribe.cpp, y Daniel178452 publica una copia idéntica con el mismo SHA-256. No se dispone de información sobre el proceso de cuantización más allá de la designación Q8_0 (8 bits por peso, esquema de cuantización por bloques de llama.cpp). No hay datos publicados sobre RLHF, DPO ni ajuste fino adicional en esta conversión.

## Capacidades

- Transcripción de voz a texto en 100 idiomas, con detección automática de idioma o selección manual mediante el parámetro `--language`.
- Traducción de voz de cualquiera de los idiomas soportados al inglés (capacidad ausente en Whisper Turbo, según la model card).
- Generación de marcas de tiempo a nivel de segmento y de palabra, útil para subtítulos en formato SRT.
- Procesamiento de audio WAV de 16 kHz mono; el motor requiere conversión previa con ffmpeg para otros formatos.
- Ejecución completamente local y offline, sin envío de audio a servicios externos.
- Integración con el dictado por voz de KDE Plasma mediante la aplicación surr, con pegado directo del texto en la posición del cursor.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente: es un modelo ASR puro.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Dictado por voz en el escritorio Linux: mediante surr, el usuario mantiene pulsada la tecla Pause, habla y el texto transcrito se pega en la aplicación activa. El modelo Q8_0 ofrece la mayor precisión de la familia Whisper en portugués de Brasil (13,00% de error) y funciona sin conexión.
- Generación de subtítulos para vídeo: la CLI de surr acepta un archivo de audio o vídeo y produce un SRT con marcas de tiempo (`--output reuniao.srt`). Adecuado para reuniones, clases y contenido audiovisual en cualquiera de los 100 idiomas.
- Transcripción de reuniones y actas: con el flag `--transcribe` y selección de idioma, se obtiene texto plano o con marcas temporales para documentar reuniones internas sin exponer el audio a terceros.
- Traducción de contenido audiovisual al inglés: el modo de traducción de Whisper convierte directamente fala en cualquier idioma soportado a texto en inglés, útil para subtitulado internacional o para preparar material para revisión.
- Procesamiento por lotes en servidores con GPU: al ser un archivo GGUF de 1,67 GB, puede desplegarse con transcribe.cpp compilado con soporte Vulkan (`-DTRANSCRIBE_VULKAN=ON`) para transcribir colas de archivos de audio en pipelines internos.
- Archivado y búsqueda de audio histórico: transcripción local de grabaciones antiguas para indexarlas y hacerlas buscables, sin depender de APIs externas ni de cuotas de servicio.
- Investigación en ASR multilingüe: el modelo sirve como línea base reproducible (SHA-256 verificado) para comparar motores de inferencia o esquemas de cuantización sobre el mismo conjunto de pesos.

## Benchmarks y rendimiento

La model card proporciona un único dato de error para portugués de Brasil, medido por el proyecto surr sobre la media de tres conjuntos:

| Metrica | Whisper Large v3 (Q8_0) | Whisper Turbo |
|---|---|---|
| Tasa de error en pt-BR (media de 3 conjuntos) | 13,00% | 13,51% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo ASR. Tampoco se documentan cifras de WER para otros idiomas ni latencia medida.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7-2 GB con la cuantización Q8_0 (1,67 GB de pesos más overhead de activaciones y buffers del motor).
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM. El motor transcribe.cpp soporta Vulkan, por lo que funciona en GPUs integradas y dedicadas modernas; no se documentan requisitos de CUDA.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo de los últimos años con 2 GB o más de VRAM.
- CPU: el modelo puede ejecutarse en CPU, pero la model card advierte explícitamente que es más lento que el tiempo real de la fala; no se recomienda para dictado interactivo sin GPU.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli` y biblioteca), y la aplicación surr 0.6 o superior para dictado en KDE Plasma. No es compatible con whisper.cpp, que usa el formato `ggml-*.bin`; tampoco se documenta soporte de vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Traduccion a ingles | Licencia | Formato disponible |
|---|---|---|---|---|---|---|
| Whisper Large v3 (esta ficha, Q8_0) | 1,55 B | 30 s por segmento | 100 | Si | Apache 2.0 | GGUF (transcribe.cpp) |
| Whisper Turbo | no disponible en la informacion | 30 s por segmento | no disponible | No (segun la model card) | no disponible | no disponible |
| Whisper Large v3 original (openai/whisper-large-v3) | 1,55 B | 30 s por segmento | 100 | Si | Apache 2.0 | safetensors y otros formatos del ecosistema Transformers |

La comparativa se limita a los modelos mencionados en la información disponible. No se dispone de datos de otros sistemas ASR (por ejemplo, alternativas de otros proveedores) para ampliar la tabla.

## Limitaciones y advertencias

- Es un modelo exclusivamente ASR: no genera texto libre, no razona, no ejecuta código ni soporta agentes o tool calling.
- Riesgo de alucinación inherente a Whisper: en segmentos con silencio, ruido o audio de baja calidad puede generar texto inventado o repetir frases; conviene validar la salida en entornos de producción.
- Ventana de audio de 30 segundos por segmento: los archivos largos se procesan por fragmentos, lo que puede introducir cortes en palabras si no se gestiona el solapamiento.
- En CPU la inferencia es más lenta que el tiempo real, según la model card; el uso interactivo requiere GPU.
- Solo se publica la cuantización Q8_0; no hay variantes Q4, Q5 ni FP16 en este repositorio.
- El formato GGUF de transcribe.cpp no es compatible con whisper.cpp, lo que limita la reutilización de herramientas del ecosistema ggml.
- El motor requiere audio WAV de 16 kHz mono; es necesario convertir previamente con ffmpeg.
- No se documentan sesgos específicos del modelo en la información disponible; los sesgos del Whisper original (por ejemplo, en variedades dialectales y acentos) son aplicables por herencia.
- La licencia Apache 2.0 permite uso comercial, pero el aviso NOTICE de handy-computer sobre la conversión debe conservarse según los términos de la licencia.
- Esta ficha es una copia de terceros: la fuente canónica es handy-computer/whisper-large-v3-gguf en la revisión e3e29be; conviene verificar el SHA-256 tras la descarga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Daniel178452/whisper-large-v3-gguf
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-large-v3
- Repositorio de handy-computer (conversión original): https://huggingface.co/handy-computer/whisper-large-v3-gguf
- Motor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Proyecto surr: https://github.com/DanielFreitasDev/surr
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Archivo Q8_0: https://huggingface.co/Daniel178452/whisper-large-v3-gguf/resolve/main/whisper-large-v3-Q8_0.gguf
- Licencia: https://huggingface.co/Daniel178452/whisper-large-v3-gguf/blob/main/LICENSE
