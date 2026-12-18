# huyyxy/DeepTalk-ASD

## Resumen

DeepTalk-ASD es un sistema de detección de hablante activo (Active Speaker Detection, ASD) audiovisual distribuido como conjunto de pesos ONNX y un SDK de Python (`deeptalk-asd`, versión 0.3.3) por el autor huyyxy. No es un modelo de lenguaje, sino un pipeline multimodal que alinea la señal de audio con los movimientos de boca de cada rostro detectado en vídeo para asignar una puntuación de habla a cada trayectoria facial. Resuelve el problema de identificar quién está hablando en escenas con múltiples personas, como entrevistas, reuniones o videollamadas.

El sistema se compone de seis artefactos: un detector y tracker facial (InspireFace con el paquete Pikachu), un detector de actividad de voz (Silero VAD), dos extractores de características (audio a partir de MFCC y visual a partir de imágenes de boca en escala de grises de 112 × 112 píxeles) y un backend audiovisual que fusiona ambas modalidades para emitir la puntuación final. Adicionalmente incluye un modelo de verificación de hablante (WeSpeaker ResNet34 entrenado sobre CN-Celeb en chino) que permite comparar candidatos contra perfiles de voz ya registrados.

La relevancia actual radica en su empaquetado ligero en ONNX (el repositorio ocupa 0,2 GB) y su integración con `onnxruntime`, lo que facilita el despliegue en CPU y en el navegador (el proyecto incluye un ejemplo web que analiza ventanas de 360 ms cada 120 ms). Está construido sobre LR-ASD, una red ligera y robusta para ASD publicada en el International Journal of Computer Vision en 2025.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline audiovisual LR-ASD: frontend de audio (MFCC), frontend visual (CNN sobre parches de boca 112 × 112), backend de fusión audiovisual; más InspireFace (detección y tracking facial), Silero VAD y WeSpeaker ResNet34 (verificación de hablante) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (ventana de análisis de 360 ms en el ejemplo web; no aplica contexto de texto) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en formato ONNX) |
| Idiomas soportados | no disponible (el modelo de verificación de hablante está entrenado sobre CN-Celeb en chino; el ASD audiovisual es independiente del idioma) |
| Licencia | Código del proyecto bajo MIT; los pesos preentrenados y recursos faciales siguen las condiciones de sus respectivos proyectos upstream (LR-ASD, InspireFace, Silero, WeSpeaker). La licencia específica de esta ficha en Hugging Face figura como "no disponible" |
| Formato de pesos | ONNX (`silero_vad.onnx`, `audio_frontend.onnx`, `visual_frontend.onnx`, `av_backend.onnx`, `wespeaker_zh_cnceleb_resnet34.onnx`) y paquete Pikachu de InspireFace |

## Arquitectura y entrenamiento

El núcleo del sistema es LR-ASD (Lightweight and Robust Network for Active Speaker Detection), una arquitectura de dos ramas que procesa simultáneamente audio y vídeo. La rama de audio extrae características temporales a partir de MFCC mediante `audio_frontend.onnx`; la rama visual procesa secuencias de imágenes de boca en escala de grises de 112 × 112 píxeles con `visual_frontend.onnx`. Ambas representaciones se fusionan en `av_backend.onnx`, que genera una puntuación de habla por cada trayectoria facial. La detección y el seguimiento de rostros se delegan en InspireFace (paquete Pikachu, versión 4.0), y la detección de actividad de voz en Silero VAD.

El proyecto añade un componente de verificación de hablante (`wespeaker_zh_cnceleb_resnet34.onnx`, WeSpeaker ResNet34 entrenado sobre CN-Celeb en chino) que permite comparar candidatos contra perfiles de voz previamente registrados. El autor no documenta en la model card el número de tokens, la composición del dataset de entrenamiento ni si hubo etapas de ajuste fino con RLHF o DPO; esos datos son responsabilidad del trabajo original de LR-ASD (Liao et al., IJCV 2025). No se describen innovaciones como decodificación especulativa o atención lineal, al no tratarse de un modelo generativo.

## Capacidades

- Detección de hablante activo audiovisual: asigna una puntuación de habla a cada trayectoria facial alineando audio y movimiento de boca.
- Detección y seguimiento de rostros en vídeo mediante InspireFace (paquete Pikachu).
- Detección de actividad de voz (VAD) con Silero VAD para filtrar segmentos sin habla.
- Verificación de hablante con WeSpeaker ResNet34 (entrenado sobre CN-Celeb en chino) para comparar candidatos contra perfiles de voz registrados.
- Procesamiento en tiempo real en el navegador: el ejemplo web analiza ventanas de 360 ms cada 120 ms y resalta al hablante principal.
- Ejecución multiplataforma vía `onnxruntime` (CPU y entornos con ONNX Runtime).
- SDK de Python (`deeptalk-asd`) con fábrica `ASDDetectorFactory` y descarga automática de pesos.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general ni tool calling.

## Casos de uso

- Entrevistas y debates en vídeo: el sistema calcula una puntuación por cada rostro detectado y permite cambiar el recuadro resaltado cuando el presentador cede la palabra al invitado, como muestra el ejemplo de alternancia de hablantes incluido en el repositorio.
- Reuniones y videollamadas grabadas: al combinar VAD con el backend audiovisual, se puede segmentar quién habla en cada momento para generar transcripciones con etiquetas de hablante o resúmenes por participante.
- Edición automática de contenido: en montajes de pódcast o directos con varias cámaras, la puntuación de habla sirve para decidir qué plano activar en cada instante sin revisión manual.
- Sistemas de vigilancia y análisis de escenas: el ejemplo `cctv-speaker-handoff.mp4` ilustra el uso en grabaciones de CCTV donde varias personas aparecen en cuadro y es necesario saber quién emite voz.
- Verificación de identidad de hablante en flujos con perfiles registrados: WeSpeaker ResNet34 permite comparar la voz del candidato detectado contra un perfil almacenado, útil en controles de acceso o validación de participantes.
- Aplicaciones web interactivas: el ejemplo en navegador procesa audio y vídeo en ventanas cortas (360 ms cada 120 ms), adecuado para demos o herramientas ligeras de análisis en cliente sin backend pesado.
- Extracción de pistas de audio por hablante: el autor remite a DeepTalk-Falcon para exportar la pista de audio independiente de una persona concreta una vez identificada por DeepTalk-ASD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio completo ocupa 0,2 GB, por lo que el conjunto de pesos ONNX es muy ligero y cabe holgadamente en memoria de cualquier GPU consumer o incluso en CPU.
- GPU recomendadas: no disponible. Al ejecutarse con `onnxruntime`, funciona en CPU y en GPU compatibles con ONNX Runtime (CUDA, DirectML, etc.), aunque el autor no publica una lista de GPU validadas.
- GPU consumer: por el tamaño del paquete (0,2 GB) y el uso de ONNX, es previsible que quepa en cualquier GPU consumer moderna e incluso en equipos sin GPU dedicada; no hay cifras oficiales de latencia.
- Opciones de despliegue: SDK de Python `deeptalk-asd` con `onnxruntime`, ejemplo web en navegador, y ejecución directa de los ficheros ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo no generativo).
- Latencia y throughput: no disponible. El ejemplo web procesa ventanas de 360 ms cada 120 ms, lo que sugiere un coste por ventana bajo, pero no se publican medidas de latencia ni FPS.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepTalk-ASD | Pipeline ASD audiovisual (LR-ASD + InspireFace + Silero VAD + WeSpeaker) | no disponible | no aplica (ventana de 360 ms en ejemplo web) | Código MIT; pesos sujetos a licencias upstream | Hugging Face (`huyyxy/DeepTalk-ASD`) y GitHub |
| LR-ASD (original) | Red ASD audiovisual ligera | no disponible | no aplica | Según repositorio de Junhua-Liao | GitHub (`Junhua-Liao/LR-ASD`) |
| TalkNet-ASD | Red ASD audiovisual | no disponible | no aplica | Según repositorio original | Repositorios públicos de investigación |
| LoCoNet | Red ASD audiovisual | no disponible | no aplica | Según repositorio original | Repositorios públicos de investigación |

No se dispone de datos de parámetros, benchmarks ni licencias detalladas de las alternativas en la información proporcionada; la comparativa se limita a categoría y disponibilidad.

## Limitaciones y advertencias

- La puntuación de habla no es una probabilidad: el SDK de Python considera hablante activo cuando la puntuación es mayor que cero, y el autor advierte explícitamente de que no debe interpretarse como probabilidad.
- En situaciones de solapamiento de voces, el recuadro resaltado puede reflejar solo a uno de los hablantes simultáneos.
- Causas conocidas de error: voz en off (fuera de cuadro), oclusión de la boca, doblaje y desfase audio-vídeo.
- La puntuación de habla no prueba la identidad de la persona; para identificación se requiere el componente de verificación de hablante y perfiles registrados.
- El modelo de verificación de hablante (WeSpeaker ResNet34) está entrenado sobre CN-Celeb en chino, por lo que su rendimiento en otros idiomas no está documentado.
- Licencias: el código del proyecto es MIT, pero los pesos preentrenados y recursos faciales siguen las condiciones de LR-ASD, InspireFace, Silero y WeSpeaker; es obligatorio revisar la nota de licencia del repositorio antes de uso comercial o redistribución.
- Privacidad: el tratamiento de rostros y huellas de voz exige autorización previa y restringir el almacenamiento y acceso a los perfiles de voz.
- No se documentan sesgos específicos, pero al ser un sistema de visión y audio hereda los sesgos de los datasets de entrenamiento de LR-ASD e InspireFace, no detallados en la model card.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier uso de ese tipo requeriría combinarlo con otro modelo.

## Enlaces

- Hugging Face: https://huggingface.co/huyyxy/DeepTalk-ASD
- Repositorio GitHub: https://github.com/huyyxy/DeepTalk-ASD
- Documentación en chino: https://github.com/huyyxy/DeepTalk-ASD/blob/main/README_cn.md
- Ejemplo de alternancia de hablantes (vídeo): https://github.com/huyyxy/DeepTalk-ASD/blob/main/assets/cctv-speaker-handoff.mp4
- Ejemplo web: https://github.com/huyyxy/DeepTalk-ASD/tree/main/web
- Nota de licencia del proyecto: https://github.com/huyyxy/DeepTalk-ASD#license
- Módulo de gestión de modelos: https://github.com/huyyxy/DeepTalk-ASD/blob/main/src/deeptalk_asd/model_manager.py
- Snapshot v0.3.0 de pesos: https://huggingface.co/huyyxy/DeepTalk-ASD/tree/d503621d075b63d9fa8cc5d4a3ba59ce51bd7905/v0.3.0
- LR-ASD (proyecto base): https://github.com/Junhua-Liao/LR-ASD
- Paper LR-ASD (IJCV 2025): https://doi.org/10.1007/s11263-025-02399-2
- InspireFace SDK: https://github.com/HyperInspire/InspireFace
- Paquete Pikachu para InspireFace: https://github.com/HyperInspire/InspireFace#preparation
- DeepTalk-Falcon (extracción de pista de audio por hablante): https://huggingface.co/huyyxy/DeepTalk-Falcon
