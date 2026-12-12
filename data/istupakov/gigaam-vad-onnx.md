# istupakov/gigaam-vad-onnx

## Resumen

GigaAM VAD ONNX es una exportación al formato ONNX del modelo de detección de actividad de voz (VAD, voice activity detection) del proyecto GigaAM, desarrollado por el equipo de Sber (Salute Developers). No es un modelo de reconocimiento de voz: su función es identificar los intervalos de audio que contienen habla y devolver sus marcas temporales de inicio y fin en segundos, sin transcribir el contenido. La exportación la mantiene el desarrollador independiente istupakov para integrarla en su librería `onnx-asr`.

El modelo está pensado como componente previo a un pipeline de ASR: se ejecuta primero para segmentar grabaciones largas en fragmentos con voz y después se pasa cada segmento a un modelo de reconocimiento (por ejemplo, `gigaam-v4-e2e-ctc` dentro del mismo ecosistema). Esto reduce coste computacional y mejora la precisión al evitar procesar silencios y ruido con el modelo grande.

La relevancia actual radica en su formato ONNX, que permite ejecución en CPU, CUDA, TensorRT, WebGPU o MLX según la variante de exportación, y en su licencia MIT, que facilita su integración en productos comerciales. El repositorio es pequeño (0,0 GB según Hugging Face) y acumula 205 descargas, lo que sugiere un uso emergente dentro del ecosistema `onnx-asr`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo VAD de GigaAM exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (opera sobre ventanas de audio, no sobre tokens de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la deteccion de voz es independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del detector de voz; únicamente indica que se trata de una exportación ONNX del modelo GigaAM VAD original alojado en el repositorio `salute-developers/GigaAM`. No se especifican el número de parámetros, la composición del dataset de entrenamiento, el número de horas de audio utilizadas ni si hubo ajuste fino con datos etiquetados de actividad de voz.

La innovación técnica relevante no está en el modelo en sí, sino en el proceso de exportación a ONNX y su integración con `onnx-asr`, que abstrae la carga del modelo mediante `onnx_asr.load_vad("gigaam-vad")` y expone una API de segmentación que devuelve tuplas `(start, end)` en segundos. La misma librería permite encadenar el VAD con un modelo ASR mediante `model.with_vad(vad).recognize(...)`, lo que habilita pipelines de transcripción de grabaciones largas sin gestión manual de segmentos.

## Capacidades

- Detección de actividad de voz: identifica intervalos de habla en un archivo de audio y devuelve marcas temporales de inicio y fin en segundos.
- Segmentación de grabaciones largas: pensado para dividir audio extenso antes de pasarlo a un modelo ASR.
- Integración con pipelines ASR: funciona junto con modelos de `onnx-asr`, como `gigaam-v4-e2e-ctc`, para transcribir cada segmento detectado.
- Ejecución multiplataforma: al ser ONNX, puede ejecutarse en CPU, CUDA, TensorRT, WebGPU y MLX según la variante de exportación y la disponibilidad de cada backend.
- Independencia del idioma: al detectar voz y no contenido lingüístico, no está limitado a un conjunto concreto de idiomas.
- No realiza transcripción, diarización, identificación de hablante ni clasificación de emociones.

## Casos de uso

- Preprocesado de transcripciones largas: cargar el VAD con `onnx_asr.load_vad("gigaam-vad")` y encadenarlo a un modelo ASR para transcribir reuniones, entrevistas o pódcasts de horas de duración segmento a segmento, evitando procesar silencios con el modelo grande.
- Ahorro de cómputo en servidores ASR: descartar los tramos sin voz antes de invocar el modelo de reconocimiento reduce el tiempo de GPU y el coste por hora de audio procesada.
- Filtrado de audio en bruto: en pipelines de ingesta de llamadas o grabaciones, usar el VAD para separar los fragmentos con habla de los que solo contienen ruido de fondo o música.
- Segmentación para subtitulado: generar cortes temporales que sirvan de base para alinear subtítulos o para trocear el audio en clips de duración controlada.
- Detección de silencios en herramientas de grabación: integrar el modelo en aplicaciones que necesiten marcar automáticamente los momentos con actividad de voz, por ejemplo para recortar o indexar.
- Procesamiento en el navegador o en dispositivos: gracias a la exportación ONNX y a backends como WebGPU o MLX, puede ejecutarse en entornos sin GPU dedicada para tareas de segmentación previa.
- Evaluación de calidad de audio: medir la proporción de voz frente a silencio en un lote de grabaciones para detectar ficheros problemáticos antes de enviarlos a transcripción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es pequeño (repositorio de 0,0 GB) y está pensado para ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; la model card remite a la guía de aceleración de `onnx-asr` para CUDA, TensorRT, WebGPU y MLX.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna e incluso en CPU, dado el tamaño reducido del repositorio; no se detallan requisitos mínimos.
- Opciones de despliegue: `onnx-asr` con extras `cpu` y `hub` (`pip install "onnx-asr[cpu,hub]"`), además de backends CUDA, TensorRT, WebGPU y MLX según la variante de exportación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Contexto / funcion |
|---|---|---|---|---|
| GigaAM VAD ONNX (este) | VAD | ONNX | MIT | Detección de intervalos de voz, integrado en `onnx-asr` |
| Silero VAD | VAD | ONNX / PyTorch | MIT | Detección de voz genérica, ampliamente usado en producción |
| WebRTC VAD | VAD | C / librería nativa | BSD | Detección de voz ligera basada en reglas, sin modelo neuronal |
| pyannote segmentation | Segmentación de voz | PyTorch | MIT / condiciones del modelo | Segmentación y diarización de hablantes |

La comparación con Silero VAD y WebRTC VAD es la más directa por categoría (detección de actividad de voz). No se dispone de datos de rendimiento comparativos publicados para este modelo concreto; la elección entre ellos dependerá de la integración con `onnx-asr` y del backend de ejecución disponible.

## Limitaciones y advertencias

- No transcribe: solo devuelve intervalos de voz; requiere un modelo ASR adicional para obtener texto.
- Sin datos de entrenamiento publicados: no se puede evaluar su robustez frente a ruido, acentos, música de fondo o solapamiento de hablantes.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precisión ni de comparación con otros VAD.
- Idiomas no declarados: aunque el VAD es independiente del idioma, la model card no confirma el rendimiento en lenguas distintas del ruso, contexto del proyecto GigaAM original.
- Dependencia del ecosistema `onnx-asr`: la API mostrada en la model card está ligada a esa librería; su uso fuera de ella requiere cargar el ONNX manualmente.
- Licencia MIT: permite uso comercial, pero conviene revisar la licencia del modelo GigaAM original del que deriva esta exportación.
- Repositorio con pocas descargas (205) y sin likes: menor validación comunitaria que alternativas consolidadas como Silero VAD.
- Riesgo de alucinación no aplicable en el sentido habitual (no genera texto), pero sí de falsos positivos y negativos en la detección de voz.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/gigaam-vad-onnx
- Repositorio GigaAM original: https://github.com/salute-developers/GigaAM
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso y opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
