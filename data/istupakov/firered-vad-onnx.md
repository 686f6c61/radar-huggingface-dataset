# istupakov/firered-vad-onnx

## Resumen

`istupakov/firered-vad-onnx` es la exportación a ONNX del modelo de detección de actividad de voz (VAD) FireRedVAD, desarrollado originalmente por FireRedTeam y empaquetado por istupakov para su uso con la librería `onnx-asr`. Su función es identificar qué fragmentos de un audio contienen voz o canto, devolviendo probabilidades de voz cada 10 ms sobre audio a 16 kHz.

El modelo resuelve un problema clásico en pipelines de ASR: segmentar grabaciones largas en intervalos con habla antes de pasarlas a un modelo de reconocimiento, evitando procesar silencios y mejorando la eficiencia. Es relevante porque permite usar VAD en producción sin depender de frameworks pesados, con inferencia en CPU, CUDA, TensorRT, WebGPU, MLX u otras opciones según la variante.

Se trata de un modelo base FireRedVAD cuantizado y exportado a ONNX, con normalización de características incluida y procesamiento de grabaciones largas mediante ventanas solapadas con recorte de contexto. No dispone de parámetros de lenguaje ni de ventana de contexto textual: es un modelo de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo VAD exportado a ONNX; arquitectura base de FireRedVAD no detallada en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (procesa audio en ventanas solapadas con recorte de contexto; duración máxima no especificada) |
| Tipos de cuantizacion | cuantizado (base_model:quantized:FireRedTeam/FireRedVAD; nivel de cuantización no especificado) |
| Idiomas soportados | no disponible (detección de voz independiente del idioma) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible indica que se trata de la exportación ONNX del modelo offline FireRedVAD para la librería `onnx-asr`. El export incluye la normalización de características y procesa grabaciones largas en ventanas solapadas con recorte de contexto. El modelo base es `FireRedTeam/FireRedVAD`, y esta versión está cuantizada.

No se han proporcionado en la información disponible detalles sobre el número de parámetros, la arquitectura interna (tipo de red, capas, mecanismos de atención), el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas como RLHF o DPO. Tampoco se detalla el método exacto de cuantización empleado.

## Capacidades

- Detección de actividad de voz (VAD) en audio a 16 kHz.
- Detección de voz y de canto (speech and singing).
- Salida de probabilidades de voz cada 10 ms.
- Segmentación de audio en intervalos de voz con marcas de inicio y fin en segundos.
- Procesamiento de grabaciones largas mediante ventanas solapadas con recorte de contexto.
- Integración con modelos ASR para transcribir cada segmento de voz detectado (por ejemplo, mediante `model.with_vad(vad).recognize(...)`).
- Ejecución en CPU por defecto, con opciones de aceleración por hardware (CUDA, TensorRT, WebGPU, MLX y otras) según la variante y el modelo.
- No dispone de generación de texto, tool calling, capacidades de agente ni razonamiento multi-paso.

## Casos de uso

- Segmentación previa a transcripción ASR: el modelo identifica los intervalos con voz en un WAV y permite pasar solo esos segmentos a un modelo ASR, reduciendo cómputo y evitando transcribir silencios.
- Transcripción de grabaciones largas: combinado con un modelo ASR mediante `with_vad`, procesa audios extensos dividiéndolos en segmentos de voz con marcas de tiempo.
- Filtrado de audio en pipelines de datos: descarta fragmentos sin voz antes de alimentar un corpus de entrenamiento o un sistema de indexación.
- Detección de canto en contenido musical: al detectar voz y canto, puede usarse para separar o marcar segmentos cantados en grabaciones.
- Sistemas de atención al cliente y call centers: detecta turnos de habla en grabaciones de llamadas para activar el reconocimiento solo cuando hay voz.
- Diarización y análisis de reuniones: como paso previo a la identificación de hablantes, segmenta las intervenciones con resolución de 10 ms.
- Aplicaciones en tiempo casi real con aceleración por hardware: usando variantes CUDA, TensorRT o WebGPU, se integra en pipelines de audio en streaming o procesamiento por lotes.
- Preprocesado en dispositivos con recursos limitados: al ejecutarse en CPU con ONNX, es adecuado para entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es de 0.0 GB según la información de Hugging Face; el modelo está cuantizado y pensado para ejecución en CPU).
- GPU recomendadas: no disponible. La documentación de `onnx-asr` menciona aceleración por CUDA, TensorRT, WebGPU y MLX, pero no se especifican GPU concretas (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no disponible de forma explícita; al ejecutarse en CPU por defecto y estar cuantizado, es previsible que quepa en hardware modesto, pero no se confirma en la información proporcionada.
- Opciones de despliegue: `onnx-asr` (instalación con `pip install "onnx-asr[cpu,hub]"`), con soporte de CPU, CUDA, TensorRT, WebGPU y MLX según la variante y el modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos VAD alternativos en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| istupakov/firered-vad-onnx | no disponible | no disponible (audio en ventanas solapadas) | no disponible | apache-2.0 | Hugging Face, librería onnx-asr |
| Alternativas VAD (p. ej. Silero VAD, WebRTC VAD) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para detección de actividad de voz; no genera texto ni realiza otras tareas.
- La información disponible no detalla el rendimiento en condiciones de ruido, audio de baja calidad o acentos concretos.
- No se especifican los idiomas soportados; aunque el VAD suele ser independiente del idioma, no se confirma en la información disponible.
- La cuantización puede introducir una ligera pérdida de precisión frente al modelo base FireRedTeam/FireRedVAD; no se cuantifica dicha pérdida.
- La duración máxima de audio procesable no está especificada; las grabaciones largas se gestionan con ventanas solapadas, pero no se indican límites ni parámetros concretos.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base FireRedTeam/FireRedVAD.
- El número de descargas (335) y likes (1) es bajo, lo que sugiere una adopción limitada y menos validación comunitaria.
- No se han publicado benchmarks que permitan comparar su precisión con otras soluciones VAD.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/firered-vad-onnx
- Repositorio FireRedVAD: https://github.com/FireRedTeam/FireRedVAD
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Guía de uso de onnx-asr: https://istupakov.github.io/onnx-asr/usage/
- Opciones VAD en onnx-asr: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
