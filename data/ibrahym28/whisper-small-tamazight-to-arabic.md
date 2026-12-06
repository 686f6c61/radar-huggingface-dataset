# ibrahym28/whisper-small-tamazight-to-arabic

## Resumen

Whisper-small-tamazight-to-arabic es un ajuste fino del modelo Whisper Small de OpenAI, publicado por el usuario ibrahym28 en Hugging Face. El modelo está orientado a la traducción automática de voz a texto desde tamazight (lenguas bereberes del norte de África) hacia árabe, una combinación lingüística con escasísima cobertura en los sistemas ASR comerciales. Con 241.734.912 parámetros, se sitúa en la gama media de la familia Whisper y hereda su arquitectura encoder-decoder transformer con atención completa.

La relevancia del modelo radica en su enfoque: las lenguas tamazight cuentan con recursos digitales muy limitados y apenas disponen de sistemas de reconocimiento o traducción de voz funcionales. Un ajuste fino de Whisper Small sobre este par de idiomas puede resultar útil para investigación lingüística, preservación del patrimonio oral y prototipos de accesibilidad en comunidades bereberohablantes.

No obstante, la información pública disponible es mínima: no se especifican la licencia, los idiomas soportados formalmente, el pipeline ni los datos de entrenamiento. El repositorio tiene 22 descargas y ningún "like", lo que sugiere un modelo experimental de baja difusión. Debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (Whisper Small usa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a tamazight y arabe por el nombre del modelo) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Whisper Small, un transformer encoder-decoder con atención completa, diseñado originalmente para transcripción y traducción de voz multilingüe. Whisper procesa audio en ventanas de 30 segundos convertidas a espectrogramas mel, y genera texto de forma autoregresiva con tokens de control de idioma y tarea. El ajuste fino parece orientado a la tarea de traducción de voz (speech translation), tomando audio en tamazight y produciendo texto en árabe.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de horas de audio utilizadas, la composición del corpus, ni si se aplicaron técnicas de aumentación o regularización. Tampoco hay datos sobre si se empleó alguna fase de alineación o ajuste con datos sintéticos. La información técnica sobre el proceso de entrenamiento es, por tanto, no disponible.

## Capacidades

- Traducción de voz a texto de tamazight a árabe (según el nombre y la orientación declarada del modelo).
- Reconocimiento automático del habla en el dominio de origen, heredado parcialmente de Whisper Small.
- Procesamiento de audio en ventanas de hasta 30 segundos por segmento, limitación propia de la arquitectura Whisper.
- Capacidades multilingües residuales de Whisper Small, aunque no documentadas en esta ficha.
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se ha documentado modo thinking, visión, audio de salida ni otras capacidades especiales.

## Casos de uso

- Preservación de patrimonio oral: transcripción y traducción de grabaciones de poesía, relatos y tradición oral en tamazight al árabe para su catalogación y archivo digital, aprovechando la ventana de 30 segundos por segmento.
- Investigación lingüística: generación de corpus paralelos tamazight-árabe a partir de entrevistas y grabaciones de campo, que pueden servir para estudios comparativos y para entrenar modelos posteriores.
- Accesibilidad en servicios públicos: prototipos de atención en oficinas y puntos de información donde un hablante de tamazight necesite comunicarse en árabe, con revisión humana obligatoria dada la falta de benchmarks.
- Subtitulado y documentales: traducción de material audiovisual etnográfico o educativo del tamazight al árabe para difusión en medios regionales.
- Educación y materiales didácticos: apoyo a la creación de transcripciones bilingües para escuelas en zonas bereberohablantes, siempre con validación por hablantes nativos.
- Investigación en ASR de bajos recursos: el modelo sirve como línea base para experimentos de ajuste fino y comparación en lenguas con pocos datos, dado su tamaño manejable de 241 millones de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (241,7 M de parámetros), más memoria para activaciones y buffers de audio.
- VRAM estimada en fp16: alrededor de 0,5 GB para pesos, con margen adicional para el procesamiento de espectrogramas.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.).
- GPU recomendadas para producción: T4, L4, A10G o RTX 4090 para mayor throughput; A100/H100 no son necesarias por el tamaño del modelo.
- Opciones de despliegue: transformers con pipeline de Whisper, vLLM (soporte limitado para encoder-decoder), Faster-Whisper para inferencia optimizada, o llama.cpp no aplica al ser un modelo de audio.
- Latencia y throughput estimados: no disponibles; dependerán de la longitud del audio y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-tamazight-to-arabic | 241,7 M | ventanas de 30 s | tamazight y arabe (no confirmado) | no disponible | Hugging Face |
| Whisper Small (OpenAI) | 244 M | ventanas de 30 s | multilingue (99 idiomas) | MIT | Hugging Face, OpenAI |
| Whisper Medium (OpenAI) | 769 M | ventanas de 30 s | multilingue (99 idiomas) | MIT | Hugging Face, OpenAI |
| MMS (Meta) | variable | no disponible | mas de 1000 idiomas | CC-BY-NC | Hugging Face |

La comparación con Whisper Small original es la más directa: mismo tamaño y arquitectura, pero el ajuste fino especializa el modelo en un par de idiomas concreto a costa de perder cobertura multilingüe general. Frente a Whisper Medium, este modelo es más ligero y desplegable en hardware modesto, aunque con menor capacidad bruta. MMS de Meta cubre muchas más lenguas de bajos recursos, pero su licencia no comercial limita el uso en producción.

## Limitaciones y advertencias

- No hay información sobre la licencia, lo que impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier despliegue productivo.
- No se han publicado métricas de calidad (WER, BLEU, chrF) ni benchmarks, por lo que el rendimiento real es desconocido.
- El modelo se basa en Whisper Small, que tiene una tasa de alucinación documentada en audio ruidoso, con música o en silencios largos.
- La cobertura de tamazight en Whisper original es prácticamente nula; el ajuste fino puede estar limitado a un dialecto o variedad concreta no especificada.
- La ventana de 30 segundos por segmento limita la transcripción de audio largo sin segmentación previa.
- No se documentan sesgos específicos, pero los modelos de voz entrenados con corpus pequeños suelen presentar sesgos de género, edad y dialecto.
- El repositorio tiene muy baja difusión (22 descargas, 0 likes) y fue creado recientemente; no hay evidencia de validación por la comunidad.
- No se especifican los idiomas soportados formalmente, por lo que el comportamiento fuera del par tamazight-árabe es impredecible.

## Enlaces

- Hugging Face: https://huggingface.co/ibrahym28/whisper-small-tamazight-to-arabic
- Whisper Small original (OpenAI): https://huggingface.co/openai/whisper-small
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Repositorio oficial de Whisper: https://github.com/openai/whisper
