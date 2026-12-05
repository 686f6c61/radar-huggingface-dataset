# davitlive5/sonabo-v2

## Resumen

sonabo-v2 es un modelo de síntesis de voz (text-to-speech) para armenio oriental, desarrollado por Davit Ghazaryan (usuario davitlive5) como parte de un esfuerzo abierto por la tecnología del habla en armenio. Se trata de un fine-tune del modelo base Qwen3-TTS-12Hz-0.6B-Base de Alibaba Qwen, que no soporta armenio de forma nativa; este ajuste añade la capacidad de leer texto armenio con claridad, clonar voces a partir de una grabación corta de referencia y emitir audio en streaming.

El modelo combina un componente de generación (talker) de aproximadamente 0,6 mil millones de parámetros con un tokenizador y códec de voz a 12,5 Hz, y produce audio monofónico a 24 kHz. Su relevancia radica en que cubre un idioma de bajos recursos como el armenio oriental manteniendo buena parte del rendimiento del modelo base en inglés y ruso, lo que permite atender a hablantes de los tres idiomas con un único modelo.

La ficha se basa en la model card publicada, que reporta un WER de aproximadamente el 5 % en una prueba de ida y vuelta con ASR y un tiempo hasta el primer audio de unos 30 ms cuando se sirve con vLLM-Omni. El repositorio tiene un tamaño de 2,5 GB y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (talker + tokenizador/códec de voz a 12,5 Hz), fine-tune de Qwen3-TTS-12Hz-0.6B-Base |
| Parametros totales | 914.643.008 (según safetensors); la model card indica 0,6B para el talker |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | armenio oriental (hy-AM); también lee inglés y ruso |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Frecuencia de muestreo de salida | 24 kHz mono |
| Clonación de voz | x-vector (embedding de hablante) a partir de 3-30 s de audio de referencia |
| Streaming | sí (vLLM-Omni o API de streaming de qwen-tts) |
| Hardware recomendado | 1 GPU con ≥6 GB de VRAM; funciona en CPU pero más lento que tiempo real |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen3-TTS-12Hz-0.6B-Base, una arquitectura de síntesis de voz de Qwen que separa la generación de tokens de habla (talker) de la decodificación mediante un tokenizador y códec a 12,5 Hz. El ajuste se realizó sobre el checkpoint base para incorporar el armenio oriental, idioma que el modelo original no soporta. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esa información no está disponible.

Entre las innovaciones prácticas documentadas destaca el uso de clonación por x-vector (embedding de hablante) en lugar de clonación en contexto: según el autor, la clonación en contexto con audio y transcripción de referencia era claramente peor para armenio (WER de aproximadamente el 12 % frente al 5 % con x-vector). También es relevante el modo `non_streaming_mode=True`, que entrega la frase completa al modelo antes de generar el audio (el audio sigue emitiéndose en streaming): sin él, el WER en armenio sube hasta aproximadamente el 50 % porque el texto se queda rezagado respecto al audio. El repositorio incluye además la utilidad `hy_norm` para normalizar números, fechas, horas, moneda, porcentajes y abreviaturas antes de la síntesis.

## Capacidades

- Generación de voz en armenio oriental con inteligibilidad medida (WER de ida y vuelta con ASR de aproximadamente el 5 %).
- Lectura de inglés y ruso manteniendo buena parte del rendimiento del modelo base.
- Clonación de voz a partir de 3-30 s de audio de referencia de un solo hablante, sin necesidad de transcripción.
- Streaming de audio con latencia baja (unos 30 ms hasta el primer audio reproducible con vLLM-Omni).
- Normalización de texto integrada mediante `hy_norm` (dígitos, fechas, horas, moneda, porcentajes, abreviaturas).
- Soporte de despliegue en servidor con vLLM-Omni y API compatible con `/v1/audio/speech`.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Atención al cliente automatizada en armenio: el modelo puede leer respuestas generadas por un LLM en armenio oriental con WER bajo y clonar la voz de un agente concreto, de modo que un mismo sistema atienda llamadas en armenio, inglés y ruso.
- Sistemas de respuesta interactiva de voz (IVR): con tiempos hasta el primer audio de 30 ms en una sola secuencia y un factor de tiempo real de 0,14, es adecuado para menús y avisos donde la latencia percibida importa.
- Lectura de textos largos y documentos: la normalización de números, fechas y horas (conjunto de prueba específico con WER del 5 %) lo hace apto para locutar noticias, avisos administrativos o contenido educativo.
- Accesibilidad: conversión de texto a voz para usuarios con discapacidad visual en armenio, con voces personalizadas clonadas a partir de grabaciones del propio usuario o de locutores autorizados.
- Doblaje y producción de audio: generación de pistas de voz para vídeos y materiales formativos en armenio, con la posibilidad de mantener una voz consistente mediante el mismo x-vector de referencia.
- Servicios multilingües con una sola infraestructura: al conservar inglés y ruso, un único despliegue puede cubrir a hablantes de los tres idiomas sin mantener modelos separados.
- Integración en pipelines de streaming: el servidor vLLM-Omni con `codec_chunk_ramp` permite emitir audio desde los primeros fotogramas del códec, útil en asistentes conversacionales en tiempo real.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). Conjunto de evaluación: 112 frases por voz (habla leída, dominios mixtos, no vistas en entrenamiento) más 20 frases con números, fechas y horas. La inteligibilidad se mide transcribiendo el audio generado con un modelo ASR armenio (Lapillus-v2) y calculando el WER frente al texto de entrada.

| Voz | WER ↓ | CER ↓ | UTMOS ↑ | Similitud de hablante ↑ |
|---|---|---|---|---|
| Voz femenina | 4,91 | 1,10 | 3,71 | 0,847 |
| Voz masculina | 4,27 | 1,00 | 4,09 | 0,855 |
| Conjunto de números/fechas (femenina) | 5,00 | 1,95 | — | — |

Otros idiomas (WER, ida y vuelta con ASR, menor es mejor):

| Modelo | Inglés | Ruso |
|---|---|---|
| Qwen3-TTS-12Hz-0.6B-Base (sin armenio) | 3,12 | 16,85 |
| sonabo-v1 | 3,75 | 23,60 |

Velocidad de servicio (medida en un checkpoint anterior con la misma arquitectura; RTX 5070 de 12 GB, vLLM-Omni 0.32, PCM en streaming):

| Streams concurrentes | Tiempo hasta el primer audio (mediana / peor) | Factor de tiempo real por stream |
|---|---|---|
| 1 | 30 / 35 ms | 0,14 |
| 8 | 70 / 154 ms | 0,26 |
| 16 | 144 / 405 ms | 0,41 |
| 32 | 476 / 826 ms | 0,68 |

## Requisitos de hardware

- VRAM estimada: se recomienda una GPU con al menos 6 GB de VRAM para inferencia; el repositorio ocupa 2,5 GB.
- GPU recomendadas: cualquier GPU con ≥6 GB; las mediciones de velocidad se hicieron en una RTX 5070 de 12 GB. Para mayor concurrencia, GPU de datacenter como A100 o H100 son opciones razonables, aunque no se publican mediciones específicas en ellas.
- Cabe en GPU de consumo: sí, en tarjetas con ≥6 GB (por ejemplo, RTX 5070 y modelos con VRAM similar).
- CPU: funciona, pero más lento que tiempo real según la model card.
- Opciones de despliegue: vLLM-Omni (recomendado para producción, con configuración `vllm/qwen3_tts_hy.yaml`), API de streaming de la librería `qwen-tts` y script `inference.py` incluido en el repositorio.
- Latencia y throughput: con vLLM-Omni, 30 ms de mediana hasta el primer audio con 1 stream y 476 ms con 32 streams concurrentes; factor de tiempo real de 0,14 con 1 stream y 0,68 con 32.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Clonación de voz | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sonabo-v2 | ~0,6B (914.643.008 según safetensors) | Armenio oriental, inglés, ruso | Sí (x-vector) | Apache-2.0 | Hugging Face |
| Qwen3-TTS-12Hz-0.6B-Base | 0,6B | Sin armenio; inglés y ruso | Sí | Apache-2.0 | Hugging Face |
| Lapillus-v2 / Lapillus-v3 | no disponible | Armenio (reconocimiento de voz, no TTS) | no aplica | no disponible | Hugging Face |

La comparación directa con otros modelos TTS específicos para armenio no está disponible en la información proporcionada. Frente a su modelo base, sonabo-v2 añade armenio oriental a costa de un ligero empeoramiento en inglés (WER 3,75 frente a 3,12) y en ruso (23,60 frente a 16,85).

## Limitaciones y advertencias

- El WER de aproximadamente el 5 % incluye parte del error del propio modelo ASR utilizado para la evaluación; el error real de síntesis puede ser distinto.
- Es imprescindible usar `non_streaming_mode=True`: en el modo de texto en streaming por defecto, el WER en armenio sube hasta aproximadamente el 50 %.
- La clonación en contexto (audio más transcripción) es claramente peor para armenio (WER de aproximadamente el 12 %); debe usarse x-vector.
- El texto debe normalizarse con `hy_norm.normalize`, ya que el modelo se entrenó con texto escrito con números y fechas deletreados.
- El repositorio no incluye voces de referencia: es responsabilidad del usuario aportar grabaciones de hablantes que hayan consentido ser clonados.
- Riesgo de uso indebido de la clonación de voz (suplantación, contenido falso); no se documentan mecanismos de marca de agua o detección en la información disponible.
- El rendimiento en ruso empeora de forma notable respecto al modelo base (WER 23,60 frente a 16,85), por lo que no es la mejor opción para producción en ese idioma.
- No se detallan sesgos conocidos, composición del dataset de entrenamiento ni resultados de benchmarks verificados de forma independiente.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y la normativa aplicable sobre síntesis de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davitlive5/sonabo-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Modelos de reconocimiento de voz armenio Lapillus-v3: https://huggingface.co/davitlive5/Lapillus-v3
- Modelo ASR Lapillus-v2 (usado en la evaluación): https://huggingface.co/davitlive5/Lapillus-v2
- Paper referenciado en los tags (arXiv:2601.15621): https://arxiv.org/abs/2601.15621
