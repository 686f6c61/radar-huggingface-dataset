# coffeecatai/cohere-transcribe-2-nano-coreml

## Resumen

Cohere Transcribe 2.0 nano audio encoder, Core ML es una conversión del codificador de audio del modelo CohereLabs/cohere-transcribe-2.0-nano al formato Core ML, publicada por el usuario coffeecatai. No se trata de un modelo de reconocimiento de voz completo, sino únicamente del componente encoder: recibe características log-mel y devuelve las representaciones acústicas que alimentarían a un decodificador externo. El paquete incluye la proyección encoder-to-decoder, de modo que la salida puede conectarse directamente a la parte decodificadora del modelo original.

El interés de esta conversión es la ejecución en el ecosistema Apple: el modelo compilado (`AudioEncoder.mlmodelc`) usa pesos int8 con cómputo fp16 y está pensado para iOS 17 / macOS 14 o superior, aprovechando la Neural Engine. El repositorio ocupa 0,3 GB y los ficheros de más de 1 MB se distribuyen comprimidos con zstd, por lo que hay que descomprimirlos antes de usarlos.

La relevancia es práctica: permite llevar la parte más costosa computacionalmente de un sistema ASR (el encoder) a dispositivos Apple con una fidelidad muy alta respecto al encoder original en fp32 PyTorch (similitud coseno media de 0,998 y mínima de 0,940 sobre 333 clips). No se dispone de información sobre el tamaño en parámetros del modelo base ni sobre sus idiomas soportados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio de un modelo ASR transformer (cohere-transcribe-2.0-nano), convertido a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Entrada de 35 s de audio (128 x 3500 frames log-mel); salida de 438 x 1024 features |
| Tipos de cuantizacion | Pesos int8, computo fp16 (modelo compilado Core ML) |
| Idiomas soportados | no disponible en la informacion proporcionada (la model card menciona evaluacion en 14 idiomas sin listarlos) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mlmodelc` compilado (Core ML); ficheros > 1 MB comprimidos con zstd (`.zst`) |

Especificaciones de entrada y salida:

| Parametro | Valor |
|---|---|
| Entrada `mel` | `[1, 128, 3500]` float32 (35 s de frames log-mel, relleno de ceros tras `length`) |
| Entrada `length` | `[1]` int32 (frames mel validos) |
| Salida `audio_features` | `[1, 438, 1024]` float32; validas las primeras ceil(`length` / 8) filas |
| Requisitos de plataforma | iOS 17 / macOS 14 o superior |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El artefacto es una conversión, no un entrenamiento nuevo. Se parte del encoder de CohereLabs/cohere-transcribe-2.0-nano y se compila a Core ML con cuantización int8 de pesos y cómputo fp16, incluyendo la proyección encoder-to-decoder. La arquitectura subyacente corresponde al encoder de un sistema de reconocimiento automático del habla de tipo transformer, que procesa ventanas de 35 segundos de características log-mel (128 bandas, 3500 frames) y produce 438 filas de 1024 dimensiones, con un factor de reducción temporal de 8 (solo son válidas las primeras ceil(`length` / 8) filas).

No se proporcionan datos sobre el entrenamiento del modelo base: ni número de tokens, ni composición del dataset, ni si hubo RLHF/DPO. La innovación técnica destacable de esta publicación es la propia conversión a Core ML con fidelidad medida: similitud coseno frente al encoder fp32 PyTorch de 0,998 de media y 0,940 mínima sobre 333 clips en Neural Engine, y equivalencia funcional en la transcripción final (292 de 300 transcripciones idénticas en FLEURS en_us y de_de).

## Capacidades

- Extracción de características acústicas: convierte log-mel en representaciones de audio listas para un decodificador ASR.
- Integración encoder-to-decoder: la proyección incluida permite conectar la salida con la parte decodificadora del modelo Cohere Transcribe 2.0 nano.
- Ejecución en Neural Engine de Apple: diseñado para iOS 17 / macOS 14 o superior.
- Procesamiento de ventanas de hasta 35 segundos de audio por inferencia, con gestión de longitud variable mediante la entrada `length`.
- No incluye decodificación de texto: por sí solo no transcribe; requiere el decodificador correspondiente.
- Capacidades multilingües: no disponibles en detalle en la información proporcionada; la model card reporta evaluación en 14 idiomas sin especificarlos.
- No se documentan tool calling, function calling, agentes ni modos de razonamiento (no aplica a un encoder ASR).

## Casos de uso

- Transcripción en aplicaciones iOS y macOS: integrar el encoder en una app nativa que combine esta salida con el decodificador de Cohere Transcribe 2.0 nano para dictado o subtitulado en dispositivo, aprovechando la Neural Engine y evitando enviar audio a la nube.
- Procesamiento de audio sin conexión: escenarios de privacidad estricta (sanidad, legal, grabaciones personales) donde el audio no puede salir del dispositivo; el modelo compilado se ejecuta localmente en Apple Silicon.
- Subtitulado de reuniones y notas de voz: ventanas de hasta 35 segundos encajan con segmentos de habla típicos; la salida de 438 x 1024 features alimenta un decodificador que genera el texto por segmentos.
- Prototipado rápido de pipelines ASR en macOS: usar el encoder como componente validado (fidelidad 0,998 de similitud coseno) para comparar decodificadores o postprocesado sin reentrenar el encoder.
- Evaluación de modelos ASR en investigación: al reproducir casi exactamente las transcripciones del encoder fp32 (292 de 300 idénticas en FLEURS), sirve para experimentos de reproducibilidad en hardware Apple.
- Distribución de apps ligeras: el repositorio de 0,3 GB con pesos int8 facilita empaquetar el encoder dentro de un bundle de aplicación con límites de tamaño, descomprimiendo los ficheros zstd en el primer arranque.
- Benchmarking de latencia en dispositivos: medir el rendimiento del encoder en distintos chips Apple (Neural Engine) para dimensionar la viabilidad de un producto ASR en tiempo real.

## Benchmarks y rendimiento

Resultados reportados en la model card (encoder Core ML frente a encoder fp32 PyTorch en el mismo pipeline):

| Metrica | Core ML (int8/fp16) | PyTorch fp32 |
|---|---|---|
| Similitud coseno media (333 clips) | 0,998 | referencia |
| Similitud coseno minima (333 clips) | 0,940 | referencia |
| WER FLEURS en_us (150 clips) | 4,20 % | 4,20 % |
| WER FLEURS de_de (150 clips) | 3,66 % | 3,75 % |
| Transcripciones identicas (300 clips en_us + de_de) | 292 de 300 | referencia |
| Transcripciones identicas (28 clips, 14 idiomas) | 27 de 28 (la restante difiere en un signo de puntuacion) | referencia |

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni son aplicables a un encoder ASR.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para ejecución en dispositivos Apple (Neural Engine, GPU o CPU vía Core ML). No se especifica memoria unificada mínima.
- GPU/dispositivos recomendados: chips Apple con Neural Engine (series A y M) en iOS 17 / macOS 14 o superior. No se documentan requisitos para GPU NVIDIA.
- GPU de consumo: no aplica en el sentido habitual; cabe en dispositivos Apple de gama consumer compatibles con iOS 17 / macOS 14.
- Opciones de despliegue: Core ML (`AudioEncoder.mlmodelc`) mediante Core ML Tools / APIs nativas de Apple; requiere descomprimir previamente los ficheros `.zst`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un encoder Core ML).
- Latencia y throughput: no disponibles en la información proporcionada; solo se reporta la precisión numérica en Neural Engine.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coffeecatai/cohere-transcribe-2-nano-coreml | Encoder ASR en Core ML (int8/fp16) | no disponible | 35 s de audio (128 x 3500 mel) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| CohereLabs/cohere-transcribe-2.0-nano | Modelo ASR completo (base) | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face (referenciado como base) |
| Encoder fp32 PyTorch del mismo modelo | Encoder de referencia | no disponible | misma entrada mel | Apache 2.0 (según la conversión) | Uso interno en pipelines PyTorch |

No se dispone de datos suficientes para comparar con otros modelos ASR de la misma categoría (por ejemplo, Whisper u otros) en parámetros, contexto o rendimiento dentro de la información proporcionada.

## Limitaciones y advertencias

- No es un modelo ASR completo: solo contiene el encoder y la proyección; sin el decodificador no produce transcripciones.
- La fidelidad no es exacta: la similitud coseno mínima baja a 0,940 y algunas transcripciones difieren (8 de 300 en FLEURS en_us/de_de; 1 de 28 en el conjunto multilingüe).
- Ventana fija de 35 segundos: audios más largos requieren segmentación manual y gestión de la entrada `length`.
- Requiere descomprimir los ficheros `.zst` de más de 1 MB antes de usar el modelo; un uso incorrecto provoca fallos de carga.
- Dependencia de plataforma: solo iOS 17 / macOS 14 o superior; no es portable a otros entornos sin reconversión.
- Idiomas soportados no detallados: la model card menciona 14 idiomas sin listarlos, lo que impide verificar cobertura concreta.
- Sin datos públicos de sesgos, alucinación o robustez acústica del modelo base en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse los ficheros `LICENSE` y `NOTICE` incluidos.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria independiente; conviene verificar la integridad de los pesos antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/coffeecatai/cohere-transcribe-2-nano-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
