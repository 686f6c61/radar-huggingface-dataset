# ggufvault/whisper-large-v3-GGUF

## Resumen

whisper-large-v3-GGUF es una versión cuantizada en formato GGML/GGUF del modelo de reconocimiento automático del habla (ASR) openai/whisper-large-v3, publicada por el usuario ggufvault. El modelo base es un transformer encoder-decoder de 1.540 millones de parámetros (1,54 B) desarrollado por OpenAI, diseñado para transcripción de audio multilingüe y traducción de voz a texto. Esta variante ofrece tres cuantizaciones (q8_0, q5_0 y q4_0) generadas con whisper.cpp, pensadas para ejecución local en CPU y GPU sin necesidad de infraestructura de servidor.

La relevancia de esta ficha radica en que permite desplegar un modelo ASR de calidad casi equivalente a BF16 en equipos de consumo: la versión q8_0 ocupa 1,66 GB y requiere aproximadamente 2,3 GB de VRAM/RAM, mientras que q4_0 baja a 0,89 GB con unos 1,5 GB de memoria mínima. El modelo soporta ocho idiomas declarados (inglés, chino, alemán, español, ruso, coreano, francés y japonés) y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de transcripción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WhisperForConditionalGeneration (transformer encoder-decoder) |
| Parametros totales | 1,54 B (1.540 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento en Whisper) |
| Tipos de cuantizacion | q8_0, q5_0, q4_0 (GGML/GGUF) |
| Idiomas soportados | en, zh, de, es, ru, ko, fr, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivos .bin de whisper.cpp); el modelo base en safetensors/PyTorch/JAX |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Whisper de OpenAI: un encoder transformer que procesa espectrogramas log-Mel de audio de 30 segundos y un decoder autorregresivo que genera tokens de texto, con mecanismos de atención estándar y embeddings posicionales sinusoidales. La variante publicada aquí no reentrena el modelo, sino que aplica cuantización GGML mediante whisper.cpp sobre los pesos originales, produciendo archivos binarios con precisión de 8, 5 y 4 bits respectivamente.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La cuantización es estática (K-Quants/I-Quants según la nomenclatura de llama.cpp), y la model card indica que q8_0 es prácticamente indistinguible de BF16 en calidad, mientras que q4_0 es una cuantización entera de 4 bits de tipo legacy, más rápida pero con mayor pérdida de precisión.

## Capacidades

- Reconocimiento automático del habla (ASR) en ocho idiomas: inglés, chino, alemán, español, ruso, coreano, francés y japonés.
- Transcripción de audio con marcas de tiempo a nivel de segmento (capacidad heredada de Whisper).
- Traducción de voz a texto (speech translation) hacia inglés, según las capacidades estándar de Whisper large-v3.
- Procesamiento de audio en ventanas de 30 segundos, con posibilidad de encadenar segmentos para grabaciones más largas.
- Ejecución local mediante whisper.cpp, llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- No se declara soporte de tool calling, function calling, agentes ni modos de razonamiento extendido, ya que es un modelo ASR y no un LLM conversacional.

## Casos de uso

- Transcripción de reuniones y videollamadas: el modelo puede procesar grabaciones segmentadas en ventanas de 30 segundos y generar transcripciones con marcas de tiempo, ejecutándose en local con q8_0 en una GPU de 4 GB o en CPU con suficiente RAM.
- Subtitulado automático de vídeo: integrado en pipelines de postproducción mediante whisper.cpp, permite generar archivos SRT/VTT en varios idiomas sin enviar audio a servicios en la nube.
- Atención al cliente con análisis de llamadas: transcripción offline de grabaciones para extraer texto y alimentar sistemas de análisis de sentimiento o búsqueda, cumpliendo requisitos de privacidad al no salir el audio del entorno local.
- Accesibilidad y dictado por voz: aplicación de escritorio que convierte voz en texto en tiempo real usando q4_0 (0,89 GB) en equipos con poca VRAM o en modo CPU.
- Investigación en lingüística computacional: generación de corpus transcritos multilingües (español, alemán, francés, etc.) con un modelo de 1,54 B parámetros ejecutable en estaciones de trabajo convencionales.
- Pipelines de datos para entrenamiento de modelos: transcripción masiva de audio de dominio público o interno para construir datasets de texto, aprovechando la licencia Apache 2.0 para uso comercial.
- Sistemas embebidos y edge computing: la variante q4_0 cabe en dispositivos con ~1,5 GB de memoria, permitiendo ASR en Raspberry Pi o mini-PC con GPU integrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de WER (word error rate) ni comparativas numéricas con otros modelos; únicamente afirma cualitativamente que q8_0 es "prácticamente indistinguible de BF16" y que q4_0 es una cuantización legacy más rápida pero menos precisa.

## Requisitos de hardware

- VRAM/RAM mínima estimada: q8_0 ~2,3 GB; q5_0 ~1,7 GB; q4_0 ~1,5 GB (según la tabla de la model card, incluyendo headroom de KV-cache).
- GPU recomendadas: cualquier GPU con al menos 2,5 GB de VRAM para q8_0 (GTX 1650 4 GB, RTX 3050, RTX 4060, etc.); para q4_0 basta con ~1,5 GB, por lo que cabe en GPUs integradas o en modo CPU.
- Cabe en GPU de consumo: sí, en todas las gamas medias y bajas con 4 GB o más; en q4_0 incluso en equipos sin GPU dedicada usando RAM del sistema.
- Opciones de despliegue: whisper.cpp (whisper-cli), llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card.
- Latencia y throughput: no disponibles en la información proporcionada. La model card solo indica que q8_0 ofrece el mejor equilibrio entre precisión, velocidad y memoria dentro del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-GGUF (este) | 1,54 B | ventanas de 30 s | 8 declarados | Apache 2.0 | GGUF en HF |
| openai/whisper-large-v3 (base) | 1,54 B | ventanas de 30 s | multilingüe (99 idiomas en el base) | Apache 2.0 | safetensors/PyTorch/JAX |
| whisper-large-v2 | 1,55 B | ventanas de 30 s | multilingüe | Apache 2.0 | safetensors |
| whisper-medium | 769 M | ventanas de 30 s | multilingüe | Apache 2.0 | safetensors |

La comparativa se limita a variantes de la familia Whisper porque la información proporcionada no incluye otros modelos ASR (como Wav2Vec2, Conformer o SeamlessM4T). Frente al modelo base, esta variante GGUF reduce el tamaño en disco de ~6 GB (BF16) a 0,89–1,66 GB según cuantización, a costa de una pérdida de precisión no cuantificada en la model card.

## Limitaciones y advertencias

- La model card no reporta métricas de WER por idioma ni por cuantización, por lo que la degradación real de q4_0 frente a q8_0 no está cuantificada.
- Aunque el modelo base Whisper large-v3 soporta más de 90 idiomas, esta ficha solo declara ocho; el rendimiento en idiomas no listados no está garantizado.
- Riesgo de alucinación en segmentos de audio con silencio, ruido o música: Whisper tiende a generar texto inventado en esas condiciones, caveat conocido del modelo base.
- La cuantización q4_0 es de tipo legacy y puede degradar la precisión en audio con acento marcado o ruido de fondo.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar la model card del modelo base antes de despliegues downstream, tal como indica el propio autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de validación comunitaria de las cuantizaciones.
- No se proporcionan datos de latencia, throughput ni consumo energético, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/whisper-large-v3-GGUF
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de características de cuantización de llama.cpp: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
- Análisis de cuantización GGUF de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Descarga directa q8_0: https://huggingface.co/ggufvault/whisper-large-v3-GGUF/resolve/main/whisper-large-v3-q8_0.bin
