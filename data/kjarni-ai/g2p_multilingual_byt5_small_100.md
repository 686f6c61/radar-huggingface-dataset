# kjarni-ai/g2p_multilingual_byT5_small_100

## Resumen

El modelo `kjarni-ai/g2p_multilingual_byT5_small_100` es una conversión a safetensors del modelo CharsiuG2P desarrollado por Jian Zhu, Cong Zhang y David Jurgens, empaquetado por kjarni-ai para su ejecución local con la herramienta Kjarni. Su función es la conversión grafema-fonema (G2P): recibe un código de idioma y una palabra y devuelve su pronunciación en alfabeto fonético internacional (IPA). Cubre aproximadamente 100 idiomas y está pensado para integrarse en pipelines de síntesis de voz, transcripción fonética y herramientas lingüísticas.

Arquitectura ByT5-small, un transformer encoder-decoder que opera directamente sobre bytes UTF-8 en lugar de tokens subword, lo que le permite manejar cualquier sistema de escritura sin vocabulario fijo. Cuenta con 299.637.760 parámetros y un peso de repositorio de 1,2 GB. La licencia es MIT, lo que facilita su uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que se trata de una conversión de pesos sin cambios respecto al original, con el tokenizador de `google/byt5-small`, verificada para producir la misma salida greedy que transformers en un conjunto de 16 palabras en 9 idiomas. Es una pieza útil para sistemas TTS que necesitan pronunciación de palabras fuera de diccionario, como el modelo Kokoro del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ByT5 (transformer encoder-decoder sobre bytes UTF-8) |
| Parametros totales | 299.637.760 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors sin cuantizar en el repo) |
| Idiomas soportados | aproximadamente 100 idiomas (codigos de CharsiuG2P, p. ej. `eng-us`, `eng-uk`, `ice`, `ger`, `fra`) |
| Licencia | MIT |
| Formato de pesos | safetensors (convertido desde `pytorch_model.bin` del modelo original) |

## Arquitectura y entrenamiento

ByT5 es una variante de T5 que tokeniza el texto a nivel de byte en lugar de usar SentencePiece. Esto elimina el vocabulario subword y permite procesar cualquier cadena UTF-8, lo que resulta especialmente adecuado para G2P multilingüe donde los sistemas de escritura varían ampliamente. El modelo es un encoder-decoder estándar de la familia T5 en tamaño "small", con 299,6 millones de parámetros.

El entrenamiento original se describe en el paper de Zhu, Zhang y Jurgens (arXiv:2204.03067), donde se entrena sobre datos de pronunciación de múltiples idiomas derivados de diccionarios de CharsiuG2P. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento ni de si se aplicó RLHF o DPO; el modelo es un modelo supervisado de traducción secuencia a secuencia. La conversión de kjarni-ai no modifica los pesos: solo cambia el formato a safetensors y añade los ficheros del tokenizador de `google/byt5-small`. La decodificación es greedy, igual que en el modelo original.

## Capacidades

- Conversión grafema-fonema a IPA para aproximadamente 100 idiomas, con entrada en formato `<codigo-idioma>: palabra`.
- Manejo de cualquier sistema de escritura gracias a la tokenización a nivel de byte (ByT5).
- Procesamiento por lotes de varias palabras en un mismo idioma (`pronounce_batch`).
- Integración con la herramienta Kjarni en CLI, Python, Rust, C#, C++ (C++23) y Go.
- Uso como componente auxiliar en pipelines TTS: el modelo Kokoro de kjarni-ai lo consulta para palabras inglesas que no están en sus diccionarios.
- No soporta tool calling, agentes, razonamiento multi-paso ni visión; es un modelo especializado de traducción texto a texto.

## Casos de uso

- Síntesis de voz (TTS): generar la pronunciación IPA de palabras fuera de diccionario antes de pasarlas al sintetizador, como hace Kokoro con palabras inglesas desconocidas.
- Diccionarios de pronunciación automatizados: construir o ampliar léxicos fonéticos para múltiples idiomas a partir de listas de palabras, usando `pronounce_batch` para procesar lotes.
- Herramientas de aprendizaje de idiomas: mostrar la transcripción IPA de palabras en inglés, islandés, alemán, francés y otros idiomas para estudiantes.
- Procesamiento de nombres propios y neologismos: obtener una aproximación fonética de palabras que no aparecen en diccionarios convencionales, gracias a la tokenización por bytes.
- Normalización fonética en pipelines de ASR: convertir transcripciones ortográficas a IPA para comparación o alineamiento con salidas fonéticas.
- Investigación lingüística y fonética computacional: generar datos de pronunciación para estudios comparativos entre lenguas de escritura latina y no latina.
- Integración en aplicaciones de accesibilidad: lectura en voz alta con pronunciación correcta de términos técnicos o extranjeros en sistemas de lectura de pantalla.

## Benchmarks y rendimiento

Resultados publicados por los autores de CharsiuG2P (PER y WER sobre palabras de test no vistas, 500 por idioma, para idiomas con más de 3000 entradas de diccionario):

| Modelo | PER | WER |
|---|---|---|
| g2p_multilingual_byT5_tiny_8_layers_100 | 0.107 | 0.314 |
| g2p_multilingual_byT5_tiny_12_layers_100 | 0.098 | 0.287 |
| g2p_multilingual_byT5_tiny_16_layers_100 | 0.096 | 0.281 |
| g2p_multilingual_byT5_small_100 (este modelo) | 0.089 | 0.261 |

Aproximadamente uno de cada once fonemas es incorrecto y una de cada cuatro palabras contiene al menos un error. La precisión varía mucho por idioma: los idiomas de escritura latina obtienen los mejores resultados, mientras que las variedades del chino, el japonés, el vietnamita y la mayoría de lenguas asiáticas son más difíciles. Los idiomas no vistos en entrenamiento y los sistemas de escritura no vistos fallan.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB solo para pesos, más overhead de activaciones; en la práctica cabe en GPUs consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, GTX 1660, etc.); para lotes grandes, RTX 4090 o A100/H100 si se procesan muchos idiomas en paralelo.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas con 4 GB o más.
- Opciones de despliegue: la vía documentada es Kjarni (CLI, Python, Rust, C#, C++, Go); al ser un modelo T5 estándar en safetensors, también puede cargarse con transformers, aunque la model card solo verifica la paridad de salida a través de Kjarni.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PER / WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| g2p_multilingual_byT5_small_100 (este) | 299,6 M | no disponible | 0.089 / 0.261 | MIT | Hugging Face (kjarni-ai y charsiu) |
| g2p_multilingual_byT5_tiny_16_layers_100 | no disponible | no disponible | 0.096 / 0.281 | MIT | Hugging Face (charsiu) |
| g2p_multilingual_byT5_tiny_12_layers_100 | no disponible | no disponible | 0.098 / 0.287 | MIT | Hugging Face (charsiu) |
| g2p_multilingual_byT5_tiny_8_layers_100 | no disponible | no disponible | 0.107 / 0.314 | MIT | Hugging Face (charsiu) |

Las alternativas comparables son las variantes "tiny" del mismo autor, con menor número de capas y peor precisión. No se dispone de datos de otros modelos G2P multilingües en la información proporcionada.

## Limitaciones y advertencias

- Precisión limitada: aproximadamente un 26 % de palabras contienen al menos un error fonético (WER 0.261).
- Rendimiento desigual por idioma: los idiomas de escritura latina funcionan mejor; chino, japonés, vietnamita y otras lenguas asiáticas son más propensos a errores.
- Idiomas no vistos en entrenamiento y sistemas de escritura desconocidos fallan.
- Los datos de uzbeko (`uzb`) son incorrectos según los autores; no debe confiarse en la salida en ese idioma.
- Riesgo de alucinación fonética en palabras raras, nombres propios o neologismos, aunque la tokenización por bytes reduce el problema de vocabulario fuera de dominio.
- La model card solo verifica la paridad con transformers en 16 palabras de 9 idiomas; no hay una validación exhaustiva publicada de la conversión.
- Requiere Kjarni 0.9.1 o superior para la vía de uso documentada.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero conviene conservar el aviso de copyright original de CharsiuG2P.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/g2p_multilingual_byT5_small_100
- Modelo base original: https://huggingface.co/charsiu/g2p_multilingual_byT5_small_100
- Tokenizador ByT5: https://huggingface.co/google/byt5-small
- Repositorio CharsiuG2P: https://github.com/lingjzhu/CharsiuG2P
- Paper: https://arxiv.org/abs/2204.03067
- Kjarni (herramienta de ejecución): https://kjarni.ai
- Repositorio Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Tests de paridad de Kjarni: https://github.com/kjarni-ai/kjarni/blob/main/crates/kjarni/src/pronouncer/tests.rs
- Modelo TTS Kokoro de kjarni-ai: https://huggingface.co/kjarni-ai/Kokoro-82M
