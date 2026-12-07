# kevinhermawan/whisper-medium-fp16-CoreAI

## Resumen

Whisper medium fp16 Core AI es una conversión del modelo de reconocimiento automático del habla (ASR) Whisper medium de OpenAI al formato Core AI de Apple, orientado a inferencia en dispositivo (on-device). El trabajo de conversión lo firma Kevin Hermawan, que no mantiene afiliación con Apple ni con OpenAI. El modelo resuelve la transcripción de audio multilingüe con un transformer encoder-decoder de 769 millones de parámetros, y su interés actual reside en que permite ejecutar un ASR de calidad media dentro del ecosistema Apple sin depender de servicios en la nube.

La conversión divide el modelo original en tres artefactos: un extractor de características log-mel, un encoder y un decoder, todos en formato `.aimodel`. El encoder y el decoder se almacenan en float16, mientras que el cálculo de características se hace en float32. Según la model card, los tokens greedy obtenidos con la grabación de prueba `jfk.flac` coinciden con los que produce `generate` de Transformers, lo que da una referencia de equivalencia funcional frente al modelo original.

El modelo conserva la licencia MIT de OpenAI, el pipeline `automatic-speech-recognition` y la cobertura de alrededor de 99 idiomas del Whisper medium original. El repositorio ocupa 1,5 GB y no registra descargas ni interacciones en el momento de la consulta, lo que lo sitúa como una conversión reciente y de nicho dentro del ecosistema Core AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium) |
| Parametros totales | 769 millones (modelo base openai/whisper-medium) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por segmento (16 kHz mono) |
| Tipos de cuantizacion | float16 (encoder y decoder); float32 en el cálculo de features |
| Idiomas soportados | 99 idiomas, entre ellos es, en, fr, de, it, pt, zh, ja, ko, ar, hi, ru y la mayoría de lenguas europeas y asiáticas |
| Licencia | MIT (Copyright 2022 OpenAI) |
| Formato de pesos | `.aimodel` (Core AI), más `tokens.json` y `manifest.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper medium de OpenAI, un transformer encoder-decoder entrenado con supervisión débil a gran escala sobre pares audio-transcripción multilingües y multitarea. El encoder procesa ventanas de 30 segundos de audio a 16 kHz convertidas en características log-mel, y el decoder genera tokens autorregresivamente con atención cruzada sobre la salida del encoder. La conversión a Core AI separa el pipeline en tres módulos: `features.aimodel` calcula las características log-mel en float32, `encoder.aimodel` produce las claves y valores de atención cruzada de cada capa del decoder, y `decoder.aimodel` devuelve logits y las puntuaciones de atención de las cabezas de alineación.

No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre la composición detallada del dataset en la información proporcionada. Whisper se entrenó sin RLHF ni DPO, con un objetivo de predicción de tokens supervisado. La innovación técnica de esta conversión es el empaquetado en formato Core AI con pesos float16 y la preservación de la equivalencia de tokens greedy frente a Transformers, lo que facilita el despliegue en dispositivos Apple.

## Capacidades

- Reconocimiento automático del habla multilingüe con detección de idioma y transcripción.
- Traducción de audio a inglés (capacidad multitarea heredada de Whisper).
- Segmentación temporal mediante las cabezas de alineación incluidas en el decoder.
- Procesamiento de ventanas de 30 segundos de audio mono a 16 kHz.
- Ejecución on-device en el ecosistema Core AI de Apple, sin llamadas a servicios externos.
- Salida de logits y puntuaciones de atención cruzada para tareas de alineación y marcas de tiempo.
- No dispone de tool calling, function calling, capacidades de agente ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y notas de voz en aplicaciones iOS y macOS: el modelo procesa segmentos de 30 segundos y permite transcribir audio localmente sin enviar datos a la nube, lo que encaja con requisitos de privacidad.
- Subtitulado automático de vídeo: las cabezas de alineación del decoder permiten generar marcas de tiempo por segmento, útiles para producir subtítulos sincronizados en editores de vídeo.
- Dictado por voz en aplicaciones de productividad: la inferencia on-device con ventanas de 30 s y latencia baja respecto a servicios remotos facilita la entrada de texto por voz en movilidad.
- Traducción de audio a inglés en herramientas de accesibilidad: la capacidad multitarea de Whisper permite transcribir y traducir contenido hablado en idiomas distintos del inglés.
- Análisis de llamadas de atención al cliente: la transcripción local de grabaciones permite extraer texto para análisis posterior sin exponer conversaciones a terceros.
- Archivado y búsqueda de contenido audiovisual: la transcripción multilingüe permite indexar bibliotecas de audio y vídeo para búsqueda por texto.
- Aplicaciones de investigación en lingüística: la cobertura de 99 idiomas y la salida de puntuaciones de atención facilitan estudios de alineación y reconocimiento en lenguas minoritarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que los tokens greedy de la conversión coinciden con los de `generate` de Transformers sobre `jfk.flac`, sin cifras de WER ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,5 GB, coherente con pesos float16 de un modelo de 769 millones de parámetros; el consumo en memoria unificada de dispositivos Apple será del orden de esa cifra más el estado de activaciones.
- GPU recomendadas: hardware Apple compatible con Core AI (chips de la familia M y A recientes); no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: el tamaño de 1,5 GB permite su ejecución en GPUs de consumo con al menos 4 GB de memoria, aunque el formato `.aimodel` está orientado a Core AI y no a CUDA.
- Opciones de despliegue: Core AI de Apple; para el modelo original, Transformers, faster-whisper, llama.cpp (con conversiones GGUF) o Whisper.cpp, si bien estas alternativas no usan los artefactos `.aimodel`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Whisper medium fp16 Core AI (este) | 769 M | 30 s | 99 | MIT | `.aimodel` |
| openai/whisper-medium | 769 M | 30 s | 99 | MIT | safetensors |
| openai/whisper-small | 244 M | 30 s | 99 | MIT | safetensors |
| openai/whisper-large-v3 | 1550 M | 30 s | 99 | MIT | safetensors |

La comparativa se limita a variantes de la misma familia porque no se dispone de datos de benchmarks que permitan contrastar rendimiento con otros sistemas ASR.

## Limitaciones y advertencias

- Riesgo de alucinación en audio con ruido, silencios largos o habla solapada, comportamiento documentado en la familia Whisper.
- Sesgos heredados del entrenamiento con supervisión débil: posible peor rendimiento en variedades dialectales y en lenguas con pocos datos.
- Ventana fija de 30 segundos por segmento; audios más largos requieren segmentación externa y pueden perder contexto entre segmentos.
- El formato `.aimodel` está atado al ecosistema Core AI de Apple, lo que limita la portabilidad a otras plataformas.
- La licencia MIT permite uso comercial, pero el repositorio no está afiliado ni respaldado por Apple u OpenAI, y las marcas pertenecen a sus titulares.
- No se han publicado métricas de calidad (WER) para esta conversión concreta, por lo que conviene validar el rendimiento en el dominio de producción antes de desplegar.
- El repositorio no registra descargas ni validación comunitaria en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/kevinhermawan/whisper-medium-fp16-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-medium
- Paper de Whisper: https://arxiv.org/abs/2212.04356
