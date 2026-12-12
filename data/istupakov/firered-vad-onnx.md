# istupakov/firered-vad-onnx

## Resumen

FireRed VAD ONNX es una exportación a formato ONNX del modelo de detección de actividad de voz (VAD) FireRedVAD, desarrollado originalmente por el equipo FireRedTeam. El autor de esta exportación es istupakov, que la publica integrada en su ecosistema onnx-asr para facilitar su uso en pipelines de reconocimiento automático de habla. El modelo detecta voz y canto en audio muestreado a 16 kHz y emite probabilidades de voz cada 10 ms.

La relevancia de esta ficha reside en que se trata de un componente auxiliar, no de un modelo generativo: su función es segmentar audio en intervalos de voz para alimentar modelos ASR, dividir grabaciones largas o filtrar silencio antes de la transcripción. La exportación incluye la normalización de características y procesa grabaciones largas mediante ventanas solapadas con recorte de contexto, lo que simplifica su integración en producción.

Al estar publicada en ONNX, la inferencia no depende del framework original y puede ejecutarse en CPU, CUDA, TensorRT, WebGPU o MLX según la variante de exportación disponible. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo VAD, exportación ONNX del modelo base FireRedVAD) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesa audio en ventanas solapadas con recorte de contexto) |
| Tipos de cuantizacion | no disponible (el tag del repo indica base_model:quantized, pero no se detalla el esquema) |
| Idiomas soportados | no disponible (detección de voz y canto, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base FireRedVAD en la documentación proporcionada. La model card indica únicamente que se trata de un export ONNX del modelo offline de FireRedVAD, que la exportación incorpora la normalización de características y que las grabaciones largas se procesan en ventanas solapadas con recorte de contexto. No se detallan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de ajuste como RLHF o DPO.

La innovación práctica de esta exportación es la integración con onnx-asr: el modelo se carga mediante `onnx_asr.load_vad("firered-vad")` y expone un método `segment()` que devuelve intervalos de voz en segundos, además de poder combinarse con un modelo ASR mediante `model.with_vad(vad)` para transcribir grabaciones largas por segmentos.

## Capacidades

- Detección de actividad de voz en audio a 16 kHz.
- Detección de canto además de habla.
- Salida de probabilidades de voz cada 10 ms.
- Segmentación de audio en intervalos de inicio y fin en segundos.
- Procesamiento de grabaciones largas mediante ventanas solapadas con recorte de contexto.
- Integración con modelos ASR del ecosistema onnx-asr para transcripción segmentada.
- Ejecución sobre múltiples backends (CPU, CUDA, TensorRT, WebGPU, MLX) según la variante de exportación disponible.
- No soporta tool calling, agentes ni generación de texto: es un modelo discriminativo de segmentación de audio.

## Casos de uso

- Segmentación previa a transcripción ASR: cargar el VAD con `onnx_asr.load_vad` y usar `model.with_vad(vad).recognize()` para transcribir grabaciones largas dividiéndolas en intervalos de voz, evitando enviar silencio al modelo ASR.
- Filtrado de silencio en pipelines de audio: eliminar tramos sin voz antes de procesar reuniones, pódcast o llamadas, reduciendo coste computacional y latencia en la transcripción.
- Detección de canto en producción musical o radiodifusión: el modelo distingue voz y canto, lo que permite clasificar segmentos de audio en emisiones con música y locución.
- Diarización aproximada de reuniones: usar los intervalos de voz devueltos por `segment()` para trocear una grabación en turnos y alimentar posteriormente un sistema de identificación de hablantes.
- Preprocesado en asistentes de voz embebidos: al ejecutarse en ONNX sobre CPU o WebGPU, puede integrarse en aplicaciones de escritorio o navegador para activar la captura solo cuando hay voz.
- Monitorización de calidad de audio en centros de contacto: detectar ausencia de voz en grabaciones para identificar llamadas fallidas o problemas de micrófono.
- Segmentación de corpus para entrenamiento ASR: generar alineaciones de voz automáticamente sobre grandes volúmenes de audio antes de etiquetar o transcribir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo no publica tamaño de parámetros ni variantes de cuantización detalladas.
- GPU recomendadas: no disponible. La model card menciona aceleración por CUDA, TensorRT, WebGPU y MLX, pero la disponibilidad depende del modelo y de la variante de exportación.
- Consumer GPU: no se puede confirmar; al ser un modelo VAD de tamaño presumiblemente reducido, es probable que quepa en GPU de consumo, pero no hay datos que lo verifiquen.
- Opciones de despliegue: onnx-asr (con backends CPU, CUDA, TensorRT, WebGPU y MLX), y en general cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Contexto / ventana | Notas |
|---|---|---|---|---|---|
| FireRed VAD ONNX (este) | VAD (voz y canto) | ONNX | Apache 2.0 | ventanas solapadas, resolución 10 ms | Integrado en onnx-asr |
| Silero VAD | VAD | ONNX / PyTorch | MIT | ventanas de 30 ms aprox. | Referencia habitual en la comunidad; no detecta canto de forma específica |
| WebRTC VAD | VAD | C / bindings | BSD | tramas de 10, 20 o 30 ms | Muy ligero, basado en reglas, menor robustez en ruido |

Los datos de Silero VAD y WebRTC VAD se incluyen como referencia general de la categoría; no se dispone de comparaciones de rendimiento publicadas entre estos modelos y FireRed VAD ONNX en la información proporcionada.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento en distintos acentos, idiomas o condiciones de ruido.
- Riesgo de falsos positivos y falsos negativos en audio con música, ruido de fondo o habla muy baja; no hay métricas publicadas que lo cuantifiquen.
- El modelo está diseñado para audio a 16 kHz; otras frecuencias de muestreo requerirán remuestreo previo.
- No es un modelo generativo: no transcribe ni comprende el contenido del habla, solo detecta su presencia.
- La disponibilidad de aceleración por CUDA, TensorRT, WebGPU o MLX depende de la variante de exportación concreta y no está garantizada para todas.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base FireRedVAD por si el proyecto original añade restricciones adicionales.
- El repositorio figura con tamaño 0.0 GB en la información disponible, lo que puede indicar que los pesos se distribuyen mediante LFS o que los metadatos no reflejan el tamaño real; verificar antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/firered-vad-onnx
- Modelo base: https://huggingface.co/FireRedTeam/FireRedVAD
- Repositorio FireRedVAD: https://github.com/FireRedTeam/FireRedVAD
- onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
