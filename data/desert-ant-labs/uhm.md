# desert-ant-labs/uhm

## Resumen

Uhm es un modelo de clasificación de audio especializado en la detección de muletillas y disfluencias del habla ("uh", "um", "hmm") con precisión de frame de hasta 20 ms. Lo desarrolla Desert Ant Labs y se distribuye como un conjunto de pesos compilados para inferencia en dispositivo (Core ML, Core AI, LiteRT/TFLite y ONNX), no como un modelo de lenguaje generativo. Su función es localizar en el tiempo los tramos de audio ocupados por muletillas, sin necesidad de transcripción, para permitir su eliminación automática en flujos de edición de audio y vídeo.

El modelo está entrenado en inglés y aplica transferencia acústica a español, francés, alemán y neerlandés. El repositorio ocupa 0,4 GB e incluye cinco variantes de pesos que van de 24 MB (LiteRT int8) a 98 MB (ONNX fp32), lo que lo hace apto para ejecución local en móvil, navegador y escritorio. La licencia es propietaria de tipo *source-available* (desert-ant-labs-source-available), lo que condiciona el uso comercial.

Su relevancia actual radica en que resuelve una tarea muy concreta (detección de disfluencias) con despliegue multiplataforma y sin dependencia de la nube, algo poco habitual en modelos de audio de este tamaño. La versión de pesos publicada es la v1.2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de clasificación de audio; se distribuye compilado para Core ML, Core AI, LiteRT y ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa audio a 16 kHz; ventana de análisis no especificada) |
| Tipos de cuantizacion | fp16 (Core ML, Core AI, ONNX web), int8 weight-only (LiteRT/TFLite), fp32 (ONNX de referencia) |
| Idiomas soportados | de, en, es, fr, nl (entrenado en inglés con transferencia acústica al resto) |
| Licencia | desert-ant-labs-source-available (propietaria, source-available) |
| Formato de pesos | Core ML compilado (`.mlmodelc`), Core AI (`.aimodel`), LiteRT (`.tflite`), ONNX (`.onnx` fp16 y fp32) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de red, capas, número de parámetros ni composición del dataset). La model card solo indica que se trata de un modelo de clasificación de audio que opera sobre señal PCM mono a 16 kHz y que produce tramos temporales con una confianza asociada. El entrenamiento se realizó en inglés, con transferencia acústica a español, francés, alemán y neerlandés; no se especifica el número de horas de audio ni si hubo etapas de ajuste fino supervisado o preferencias.

Un detalle técnico relevante es la equivalencia entre formatos: la variante LiteRT int8 weight-only (24 MB) coincide con el ONNX fp32 en el 99,7-100 % de los argmax por frame, según el autor. Además, el etiquetado del tipo de muletilla (uh, um, hmm, and, other) no lo realiza el modelo en sí, sino un clasificador auxiliar que corre sobre el framework SoundAnalysis de Apple, por lo que fuera de plataformas Apple el campo `type` queda a `null`.

## Capacidades

- Detección de muletillas y disfluencias con resolución temporal de hasta 20 ms, devolviendo inicio, fin y confianza (0-1) por cada tramo.
- Funcionamiento sin transcripción: analiza directamente la señal de audio.
- Ajuste del punto de operación mediante presets de sesgo: `.precision` (umbral 0,75), `.balanced` (0,65) y `.recall` (0,50).
- Filtro de duración mínima configurable (0,12 s por defecto, ajustable a 0,08 s).
- Etiquetado del tipo de muletilla (uh, um, hmm, and, other) en plataformas Apple vía SoundAnalysis.
- Reconciliación con transcripciones: recibe palabras con marcas de tiempo y devuelve los rangos ajustados para recortar muletillas sin cortar palabras reales (elimina palabras que el reconocedor asignó a la muletilla, recorta palabras que se solapan y divide palabras que la contienen).
- Soporte de audio en múltiples formatos de entrada en Apple (cualquiera legible por AVFoundation) y PCM crudo en el resto de plataformas.
- Seguimiento de progreso y cancelación de tareas en archivos largos.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente.

## Casos de uso

- Edición de pódcast y entrevistas: el modelo localiza cada "uh" y "um" con precisión de frame y, combinado con la reconciliación de transcripción, permite recortar automáticamente las muletillas sin cortar palabras adyacentes.
- Limpieza de audio para vídeo corporativo: integrado en un pipeline de postproducción, detecta disfluencias en bruto y genera una lista de cortes que el editor revisa antes de aplicar.
- Herramientas de accesibilidad y mejora del habla: en aplicaciones de comunicación asistida, marca los tramos de relleno para su atenuación o eliminación en tiempo casi real en el dispositivo.
- Preprocesado para transcripción y subtitulado: al eliminar muletillas antes de pasar el audio a un ASR, se reducen errores y se mejora la legibilidad de los subtítulos generados.
- Análisis de fluidez en formación y logopedia: cuantifica la frecuencia y duración de disfluencias por sesión para medir progreso, ejecutándose localmente y sin enviar audio a la nube.
- Aplicaciones móviles de grabación de voz: en iOS, macOS, Android o navegador, el SDK descarga los pesos una vez y los cachea, permitiendo detectar muletillas en el propio dispositivo con modelos de 24-51 MB.
- Filtrado en servidores y Node.js: la variante ONNX fp16 (51 MB) o LiteRT permite procesar lotes de audio en backend con `onnxruntime` o el core nativo, sin depender de GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento objetivo que aporta el autor es la equivalencia entre la variante LiteRT int8 weight-only y el ONNX fp32: coincidencia del 99,7-100 % en el argmax por frame.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño de los pesos (24-98 MB) es compatible con ejecución en CPU y en memoria unificada de móviles.
- GPU recomendadas: no se especifican; el despliegue está orientado a CPU/NPU en dispositivo (Core ML/Core AI en Apple, LiteRT en Android/Linux/Windows, WebAssembly en navegador).
- Cabe en cualquier GPU de consumo y en dispositivos móviles; no requiere GPU dedicada.
- Opciones de despliegue: SDK Swift (iOS, macOS, tvOS, visionOS), Kotlin (Android), JavaScript (navegador con LiteRT.js y WebAssembly; Node con core nativo), y ONNX Runtime en Python y servidor.
- Latencia y throughput: no disponibles; la model card solo expone `phaseTimings.inferenceSec` para medir el tiempo de inferencia por ejecución.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de detección de muletillas ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Entrenado en inglés con transferencia acústica a es, fr, de y nl; el rendimiento en esos idiomas puede ser inferior al del inglés y no se documenta con métricas.
- El etiquetado del tipo de muletilla solo funciona en plataformas Apple (SoundAnalysis); en Kotlin y JavaScript el campo `type` es `null`.
- Licencia propietaria source-available: es necesario revisar los términos en https://license.desertant.com/ antes de cualquier uso comercial o redistribución.
- Riesgo de falsos positivos y negativos: el autor expone presets de sesgo precisamente para equilibrar precisión y exhaustividad, lo que implica que ningún umbral es perfecto.
- La detección se limita a rellenos vocálicos y algunas variantes ("and", "other"); no cubre otras disfluencias como repeticiones o bloqueos.
- No es un modelo generativo: no transcribe, no resume y no razona sobre el contenido; solo localiza tramos de audio.
- No se documentan sesgos por acento, género, edad o calidad de grabación, ni el comportamiento con ruido de fondo.
- La arquitectura, el tamaño en parámetros y la composición del dataset no están publicados, lo que dificulta evaluar su robustez fuera de los casos de uso previstos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/uhm
- Pesos v1.2.0: https://huggingface.co/desert-ant-labs/uhm/tree/v1.2.0
- Demo: https://desertant.com/models/uhm/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Licencia: https://license.desertant.com/
