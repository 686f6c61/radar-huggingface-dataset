# funasr/fsmn-vad-onnx

## Resumen

FSMN-VAD es un detector de actividad de voz (voice activity detection, VAD) desarrollado por el equipo de FunASR (ModelScope/Alibaba) y distribuido en formato ONNX Runtime para ejecución en CPU. Su función es localizar los instantes de inicio y fin del habla dentro de una grabación de audio, devolviendo intervalos en milisegundos. No es un modelo generativo de lenguaje, sino un modelo acústico especializado de la familia de redes feedforward sequential memory network (FSMN), descrita en el artículo arXiv:1803.05030.

El modelo se entrenó con 5.000 horas de audio y se publica con licencia Apache 2.0. Su relevancia práctica radica en que permite segmentar audio antes de pasarlo a un sistema ASR (reconocimiento automático del habla), filtrar silencios en pipelines de transcripción y reducir coste computacional en producción. Al estar exportado a ONNX y cuantizado, puede ejecutarse en CPU sin GPU, lo que facilita el despliegue en servidores modestos o en el borde.

La información disponible no detalla el número de parámetros, la longitud de contexto ni los idiomas soportados; estos datos se indican como no disponibles en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Feedforward sequential memory network (FSMN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por ventanas; el ejemplo usa grabaciones de varios segundos) |
| Tipos de cuantizacion | ONNX cuantizado (`model_quant.onnx`) y precisión completa (`model.onnx`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con ficheros auxiliares `config.yaml` y `am.mvn`) |

## Arquitectura y entrenamiento

FSMN-VAD emplea una red feedforward sequential memory network (FSMN), una arquitectura de memoria secuencial presentada en el artículo arXiv:1803.05030. Este tipo de red introduce bloques de memoria que capturan dependencias temporales del audio sin necesidad de mecanismos de atención completos, lo que reduce el coste computacional frente a arquitecturas transformer y facilita la inferencia en streaming y en CPU.

El modelo se entrenó con 5.000 horas de audio, según indica la model card. No se especifica la composición del dataset, si hubo etapas de ajuste fino supervisado adicionales ni detalles sobre el preprocesado. La exportación a ONNX Runtime y la versión cuantizada permiten ejecutar la detección de voz en CPU con baja latencia, y la model card menciona además una guía para VAD en streaming con entrada de micrófono en vivo.

## Capacidades

- Detección de actividad de voz: identifica intervalos de habla dentro de una grabación y devuelve pares inicio/fin en milisegundos.
- Segmentación de audio: permite recortar fragmentos de habla a partir de los intervalos detectados, convirtiendo milisegundos a offsets de muestra.
- Ejecución en CPU: el modelo ONNX está pensado para inferencia en CPU, sin requerir GPU.
- Modo cuantizado y precisión completa: ofrece `model_quant.onnx` para menor huella y `model.onnx` para mayor precisión.
- Streaming: la documentación de FunASR incluye una guía de VAD en streaming para entrada de micrófono en vivo.
- Manejo de audio sin habla: devuelve una lista vacía de intervalos cuando no se detecta voz.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes; es un modelo acústico especializado.

## Casos de uso

- Preprocesado para transcripción ASR: segmentar una grabación larga en intervalos de habla antes de enviarlos a un modelo de reconocimiento, evitando procesar silencios y reduciendo el coste de inferencia.
- Filtrado de silencios en pipelines de audio: eliminar tramos sin voz de grabaciones de reuniones o llamadas para almacenar solo el contenido relevante.
- Atención al cliente automatizada: detectar cuándo el usuario empieza y termina de hablar en una llamada para activar el reconocimiento y la respuesta del sistema en el momento adecuado.
- Indexación de archivos de audio: generar marcas temporales de habla para permitir búsqueda y navegación por segmentos en archivos de podcast, clases o entrevistas.
- Detección de actividad en dispositivos de borde: al ejecutarse en CPU con ONNX cuantizado, puede integrarse en sistemas con recursos limitados para activar la captura solo cuando hay voz.
- Control de calidad de grabaciones: verificar si un archivo contiene habla y en qué tramos, como paso previo a la validación de datasets de entrenamiento.
- Segmentación para subtitulado: dividir audio en fragmentos alineados con intervalos de voz para facilitar la generación de subtítulos sincronizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para ejecutarse en CPU mediante ONNX Runtime.
- GPU recomendadas: no disponibles; no se requiere GPU.
- Compatibilidad con GPU de consumo: no aplica, ya que la inferencia prevista es en CPU.
- Opciones de despliegue: ONNX Runtime a través del paquete `funasr-onnx` (clase `Fsmn_vad`), con soporte para modo cuantizado (`quantize=True`) y precisión completa (`quantize=False`).
- Latencia y throughput: no disponibles. El ejemplo de la model card procesa un WAV de 16 kHz en CPU y devuelve el intervalo `[[[610, 5530]]]`, pero no se reportan tiempos de ejecución.
- Requisitos de audio: el ejemplo usa grabaciones mono a 16 kHz; el código de la model card valida esta condición.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, existen otros detectores de actividad de voz de código abierto (por ejemplo, Silero VAD o WebRTC VAD), pero no se incluyen en la información disponible sus parámetros, contexto ni resultados de benchmarks para comparar de forma rigurosa.

## Limitaciones y advertencias

- No se especifican los idiomas soportados ni la composición del dataset de entrenamiento, por lo que el comportamiento en idiomas distintos de los usados en entrenamiento no está documentado.
- No se publican benchmarks ni métricas de precisión/recall, lo que dificulta evaluar su robustez en entornos ruidosos.
- El ejemplo de la model card asume audio mono a 16 kHz; otras frecuencias o canales requieren conversión previa.
- Al ser un modelo acústico especializado, no debe usarse para tareas de generación de texto ni razonamiento.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las dependencias de FunASR y ONNX Runtime.
- Las versiones antiguas descargadas con solo `vad.yaml` y `vad.mvn` requieren los ficheros adicionales `config.yaml` y `am.mvn` de este repositorio para funcionar correctamente.
- El repositorio figura con tamaño de 0.0 GB y 0 descargas en la información disponible, lo que puede indicar que los pesos se gestionan mediante ficheros específicos o que las métricas están desactualizadas.

## Enlaces

- Hugging Face: https://huggingface.co/funasr/fsmn-vad-onnx
- Repositorio FunASR en GitHub: https://github.com/modelscope/FunASR
- Documentación de FunASR: https://www.funasr.com/en/
- Guía de VAD en streaming: https://www.funasr.com/en/docs/streaming-vad.html
- Artículo FSMN: https://arxiv.org/abs/1803.05030
- Cita Paraformer (INTERSPEECH 2022): incluida en la model card del repositorio
