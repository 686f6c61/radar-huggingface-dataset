# lionellee/WeSpeaker-ResNet34-LM-CoreML

## Resumen

WeSpeaker-ResNet34-LM-CoreML es una conversión al formato CoreML del modelo de embeddings de locutor WeSpeaker ResNet34-LM, originalmente publicado por pyannote en Hugging Face. El modelo toma audio a 16 kHz y produce un vector de 256 dimensiones normalizado en L2 que representa la identidad vocal del hablante, lo que permite tareas de verificación de locutor (comparar dos audios) y diarización (segmentar una conversación por hablantes). La conversión la firma el usuario lionellee y está pensada para ejecutarse en el Apple Neural Engine mediante la librería Swift soniqo/speech-swift.

El interés de esta variante es práctico: al estar compilada para CoreML, puede ejecutarse de forma local en dispositivos Apple (Mac con chip M-series, iPhone, iPad) sin depender de Python ni de GPU dedicadas, con la latencia y el consumo propios del Neural Engine. No es un modelo generativo ni un LLM: es un extractor de características de audio de unos 6,6 millones de parámetros, con arquitectura ResNet34 y pooling estadístico, licencia MIT y un tamaño de repositorio mínimo.

Conviene subrayar que esta ficha describe un modelo de clasificación de audio, no un modelo de lenguaje. Por tanto, no aplican parámetros como longitud de contexto, cuantización o tool calling en el sentido habitual; se indican como no disponibles o no aplicables cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet34 con pooling estadístico (statistics pooling) |
| Parametros totales | ~6,6 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; ventana de entrada no especificada) |
| Tipos de cuantizacion | no disponible (conversion CoreML; BatchNorm fusionada en Conv2d) |
| Idiomas soportados | no disponible (independiente del idioma de forma teorica, no declarado) |
| Licencia | MIT |
| Formato de pesos | CoreML (paquete .mlpackage/.mlmodel); existe variante MLX en el ecosistema |
| Entrada | espectrograma log-mel de 80 bins a 16 kHz |
| Salida | embedding de locutor de 256 dimensiones, normalizado en L2 |
| Pipeline | audio-classification |
| Modelo base | pyannote/wespeaker-voxceleb-resnet34-LM |

## Arquitectura y entrenamiento

La arquitectura es una CNN ResNet34 adaptada a audio, con una capa de pooling estadístico que agrega las activaciones temporales en un vector fijo de 256 dimensiones. Durante la conversión a CoreML, las capas BatchNorm se fusionaron dentro de las convoluciones (Conv2d), lo que elimina operaciones en inferencia y facilita la ejecución en el Neural Engine. La entrada es un espectrograma log-mel de 80 bins calculado sobre audio a 16 kHz.

No se detallan en la información disponible los datos de entrenamiento, el número de tokens o utterances, la composición del dataset ni si hubo ajuste fino con RLHF/DPO. El modelo base (pyannote/wespeaker-voxceleb-resnet34-LM) procede del ecosistema WeSpeaker y, por su nombre, está asociado a VoxCeleb, pero la model card de esta conversión no aporta cifras concretas de entrenamiento. Tampoco se documentan innovaciones adicionales más allá de la fusión de BatchNorm y la orientación a Neural Engine.

## Capacidades

- Extracción de embeddings de locutor: genera un vector de 256 dimensiones normalizado en L2 a partir de audio de 16 kHz.
- Verificación de locutor: permite comparar dos embeddings mediante similitud coseno para decidir si pertenecen a la misma persona.
- Diarización de hablantes: sirve como bloque de extracción de características dentro de pipelines de segmentación por hablante.
- Clasificación de audio orientada a identidad vocal (pipeline audio-classification).
- Ejecución en Apple Neural Engine vía CoreML, con API Swift (`WeSpeakerModel.fromPretrained(backend: .coreML)`).
- Cálculo de similitud integrado en la librería (`WeSpeakerModel.cosineSimilarity`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio generativo; su única salida es el embedding.

## Casos de uso

- Verificación biométrica de voz en apps iOS/macOS: el modelo se integra vía CoreML y permite comparar el embedding de una frase pronunciada con el enrolled del usuario para autenticación local, sin enviar audio a servidores.
- Diarización de reuniones en local: combinado con un segmentador de voz, se extraen embeddings por segmento y se agrupan por similitud coseno para etiquetar quién habla en cada tramo.
- Transcripción enriquecida con hablantes: en pipelines de ASR sobre dispositivos Apple, los embeddings permiten asignar cada fragmento transcrito a un hablante concreto antes de generar el acta.
- Indexación y búsqueda por voz en archivos multimedia: se calculan embeddings de cada intervención y se buscan fragmentos de un locutor concreto por similitud, útil en archivos de podcast o grabaciones periodísticas.
- Control de acceso y antifraude en call centers: verificación de que la persona que llama coincide con el cliente registrado, ejecutando la inferencia en el propio dispositivo o en servidores Mac con Neural Engine.
- Moderación y análisis de contenido: detección de múltiples locutores o de un locutor recurrente en grabaciones, como apoyo a la revisión manual.
- Prototipado rápido en Swift: gracias a la API de speech-swift, se puede montar un demo de verificación de locutor en pocas líneas y desplegarlo en iPhone o Mac sin dependencias de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas como EER, minDCF, accuracy en VoxCeleb ni comparativas numéricas con otros extractores de embeddings.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido de GPU dedicada; al ejecutarse en CoreML sobre Neural Engine, el consumo es de memoria unificada del SoC Apple.
- Huella del modelo: ~6,6 M de parámetros, por lo que el peso en disco y en memoria es muy reducido (del orden de decenas de MB, sin cifra exacta publicada).
- GPU/dispositivos recomendados: chips Apple M-series (M1 en adelante) y SoC A-series recientes con Neural Engine; también puede ejecutarse en CPU mediante CoreML.
- Cabe en hardware de consumo: sí, está diseñado específicamente para dispositivos Apple de consumo.
- Opciones de despliegue: CoreML a través de la librería Swift soniqo/speech-swift; variante MLX para GPU en el ecosistema (aufklarer/WeSpeaker-ResNet34-LM-MLX).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Salida | Formato/backend | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeSpeaker-ResNet34-LM-CoreML (este) | ~6,6 M | embedding 256-d | CoreML / Neural Engine | MIT | Hugging Face (lionellee) |
| WeSpeaker-ResNet34-LM-MLX | ~6,6 M (mismo base) | embedding 256-d | MLX / GPU Apple | no disponible en la informacion | Hugging Face (aufklarer) |
| pyannote/wespeaker-voxceleb-resnet34-LM | ~6,6 M | embedding 256-d | PyTorch | no disponible en la informacion | Hugging Face (pyannote) |

Las tres variantes comparten arquitectura y dimensionalidad de salida; la diferencia principal es el backend de ejecución (Neural Engine, GPU Apple vía MLX o PyTorch). No se dispone de datos de rendimiento comparativo entre ellas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta instrucciones; cualquier uso en ese sentido es inadecuado.
- Riesgo de sesgo: los embeddings de locutor pueden comportarse de forma desigual según edad, género, acento o calidad de grabación; no se documentan evaluaciones de equidad.
- Sensibilidad al audio: el rendimiento depende de la relación señal-ruido, la duración del segmento y la coherencia del canal; audios cortos o ruidosos degradan la calidad del embedding.
- Sin métricas publicadas: no hay EER ni minDCF en la model card, por lo que la calidad real debe validarse en el dominio de despliegue.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base pyannote y de los datos de entrenamiento originales.
- Dependencia del ecosistema Apple: la variante CoreML está atada a CoreML/Neural Engine; para otros entornos hay que recurrir a la versión MLX o al modelo base en PyTorch.
- Idiomas no declarados: aunque un extractor de locutor suele ser relativamente independiente del idioma, no se especifica cobertura ni evaluación multilingüe.
- Repositorio con muy poca tracción (20 descargas, 0 likes): menor probabilidad de mantenimiento y soporte comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lionellee/WeSpeaker-ResNet34-LM-CoreML
- Modelo base: https://huggingface.co/pyannote/wespeaker-voxceleb-resnet34-LM
- Variante MLX: https://huggingface.co/aufklarer/WeSpeaker-ResNet34-LM-MLX
- Librería Swift: https://github.com/soniqo/speech-swift
- Guía de embeddings de locutor: https://soniqo.audio/guides/embed-speaker
- Documentación: https://soniqo.audio
