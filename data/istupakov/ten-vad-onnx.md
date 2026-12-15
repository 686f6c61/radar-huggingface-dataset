# istupakov/ten-vad-onnx

## Resumen

TEN VAD ONNX es la exportación a formato ONNX del detector de actividad vocal (VAD) TEN VAD, desarrollado originalmente por el framework TEN (TEN-framework) y empaquetado por el autor istupakov para su uso con la librería `onnx-asr`. El modelo resuelve la tarea de segmentación de voz: identifica qué intervalos de una señal de audio contienen habla y cuáles son silencio o ruido, devolviendo marcas temporales de inicio y fin en segundos. Su relevancia práctica radica en que permite trocear grabaciones largas antes de pasarlas a un sistema ASR, evitando procesar silencios y reduciendo costes de cómputo.

Técnicamente es un modelo ligero de detección de voz que procesa audio a 16 kHz en pasos de 16 ms, con soporte tanto para streaming como para procesamiento por lotes. La exportación incluye normalización de características y actualizaciones de contexto de tres frames, manteniendo un estado recurrente independiente por grabación y por llamada. Está pensado para integrarse en pipelines de reconocimiento de voz, no para generar texto ni realizar tareas de razonamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente para detección de actividad vocal (VAD), exportada a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (procesa audio en pasos de 16 ms con contexto de tres frames) |
| Tipos de cuantización | el repositorio incluye una variante cuantizada del modelo base (base_model:quantized:TEN-framework/ten-vad); no se detallan los esquemas concretos |
| Idiomas soportados | no disponible (el VAD es independiente del idioma del habla) |
| Licencia | ten-vad-license (categoría "other", enlace a LICENSE en el repositorio) |
| Formato de pesos | ONNX |
| Frecuencia de muestreo | 16 kHz |
| Paso de procesamiento | 16 ms |
| Modos de inferencia | streaming y batch |
| Librería | onnx-asr |

## Arquitectura y entrenamiento

El modelo base es TEN VAD, un detector de actividad vocal con estado recurrente que se actualiza frame a frame. La exportación a ONNX añade normalización de características y actualizaciones de contexto de tres frames, de modo que cada predicción tiene en cuenta una ventana corta de frames adyacentes. El estado recurrente se mantiene separado para cada grabación y cada llamada, lo que permite procesar múltiples audios de forma independiente sin contaminación entre ellos.

Un detalle técnico relevante es que el pitch se fija a cero antes de la normalización, siguiendo el comportamiento de sherpa-onnx. Por ello, los resultados pueden diferir respecto a la implementación original de TEN. No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens o muestras utilizadas, ni sobre si se aplicó algún tipo de ajuste fino o RLHF; estos datos no están disponibles en la documentación proporcionada.

## Capacidades

- Detección de actividad vocal (VAD) sobre audio a 16 kHz.
- Segmentación de audio en intervalos de habla con marcas de inicio y fin en segundos.
- Procesamiento en streaming (frame a frame, pasos de 16 ms) y en modo batch.
- Integración con modelos ASR mediante la API `with_vad` de `onnx-asr` para transcribir grabaciones largas por segmentos.
- Gestión independiente del estado recurrente por grabación y por llamada.
- No dispone de capacidades de generación de texto, razonamiento, código, visión ni tool calling, al no ser un modelo de lenguaje.

## Casos de uso

- Segmentación previa a transcripción ASR: dividir una grabación larga en intervalos de habla antes de pasarla a un modelo como `nemo-parakeet-tdt-0.6b-v3`, evitando procesar silencios y reduciendo el tiempo total de transcripción.
- Pipelines de subtitulado automático: generar marcas temporales de inicio y fin de cada intervención para alinear los subtítulos con el audio original.
- Sistemas de atención al cliente con grabaciones de llamadas: detectar turnos de habla para separar intervenciones del agente y del cliente antes de analizarlas.
- Preprocesado en aplicaciones de voz en tiempo real: usar el modo streaming para detectar cuándo empieza y termina una intervención y activar el reconocedor solo en esos tramos.
- Filtrado de audio para datasets de entrenamiento: descartar automáticamente fragmentos sin habla de grandes colecciones de audio antes de etiquetarlas o transcribirlas.
- Integración en despliegues locales o embebidos: al ser un modelo ONNX ligero, puede ejecutarse en CPU y en entornos con recursos limitados donde no es viable cargar un modelo ASR completo de forma permanente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; al ser un modelo VAD ligero en ONNX, es previsible que requiera muy poca memoria, pero no se aportan cifras.
- GPU recomendadas: no disponible. La guía de inicio rápido utiliza CPU por defecto; la documentación de `onnx-asr` menciona aceleración por CUDA, TensorRT, WebGPU y MLX, aunque la disponibilidad depende del modelo y de la variante de exportación.
- Cabe en GPU de consumo: no se especifica, pero el tamaño del repositorio es de 0,0 GB y el modelo está pensado para ejecutarse en CPU.
- Opciones de despliegue: `onnx-asr` (con extra `cpu` o `hub`), y potencialmente sherpa-onnx, dado que la exportación sigue su comportamiento de normalización. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible; el paso de procesamiento es de 16 ms por frame.

## Comparativa con modelos similares

| Modelo | Tipo | Frecuencia / paso | Licencia | Disponibilidad |
|---|---|---|---|---|
| TEN VAD ONNX (este) | VAD en ONNX | 16 kHz / 16 ms | ten-vad-license | Hugging Face, vía onnx-asr |
| TEN VAD original | VAD | no disponible | ten-vad-license | Repositorio GitHub de TEN-framework |
| sherpa-onnx VAD | VAD en ONNX | no disponible | no disponible | Proyecto sherpa-onnx |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación se limita a tipo, formato y disponibilidad.

## Limitaciones y advertencias

- Los resultados pueden diferir de la implementación original de TEN VAD porque el pitch se fija a cero antes de la normalización, siguiendo el criterio de sherpa-onnx.
- La licencia es `ten-vad-license` (categoría "other"); es necesario revisar el archivo LICENSE del repositorio antes de usar el modelo en producción o con fines comerciales, ya que no se detallan sus términos en la información disponible.
- No se especifican los idiomas soportados ni el comportamiento del detector ante acentos, ruido de fondo o habla superpuesta.
- No hay información sobre sesgos, tasas de falsos positivos o negativos, ni sobre el conjunto de evaluación utilizado.
- Al ser un modelo de detección de voz, no genera texto ni realiza tareas de razonamiento; cualquier expectativa de uso como modelo de lenguaje es incorrecta.
- El estado recurrente debe gestionarse por grabación y por llamada; reutilizarlo entre audios distintos puede producir resultados incorrectos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/istupakov/ten-vad-onnx
- Repositorio TEN VAD: https://github.com/TEN-framework/ten-vad
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Guía de instalación y aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
