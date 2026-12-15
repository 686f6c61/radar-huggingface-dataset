# istupakov/silero-vad-onnx

## Resumen

Silero VAD ONNX es la exportación a formato ONNX del detector de actividad de voz Silero VAD (versión 6.3 en la rama principal, con la 6.2 disponible bajo la etiqueta `v6.2`), empaquetada específicamente para la librería `onnx-asr` de istupakov. No es un modelo generativo ni un modelo de lenguaje: es un clasificador binario por tramas que determina si un fragmento de audio contiene voz humana o silencio/ruido, y devuelve los intervalos de inicio y fin en segundos.

Su relevancia práctica radica en que actúa como preprocesador de pipelines de reconocimiento automático del habla (ASR). Segmentar primero el audio con VAD permite transcribir grabaciones largas por fragmentos de voz, reducir el coste computacional al no procesar silencios y mejorar la precisión en entornos con ruido. Al estar exportado a ONNX, se ejecuta en CPU sin dependencias pesadas y también admite aceleración por CUDA, TensorRT, WebGPU o MLX según la variante de exportación.

El repositorio tiene un tamaño de 0,0 GB (pesos muy ligeros, del orden de megabytes), acumula más de 27.000 descargas y se distribuye bajo licencia MIT, lo que facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para detección de actividad de voz (VAD); arquitectura interna no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por tramas; la ventana exacta no se especifica) |
| Tipos de cuantizacion | no disponible (exportación ONNX; variantes de precisión no detalladas) |
| Idiomas soportados | no disponible (la detección de voz es independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del detector ni los datos de entrenamiento empleados por el proyecto original Silero VAD. Se trata de una reexportación a ONNX del modelo de Silero (snakers4/silero-vad), mantenida por istupakov para su uso con la librería `onnx-asr`. La versión empaquetada en la rama principal es la 6.3; la 6.2 se conserva bajo la etiqueta `v6.2` del repositorio.

La innovación relevante de esta ficha no está en el entrenamiento, sino en el formato de distribución: al ser ONNX, el modelo se carga con `onnx_asr.load_vad("silero-vad")` y expone una API de segmentación (`vad.segment("test.wav")`) que devuelve tuplas `(start, end)` en segundos. Además, se integra con modelos ASR de la misma librería mediante `model.with_vad(vad).recognize("long.wav")`, que transcribe cada segmento de voz detectado y devuelve inicio, fin y texto. La aceleración por hardware (CUDA, TensorRT, WebGPU, MLX) depende de la variante de exportación y del modelo concreto.

## Capacidades

- Detección de actividad de voz por tramas sobre audio WAV, devolviendo intervalos de inicio y fin en segundos.
- Segmentación de grabaciones largas en fragmentos de voz para su posterior transcripción con modelos ASR.
- Ejecución en CPU sin dependencias pesadas; soporte opcional de aceleración por CUDA, TensorRT, WebGPU y MLX según la variante de exportación.
- Integración directa con la librería `onnx-asr` mediante `load_vad` y el método `with_vad` de los modelos ASR.
- Independencia del idioma: al detectar voz y no contenido léxico, funciona con cualquier idioma.
- No dispone de generación de texto, razonamiento, tool calling, agentes ni capacidades multimodales más allá del audio de entrada.

## Casos de uso

- Segmentación previa a transcripción de reuniones y entrevistas: cargar el VAD con `onnx_asr.load_vad("silero-vad")` y pasar los intervalos al modelo ASR mediante `with_vad` para transcribir grabaciones de una hora o más sin procesar los silencios.
- Reducción de coste en pipelines ASR en producción: filtrar los tramos sin voz antes de enviar audio a un modelo de reconocimiento reduce el tiempo de GPU y el consumo de API en servicios con mucho audio muerto.
- Detección de presencia de voz en sistemas de atención al cliente: decidir si una llamada contiene habla real antes de activar la transcripción o el análisis de sentimiento.
- Control de calidad de datasets de audio: descartar automáticamente ficheros o fragmentos sin voz en corpus de entrenamiento y validación de modelos de habla.
- Activación por voz en dispositivos embebidos: al ser un modelo ONNX ligero y ejecutable en CPU, sirve como primera etapa de wake-word o de detección de inicio de habla antes de invocar un ASR más pesado.
- Limpieza y troceado de podcasts y vídeos: obtener los intervalos de voz para generar capítulos, eliminar silencios o alinear subtítulos con los segmentos detectados.
- Preprocesado en pipelines de diarización: combinar los segmentos de voz con un modelo de separación de hablantes para asignar turnos de conversación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño del repositorio (0,0 GB) y la naturaleza del modelo, el consumo es del orden de megabytes y cabe holgadamente en CPU.
- GPU recomendadas: no se especifican; la guía de la librería menciona aceleración opcional por CUDA, TensorRT, WebGPU y MLX, cuya disponibilidad depende de la variante de exportación.
- Cabe en cualquier GPU consumer (RTX 4090 y similares) y también en CPU sin GPU dedicada; el quick start oficial usa CPU.
- Opciones de despliegue: librería `onnx-asr` (`pip install "onnx-asr[cpu,hub]"`), con ejecución en CPU por defecto y variantes aceleradas por CUDA, TensorRT, WebGPU o MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector VAD.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Silero VAD ONNX (istupakov) | VAD | ONNX | MIT | Hugging Face, vía `onnx-asr` | Exportación del Silero VAD 6.3 para la librería `onnx-asr` |
| Silero VAD original (snakers4) | VAD | PyTorch / ONNX / JIT | MIT | GitHub y PyTorch Hub | Proyecto upstream; esta ficha es su exportación para `onnx-asr` |
| WebRTC VAD | VAD | C/C++ | BSD | Librería WebRTC | Detector clásico basado en energía espectral, sin red neuronal; no comparable en precisión con modelos neuronales |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numérico de estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de error ni comportamiento en condiciones de ruido extremo; conviene validar el umbral de detección en el dominio concreto de producción.
- Al ser un detector de voz y no un modelo de lenguaje, no genera texto ni tiene riesgo de alucinación léxica; sus errores son falsos positivos (ruido clasificado como voz) o falsos negativos (voz cortada o susurros no detectados).
- La versión empaquetada en la rama principal es la 6.3; si se necesita la 6.2 hay que fijar `revision="v6.2"`, lo que puede afectar a la reproducibilidad de pipelines ya desplegados.
- La disponibilidad de aceleración por CUDA, TensorRT, WebGPU o MLX depende de la variante de exportación y del modelo; el quick start oficial solo garantiza CPU.
- La licencia MIT permite uso comercial sin restricciones significativas, pero el proyecto upstream (Silero VAD) debe consultarse para condiciones adicionales si se redistribuye el modelo original.
- No se especifican la ventana de análisis ni los parámetros internos del modelo, por lo que el ajuste fino de umbrales y tamaños de trama queda fuera del alcance de esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/silero-vad-onnx
- Etiqueta v6.2: https://huggingface.co/istupakov/silero-vad-onnx/tree/v6.2
- Repositorio upstream Silero VAD: https://github.com/snakers4/silero-vad
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de instalación y aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
