# masahiroid/kotoba-whisper-v2.0-coreai

## Resumen

kotoba-whisper-v2.0-coreai es una conversión no oficial del modelo de reconocimiento automático del habla (ASR) kotoba-tech/kotoba-whisper-v2.0 al formato Core AI de Apple, el runtime de IA en dispositivo que sucede a Core ML en iOS y macOS 27 o superior. El modelo original, desarrollado por kotoba-tech, es un derivado de estilo distil-whisper especializado en japonés que mantiene el encoder de 32 capas de Whisper pero sustituye el decoder de 32 capas por uno destilado de solo 2 capas, lo que reduce los parámetros a 756 millones y acelera la inferencia aproximadamente 6,3 veces respecto a whisper-large-v3.

La conversión la firma el usuario masahiroid y reutiliza sin modificaciones la receta oficial de Whisper publicada por Apple en su repositorio coreai-models, escrita de forma genérica contra AutoModelForSpeechSeq2Seq. Al compartir la misma arquitectura de encoder que whisper-large-v3, el derivado distil-whisper se adaptó directamente, sin reescrituras específicas para el Neural Engine. El resultado son pesos en float16 que se ejecutan tanto en GPU como en Neural Engine, con una fidelidad numérica muy alta respecto a la referencia en PyTorch (similitud coseno de 0,9999860).

Es relevante porque permite ejecutar ASR en japonés e inglés de forma totalmente local en dispositivos Apple, sin depender de servicios en la nube, con un modelo de 1,5 GB de repositorio y licencia Apache 2.0. La conversión incluye además una auditoría de seguridad con model-audit-lite que documenta formato de pesos, código empaquetado y linaje del modelo (ML-BOM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper con decoder destilado (estilo distil-whisper); encoder de 32 capas + decoder de 2 capas |
| Parametros totales | 756 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de hasta 30 segundos (preprocesado estándar de Whisper); longitud de secuencia de decoder no especificada |
| Tipos de cuantizacion | float16 (única precisión distribuida) |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core AI `.aimodel` (float16); modelo base original en safetensors |
| Tamano del repositorio | 1,5 GB |
| Unidades de computo | GPU y Neural Engine (ambas validadas) |
| Framework | Core AI (receta oficial de Whisper de Apple, aplicada tal cual) |
| Modelo base | kotoba-tech/kotoba-whisper-v2.0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper: un encoder transformer de 32 capas que procesa espectrogramas Mel de audio de 16 kHz y un decoder autorregresivo. En kotoba-whisper-v2.0 el decoder se ha destilado de 32 a 2 capas, siguiendo el paradigma distil-whisper, lo que reduce drásticamente el coste computacional manteniendo el encoder completo. El resultado son 756 millones de parámetros en total. La conversión a Core AI conserva esta estructura sin reescritura arquitectónica: la receta de Apple, escrita contra AutoModelForSpeechSeq2Seq, se aplicó directamente porque el encoder coincide con el de whisper-large-v3.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens de audio, la composición de los datos ni si hubo fases de RLHF o DPO en la información proporcionada. La model card de la conversión tampoco detalla el proceso de destilación del modelo original. La innovación técnica destacable de esta conversión es la ejecución nativa en Core AI sobre GPU y Neural Engine sin necesidad de reescritura BC1S (a diferencia de otras conversiones del mismo autor para modelos de la familia BERT), y la validación numérica mediante teacher forcing con prefijo forzado frente a la referencia en PyTorch fp32.

Una limitación de diseño explícita es que la implementación no utiliza caché KV: recalcula la secuencia completa en cada paso de decodificación, el mismo enfoque que la conversión previa a Core ML del mismo autor. Esto simplifica el grafo pero penaliza la latencia en generaciones largas.

## Capacidades

- Reconocimiento automático del habla (transcripción) en japonés e inglés.
- Traducción de voz a texto dentro del par de idiomas soportado mediante los tokens de tarea de Whisper.
- Procesamiento de audio de hasta 30 segundos por ventana con el preprocesado estándar de Whisper (16 kHz mono).
- Ejecución totalmente en dispositivo en iOS y macOS 27 o superior, sin conexión a red.
- Inferencia en GPU y en Neural Engine, con selección de unidad de cómputo mediante SpecializationOptions.
- Integración en Python a través del runtime coreai.runtime con API asíncrona (AIModel, load_function).
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento extendido (thinking mode), visión ni audio más allá de la transcripción.
- No es un modelo de agentes ni de razonamiento multi-paso.

## Casos de uso

- Transcripción de notas de voz en aplicaciones iOS: integración del `.aimodel` en una app nativa para convertir grabaciones de hasta 30 segundos en texto japonés o inglés sin enviar audio a servidores, lo que preserva la privacidad y elimina costes de API.
- Subtitulado local de reuniones y entrevistas: procesado por ventanas de 30 segundos con el preprocesado estándar de Whisper para generar transcripciones en japonés en herramientas de escritorio para macOS.
- Dictado por voz en editores de texto: el modelo puede alimentar funciones de entrada por voz en macOS con latencia baja gracias al decoder de 2 capas y la ejecución en Neural Engine.
- Accesibilidad para personas con discapacidad auditiva: transcripción en tiempo casi real de conversaciones presenciales en dispositivos Apple, sin dependencia de conectividad.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de grabaciones cortas para construir índices de texto buscables en aplicaciones de gestión documental.
- Prototipado e investigación en ASR japonés: al ser una conversión fiel (similitud coseno de 0,9999860 frente a PyTorch fp32), sirve para comparar el comportamiento del modelo original en un runtime de producción en dispositivo sin reentrenar.
- Aplicaciones de aprendizaje de idiomas: transcripción de pronunciación del usuario en japonés o inglés para comparar con texto de referencia en apps educativas.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estándar de ASR (como WER en Common Voice, JSUT o LibriSpeech). El único dato de rendimiento disponible es la validación numérica de la conversión frente a la referencia en PyTorch fp32:

| Objetivo | Similitud coseno (recortada) | Coincidencia del siguiente token | Solapamiento top-5 |
|---|---|---|---|
| Especialización GPU | 0,9999860 | Sí | 5/5 |
| Especialización Neural Engine | 0,9999860 | Sí | 5/5 |

La similitud coseno se calcula tras recortar los logits a ±1e4 porque Whisper produce valores extremos en los tokens suprimidos. No se han publicado resultados de benchmarks de precisión (WER) ni de latencia o throughput en la información disponible.

## Requisitos de hardware

- VRAM y memoria: los pesos en float16 ocupan aproximadamente 1,5 GB; el modelo está pensado para ejecutarse en memoria unificada de dispositivos Apple, no en GPU discretas.
- Hardware objetivo: dispositivos con iOS 27 o macOS 27 o superior, con GPU y Neural Engine compatibles con Core AI.
- GPU dedicadas: no aplica; el runtime Core AI está orientado a silicio Apple (M-series y A-series). No se documenta soporte para A100, H100 o RTX 4090.
- Cabe en hardware de consumo: sí, en cualquier Mac con chip Apple Silicon y en iPhone/iPad compatibles con Core AI, dado el tamaño de 756 M de parámetros en float16.
- Opciones de despliegue: runtime coreai.runtime (paquete coreai-core==1.0.0b3) desde Python, con AIModel.load sobre el archivo `.aimodel`; también existe una conversión previa a Core ML del mismo autor.
- Latencia y throughput: no disponibles en la información proporcionada. La ausencia de caché KV implica recálculo completo de la secuencia en cada token, lo que afecta a la latencia en transcripciones largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|---|
| kotoba-whisper-v2.0-coreai | 756 M (encoder 32 capas + decoder 2 capas) | 30 s por ventana | ja, en | Apache 2.0 | Core AI (.aimodel, fp16) | Conversión comunitaria; validada frente a PyTorch fp32 |
| kotoba-tech/kotoba-whisper-v2.0 | 756 M (misma arquitectura) | 30 s por ventana | ja, en | Apache 2.0 | safetensors (PyTorch) | Modelo original; 6,3x más rápido que whisper-large-v3 según su model card |
| openai/whisper-large-v3 | 1550 M | 30 s por ventana | Multilingüe (99 idiomas) | MIT | safetensors, múltiples runtimes | Referencia de calidad; mayor coste computacional |
| openai/whisper-large-v3-turbo | 809 M (decoder de 4 capas) | 30 s por ventana | Multilingüe | MIT | safetensors, múltiples runtimes | Alternativa optimizada de OpenAI |

La comparación se limita a los datos disponibles; no se dispone de cifras de WER comparativas entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión comunitaria no oficial; kotoba-tech no la respalda ni la mantiene.
- Solo soporta japonés e inglés; no cubre otros idiomas de Whisper.
- Ventana de audio limitada a 30 segundos por inferencia, con necesidad de segmentación para grabaciones largas.
- Ausencia de caché KV: la decodificación recalcula la secuencia completa en cada paso, lo que incrementa la latencia en transcripciones extensas.
- La precisión float16 puede introducir diferencias numéricas menores frente a fp32, aunque la validación reportada es muy alta.
- Riesgo de alucinación inherente a los modelos Whisper en segmentos de silencio, ruido o audio de baja calidad; no se documenta mitigación específica en esta conversión.
- Sesgos no documentados en la información disponible; al derivar de Whisper, puede heredar sesgos del corpus original.
- Dependencia de versiones concretas: Core AI requiere iOS/macOS 27 o superior y el paquete coreai-core==1.0.0b3, lo que limita la portabilidad a entornos no Apple.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribución al modelo base y verificarse las condiciones del modelo original.
- El repositorio tiene muy poca tracción (20 descargas, 0 likes) y fue creado en octubre de 2026, por lo que la validación por parte de la comunidad es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/kotoba-whisper-v2.0-coreai
- Modelo base original: https://huggingface.co/kotoba-tech/kotoba-whisper-v2.0
- Repositorio de recetas oficiales de Apple para Core AI: https://github.com/apple/coreai-models
- Documentación de Core AI de Apple: https://developer.apple.com/documentation/coreai
- Herramienta de auditoría de seguridad model-audit-lite: https://github.com/masahiroid/model-audit-lite
- Conversión previa a Core ML del mismo autor (referenciada en la model card): https://huggingface.co/masahiroid/kotoba-whisper-v2.0-coreml
- Conversión relacionada ruri-v3-130m-coreai: https://huggingface.co/masahiroid/ruri-v3-130m-coreai
- Conversión relacionada japanese-reranker-xsmall-v2-coreai: https://huggingface.co/masahiroid/japanese-reranker-xsmall-v2-coreai
