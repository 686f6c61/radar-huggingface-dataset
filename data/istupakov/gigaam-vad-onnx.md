# istupakov/gigaam-vad-onnx

## Resumen

GigaAM VAD ONNX es la exportación a formato ONNX del modelo de detección de actividad de voz (VAD, voice activity detection) GigaAM VAD, desarrollado originalmente por Salute Developers dentro de la familia GigaAM y empaquetado por el usuario istupakov para su uso con la librería onnx-asr. Su función concreta es localizar intervalos de habla en un fichero de audio sin transcribir el contenido, devolviendo marcas de inicio y fin en segundos.

El modelo resulta relevante porque permite segmentar grabaciones largas antes de pasarlas a un sistema ASR, reduciendo coste computacional y evitando que los motores de reconocimiento procesen silencios o ruido. Al estar exportado a ONNX, se puede ejecutar en CPU o con aceleración por CUDA, TensorRT, WebGPU o MLX según la variante de exportación disponible, lo que facilita su integración en pipelines locales y en producción.

La información pública disponible es escasa: no se detallan la arquitectura interna, el número de parámetros, la longitud de contexto ni los idiomas soportados. El repositorio ocupa 0.0 GB según los metadatos de Hugging Face y cuenta con 412 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (opera sobre ficheros de audio, no sobre tokens de texto) |
| Tipos de cuantizacion | no disponible (formato ONNX; variantes de precisión no detalladas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo en la documentación disponible. Se trata de un modelo de detección de actividad de voz, por lo que su salida son intervalos temporales (inicio y fin en segundos) y no secuencias de texto. El modelo original procede del proyecto GigaAM de Salute Developers, y esta versión es una exportación a ONNX realizada para la librería onnx-asr.

Tampoco se detallan los datos de entrenamiento, el número de horas de audio utilizadas, la composición del dataset ni si se aplicaron técnicas de ajuste fino o destilación. La model card únicamente indica que detecta intervalos de habla sin transcribirlos y que puede combinarse con un modelo ASR para transcribir grabaciones largas segmento a segmento.

## Capacidades

- Detección de actividad de voz: identifica intervalos de habla en ficheros de audio y devuelve marcas de inicio y fin en segundos.
- Segmentación de grabaciones largas: permite dividir audio extenso en fragmentos de habla para pasarlos después a un modelo ASR.
- Integración con onnx-asr: se carga mediante `onnx_asr.load_vad("gigaam-vad")` y se combina con modelos ASR como `gigaam-v4-e2e-ctc` mediante `model.with_vad(vad).recognize(...)`.
- Ejecución en CPU por defecto, con opciones de aceleración por CUDA, TensorRT, WebGPU y MLX según la variante de exportación disponible.
- No realiza transcripción, traducción, generación de texto ni tool calling: su alcance se limita a la detección de voz.

## Casos de uso

- Segmentación previa a transcripción de reuniones: el modelo localiza los turnos de habla en una grabación larga y permite enviar solo esos fragmentos al ASR, reduciendo el tiempo de proceso y evitando transcribir silencios.
- Procesado de podcasts y entrevistas: al dividir el audio en segmentos de voz, se facilita la generación de subtítulos con marcas temporales precisas por intervención.
- Filtrado de audio en pipelines de atención al cliente: permite descartar llamadas o tramos sin voz antes de aplicar modelos de reconocimiento o análisis de sentimiento, ahorrando cómputo.
- Detección de presencia de voz en sistemas de vigilancia o grabación continua: el VAD identifica cuándo hay habla para activar la grabación o el análisis solo en esos tramos.
- Preprocesado en aplicaciones de dictado y asistentes de voz: se usa para delimitar el inicio y el fin de cada emisión del usuario antes de pasar el audio al reconocedor.
- Integración en pipelines de ASR con onnx-asr: combinado con `gigaam-v4-e2e-ctc`, permite transcribir ficheros largos devolviendo inicio, fin y texto por segmento, tal como muestra la documentación de la librería.
- Ejecución en entornos sin GPU: al estar en formato ONNX y funcionar en CPU, es adecuado para despliegues en servidores modestos o dispositivos locales donde no hay aceleración hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecutarse en CPU por defecto.
- GPU recomendadas: no disponible; la documentación menciona aceleración por CUDA, TensorRT, WebGPU y MLX según la variante de exportación, sin especificar modelos de GPU concretos.
- Cabe en GPU consumer: no disponible como dato explícito; al ser un modelo VAD exportado a ONNX y ejecutable en CPU, es razonable esperar que quepa en GPUs consumer, pero no se confirma en la documentación.
- Opciones de despliegue: librería onnx-asr (con extra `[cpu,hub]` para CPU y descarga desde Hugging Face); aceleración opcional mediante CUDA, TensorRT, WebGPU o MLX según disponibilidad de la variante.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones internas de este modelo, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas como Silero VAD, WebRTC VAD o Pyannote VAD. La única diferencia verificable en la información disponible es la licencia MIT y el formato ONNX integrado en onnx-asr.

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| GigaAM VAD ONNX | no disponible | no disponible | MIT | ONNX | no disponible |
| Alternativas VAD (Silero, WebRTC, Pyannote) | no disponible en esta ficha | no disponible | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |

## Limitaciones y advertencias

- No se han publicado detalles sobre sesgos, idiomas soportados ni comportamiento en audio con ruido, música o habla solapada.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí existe riesgo de falsos positivos o falsos negativos en la detección de voz; no hay métricas publicadas que lo cuantifiquen.
- La documentación no especifica la duración máxima de audio procesable ni si el modelo requiere remuestreo a una frecuencia concreta.
- La licencia MIT permite uso comercial, pero se recomienda revisar la licencia del modelo original GigaAM en el repositorio de Salute Developers por si impone condiciones adicionales.
- El repositorio figura con tamaño 0.0 GB en los metadatos de Hugging Face, lo que sugiere que los pesos pueden descargarse de forma dinámica o que los metadatos no reflejan el tamaño real; conviene verificarlo antes de desplegar.
- Al ser una exportación de terceros (istupakov) y no la versión oficial de Salute Developers, la paridad de comportamiento con el modelo original no está garantizada en la información disponible.
- No se detalla la variante de cuantización ni la precisión numérica de los pesos ONNX, lo que afecta a las estimaciones de memoria y latencia.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/gigaam-vad-onnx
- Repositorio original GigaAM (Salute Developers): https://github.com/salute-developers/GigaAM
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Guía de uso de onnx-asr: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD en onnx-asr: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Aceleración hardware en onnx-asr: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
