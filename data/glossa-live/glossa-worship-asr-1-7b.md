# glossa-live/glossa-worship-asr-1.7b

## Resumen

Glossa Worship ASR 1.7B es un modelo de reconocimiento automatico del habla (ASR) especializado en el audio de cultos cristianos: sermones, lectura de Escritura y canciones de alabanza. Lo desarrolla Glossa Lab, el equipo de investigacion detras del servicio Glossa de traduccion en directo para iglesias y eventos. Es un fine-tune del modelo Qwen3-ASR-1.7B de Alibaba, con 2.038 millones de parametros totales y licencia Apache-2.0.

El problema que aborda es concreto: los modelos ASR genericos tienden a inventar texto cuando no hay voz (por ejemplo, sobre una pista instrumental de alabanza) y fallan al transcribir letras cantadas con reverb y banda de fondo. Glossa Worship ASR se entrena para callar en instrumentales, mantener la coherencia en fragmentos cortos de 5 segundos y transcribir letras cantadas en ingles y espanol.

Es relevante ahora porque el modelo es el motor de reconocimiento del servicio de traduccion en directo de Glossa y porque publica pesos, codigo y benchmarks de forma abierta. La arquitectura subyacente es la de Qwen3-ASR (encoder de audio mas decoder de lenguaje), y el fine-tune se aplico mediante LoRA sobre las capas lineales del modelo de lenguaje, con el encoder de audio congelado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (encoder de audio + decoder de lenguaje tipo transformer) |
| Parametros totales | 2.038.052.480 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (ventanas de audio recomendadas de 30 s o menos) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | en, es (ajustados y medidos); el modelo base cubre 52 idiomas, no probados |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-ASR-1.7B, un sistema ASR con encoder de audio y decoder de lenguaje. El fine-tune se realizo con LoRA de rango 32 sobre todas las capas lineales del modelo de lenguaje (35 millones de parametros entrenables), manteniendo congelado el encoder de audio y fusionando despues los adaptadores en los pesos finales. El entrenamiento uso 192 horas de audio durante 2 epocas, con tasa de aprendizaje 1e-4 y decaimiento coseno, y completo en 80 minutos sobre una unica NVIDIA RTX PRO 6000.

La mayor parte del audio de entrenamiento se genero con modelos abiertos, y cada etiqueta se conservo solo si el modelo base transcribia exactamente las palabras previstas. Las fuentes incluyen textos y letras generados con Qwen3-30B-A3B-Instruct-2507, voz sintetica de Qwen3-TTS-12Hz-1.7B, canciones y pistas instrumentales de ACE-Step 1.5, y corpus publicos como Common Voice 17, VoxPopuli, LibriSpeech, Multilingual LibriSpeech y FLEURS, ademas de MUSAN y RIRS_NOISES para ruido y respuestas de sala. No se usaron grabaciones de culto con derechos de autor. El idioma se proporciono o se detecto automaticamente al azar, y en la mitad de los ejemplos el prompt de sistema incluia contexto de pasajes anteriores.

## Capacidades

- Transcripcion de voz en ingles y espanol para sermones y lectura de Escritura.
- Transcripcion de letras cantadas sobre banda y reverb.
- Deteccion de ausencia de voz: devuelve transcripcion vacia en instrumentales, con cero palabras inventadas en 12 instrumentales de 30 segundos frente a 181 del modelo base.
- Robustez en fragmentos cortos de 5 segundos en modo directo, sin completar frases de forma especulativa.
- Aceptacion de contexto opcional (nombre de la iglesia, pasaje biblico, nombres propios) mediante el parametro `prompt`; el modelo usa el contexto para resolver palabras y nombres sin copiarlo.
- Deteccion automatica de idioma si se omite el parametro `language`.
- Procesamiento por ventanas de 30 segundos con arrastre de contexto para grabaciones completas, mediante el script `scripts/transcribe.py` del repositorio.
- Compatible con la API de `transformers` 5.13 o superior y con endpoints compatibles.

## Casos de uso

- Subtitulado en directo de cultos: el modelo procesa ventanas de 5 segundos en modo directo y devuelve subtitulos con una latencia mediana de 0,46 s en el servicio de Glossa, adecuado para proyeccion en pantalla durante el sermón.
- Traduccion simultanea en iglesias: al ser el motor de reconocimiento de Glossa, se integra en pipelines de traduccion en directo donde la calidad del ASR condiciona la del texto traducido.
- Transcripcion de sermones para archivo: con el script de ventanas de 30 segundos y contexto acumulado, permite generar transcripciones completas de cultos en ingles y espanol.
- Generacion de subtitulos para video de alabanza: transcribe letras cantadas sobre pistas y reverb, un escenario donde los ASR genericos producen errores altos.
- Filtrado de silencio en produccion de audio: al devolver transcripcion vacia en instrumentales, evita que un pipeline de subtitulado publique texto inventado durante interludios musicales.
- Lectura de Escritura con contexto: pasando el pasaje biblico en el prompt, el modelo resuelve nombres y terminos propios que de otro modo fallaria.
- Investigacion sobre ASR musical: los pesos, el codigo y los benchmarks abiertos permiten reproducir y extender el fine-tune para otros dominios con canto.

## Benchmarks y rendimiento

Resultados publicados por el autor, en modo directo (fragmentos de 5 segundos, idioma fijado), con tasa de error de palabras (WER, menor es mejor):

| Prueba | Qwen3-ASR-1.7B | Glossa Worship ASR |
|---|---|---|
| Habla, EN / ES | 15,1% / 11,4% | 11,5% / 8,3% |
| 40 canciones (Jam-ALT), EN / ES | 39,0% / 32,1% | 29,2% / 23,4% |
| Palabras inventadas, 12 instrumentales (ventanas de 30 s) | 181 | 0 |

En grabaciones publicas de cultos reales, procesadas en tiempo real por el servicio de Glossa: sermones 4,6% (ingles) y 9,4% (espanol); canciones de alabanza en directo 40,1% (espanol); subtitulos finales con mediana de 0,46 s. El autor indica que las comparaciones con el modelo base se midieron con el adaptador LoRA en bfloat16, y que los pesos fusionados publicados dan 11,6% / 8,2% en la primera fila.

## Requisitos de hardware

- VRAM estimada: el ejemplo oficial usa bfloat16, lo que requiere aproximadamente 4 GB solo para los pesos; con cache de activaciones y audio de entrada, un margen de 6-8 GB es razonable.
- GPU recomendadas: el entrenamiento se hizo en una NVIDIA RTX PRO 6000; para inferencia basta una GPU consumer moderna con al menos 8 GB de VRAM.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, y probablemente en modelos de 8 GB con bfloat16.
- Opciones de despliegue: `transformers` 5.13 o superior (via `AutoModelForMultimodalLM` y `AutoProcessor`); el autor no documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia mediana de 0,46 s para subtitulos finales en el servicio de Glossa; no se publican cifras de throughput por GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Glossa Worship ASR 1.7B | 2.038 M | ventanas de 30 s | en, es | Apache-2.0 | ASR especializado en culto, canto e instrumentales |
| Qwen3-ASR-1.7B | 1.7B (nominal) | no disponible | 52 idiomas | no disponible en la informacion | ASR generico multilingue, modelo base |
| Whisper large-v3 | no disponible en la informacion | ventanas de 30 s | multilingue | no disponible en la informacion | ASR generico multilingue |

La comparacion cuantitativa disponible se limita al modelo base: Glossa Worship ASR reduce el WER de 15,1% a 11,5% en habla inglesa y de 39,0% a 29,2% en canciones, y elimina por completo las palabras inventadas en instrumentales. Frente a alternativas genericas como Whisper no hay datos de benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- Las ventanas de audio deben mantenerse en 30 segundos o menos; en ventanas de cinco minutos de canto el modelo puede repetir una linea en bucle.
- Solo ingles y espanol estan ajustados y medidos; el resto de idiomas del modelo base no se han probado.
- El canto sigue siendo dificil: las tasas de error en letras se mantienen entre el 18% y el 40%.
- El canto sin palabras ("oh-oh", "a-a-a") se transcribe como vacio por diseno.
- El benchmark de cultos es pequeno: 12 extractos de 6 servicios mas 2 canciones en directo, con transcripciones de referencia generadas por un modelo de lenguaje de audio, no a mano.
- Posible solapamiento de datos: cuatro charlas en ingles del conjunto de prueba son enunciados del test de VoxPopuli, y otras partes de las mismas sesiones parlamentarias estaban en los corpus de entrenamiento; un lector biblico en espanol puede aparecer tambien en Multilingual LibriSpeech. Las puntuaciones en esos elementos pueden ser ligeramente optimistas.
- Gran parte del audio de entrenamiento en canto fue generado, lo que no sustituye por completo a congregaciones reales.
- Riesgo de alucinacion residual en condiciones acusticas muy distintas a las de entrenamiento, aunque el modelo se disena para devolver vacio en ausencia de voz.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento fuera del dominio de culto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glossa-live/glossa-worship-asr-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- Codigo y benchmarks en GitHub: https://github.com/Glossa-live/glossa-songs-model
- Documentacion de metodologia: https://github.com/Glossa-live/glossa-songs-model/blob/main/docs/how-we-built-it.md
- Tablas completas de benchmarks: https://github.com/Glossa-live/glossa-songs-model/blob/main/docs/benchmarks.md
- Servicio Glossa: https://glossa.live/
- Paper de MUSAN (arXiv:1510.08484): https://arxiv.org/abs/1510.08484
