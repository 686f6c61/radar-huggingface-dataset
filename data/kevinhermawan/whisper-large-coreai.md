# kevinhermawan/whisper-large-CoreAI

## Resumen

Whisper large CoreAI es una conversión del modelo de reconocimiento automático del habla (ASR) Whisper large de OpenAI al formato CoreAI de Apple, orientada a la inferencia en dispositivo (on-device). El autor de la conversión es Kevin Hermawan, mientras que el modelo original fue desarrollado por OpenAI y publicado en 2022 junto con el artículo "Robust Speech Recognition via Large-Scale Weak Supervision" (arXiv:2212.04356). El modelo base es `openai/whisper-large`, un transformer encoder-decoder con aproximadamente 1550 millones de parámetros entrenado sobre 680 000 horas de audio débilmente supervisado.

El problema que resuelve esta conversión es la ejecución de un modelo ASR de gran tamaño en el ecosistema de Apple sin depender de infraestructura en la nube. Para ello, el repositorio descompone el modelo en tres artefactos independientes (features, encoder y decoder) en formato `.aimodel`, con pesos en float16 y cálculo de características en float32, lo que permite integrar el reconocimiento de voz en aplicaciones nativas con baja latencia y sin conexión.

La relevancia actual radica en la creciente demanda de transcripción local y privada en dispositivos Apple, donde el formato CoreAI es el mecanismo nativo de aceleración. El repositorio incluye además los metadatos necesarios para la decodificación (tokens, idiomas y cabezas de alineación) y mantiene la licencia MIT del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large), convertido a formato CoreAI (`.aimodel`) |
| Parametros totales | Aproximadamente 1550 millones (modelo base Whisper large; no se indica recuento exacto tras la conversión) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos a 16 kHz mono por inferencia |
| Tipos de cuantizacion | Pesos en float16 (encoder y decoder); características calculadas en float32 |
| Idiomas soportados | 99 idiomas, entre ellos es, en, fr, de, it, pt, zh, ja, ar, ru, hi y muchos otros |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | `.aimodel` (CoreAI), más `tokens.json`, `manifest.json` y `LICENSE`; tamano del repo 3.1 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large, un transformer encoder-decoder de tipo seq2seq diseñado para ASR multilingüe y traducción de voz. El encoder procesa espectrogramas log-mel de 30 segundos y el decoder genera tokens de texto de forma autorregresiva, con cabezas de atención cruzada que permiten la alineación temporal. Whisper large fue entrenado por OpenAI sobre 680 000 horas de audio débilmente supervisado, sin ajuste fino específico por tarea, lo que le confiere robustez frente a acentos, ruido y dominios diversos.

La conversión a CoreAI divide el modelo en tres componentes: `features.aimodel` (convierte 30 segundos de audio mono a 16 kHz en características log-mel en float16, calculando internamente en float32), `encoder.aimodel` (produce las claves y valores de atención cruzada de cada capa del decoder) y `decoder.aimodel` (genera logits y puntuaciones de atención de las cabezas de alineación). Según la model card, en la grabación de prueba `jfk.flac` de OpenAI los tokens greedy del modelo convertido coinciden con los de `generate` de Transformers. No se detalla en la información disponible si hubo RLHF, DPO ni ajuste adicional durante la conversión.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 99 idiomas, con detección de idioma integrada.
- Transcripción de audio de hasta 30 segundos por ventana, con marcas de tiempo mediante las cabezas de alineación.
- Traducción de voz a texto en inglés desde otros idiomas (capacidad heredada de Whisper).
- Ejecución en dispositivo (on-device) en el ecosistema Apple mediante el formato CoreAI, sin necesidad de conexión a red.
- Salida de logits y puntuaciones de atención cruzada, lo que permite implementar decodificación greedy y estrategias de alineación temporal.
- No se documenta soporte de tool calling, function calling, agentes ni multi-step reasoning, al tratarse de un modelo puramente ASR.
- No se documentan capacidades de visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción local de reuniones y notas de voz: el modelo procesa ventanas de 30 segundos en el dispositivo, lo que permite transcribir audio sin enviar datos a la nube y preservar la privacidad.
- Subtitulado automático de vídeo con marcas de tiempo: las cabezas de alineación del decoder permiten generar timestamps por segmento, útiles para herramientas de edición y accesibilidad.
- Asistentes de voz en aplicaciones iOS y macOS: la integración nativa con CoreAI reduce la latencia y evita dependencias de servidores externos.
- Dictado multilingüe en productividad: con 99 idiomas y detección automática, el modelo sirve para aplicaciones de escritura por voz en entornos corporativos internacionales.
- Análisis de llamadas de atención al cliente: la transcripción on-device permite extraer texto de conversaciones para su posterior procesamiento por modelos de lenguaje, cumpliendo requisitos de residencia de datos.
- Investigación en ASR y evaluación de pipelines: al conservar la equivalencia de tokens con Transformers en la prueba `jfk.flac`, sirve como referencia para validar implementaciones CoreAI frente a la versión original.
- Traducción de contenido audiovisual: la capacidad de traducción de voz a inglés de Whisper facilita la localización de material en otros idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que, en la grabación `jfk.flac`, los tokens greedy del modelo convertido coinciden con los de `generate` de Transformers, sin aportar métricas de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 3.1 GB y los pesos del encoder y decoder están en float16, por lo que se requiere memoria unificada o VRAM del orden de varios GB para cargar el modelo completo.
- GPU recomendadas: al tratarse de un formato CoreAI, el destino son chips Apple (serie M y A con Neural Engine); no se documentan requisitos para GPU NVIDIA o AMD.
- Compatibilidad con GPU de consumo: no se especifica; el formato `.aimodel` no es compatible con CUDA ni con llama.cpp.
- Opciones de despliegue: exclusivamente el runtime CoreAI de Apple; no se mencionan vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Whisper large CoreAI (este) | ~1550 M | 30 s por ventana | 99 | MIT | `.aimodel` (CoreAI, on-device Apple) |
| openai/whisper-large | ~1550 M | 30 s por ventana | 99 | MIT | PyTorch / safetensors (Transformers) |
| openai/whisper-large-v3 | ~1550 M | 30 s por ventana | 99 | MIT | PyTorch / safetensors, con mejoras de robustez y WER |
| faster-whisper (large) | ~1550 M | 30 s por ventana | 99 | MIT | CTranslate2 (CPU/GPU, cuantización int8) |

La diferencia principal frente a las alternativas es el formato de despliegue: este repositorio está optimizado para CoreAI en dispositivos Apple, mientras que las otras opciones se orientan a servidores o a GPU de propósito general.

## Limitaciones y advertencias

- Ventana de audio limitada a 30 segundos por inferencia; audios más largos requieren segmentación y gestión manual de solapamientos.
- Riesgo de alucinación en pasajes con silencio, ruido intenso o audio musical, comportamiento conocido de la familia Whisper.
- Sesgos heredados del entrenamiento débilmente supervisado de OpenAI, con posible menor precisión en variedades dialectales y acentos poco representados.
- El rendimiento en idiomas de bajos recursos puede ser notablemente inferior al de inglés, aunque el modelo los liste como soportados.
- La licencia MIT permite uso comercial, pero el autor aclara que el repositorio no está afiliado ni respaldado por Apple u OpenAI; los nombres de producto y marcas pertenecen a sus titulares.
- Dependencia exclusiva del runtime CoreAI y del ecosistema Apple: no es portable a otras plataformas sin reconversión.
- No se documentan métricas de calidad tras la conversión más allá de la prueba puntual con `jfk.flac`, por lo que conviene validar el WER en el dominio objetivo antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica escasa validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kevinhermawan/whisper-large-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-large
- Artículo de Whisper: https://arxiv.org/abs/2212.04356
- Repositorio oficial de OpenAI Whisper: https://github.com/openai/whisper (referencia general de la familia, no citado en la model card)
