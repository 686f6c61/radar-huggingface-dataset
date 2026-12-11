# Kvitik/voxshift

## Resumen

VoxShift es una aplicación de escritorio gratuita para Windows 10 y 11 (64 bits) desarrollada por el autor independiente Kvitik, publicada en Hugging Face bajo el identificador `Kvitik/voxshift`. No es un modelo de lenguaje ni un modelo fundacional: es una herramienta de conversión de voz en tiempo real (pipeline `audio-to-audio`) que aplica efectos de transformación de voz o sustitución completa del timbre mediante modelos RVC (Retrieval-based Voice Conversion). El repositorio, de 0,3 GB, contiene el ejecutable `VoxShift.exe` (66 MB) y material auxiliar, no pesos de un modelo entrenado por el autor.

El problema que resuelve es práctico: permitir que un usuario hable con su voz modificada o sustituida en aplicaciones de videollamada (Telegram, Zoom, Google Meet, Discord, Telemost) sin que estas detecten el cambio. Para ello enruta el audio procesado a un dispositivo virtual (VB-CABLE) que las aplicaciones de llamada reconocen como micrófono físico. Todo el procesamiento ocurre localmente en el equipo del usuario.

La relevancia actual es limitada desde el punto de vista de investigación: no aporta arquitectura propia, ni pesos entrenados, ni benchmarks. Su interés radica en ser un envoltorio de inferencia RVC de baja latencia (~30 ms para efectos, ~200 ms para clonación en GPU) con interfaz en ruso e inglés, empaquetado como freeware sin instalación. La licencia es "other" con nombre `freeware`, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la aplicación integra modelos RVC v1/v2, arquitectura del modelo base no especificada) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (audio-to-audio en tiempo real) |
| Tipos de cuantizacion | No disponible (soporta modelos `.pth` y `.onnx`; ONNX puede implicar optimización, sin detalle) |
| Idiomas soportados | Ruso (ru) e inglés (en) para la interfaz; el procesado de voz es independiente del idioma |
| Licencia | Freeware (`license: other`, `license_name: freeware`) |
| Formato de pesos | No aplica al repo (contiene `.exe`); admite modelos RVC externos `.pth`, `.onnx` y archivos `.index` |

## Arquitectura y entrenamiento

VoxShift no publica arquitectura propia ni detalles de entrenamiento. La aplicación actúa como front-end de inferencia sobre modelos RVC (Retrieval-based Voice Conversion), una familia de modelos de conversión de voz many-to-one que combina un extractor de características de contenido (típicamente HuBERT o ContentVec) con un decoder y un índice de recuperación (`.index`) para preservar el timbre objetivo. El autor no especifica qué variante exacta de RVC integra ni si incluye pesos propios; los modelos de voz los aporta el usuario desde catálogos externos (voice-models.com, weights.gg, Hugging Face) o los entrena con Applio.

En el plano de ingeniería, la innovación destacable es el pipeline de audio de baja latencia: procesado en GPU con DirectX 12 (NVIDIA, AMD o Intel), enrutado a VB-CABLE y salida hacia la aplicación de llamada. Incluye supresión de ruido neuronal, nivelación automática de volumen y grabación a MP3. No hay información sobre datasets, número de tokens, RLHF/DPO ni proceso de entrenamiento, porque el autor no entrena un modelo fundacional en este repositorio.

## Capacidades

- Conversión de voz en tiempo real con sustitución completa de timbre mediante modelos RVC v1/v2 (`.pth` y `.onnx`).
- Nueve efectos de voz predefinidos (bajo grave, voz aguda, niño, demonio, robot, femenino, alienígena, abuela) con controles de tono, timbre, graves, agudos, reverb y eco.
- Supresión de ruido neuronal (teclado, ventilador, ruido de calle).
- Nivelación automática de volumen (compresión de picos y realce de voz baja).
- Grabación de la señal procesada a MP3.
- Integración con aplicaciones de videollamada mediante dispositivo virtual VB-CABLE.
- Atajos de teclado F9/F10, funcionamiento en bandeja del sistema y autoarranque.
- Interfaz en ruso e inglés con ayuda integrada.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni procesado de texto; no es un modelo de lenguaje.

## Casos de uso

- Llamadas y videoconferencias con voz modificada: el usuario habla con normalidad y la aplicación inyecta el audio procesado en VB-CABLE, que Telegram, Zoom, Meet, Discord o Telemost leen como micrófono. Adecuado por la latencia de ~30 ms en efectos y ~200 ms en clonación.
- Streaming y juego en voz: cambio a voz de personaje, robot o demonio en el chat de voz del juego o en la emisión, con controles en tiempo real de tono y timbre.
- Privacidad frente a desconocidos: sustitución del timbre real por uno sintético en llamadas con terceros no verificados, manteniendo el contenido de la conversación.
- Creación de contenido y locución: grabación directa a MP3 de réplicas con una voz RVC concreta para vídeos cortos o mensajes de voz.
- Bromas y entretenimiento entre conocidos: llamadas con voz distinta a la propia, con la advertencia del autor de no suplantar a personas reales sin consentimiento.
- Confort personal: usuarios que prefieren comunicarse con un timbre distinto al propio pueden fijar una voz RVC estable en sus llamadas habituales.
- Prototipado de pipelines de conversión de voz: sirve como banco de pruebas local para evaluar modelos RVC `.pth`/`.onnx` con `.index` antes de integrarlos en un producto mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo declara métricas de latencia: aproximadamente 30 ms para efectos y aproximadamente 200 ms para clonación de voz en GPU. No hay datos de calidad (MOS, similitud de hablante, WER) ni comparaciones objetivas.

## Requisitos de hardware

- Efectos de voz: funcionan en cualquier PC con Windows 10/11 de 64 bits; no requieren GPU dedicada.
- Clonación RVC: se recomienda GPU compatible con DirectX 12 (NVIDIA, AMD o Intel). Sin GPU, la clonación funciona en CPU con mayor latencia (el autor no cuantifica).
- VRAM estimada: no disponible. El tamaño del ejecutable (66 MB) y del repo (0,3 GB) sugiere que los pesos RVC se cargan desde archivos externos del usuario, por lo que el consumo depende del modelo `.pth`/`.onnx` elegido.
- Cabe en GPU de consumo: sí, siempre que soporte DirectX 12; el autor no especifica modelos concretos (RTX 4090, A100, etc. no se mencionan).
- Despliegue: aplicación de escritorio Windows con ejecutable portable (sin instalación). No soporta vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Requiere el driver gratuito VB-CABLE de VB-Audio para el enrutado de audio.
- Latencia declarada: ~30 ms (efectos), ~200 ms (clonación en GPU). Throughput no disponible.

## Comparativa con modelos similares

| Herramienta | Tipo | Modelos de voz | Latencia declarada | Plataforma | Licencia |
|---|---|---|---|---|---|
| VoxShift | App de escritorio con RVC | `.pth`, `.onnx`, `.index` | ~30 ms / ~200 ms | Windows 10/11 | Freeware |
| RVC WebUI (open source) | Framework de conversión de voz | `.pth`, `.index` | No disponible | Windows/Linux | MIT (según proyecto upstream) |
| Applio | Framework de entrenamiento e inferencia RVC | `.pth`, `.index` | No disponible | Windows/Linux | No disponible en la información |
| Voicemod | App comercial de cambio de voz | Efectos y voces propietarias | No disponible | Windows/macOS | Comercial |

No se dispone de datos de rendimiento comparativo entre estas herramientas en la información proporcionada. La comparativa se limita a características funcionales y de licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier expectativa en ese sentido es un error de categoría.
- El repositorio no contiene pesos de un modelo entrenado por el autor; la calidad final depende de los modelos RVC de terceros que el usuario cargue.
- Sin benchmarks publicados: no hay evidencia objetiva de calidad de conversión, similitud de hablante ni robustez ante ruido.
- El ejecutable no está firmado digitalmente: Windows SmartScreen muestra advertencia y requiere confirmación manual ("Más información → Ejecutar de todas formas"), lo que supone un riesgo de seguridad para usuarios no técnicos.
- Licencia freeware con condiciones no detalladas: no se especifica si se permite uso comercial, redistribución o modificación. Ante la ambigüedad, no debe asumirse permiso para producción comercial.
- Riesgo de uso indebido: la propia model card advierte contra la suplantación de personas reales sin consentimiento y el fraude; es una herramienta con potencial de abuso directo.
- Idiomas de interfaz limitados a ruso e inglés; no hay localización al español.
- Dependencia de VB-CABLE (driver de terceros) para el enrutado de audio.
- Comprobación diaria de actualizaciones vía red (desactivable), único tráfico de red declarado.
- Sin información sobre sesgos, alucinación (no aplica) ni limitaciones de contexto (no aplica).

## Enlaces

- Hugging Face: https://huggingface.co/Kvitik/voxshift
- Descarga del ejecutable: https://huggingface.co/Kvitik/voxshift/resolve/main/VoxShift.exe?download=true
- VB-CABLE (driver de audio virtual): https://vb-audio.com/Cable/
- Catálogo de modelos RVC mencionado: https://voice-models.com
- Catálogo de modelos RVC mencionado: https://weights.gg
- Applio (entrenamiento de voces RVC): no disponible en la información (el autor lo menciona sin enlace)
