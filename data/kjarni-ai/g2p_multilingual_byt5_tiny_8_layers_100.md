# kjarni-ai/g2p_multilingual_byT5_tiny_8_layers_100

## Resumen

`kjarni-ai/g2p_multilingual_byT5_tiny_8_layers_100` es una conversión a safetensors del modelo `charsiu/g2p_multilingual_byT5_tiny_8_layers_100`, un modelo ByT5 (variante de T5 que trabaja a nivel de bytes) especializado en conversión grafema-fonema (G2P) multilingüe. Su función es transformar una palabra en su transcripción fonética en IPA para aproximadamente 100 idiomas, recibiendo como entrada un código de idioma y la palabra, por ejemplo `<eng-us>: barbecued` produce `ˈbɑɹbəkjud`.

El modelo original fue desarrollado por Jian Zhu, Cong Zhang y David Jurgens (proyecto CharsiuG2P) y publicado en el artículo arXiv:2204.03067. Esta versión de kjarni-ai mantiene los pesos sin cambios, con los embeddings de entrada y salida atados a `shared.weight` almacenados una sola vez, y añade la configuración del tokenizador ByT5 de `google/byt5-small`. Con 7,28 millones de parámetros y un tamaño de aproximadamente 29 MB, está pensado para ejecutarse localmente en entornos con recursos muy limitados, como una página web, donde un sistema de texto a voz (Kokoro, en el caso de Kjarni) lo consulta para palabras que sus diccionarios no cubren.

Su relevancia radica en que permite G2P multilingüe de bajo coste computacional y despliegue en el navegador, a cambio de una precisión inferior a la de las variantes más grandes de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ByT5 (T5 encoder-decoder a nivel de bytes), 8 capas |
| Parametros totales | 7.280.000 (7,28 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | aproximadamente 100 idiomas mediante códigos de idioma tipo `<eng-us>`; lista completa en el repositorio CharsiuG2P |
| Licencia | MIT |
| Formato de pesos | safetensors (convertido desde `pytorch_model.bin`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ByT5, una variante de T5 que tokeniza el texto a nivel de bytes en lugar de subpalabras, lo que le permite procesar cualquier sistema de escritura sin un vocabulario fijo. En esta configuración "tiny" de 8 capas y 7,28 M de parámetros, el modelo recibe como entrada una cadena con el formato `<código-de-idioma>: palabra` y genera la transcripción en IPA. La inferencia se realiza con decodificación greedy y `add_special_tokens=False`, tal como especifican los autores.

Los detalles concretos del entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. El artículo de referencia (arXiv:2204.03067) documenta el entrenamiento del modelo original sobre datos de diccionarios de pronunciación multilingües. Esta versión de kjarni-ai no reentrena los pesos: únicamente convierte el formato y añade la configuración del tokenizador de `google/byt5-small`, verificando que la salida coincide con la de transformers en 27 palabras en inglés e islandés.

## Capacidades

- Conversión grafema-fonema (G2P) de palabras individuales a transcripción IPA.
- Soporte de aproximadamente 100 idiomas mediante códigos de idioma explícitos en la entrada.
- Procesamiento a nivel de bytes (ByT5), lo que permite manejar sistemas de escritura no vistos durante el vocabulario de subpalabras.
- Generación de texto seq2seq (pipeline `text2text-generation`).
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de visión o audio.
- No es un modelo conversacional ni de generación de texto libre: está especializado exclusivamente en la tarea G2P.

## Casos de uso

- Síntesis de voz (TTS) en el navegador: el modelo ocupa unos 29 MB y puede descargarse en una página web; un motor TTS como Kokoro lo consulta para obtener la pronunciación IPA de palabras que sus diccionarios no contienen, como en el ejemplo `<eng-us>: barbecued`.
- Sistemas de lectura en voz alta para aplicaciones web o móviles: al ejecutarse localmente, permite generar pronunciaciones sin enviar texto a servicios externos.
- Diccionarios de pronunciación ampliables: se puede usar para generar automáticamente entradas IPA de un léxico nuevo en cualquiera de los ~100 idiomas soportados.
- Herramientas de aprendizaje de idiomas: generación de transcripciones fonéticas de vocabulario para aplicaciones de estudio de pronunciación.
- Investigación en fonética computacional: obtención rápida de transcripciones IPA para corpus de palabras en múltiples idiomas con un modelo de 7,28 M de parámetros.
- Integración en pipelines de procesamiento de voz: como paso previo a un TTS o a un sistema de reconocimiento fonético, para palabras fuera de vocabulario.
- Prototipado de bajo coste: al ser un modelo de 29 MB con licencia MIT, es adecuado para experimentos académicos o pruebas de concepto que requieran G2P sin infraestructura GPU.

## Benchmarks y rendimiento

Resultados publicados por los autores de CharsiuG2P (PER y WER sobre palabras de test reservadas, 500 por idioma, para idiomas con más de 3000 entradas de diccionario):

| Modelo | PER | WER |
|---|---|---|
| **g2p_multilingual_byT5_tiny_8_layers_100 (este modelo, 29 MB)** | **0,107** | **0,314** |
| g2p_multilingual_byT5_tiny_12_layers_100 | 0,098 | 0,287 |
| g2p_multilingual_byT5_tiny_16_layers_100 (83 MB) | 0,096 | 0,281 |
| g2p_multilingual_byT5_small_100 (1,2 GB) | 0,089 | 0,261 |

Aproximadamente uno de cada nueve fonemas es incorrecto y una de cada tres palabras contiene al menos un error. La precisión varía notablemente por idioma: los idiomas con escritura latina obtienen los mejores resultados, mientras que las variedades del chino, el japonés, el vietnamita y la mayoría de los idiomas asiáticos son más difíciles.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo pesa unos 29 MB en safetensors, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU, en GPUs consumer (RTX 3060, RTX 4090, etc.) o en el navegador.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: librería Kjarni (soporte previsto en Kjarni 0.9.2), transformers (compatible con el formato original), y en general cualquier runtime que cargue safetensors de ByT5. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | PER | WER | Licencia |
|---|---|---|---|---|
| g2p_multilingual_byT5_tiny_8_layers_100 (este) | 7,28 M / 29 MB | 0,107 | 0,314 | MIT |
| g2p_multilingual_byT5_tiny_12_layers_100 | no disponible | 0,098 | 0,287 | MIT |
| g2p_multilingual_byT5_tiny_16_layers_100 | no disponible / 83 MB | 0,096 | 0,281 | MIT |
| g2p_multilingual_byT5_small_100 | no disponible / 1,2 GB | 0,089 | 0,261 | MIT |

Las cuatro variantes pertenecen a la misma familia CharsiuG2P y comparten licencia MIT. Las variantes más grandes mejoran ligeramente la precisión a cambio de un tamaño mucho mayor; este modelo es la opción más ligera de la familia.

## Limitaciones y advertencias

- Precisión limitada: aproximadamente un fonema de cada nueve es incorrecto y una de cada tres palabras contiene al menos un error (PER 0,107, WER 0,314).
- El rendimiento varía mucho según el idioma; los idiomas con escritura latina funcionan mejor y los idiomas asiáticos (chino, japonés, vietnamita) son más difíciles.
- Los idiomas no incluidos en el entrenamiento obtienen resultados pobres y los sistemas de escritura no vistos fallan.
- Los datos de uzbeko (`uzb`) son incorrectos según los autores, por lo que su salida no debe usarse.
- El modelo no es un generador de texto general: solo está diseñado para G2P y no debe emplearse en otras tareas.
- El soporte en Kjarni está previsto para la versión 0.9.2; en la información disponible no se documenta aún su uso en esa librería.
- No se dispone de información sobre sesgos ni sobre límites de longitud de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/g2p_multilingual_byT5_tiny_8_layers_100
- Modelo base: https://huggingface.co/charsiu/g2p_multilingual_byT5_tiny_8_layers_100
- Repositorio CharsiuG2P: https://github.com/lingjzhu/CharsiuG2P
- Artículo (arXiv:2204.03067): https://arxiv.org/abs/2204.03067
- Tokenizador de referencia: https://huggingface.co/google/byt5-small
- Modelo hermano (small): https://huggingface.co/kjarni-ai/g2p_multilingual_byT5_small_100
- Plataforma Kjarni: https://kjarni.ai
