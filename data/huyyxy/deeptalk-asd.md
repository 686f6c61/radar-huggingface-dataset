# huyyxy/DeepTalk-ASD

## Resumen

DeepTalk-ASD es un sistema de detección de hablante activo (active speaker detection, ASD) multimodal que combina audio y vídeo para determinar qué persona de las presentes en una escena está hablando en cada instante. Lo desarrolla el usuario huyyxy y se distribuye como un conjunto de seis modelos ONNX orquestados por el SDK de Python `deeptalk-asd`, no como un único modelo monolítico. La tarea que resuelve es concreta: alinear la envolvente acústica del audio con los movimientos de boca de cada rostro rastreado y emitir una puntuación de habla por trayectoria facial.

El sistema se apoya en LR-ASD (Lightweight Recurrent Active Speaker Detection) para el núcleo audiovisual, e incorpora componentes auxiliares: InspireFace para detección y seguimiento facial, Silero VAD para detección de actividad de voz, un frontend de audio basado en MFCC, un frontend visual sobre recortes de boca en escala de grises de 112 × 112 píxeles, un backend audiovisual de fusión y un extractor de embeddings de voz WeSpeaker (ResNet34 entrenado sobre CN-Celeb) para verificación de hablante. El repositorio ocupa 0,2 GB y está pensado para despliegue en producción con ONNX Runtime, incluyendo un ejemplo que funciona en navegador.

Es relevante para quienes necesitan señalar quién habla en entrevistas, reuniones o retransmisiones multitudinarias sin depender de servicios en la nube, y para integrar esa señal en pipelines de vídeo existentes. No es un modelo generativo de lenguaje: es un componente de percepción audiovisual especializado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal audio-visual basado en LR-ASD; componentes ONNX independientes (detección facial InspireFace, VAD Silero, frontends de audio MFCC y visual, backend de fusión, extractor de voz WeSpeaker ResNet34) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de análisis de 360 ms en el ejemplo de navegador, con paso de 120 ms |
| Tipos de cuantización | no disponible (pesos distribuidos en formato ONNX) |
| Idiomas soportados | no disponible explícitamente; el extractor de voz WeSpeaker está entrenado sobre CN-Celeb (chino) |
| Licencia | Código del proyecto bajo MIT; los pesos preentrenados y recursos faciales siguen las condiciones de sus proyectos upstream (LR-ASD, InspireFace, Silero, WeSpeaker) |
| Formato de pesos | ONNX (ejecutable con ONNX Runtime) |

## Arquitectura y entrenamiento

El sistema es un pipeline modular más que un transformer único. La detección y el seguimiento facial los realiza InspireFace (recurso `Pikachu`). Sobre cada rostro rastreado se recortan secuencias de boca en escala de grises de 112 × 112 píxeles que alimentan `visual_frontend.onnx`. En paralelo, `silero_vad.onnx` detecta presencia de voz y `audio_frontend.onnx` extrae características temporales a partir de MFCC del audio. `av_backend.onnx` fusiona ambas representaciones y produce una puntuación de habla por trayectoria facial. El sexto componente, `wespeaker_zh_cnceleb_resnet34.onnx`, genera embeddings de voz para comparar candidatos contra un perfil de voz previamente registrado.

El núcleo audiovisual proviene de LR-ASD, un modelo recurrente ligero diseñado específicamente para ASD. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si hubo ajuste fino adicional por parte del autor. Tampoco se documenta el uso de RLHF ni de técnicas de decodificación especulativa, que no aplican a esta tarea. La innovación práctica del proyecto es el empaquetado reproducible: seis artefactos ONNX versionados (snapshot v0.3.0) con un SDK que fija la correspondencia entre versión de SDK y conjunto de pesos.

## Capacidades

- Detección de hablante activo en vídeo con múltiples rostros, emitiendo una puntuación por trayectoria facial.
- Seguimiento facial multi-persona con InspireFace, manteniendo identidad de trayectoria entre fotogramas.
- Detección de actividad de voz (VAD) para descartar segmentos sin habla.
- Verificación de hablante mediante embeddings de voz WeSpeaker contra un perfil registrado.
- Procesamiento en tiempo real en navegador (ejemplo web con ventana de 360 ms y paso de 120 ms).
- Integración como SDK de Python (`deeptalk-asd`) con descarga automática de modelos.
- Ejecución sobre ONNX Runtime, lo que permite despliegue en CPU y GPU sin dependencias de frameworks de deep learning completos.
- No incluye generación de texto, razonamiento, código, matemáticas, visión general ni tool calling: su alcance es exclusivamente la percepción audiovisual de habla.

## Casos de uso

- Entrevistas y debates en plató: el sistema puntúa a cada participante y permite que la realización cambie el encuadre o el resalte al hablante activo, como ilustra el ejemplo de alternancia entre presentador e invitado incluido en el repositorio.
- Reuniones y videoconferencias grabadas: generar metadatos de "quién habló cuándo" para transcripción diarizada, indexación de actas o resúmenes posteriores, usando el VAD para segmentar y el ASD para atribuir.
- Retransmisiones y eventos multitudinarios: resaltar automáticamente al portavoz en una mesa redonda o panel, reduciendo la carga del operador de cámara.
- Edición y postproducción de vídeo: localizar automáticamente los tramos en los que habla cada persona para acelerar el corte y la selección de tomas.
- Sistemas de accesibilidad: señalizar visualmente al hablante activo en subtitulado en directo o en aplicaciones de lectura labial asistida.
- Analítica de contenido audiovisual: medir tiempos de habla por participante en programas, clases o sesiones formativas, con exportación de puntuaciones por trayectoria.
- Verificación de identidad de hablante en flujos controlados: usar el extractor WeSpeaker para comprobar que la persona que habla coincide con un perfil de voz registrado, siempre con consentimiento y control de acceso a los perfiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión, mAP ni comparaciones cuantitativas con otros sistemas ASD.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser un conjunto de modelos ONNX ligeros (repositorio total de 0,2 GB), la huella de memoria es reducida y probablemente inferior a 2 GB en FP32, aunque el dato exacto no está documentado.
- GPU recomendadas: no especificadas. Por el tamaño del pipeline, cualquier GPU consumer moderna (por ejemplo, RTX 3060 en adelante) debería ser suficiente; también es viable en CPU con ONNX Runtime.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de tarjetas actuales, dado el reducido tamaño del conjunto de pesos.
- Opciones de despliegue: ONNX Runtime (principal), SDK de Python `deeptalk-asd`, y ejecución en navegador mediante el ejemplo web del repositorio. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma numérica. El ejemplo de navegador analiza ventanas de 360 ms cada 120 ms, lo que sugiere procesamiento en tiempo real con latencia de unos pocos cientos de milisegundos.

## Comparativa con modelos similares

| Sistema | Enfoque | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepTalk-ASD | Pipeline ASD audio-visual (LR-ASD + InspireFace + Silero + WeSpeaker) | ONNX | Código MIT; pesos con condiciones upstream | Hugging Face y GitHub |
| LR-ASD (original) | Modelo ASD audiovisual de referencia | PyTorch | Según repositorio upstream | GitHub |
| TalkNet-ASD | ASD audiovisual con atención | PyTorch | Según repositorio upstream | GitHub |
| LoCoNet | ASD con modelado de contexto largo | PyTorch | Según repositorio upstream | GitHub |

No se dispone de datos de rendimiento comparativo en la información proporcionada, por lo que la comparación se limita a enfoque, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- La puntuación de habla no es una probabilidad calibrada: el ejemplo de Python usa el umbral mayor que cero como criterio de habla, y la model card advierte explícitamente de que no debe interpretarse como probabilidad.
- Voces en off, boca tapada, doblaje y desincronización audio-vídeo provocan falsos positivos y falsos negativos.
- En situaciones de solapamiento de habla, el ejemplo de navegador resalta solo a un hablante principal, de modo que la señal puede no reflejar a todos los que hablan.
- La puntuación de habla no acredita la identidad de la persona; para identificación hay que usar el extractor de voz y un perfil registrado.
- El procesamiento de rostros y huellas de voz implica datos biométricos: es obligatorio obtener consentimiento y limitar el almacenamiento y acceso a los perfiles de voz.
- La licencia del código es MIT, pero los pesos preentrenados y recursos faciales dependen de las condiciones de LR-ASD, InspireFace, Silero y WeSpeaker; antes de uso comercial o redistribución hay que revisar la nota de licencia del proyecto.
- No se documentan sesgos demográficos ni cobertura multilingüe del extractor de voz, entrenado sobre CN-Celeb (chino).
- El repositorio no registra descargas ni interacciones, por lo que no hay evidencia comunitaria de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huyyxy/DeepTalk-ASD
- Repositorio GitHub del proyecto: https://github.com/huyyxy/DeepTalk-ASD
- Documentación en chino: https://github.com/huyyxy/DeepTalk-ASD/blob/main/README_cn.md
- Ejemplo de alternancia de hablantes (vídeo): https://github.com/huyyxy/DeepTalk-ASD/blob/main/assets/cctv-speaker-handoff.mp4
- Ejemplo en navegador: https://github.com/huyyxy/DeepTalk-ASD/tree/main/web
- Nota de licencia del proyecto: https://github.com/huyyxy/DeepTalk-ASD#license
- LR-ASD (modelo base): https://github.com/Junhua-Liao/LR-ASD
- DeepTalk-Falcon (extracción de pista de audio por persona): https://huggingface.co/huyyxy/DeepTalk-Falcon
