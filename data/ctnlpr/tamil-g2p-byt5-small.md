# ctnlpr/tamil-g2p-byt5-small

## Resumen

El modelo `ctnlpr/tamil-g2p-byt5-small` es un sistema de conversión grafema-fonema (G2P, grapheme-to-phoneme) especializado en tamil de Sri Lanka. Desarrollado por el usuario ctnlpr, transforma palabras escritas en escritura tamil a su representación fonética en el Alfabeto Fonético Internacional (IPA), separando cada teléfono con espacios. Por ejemplo, convierte பாம்பு en `p aː m b ɯ`.

Técnicamente se trata de un fine-tune del modelo multilingüe `charsiu/g2p_multilingual_byT5_small_100`, basado en la arquitectura ByT5-small (un encoder-decoder T5 que opera directamente sobre bytes en lugar de tokens subword). Cuenta con 299.637.760 parámetros y está diseñado para una tarea muy acotada: la transcripción fonética de palabras tamiles nativas.

Su relevancia es práctica para pipelines de síntesis de voz (TTS), reconocimiento de voz (ASR) y herramientas de lingüística computacional que necesiten un lexicón fonético del tamil. Conviene subrayar que se entrenó sobre datos sintéticos generados por un motor basado en reglas, no sobre transcripciones humanas, por lo que reproduce las decisiones y errores de ese motor. El modelo está pensado para un uso muy específico y su dominio queda restringido al tamil nativo sin letras grantha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ByT5-small (encoder-decoder T5 sobre bytes) |
| Parametros totales | 299.637.760 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 bytes de entrada (max_length de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente fp32) |
| Idiomas soportados | tamil (ta), variante de Sri Lanka |
| Licencia | other (ver limitaciones) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,2 GB |
| Modelo base | charsiu/g2p_multilingual_byT5_small_100 |
| Dataset de entrenamiento | ctnlpr/tamil-g2p-pairs |
| Prefijo de entrada | `<tam>: ` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ByT5, una variante de T5 que tokeniza la entrada a nivel de byte en lugar de usar un vocabulario subword. Esto resulta especialmente adecuado para el tamil, cuya escritura combina consonantes, vocales independientes y signos diacríticos, y para una tarea donde la correspondencia entre grafemas y fonemas exige preservar cada unidad de escritura. El modelo base es la versión small de 299 millones de parámetros del proyecto CharsiuG2P, un sistema multilingüe de G2P.

El entrenamiento se realizó sobre 59.067 palabras de entrenamiento y 6.567 de validación, extraídas de un corpus de libros y artículos en tamil de Sri Lanka. Los objetivos fonéticos no fueron transcritos por personas, sino generados por un motor basado en reglas (datos «silver»). Se eliminaron pares duplicados y se descartaron palabras de más de 64 bytes. La optimización usó AdamW con tasa de aprendizaje 0,0003, 500 pasos de warmup, decaimiento lineal, batch efectivo de 32 y precisión fp32, con early stopping a los 3 epochs de 5 posibles. El entrenamiento se ejecutó en una Tesla T4 en Kaggle y duró 3 horas, 25 minutos y 33 segundos.

## Capacidades

- Conversión grafema-fonema de palabras tamiles nativas a IPA, con teléfonos separados por espacios.
- Procesamiento por lotes de múltiples palabras mediante padding en la tokenización.
- Manejo de entrada a nivel de byte, lo que evita problemas de vocabulario fuera de dominio en la escritura tamil.
- Generación de transcripciones fonéticas reproducibles y deterministas (num_beams=1 en el ejemplo de uso).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al tamil; el prefijo `<tam>:` es obligatorio y no se documentan otras lenguas.

## Casos de uso

- Síntesis de voz (TTS) para tamil de Sri Lanka: el modelo genera la secuencia de fonemas IPA que alimenta un sintetizador neuronal o concatenativo, sustituyendo lexicones manuales incompletos por una transcripción automática palabra a palabra.
- Reconocimiento de voz (ASR) con lexicón fonético: se puede construir un diccionario de pronunciación para un decodificador o un sistema híbrido, usando el modelo para transcribir el vocabulario del dominio de forma masiva.
- Herramientas de aprendizaje de idiomas: generar la pronunciación IPA de vocabulario tamil para aplicaciones de enseñanza, con la advertencia de que la salida refleja reglas y no pronunciación humana verificada.
- Normalización lingüística en pipelines NLP: convertir texto tamil a una representación fonética intermedia para tareas de rimas, métrica poética o búsqueda fonética.
- Investigación en lingüística computacional: analizar la correspondencia grafema-fonema del tamil y comparar las salidas del modelo con las reglas del motor subyacente.
- Preprocesamiento para sistemas de diálogo o lectura en voz alta: transcribir nombres propios y palabras nativas antes de enviarlas a un motor TTS en tiempo de ejecución.
- Generación de datasets fonéticos aumentados: producir pares palabra-IPA a escala para entrenar otros modelos, siempre que se acepte la naturaleza sintética de las etiquetas.

## Benchmarks y rendimiento

Los únicos datos publicados proceden de la validación interna contra las referencias generadas por reglas, no contra habla real.

| Metrica | Todas las palabras de validación | Palabras no vistas en entrenamiento |
|---|---|---|
| PER (phone error rate) | 0,00 % | 0,00 % |
| WER (word error rate) | 0,00 % | 0,00 % |
| Numero de palabras | 6.567 | 67 |

| Epoch | PER validacion | WER validacion |
|---|---|---|
| 1 | 0,04 % | 0,27 % |
| 2 | 0,00 % | 0,02 % |
| 3 | 0,00 % | 0,00 % |
| 4 | 0,00 % | 0,00 % |
| 5 | 0,00 % | 0,02 % |

El mejor epoch fue el 3 de 5. El propio autor advierte que la mayoría de palabras de validación aparecen también en entrenamiento, por lo que estas cifras miden sobre todo la fidelidad al motor de reglas y no la precisión frente a pronunciación humana real. La columna de palabras no vistas se basa en una muestra muy pequeña (67 palabras).

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 1,2 GB solo para los pesos, más memoria para activaciones; en la práctica, entre 2 y 4 GB según el tamaño del lote.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una Tesla T4 (usada en el entrenamiento) es suficiente, igual que una RTX 3060 o superior.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y equivalentes.
- También puede ejecutarse en CPU para volúmenes moderados de palabras, dado el reducido tamaño del modelo.
- Opciones de despliegue: transformers (biblioteca nativa), text-generation-inference (el modelo declara endpoints_compatible), y conversión a GGUF para llama.cpp u Ollama si se desea, aunque no se documenta oficialmente.
- Latencia y throughput estimados: no disponibles en la información proporcionada; con lotes de 32 palabras y max_new_tokens=64 en una GPU moderna se espera un throughput alto, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ctnlpr/tamil-g2p-byt5-small | 299,6 M | 64 bytes | G2P tamil (IPA) | other | Hugging Face |
| charsiu/g2p_multilingual_byT5_small_100 | ~300 M | no disponible | G2P multilingue (100 idiomas) | no disponible | Hugging Face |
| Modelos G2P basados en reglas (p. ej. motores de eSpeak o similares) | no aplica | no aplica | G2P por reglas | variable | software local |

El modelo base multilingüe cubre muchas más lenguas pero no está especializado en tamil de Sri Lanka ni en la variante fonética concreta que produce este fine-tune. Frente a motores puramente basados en reglas, la ventaja es la generalización a palabras no vistas dentro del dominio, aunque el propio modelo fue entrenado para imitar esas reglas. No se dispone de comparaciones cuantitativas con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Los objetivos de entrenamiento son datos «silver» generados por un motor de reglas: el modelo hereda las decisiones y los errores de ese motor (por ejemplo, una nasal geminada se escribe como dos teléfonos: அம்மா → `a m m aː`).
- Las palabras con letras grantha (ஜ, ஷ, ஸ, ஹ, ஶ) y los préstamos lingüísticos quedan fuera de dominio, ya que no aparecieron en el entrenamiento.
- El corpus de origen es texto OCR, por lo que algunas palabras de entrenamiento contienen errores de reconocimiento.
- La evaluación se hizo contra referencias generadas por reglas, no contra habla real; las métricas de 0,00 % no deben interpretarse como precisión fonética real.
- La muestra de palabras no vistas en validación es muy pequeña (67 palabras), lo que limita la fiabilidad de esa columna.
- El prefijo `<tam>:` es obligatorio en la entrada; sin él el modelo puede producir salidas incorrectas.
- La licencia es «other» y la redistribución del corpus de origen no está confirmada; el autor recomienda mantener el repositorio privado hasta resolverlo. Antes de un uso comercial debe verificarse la licencia concreta.
- Riesgo de alucinación: al ser un modelo generativo, puede producir secuencias IPA plausibles pero incorrectas para entradas atípicas o fuera de distribución.
- No es un modelo de propósito general: no sirve para generación de texto libre, razonamiento, código ni conversación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ctnlpr/tamil-g2p-byt5-small
- Dataset de entrenamiento: https://huggingface.co/datasets/ctnlpr/tamil-g2p-pairs
- Modelo base: https://huggingface.co/charsiu/g2p_multilingual_byT5_small_100
