# anira-project/silero-vad

## Resumen

Silero VAD es un detector de actividad de voz (VAD, voice activity detection) basado en una red neuronal recurrente que clasifica bloques de audio de 512 muestras a 16 kHz como voz o no voz. Este repositorio, publicado por el proyecto anira, redistribuye la versión 6.2.3 del modelo original de Silero Team en múltiples formatos de inferencia (ONNX Runtime, LiteRT/TFLite, ExecuTorch con XNNPACK, Core ML y Vulkan, LibTorch y Core ML nativo) junto con los scripts de exportación y las comprobaciones de equivalencia numérica entre formatos.

El modelo resuelve un problema clásico en pipelines de audio: segmentar flujo de audio en tiempo real para decidir cuándo hay habla, lo que resulta esencial para sistemas de reconocimiento de voz, asistentes por voz, cancelación de ruido o diarización. Su diseño es explícitamente stateful: la entrada incluye un tensor de estado de 320 elementos que contiene los estados oculto y de celda de una LSTM (128 cada uno) más los últimos 64 samples del bloque anterior, lo que permite procesar audio de forma continua con latencia de un solo bloque.

La relevancia actual del repositorio reside en su portabilidad: el mismo modelo, con pesos idénticos, se ofrece compilado para CPU, GPU y aceleradores de Apple, con desviaciones numéricas verificadas frente a ONNX Runtime del orden de 1e-6. Es un componente pequeño (en torno a 1,25 MB por artefacto) y ligero, apto para despliegue en dispositivos móviles y edge, no un modelo de lenguaje generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente (LSTM de 128 unidades, estado explicito); no es un transformer |
| Parametros totales | no disponible (tamano de artefacto ~1,25 MB en float32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Bloques de 512 muestras a 16 kHz (~32 ms por llamada); estado recurrente de 320 valores |
| Tipos de cuantizacion | no disponible (los artefactos descritos son float32; el modelo Core ML se describe como float32 en CPU y GPU) |
| Idiomas soportados | Independiente del idioma (deteccion acustica de voz, no transcripcion) |
| Licencia | MIT (© Silero Team) |
| Formato de pesos | ONNX, TFLite/LiteRT, ExecuTorch (.pte para XNNPACK, Core ML y Vulkan), LibTorch (.pt), Core ML ML program (.mlpackage) |

## Arquitectura y entrenamiento

El modelo es un detector de voz basado en LSTM con estado recurrente explicito. Cada llamada recibe un bloque de audio de forma `[1,1,512]` (512 muestras a 16 kHz) y un tensor de estado `[1,320]`, y devuelve una probabilidad de voz `[1,1,1]` y el nuevo estado `[1,320]`. El estado agrega los estados oculto y de celda de la LSTM (128 + 128) y los últimos 64 samples del bloque previo, que en la implementación original de Silero se mantienen fuera del modelo y se anteponen a cada bloque. Un flujo de audio debe inicializarse con estado a ceros.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o muestras, ni sobre el uso de técnicas de ajuste como RLHF o DPO; la model card no los documenta. La innovación técnica destacable de este repositorio no está en el entrenamiento, sino en la exportación reproducible: los scripts reconstruyen el modelo de 16 kHz en PyTorch eager a partir de los pesos del TorchScript original (`silero_vad.jit`, misma release) y lo exportan a cada runtime, verificando la equivalencia numérica frente a ONNX Runtime en una señal sintética de voz (probabilidades entre 0,001 y 0,96; desviación máxima 7e-7 en la reconstrucción, 1,3e-6 en LiteRT y ExecuTorch, 1,6e-6 en Core ML).

## Capacidades

- Detección de actividad de voz en tiempo real sobre bloques de 512 muestras a 16 kHz, con salida de probabilidad por bloque.
- Procesamiento stateful: mantiene el estado recurrente entre llamadas, lo que permite flujos de audio continuos sin recortes artificiales.
- Ejecución en múltiples runtimes: ONNX Runtime, LiteRT/TensorFlow Lite, ExecuTorch (XNNPACK en CPU, Core ML en Apple, Vulkan en GPU) y LibTorch.
- Exportación a Core ML nativo (ML program) para macOS 13 e iOS 16 en adelante.
- Independiente del idioma: la detección es acústica, no depende de un idioma concreto.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente; es un componente especializado de preprocesado de audio.
- No se documenta un modo thinking ni etiquetas think; no aplica a este tipo de modelo.

## Casos de uso

- Segmentación previa a ASR: usar el VAD para dividir un flujo de audio en tramos con voz antes de pasarlos a un modelo de reconocimiento de voz, reduciendo el coste de inferencia y evitando transcribir silencios o ruido.
- Asistentes de voz siempre activos: el modelo, con ~1,25 MB por artefacto y estado explícito, puede ejecutarse en el dispositivo para detectar cuándo el usuario empieza a hablar y activar el reconocimiento solo entonces, ahorrando batería y ancho de banda.
- Cancelación de ruido y supresión de silencio: integrar la probabilidad de voz como señal de control en pipelines de audio para atenuar o eliminar tramos sin habla en llamadas y grabaciones.
- Diarización y análisis de reuniones: combinar la detección de voz con marcas temporales para segmentar intervenciones y medir tiempos de habla por participante.
- Telefonía y VoIP: detectar actividad de voz en el extremo del cliente para aplicar detección de silencio (VAD) y ahorro de ancho de banda, con despliegue en móviles mediante LiteRT o ExecuTorch.
- Aplicaciones Apple nativas: usar el artefacto Core ML o ExecuTorch Core ML en apps de iOS y macOS para detección de voz en el dispositivo con aceleración por CPU y GPU.
- Procesado en GPU embebida: emplear el artefacto ExecuTorch Vulkan para descargar la inferencia del VAD en GPUs en entornos donde el runtime Vulkan esté disponible.
- Validación de pipelines de audio: usar los scripts de exportación y las comprobaciones de streaming para verificar que distintas implementaciones producen probabilidades equivalentes antes de desplegar en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta comprobaciones de equivalencia numérica entre formatos (desviación máxima frente a ONNX Runtime), no métricas de calidad de detección como precisión, recall o AUC.

| Formato | Desviación máxima frente a ONNX Runtime |
|---|---|
| ExecuTorch Core ML (Apple, float32) | 1,6e-6 |
| ExecuTorch Vulkan (GPU) | Exportado; no ejecutado en el entorno de validación |
| Core ML ML program (motor nativo de anira, macOS 13/iOS 16) | 1,6e-6 |
| Reconstrucción PyTorch frente a TorchScript/ONNX | 7e-7 |
| LiteRT y ExecuTorch frente a ONNX | 1,3e-6 |

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es muy pequeño (~1,25 MB en float32) y cabe holgadamente en cualquier GPU, incluso integrada.
- GPU recomendadas: no se especifican; el artefacto Vulkan de ExecuTorch está pensado para GPUs con runtime Vulkan, y el de Core ML para CPU y GPU de Apple.
- Cabe en GPU de consumo: sí, con cualquier GPU moderna; el cuello de botella no es la memoria sino la latencia por bloque.
- Opciones de despliegue: ONNX Runtime, LiteRT/TensorFlow Lite, ExecuTorch (XNNPACK, Core ML, Vulkan), LibTorch y Core ML nativo. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el diseño procesa bloques de 512 muestras (~32 ms de audio) por llamada, con estado realimentado entre llamadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, el propio repositorio incluye el modelo ONNX original de Silero (`upstream/silero_vad.onnx`, 2,3 MB, con entrada `sr` para seleccionar 8 o 16 kHz y contexto gestionado por el llamador) frente a los artefactos exportados por anira (1,25 MB, 16 kHz, estado explícito). No se detallan otras alternativas como WebRTC VAD o modelos de terceros.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| anira-project/silero-vad (este) | no disponible (~1,25 MB) | Bloques de 512 muestras a 16 kHz | MIT | Hugging Face, múltiples runtimes |
| Silero VAD upstream (`silero_vad.onnx`) | no disponible (~2,3 MB) | Bloques de 512 muestras, 8/16 kHz | MIT | GitHub de Silero |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado: no genera texto ni razona; cualquier uso fuera de la detección de voz no está soportado.
- No se documentan sesgos conocidos, pero al ser un detector acústico puede comportarse de forma desigual con distintos acentos, idiomas, ruidos de fondo o calidades de micrófono; conviene validarlo en el dominio de despliegue.
- Riesgo de falsos positivos y negativos: la salida es una probabilidad por bloque; el umbral de decisión debe calibrarse para cada aplicación.
- Dependencia del estado: es imprescindible inicializar el estado a ceros y realimentar `state_out` como `state_in` en cada llamada; un manejo incorrecto del estado degrada la detección.
- El artefacto Vulkan se exportó pero no se ejecutó en el entorno de validación del autor, por lo que su comportamiento en GPUs no está verificado numéricamente en ese repositorio.
- La versión Core ML nativa depende del motor de anira v3 (aún no disponible según la model card) y de macOS 13 / iOS 16 o superior.
- Licencia MIT: permite uso comercial y modificación con atribución; no obstante, debe conservarse el aviso de copyright de Silero Team.
- Los pesos se distribuyen con SHA256 por archivo; se recomienda fijar una revisión y verificar el hash al descargar para garantizar la integridad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anira-project/silero-vad
- Repositorio del proyecto anira: https://github.com/anira-project/anira
- Scripts de exportación: https://github.com/anira-project/models/tree/main/models/silero-vad/export
- Modelo original de Silero VAD: https://github.com/snakers4/silero-vad
- Licencia MIT del repositorio: https://huggingface.co/anira-project/silero-vad/blob/main/LICENSE
