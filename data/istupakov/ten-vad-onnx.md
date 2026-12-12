# istupakov/ten-vad-onnx

## Resumen

TEN VAD ONNX es una exportación al formato ONNX del detector de actividad de voz (VAD) TEN VAD, desarrollado originalmente por el equipo del framework TEN. Esta versión, publicada por el usuario istupakov, está pensada específicamente para integrarse en la librería onnx-asr, lo que permite combinar detección de voz y reconocimiento automático del habla dentro de un mismo pipeline basado en ONNX Runtime.

El modelo procesa audio a 16 kHz en pasos de 16 ms y admite tanto procesamiento en streaming como por lotes. La exportación incorpora la normalización de características y la actualización de contexto de tres tramas, además de mantener un estado recurrente independiente por cada grabación y cada llamada, lo que facilita su uso en aplicaciones de larga duración. Una particularidad relevante es que el pitch se fija a cero antes de la normalización, siguiendo el criterio de sherpa-onnx, por lo que los resultados pueden diferir de la implementación original de TEN.

Su relevancia actual radica en que simplifica la segmentación de audio en pipelines de ASR: al detectar con precisión los intervalos de habla, permite transcribir grabaciones largas por segmentos y reducir coste computacional. El repositorio es muy ligero (0,0 GB según Hugging Face) y acumula 191 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente exportada a ONNX (VAD sobre TEN VAD) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa audio en tramas de 16 ms con estado recurrente |
| Tipos de cuantizacion | no disponible (el repo incluye variantes ONNX; no se detallan cuantizaciones) |
| Idiomas soportados | no disponible (depende del audio de entrada; el VAD es agnóstico al idioma) |
| Licencia | ten-vad-license (other) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Se trata de una exportación ONNX del modelo TEN VAD original, que emplea una arquitectura recurrente para clasificar tramas de audio como voz o no voz. La exportación conserva la normalización de características y la actualización de contexto de tres tramas, y mantiene el estado recurrente separado por grabación y por llamada, lo que habilita el procesamiento en streaming con continuidad entre fragmentos.

No se dispone de información sobre el número de parámetros, el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. La model card únicamente documenta detalles de la exportación: procesamiento a 16 kHz en pasos de 16 ms, soporte de streaming y batch, y la fijación del pitch a cero antes de la normalización para alinearse con sherpa-onnx.

## Capacidades

- Detección de actividad de voz sobre audio a 16 kHz con resolución temporal de 16 ms.
- Procesamiento en streaming, adecuado para micrófono en tiempo real.
- Procesamiento por lotes para ficheros de audio completos.
- Segmentación de audio en intervalos de habla con marcas de inicio y fin en segundos.
- Integración con modelos ASR mediante la API `with_vad` de onnx-asr para transcribir grabaciones largas por segmentos.
- Gestión de estado recurrente independiente por grabación y por llamada.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni multilingüismo más allá del propio audio de entrada.

## Casos de uso

- Segmentación previa a la transcripción: cargar el VAD con `onnx_asr.load_vad("ten-vad")` y obtener los intervalos de habla de un WAV para enviarlos después a un modelo ASR, reduciendo el audio procesado y evitando silencios.
- Transcripción de grabaciones largas: combinar el VAD con un modelo como nemo-parakeet-tdt-0.6b-v3 mediante `with_vad` para reconocer cada segmento con sus tiempos de inicio y fin, útil en reuniones, entrevistas o podcasts.
- Detección de voz en tiempo real: usar el modo streaming con tramas de 16 ms para activar la captura de micrófono solo cuando hay habla, por ejemplo en asistentes por voz o en sistemas de push-to-talk automático.
- Filtrado y limpieza de datasets de audio: procesar lotes de ficheros para descartar fragmentos sin voz antes de entrenar modelos ASR o de diarización.
- Telefonía y atención al cliente: aplicar el VAD sobre flujos de llamadas para delimitar turnos de habla y alimentar sistemas de transcripción o análisis de conversaciones.
- Subtitulado y edición de vídeo: detectar los tramos con voz para generar subtítulos sincronizados o para recortar silencios en la edición.
- Preprocesado en pipelines de CI/CD de audio: integrar la segmentación en procesos automatizados de evaluación de calidad de transcripciones sobre corpus de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser una exportación ONNX de un VAD, la huella es reducida y puede ejecutarse en CPU.
- GPU recomendadas: no disponible; el quick start de la model card usa CPU, y la aceleración por CUDA, TensorRT, WebGPU o MLX depende del modelo y de la variante de exportación.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido del repositorio, aunque no se publican cifras de memoria.
- Opciones de despliegue: onnx-asr (con extras `cpu` y `hub`), ONNX Runtime; la aceleración por CUDA, TensorRT, WebGPU o MLX está documentada en la guía de instalación de onnx-asr y su disponibilidad depende de la variante.
- Latencia y throughput: no disponible; únicamente se conoce el paso de procesamiento de 16 ms por trama.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Contexto / paso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TEN VAD ONNX (este) | VAD | ONNX | tramas de 16 ms, streaming y batch | ten-vad-license | Hugging Face |
| TEN VAD original | VAD | pesos originales de TEN | tramas de 16 ms | ten-vad-license | GitHub de TEN-framework |
| VAD de sherpa-onnx | VAD | ONNX | no disponible | no disponible | sherpa-onnx |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Los resultados pueden diferir de la implementación original de TEN VAD porque el pitch se fija a cero antes de la normalización, siguiendo el criterio de sherpa-onnx.
- La licencia es ten-vad-license (other); es necesario revisar el fichero LICENSE del repositorio antes de un uso comercial.
- No se documentan sesgos, tasas de error ni comportamiento en condiciones de ruido; no hay datos de evaluación publicados.
- El modelo está diseñado para audio a 16 kHz; otras frecuencias de muestreo requerirán remuestreo previo.
- La integración documentada está orientada a onnx-asr; fuera de esa librería habrá que gestionar manualmente el estado recurrente por grabación y llamada.
- No se especifican idiomas soportados; al ser un VAD, la detección no depende del idioma, pero tampoco se ofrecen garantías documentadas.
- El repositorio figura con tamaño de 0,0 GB y solo 191 descargas, por lo que conviene verificar la integridad de los ficheros antes de desplegarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/ten-vad-onnx
- Repositorio original TEN VAD: https://github.com/TEN-framework/ten-vad
- Modelo base: https://huggingface.co/TEN-framework/ten-vad
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Guía de uso de onnx-asr: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD en onnx-asr: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Aceleración por hardware en onnx-asr: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Licencia: LICENSE (incluido en el repositorio de Hugging Face)
