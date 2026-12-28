# EvolutiveX/qwen3-tts-12hz-0.6b-base

## Resumen

`EvolutiveX/qwen3-tts-12hz-0.6b-base` es una réplica sin modificaciones de `Qwen/Qwen3-TTS-12Hz-0.6B-Base`, el modelo de síntesis de voz y clonado de voz desarrollado por el equipo Qwen de Alibaba Cloud. Está publicado por el usuario EvolutiveX con un propósito operativo concreto: fijar un origen estable de archivos para que su proyecto Voice-InterConnector pueda descargar siempre los mismos artefactos verificables. Para cualquier uso distinto, el repositorio original es la referencia documental y de ejemplos.

Técnicamente se trata de un modelo de texto a voz con tokenizador de habla propio y una resolución temporal de 12 Hz, con aproximadamente 914 millones de parámetros según los metadatos del Hub y un tamaño de repositorio de 2,5 GB. La identificación del pipeline es `text-to-speech` y declara cobertura de diez idiomas, entre ellos el español, el inglés, el chino, el japonés, el coreano, el alemán, el francés, el ruso, el portugués y el italiano.

Su relevancia ahora es doble: por un lado, ofrece una alternativa abierta (Apache-2.0) a servicios cerrados de clonado de voz con soporte multilingüe amplio y un tamaño que cabe en GPUs de consumo; por otro, el modelo se publica en 2026 junto a un informe técnico en arXiv (2601.15621) que documenta el diseño de la familia Qwen3-TTS. Esta ficha describe el modelo original a partir de los datos disponibles del repositorio de réplica, ya que la model card de esta copia remite explícitamente al repositorio de Qwen para documentación y ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (familia Qwen3-TTS con tokenizador de habla a 12 Hz; pesos en safetensors, etiqueta de librería `qwen3_tts`) |
| Parametros totales | 914.643.008 (según metadatos del Hub; el identificador del modelo indica 0,6B) |
| Parametros activos | No aplica (no consta que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio solo distribuye safetensors; no se listan variantes GGUF ni cuantizadas) |
| Idiomas soportados | es, en, zh, ja, ko, de, fr, ru, pt, it |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors` y `speech_tokenizer/model.safetensors`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de lo que indican los metadatos: un modelo de la familia Qwen3-TTS con un codificador de habla separado (`speech_tokenizer`) y una representación de audio a 12 Hz, lo que implica una tasa de tokens de audio muy baja por segundo y, previsiblemente, secuencias más cortas que en codecs de mayor frecuencia. El repositorio incluye 11 archivos de modelo, todos idénticos byte a byte a la revisión `5d83992436eae1d760afd27aff78a71d676296fc` del repositorio original.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron etapas de RLHF, DPO u otras técnicas de alineación. Tampoco consta información sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal u otras) en el material proporcionado. El informe técnico de referencia es arXiv 2601.15621 y el código está en el repositorio GitHub QwenLM/Qwen3-TTS, pero su contenido no forma parte de la información disponible para esta ficha.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en diez idiomas: español, inglés, chino, japonés, coreano, alemán, francés, ruso, portugués e italiano.
- Clonado de voz, según la etiqueta `voice-clone` del repositorio.
- Generación de audio mediante un tokenizador de habla dedicado a 12 Hz.
- Integración en pipelines de descarga reproducible: el repositorio existe para que Voice-InterConnector descargue siempre los mismos archivos, con hashes SHA-256 publicados.
- No consta soporte de tool calling, function calling, razonamiento multi-paso ni modo de pensamiento, por tratarse de un modelo de audio y no de un modelo de lenguaje conversacional.
- No consta capacidad de visión ni de procesamiento de audio de entrada (reconocimiento de voz); el pipeline declarado es únicamente text-to-speech.

## Casos de uso

- Atención al cliente con voz sintética: el modelo genera respuestas habladas en español, inglés y otros ocho idiomas, lo que permite atender usuarios en su idioma nativo sin contratar servicios cerrados de TTS; su licencia Apache-2.0 facilita el despliegue comercial.
- Clonado de voz para locuciones de marca: con la capacidad de voice-clone declarada, se pueden generar locuciones consistentes con una voz corporativa aprobada, siempre que se cuente con el consentimiento de la persona cuya voz se clona.
- Audiolibros y contenidos accesibles: conversión de textos largos a audio en varios idiomas para lectores de pantalla, materiales educativos o podcasts sintéticos, aprovechando que el modelo está pensado para generar habla natural a partir de texto.
- Doblaje y localización de vídeo: generación de pistas de voz en español, francés, alemán, italiano, portugués, ruso, japonés, coreano o chino a partir de guiones traducidos, reduciendo el coste frente a doblaje humano para prototipos y contenidos internos.
- Asistentes de voz para dispositivos y aplicaciones: integración en sistemas de interacción por voz que necesiten una pila TTS local y reproducible, donde la fijación de hashes del repositorio de EvolutiveX simplifica la verificación de artefactos en despliegues.
- Generación de avisos y notificaciones habladas: lectura de alertas, recordatorios o mensajes dinámicos en aplicaciones móviles o sistemas de megafonía, con la ventaja de que el modelo pesa alrededor de 2,5 GB y puede ejecutarse en infraestructura propia.
- Prototipado de investigación en síntesis de voz: base para experimentos de clonado, evaluación de calidad perceptual o comparación con otros TTS, gracias a la licencia permisiva y a la disponibilidad de pesos en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 914.643.008 parámetros en safetensors y pesos en precisión habitual (16 bits), el peso en memoria ronda los 1,8 GB, a lo que hay que sumar el codificador de habla y las estructuras auxiliares; el repositorio completo ocupa 2,5 GB.
- GPU recomendadas: no disponible. Por tamaño, el modelo es compatible con GPUs de consumo de gama media y alta (por ejemplo, RTX 3090 o RTX 4090), así como con A100, H100 o L4 para despliegues en servidor, pero no hay recomendaciones publicadas en la información disponible.
- ¿Cabe en consumer GPU?: sí, previsiblemente, dado el tamaño de pesos; no consta una lista oficial de GPUs verificadas.
- Opciones de despliegue: no disponible. El repositorio usa la librería `safetensors` y la etiqueta `qwen3_tts`; no se listan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo de audio el ecosistema de despliegue es distinto al de los LLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EvolutiveX/qwen3-tts-12hz-0.6b-base | 914.643.008 | No disponible | 10 (es, en, zh, ja, ko, de, fr, ru, pt, it) | Apache-2.0 | Hugging Face, réplica sin cambios |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | 914.643.008 | No disponible | 10 | Apache-2.0 | Hugging Face, repositorio original |
| Otros modelos TTS de código abierto | No disponible | No disponible | No disponible | No disponible | No disponible |

La única alternativa directamente comparable en la información disponible es el repositorio original de Qwen, del que esta réplica es una copia byte a byte. No se dispone de datos sobre otros modelos TTS de la misma categoría (mismo tamaño o misma tarea) para establecer una comparativa numérica.

## Limitaciones y advertencias

- Esta publicación es una copia sin cambios del modelo original: la documentación, los ejemplos y el mantenimiento están en `Qwen/Qwen3-TTS-12Hz-0.6B-Base`. Cualquier corrección o actualización del original no se reflejará aquí salvo que EvolutiveX la replique.
- El repositorio registra 0 descargas y 0 me gusta en el momento de la consulta, y fue creado y actualizado el 2026-12-28; su adopción y soporte comunitario son, por tanto, inexistentes o no verificables.
- El clonado de voz plantea riesgos de suplantación y uso indebido; la licencia Apache-2.0 no exime de las obligaciones legales sobre consentimiento y protección de datos personales en la Unión Europea ni de las políticas de las plataformas donde se publique el audio.
- No se dispone de información sobre sesgos de idioma, acento o género, ni sobre tasas de alucinación o artefactos de audio en la información disponible.
- No consta la longitud máxima de texto de entrada ni la duración máxima de audio generable, lo que limita la planificación de cargas de trabajo de textos largos.
- No se publican guías de cuantización ni requisitos de hardware verificados; las estimaciones de VRAM deben tratarse como orientativas.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar los términos del modelo original y del informe técnico asociado antes de desplegarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EvolutiveX/qwen3-tts-12hz-0.6b-base
- Modelo original: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Código en GitHub: https://github.com/QwenLM/Qwen3-TTS
- Informe técnico: https://arxiv.org/abs/2601.15621
- Proyecto Voice-InterConnector: https://github.com/EvolutiveX/Voice-InterConnector
- Licencia: https://huggingface.co/EvolutiveX/qwen3-tts-12hz-0.6b-base/blob/main/LICENSE
