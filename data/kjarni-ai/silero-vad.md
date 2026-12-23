# kjarni-ai/silero-vad

## Resumen

Silero VAD 6.3 es un detector de actividad de voz (VAD) desarrollado por el Silero Team y redistribuido por kjarni-ai en formato safetensors para su uso con la librería Kjarni. El modelo recibe audio a 16 kHz y devuelve una probabilidad de presencia de voz para cada ventana de 32 ms, lo que permite segmentar automáticamente las partes habladas de una grabación. Con 309.633 parámetros (aproximadamente 1,2 MB), está diseñado para ejecutarse en una sola hebra de CPU a cientos de veces el tiempo real, sin necesidad de PyTorch ni ONNX Runtime.

La relevancia de esta ficha radica en que el modelo se distribuye como un artefacto nativo multiplataforma (Rust, Python, C#, C++, Go) con enlaces de FFI, lo que facilita integrar VAD en pipelines de audio sin depender de frameworks de aprendizaje profundo pesados. Según la model card, las probabilidades de Kjarni coinciden con las del modelo oficial hasta 1e-5 y los segmentos de habla son idénticos muestra a muestra a los de `get_speech_timestamps` de la implementación original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal para deteccion de voz, pesos en safetensors) |
| Parametros totales | 309.633 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (ventana de 32 ms de audio a 16 kHz) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de ~1,2 MB) |
| Idiomas soportados | no disponible (deteccion de voz independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors (`silero_vad_16k.safetensors`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo; se limita a indicar que se trata de Silero VAD 6.3 del Silero Team, sin cambios, extraído del paquete `silero-vad` y empaquetado en safetensors. El modelo opera sobre audio a 16 kHz y produce una probabilidad de voz por cada ventana de 32 ms. No se proporcionan datos sobre el conjunto de entrenamiento, el número de tokens o muestras, ni si se emplearon técnicas de refinamiento como RLHF o DPO.

La innovación destacable de esta distribución es la integración nativa con Kjarni: el modelo se ejecuta desde una librería nativa sin PyTorch ni ONNX Runtime, con bindings en Python, Rust, C#, C++ y Go, y un modo streaming que entrega probabilidades de voz cada 32 ms conforme llega el audio. La model card afirma que las probabilidades coinciden con el modelo oficial hasta 1e-5 y que los segmentos de habla son idénticos a los de `get_speech_timestamps`.

## Capacidades

- Detección de actividad de voz (VAD) sobre audio a 16 kHz con resolución de 32 ms.
- Segmentación de audio en intervalos de habla y silencio, con salida en marcas de tiempo.
- Procesamiento en streaming: probabilidad de voz por ventana conforme llega el audio.
- Acepta muestras a cualquier frecuencia de muestreo (reasampleo gestionado por la librería).
- Ejecución offline en una sola hebra de CPU a cientos de veces el tiempo real.
- Integración mediante CLI (`kjarni vad`) y bindings en Python, Rust, C#, C++ y Go.
- No dispone de capacidades de generación de texto, razonamiento, código, visión ni tool calling.

## Casos de uso

- Segmentación previa a transcripción (ASR): el modelo identifica los tramos con voz para recortar silencios antes de pasar el audio a un sistema de reconocimiento de habla, reduciendo el coste computacional y las alucinaciones del ASR en silencios.
- Detección de turnos en sistemas de atención al cliente: con una probabilidad cada 32 ms, se puede implementar detección de fin de turno para agentes de voz que necesitan saber cuándo el usuario ha dejado de hablar.
- Filtrado de audio en pipelines de grabación: descartar automáticamente las partes sin voz de grabaciones largas (reuniones, podcasts) para almacenar solo los segmentos relevantes.
- Control de calidad en centros de llamadas: verificar que las grabaciones contienen la duración esperada de habla y detectar llamadas vacías o cortadas.
- Activación por voz en dispositivos embebidos: al ejecutarse en una sola hebra de CPU y ocupar ~1,2 MB, es adecuado para sistemas con recursos limitados que necesitan despertar un pipeline mayor solo cuando hay voz.
- Procesamiento batch en servidores sin GPU: al no requerir PyTorch ni ONNX Runtime, se puede desplegar en contenedores ligeros y entornos con CPU únicamente, procesando audio a cientos de veces el tiempo real.
- Enriquecimiento de datasets de audio: generar etiquetas de actividad de voz para entrenar o evaluar otros modelos de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que las probabilidades coinciden con el modelo oficial de Silero hasta 1e-5 y que los segmentos de habla son idénticos a los de `get_speech_timestamps`, sin cifras de precisión, recall ni latencia medidas.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo ocupa aproximadamente 1,2 MB y se ejecuta en CPU.
- GPU recomendadas: no aplica (ejecución en CPU).
- Cabe en cualquier CPU moderna: una sola hebra es suficiente según la model card.
- Opciones de despliegue: CLI de Kjarni (`kjarni vad`), librería nativa con bindings en Python (`pip install kjarni`), Rust (`cargo add kjarni`), C# (`dotnet add package Kjarni`), C++ (enlace con `libkjarni_ffi`) y Go (`go get github.com/kjarni-ai/kjarni-go`).
- Latencia y throughput estimados: cientos de veces el tiempo real en una sola hebra de CPU (dato de la model card); no se proporcionan cifras exactas de latencia por ventana.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| Silero VAD 6.3 (kjarni-ai) | 309.633 | 32 ms a 16 kHz | MIT | Hugging Face (safetensors) y paquete `silero-vad` |
| Silero VAD (snakers4, original) | no disponible en la informacion | 32 ms a 16 kHz | MIT | Repositorio GitHub `snakers4/silero-vad` |
| Otros VAD (p. ej. WebRTC VAD, no referenciados) | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada en la información disponible es con la implementación original de Silero VAD del repositorio `snakers4/silero-vad`, de la que este modelo es una redistribución sin cambios en los pesos. No se dispone de datos de otros detectores de voz en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni tasas de error (falsos positivos y falsos negativos) en condiciones de ruido, música o habla solapada.
- No se especifican los idiomas ni las condiciones acústicas cubiertas por el entrenamiento; la detección de voz es en principio independiente del idioma, pero no hay datos que lo confirmen.
- No hay información sobre el rendimiento con audio de baja calidad, ruido de fondo intenso o múltiples hablantes simultáneos.
- El modelo está pensado para audio a 16 kHz; aunque la librería acepta otras frecuencias y reasamplea, no se documenta el impacto en la precisión.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- El repositorio tiene 89 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.
- La librería Kjarni es el único mecanismo de ejecución documentado; no se detalla compatibilidad con otros runtimes (ONNX Runtime, PyTorch) desde este artefacto safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/silero-vad
- Repositorio original de Silero VAD: https://github.com/snakers4/silero-vad
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni (headers y librerías para C++): https://github.com/kjarni-ai/kjarni/releases/latest
- Instalación de Kjarni: https://kjarni.ai/install.sh
- Sitio de Kjarni: https://kjarni.ai
- Binding de Go: https://github.com/kjarni-ai/kjarni-go
- Audio de ejemplo (`two_speakers.flac`): https://github.com/kjarni-ai/kjarni/raw/main/crates/kjarni/tests/fixtures/two_speakers.flac
