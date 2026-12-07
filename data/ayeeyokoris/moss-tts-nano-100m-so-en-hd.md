# ayeeyokoris/MOSS-TTS-Nano-100M-SO-EN-HD

## Resumen

MOSS-TTS-Nano-100M-SO-EN-HD es un modelo de síntesis de voz (text-to-speech) bilingüe somalí-inglés derivado por ajuste fino del modelo base OpenMOSS-Team/MOSS-TTS-Nano-100M, desarrollado por el equipo OpenMOSS y MOSI.AI. Lo publica el usuario ayeeyokoris en Hugging Face bajo licencia Apache-2.0. Su propósito es ofrecer síntesis de voz con clonación zero-shot en dos idiomas con un coste computacional mínimo: 117,3 millones de parámetros y un repositorio de 0,5 GB.

La relevancia del modelo radica en su relación entre calidad y requisitos de hardware. Está diseñado para generar audio a 48 kHz estéreo en tiempo real o más rápido sobre CPU multinúcleo convencional, sin necesidad de GPU. Incorpora clonación de voz zero-shot a partir de una muestra de referencia de 3 a 12 segundos, con o sin transcripción de la referencia, lo que permite adaptar timbre, cadencia y acento del hablante.

El modelo cubre un hueco poco atendido: la síntesis de voz de calidad para somalí, un idioma con escasa representación en sistemas TTS comerciales, combinada con inglés. Al ser un ajuste fino de un modelo de 100M, hereda la arquitectura del tokenizador de audio MOSS-Audio-Tokenizer-Nano y el pipeline de generación del modelo base. No se han publicado métricas objetivas de calidad (MOS, WER) en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en MOSS-Audio-Tokenizer-Nano (Transformer causal, ~20M parámetros) con RVQ de 16 codebooks; pipeline de generación de MOSS-TTS-Nano |
| Parametros totales | 117.311.232 (~117M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base está pensado para ejecución en CPU) |
| Idiomas soportados | somalí (so), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con código personalizado, `trust_remote_code=True`) |
| Frecuencia de muestreo de salida | 48 kHz, estéreo (2 canales) |
| Framerate del tokenizador | 12,5 Hz (flujo discreto de tokens) |
| Requiere GPU | no (ejecutable en CPU) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint OpenMOSS-Team/MOSS-TTS-Nano-100M. La arquitectura se apoya en MOSS-Audio-Tokenizer-Nano, un Transformer causal de aproximadamente 20M de parámetros que tokeniza audio a 48 kHz estéreo en un flujo discreto de 12,5 Hz mediante cuantización vectorial residual (RVQ) con 16 codebooks. El pipeline completo del TTS opera sobre esta representación discreta para generar la forma de onda final a partir del texto y, opcionalmente, de una referencia de audio para clonación.

El ajuste fino se ha orientado a equilibrar y mejorar la claridad en somalí e inglés. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifica el número de tokens de audio utilizados ni la proporción entre ambos idiomas. La innovación técnica destacable es la combinación de un tokenizador de audio ligero con RVQ de 16 codebooks y un modelo de 117M que permite inferencia más rápida que tiempo real en CPU, además de clonación zero-shot con referencias cortas (3-12 s) sin necesidad de transcripción.

## Capacidades

- Síntesis de voz (TTS) en somalí e inglés con salida nativa a 48 kHz estéreo.
- Clonación de voz zero-shot a partir de una muestra de referencia de 3 a 12 segundos.
- Clonación con o sin transcripción de la referencia (modo audio-only para inglés).
- Control de expresividad mediante parámetros de temperatura (`temperature`, `fine_temperature`).
- Generación en tiempo real o más rápida que tiempo real en CPU multinúcleo.
- Ejecución sin GPU, lo que facilita despliegue en entornos con recursos limitados.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).
- No se documentan capacidades de visión ni de audio de entrada más allá de la referencia de clonación.

## Casos de uso

- Accesibilidad para hablantes de somalí: lectura de textos, noticias o documentos en voz alta con una voz clonada del propio usuario, aprovechando el soporte nativo del idioma y la ejecución en CPU de bajo coste.
- Localización de contenidos bilingües somalí-inglés: doblaje de vídeos educativos o materiales de formación con un único modelo que cubre ambos idiomas y mantiene el timbre del narrador mediante clonación zero-shot.
- Asistentes de voz en dispositivos sin GPU: integración en aplicaciones de escritorio o servidores modestos gracias a la inferencia más rápida que tiempo real en CPU y al tamaño de 0,5 GB del repositorio.
- Preservación de voces para audiolibros: clonación de la voz de un lector a partir de una muestra corta de 3-12 s para narrar textos largos en somalí o inglés con cadencia y acento consistentes.
- Prototipado rápido de interfaces de voz: uso del pipeline `text-to-speech` de Transformers con `trust_remote_code=True` para validar experiencias conversacionales en ambos idiomas antes de escalar a modelos mayores.
- Generación de avisos y mensajes automatizados: producción de mensajes de voz para servicios de información pública o atención telefónica en somalí, donde la oferta de TTS es escasa, con control de temperatura para ajustar la expresividad.
- Investigación en TTS de bajos recursos: punto de partida para estudiar clonación zero-shot y ajuste fino en idiomas con pocos datos, dado el bajo coste de entrenamiento e inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas objetivas como MOS, SIM (similitud de hablante), WER ni comparaciones cuantitativas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; en GPU, el modelo de 117M en safetensors ocupa aproximadamente 0,5 GB en precisión completa, por lo que cabría en cualquier GPU con 1-2 GB de memoria libre.
- GPU recomendadas: no se especifican; el modelo está diseñado para CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) sería suficiente si se desea acelerar.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño reducido del checkpoint.
- Opciones de despliegue: Transformers con `AutoModel.from_pretrained(..., trust_remote_code=True)` y el método `model.tts(...)`; dependencias torch, torchaudio, sentencepiece y soundfile. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card afirma generación más rápida que tiempo real en CPU multinúcleo estándar, sin cifras concretas de latencia ni de factor de tiempo real (RTF).

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Clonación zero-shot | Salida de audio | Ejecución en CPU | Licencia |
|---|---|---|---|---|---|---|
| MOSS-TTS-Nano-100M-SO-EN-HD | ~117M | so, en | Sí (3-12 s) | 48 kHz estéreo | Sí | Apache-2.0 |
| OpenMOSS-Team/MOSS-TTS-Nano-100M (base) | ~100M | no disponible en la información | no disponible | no disponible | Sí (según model card base) | no disponible en la información |
| Alternativas TTS multilingües de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (TTS ligero con clonación zero-shot para somalí) en la documentación proporcionada.

## Limitaciones y advertencias

- Solo cubre somalí e inglés; no se documenta soporte para otros idiomas ni code-switching dentro de una misma frase.
- La clonación de voz zero-shot plantea riesgos de suplantación de identidad y uso indebido; no se documentan mecanismos de consentimiento ni marcas de agua en la model card.
- No se han publicado métricas de calidad (MOS, similitud de hablante, inteligibilidad); el rendimiento real en producción es desconocido.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene auditar el código antes de desplegarlo.
- Al ser un ajuste fino de un modelo de 100M, la expresividad y la naturalidad pueden ser inferiores a las de sistemas TTS de mayor tamaño; no hay datos que lo confirmen.
- No se detalla la composición del dataset de ajuste fino ni posibles sesgos de acento, género o registro en las voces generadas.
- La fecha de creación del repositorio (2026-12-06) y el identificador arXiv 2603.18090 no se han podido verificar de forma independiente en la información disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayeeyokoris/MOSS-TTS-Nano-100M-SO-EN-HD
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Nano-100M
- Repositorio GitHub de MOSS-TTS-Nano: https://github.com/OpenMOSS/MOSS-TTS-Nano
- Paper referenciado (arXiv 2603.18090): https://arxiv.org/abs/2603.18090
