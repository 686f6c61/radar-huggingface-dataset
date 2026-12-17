# fastforks/locotrack-b-fp16

## Resumen

`fastforks/locotrack-b-fp16` es una conversión a precisión mixta (FP16) del checkpoint original `locotrack_base.ckpt` del proyecto LocoTrack, desarrollado por Cho et al. y distribuido por `hamacojr` en Hugging Face bajo licencia Apache 2.0. El modelo original implementa seguimiento de puntos (*point tracking*) offline, una tarea de visión por computador que consiste en rastrear puntos concretos a lo largo de una secuencia de vídeo, y esta variante ha sido generada por el proyecto FastForks sin reentrenamiento alguno.

La conversión reduce el tamaño del checkpoint de 46,14 MB a 24,11 MB, lo que facilita la descarga, el almacenamiento y la carga en memoria para inferencia en FP16 sobre CUDA. Los vectores y los parámetros de CMDTop se mantienen en FP32 para preservar la precisión del empaquetado. El repositorio contiene únicamente los tensores del modelo, sin código de inferencia ni pipeline asociado (el campo `pipeline` no está definido).

Es relevante porque permite ejecutar LocoTrack en GPU con menor huella de memoria y disco manteniendo, según la validación del autor, salidas idénticas a las del checkpoint original cargado en CUDA FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de seguimiento de puntos; detalles no especificados en la información proporcionada) |
| Parametros totales | no disponible (el checkpoint pesa 24,11 MB en FP16, 46,14 MB el original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16 con vectores y parámetros CMDTop en FP32 (precisión mixta) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`locotrack-b-fp16.safetensors`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo LocoTrack más allá de que se trata de un sistema de seguimiento de puntos offline y que incluye componentes denominados "vectores" y "CMDTop", que en la conversión se mantienen en FP32. No se especifican capas, mecanismos de atención, número de parámetros ni diseño del encoder/decoder.

El modelo no ha sido reentrenado por FastForks: la conversión se realizó el 17 de diciembre de 2026 a partir del checkpoint original `locotrack_base.ckpt` publicado por Cho et al. en el dataset `hamacojr/LocoTrack-pytorch-weights`. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens o frames, ni sobre si se emplearon técnicas de ajuste como RLHF o DPO (poco probable en un modelo de visión de este tipo).

## Capacidades

- Seguimiento de puntos offline en secuencias de vídeo (point tracking).
- Inferencia en CUDA con precisión FP16.
- Carga de tensores mediante safetensors y herramientas de conversión de FastForks.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, ni razonamiento multi-paso, ni capacidades multilingües.
- No se documentan capacidades de visión adicionales (detección, segmentación, descripción) más allá del seguimiento de puntos.
- No se documenta modo thinking, audio ni otras modalidades.

## Casos de uso

- Seguimiento de puntos en vídeo para investigación en visión por computador: el modelo puede rastrear puntos seleccionados a lo largo de una secuencia, útil en experimentos de análisis de movimiento y benchmarks de tracking.
- Análisis de movimiento en vídeo deportivo o biomecánico: rastrear articulaciones o marcadores a lo largo de frames para estimar trayectorias, aprovechando la reducción de memoria del checkpoint FP16.
- Integración en pipelines de robótica o vídeo con recursos limitados: al ocupar 24,11 MB en disco y requerir menos VRAM en FP16, es adecuado para entornos con GPU de gama media.
- Reproducción de resultados de LocoTrack: al producir, según el autor, tensores y salidas idénticas a las del checkpoint original en CUDA FP16, sirve para replicar experimentos con menor coste de almacenamiento.
- Despliegue en servidores de inferencia con CUDA: el formato safetensors y la FP16 facilitan la carga en frameworks como PyTorch con `torch.cuda`.
- Evaluación comparativa de precisión mixta: útil como caso de estudio de conversión FP16 con capas críticas mantenidas en FP32 (vectores y CMDTop) para preservar precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada es cualitativa y de equivalencia numérica:

| Modo | Tensores | Llamadas golden |
|---|---:|---:|
| portable | 147 | 1 |
| kernels | 178 | 1 |

Según el autor, en una RTX 5060 Ti el checkpoint original cargado en CUDA FP16 y esta copia produjeron tensores de runner y salidas golden idénticas en cada modo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint ocupa 24,11 MB en disco, por lo que la huella en memoria es reducida.
- GPU recomendadas: el autor validó en una RTX 5060 Ti; cualquier GPU NVIDIA con soporte CUDA y FP16 debería ser suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con CUDA (la validación se hizo en una RTX 5060 Ti).
- Opciones de despliegue: carga directa con PyTorch y safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/locotrack-b-fp16 | no disponible (24,11 MB FP16) | no disponible | equivalencia con original en CUDA FP16 | Apache 2.0 | Hugging Face |
| hamacojr/LocoTrack-pytorch-weights (original) | no disponible (46,14 MB) | no disponible | referencia | Apache 2.0 | Hugging Face (dataset) |
| Otros modelos de point tracking (p. ej. TAPIR, CoTracker) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio contiene solo los tensores del modelo; no incluye código de inferencia, pipeline ni configuración de ejecución.
- El campo `pipeline` no está definido y la librería `fastforks` es específica del proyecto, por lo que la integración requiere herramientas propias.
- La validación de equivalencia se realizó en un único hardware (RTX 5060 Ti) y en dos modos (portable y kernels); no hay garantía documentada en otras GPU o versiones de CUDA.
- Al ser una conversión FP16, existe riesgo de pérdida de precisión en capas no protegidas, aunque el autor mantiene vectores y CMDTop en FP32.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas de generación.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero NOTICE y la licencia de las herramientas de conversión (Apache 2.0) antes de redistribuir.
- El modelo está pensado para seguimiento de puntos offline; no se documenta soporte en tiempo real ni en streaming.
- No se especifican sesgos conocidos ni riesgos de alucinación (no aplicables a un modelo de visión de este tipo), pero tampoco se documenta su comportamiento fuera de distribución.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/locotrack-b-fp16
- Dataset original: https://huggingface.co/datasets/hamacojr/LocoTrack-pytorch-weights
- Checkpoint original: https://huggingface.co/datasets/hamacojr/LocoTrack-pytorch-weights/resolve/a8754d0edfd9e53713dcb31ee21734aac8b727cf/locotrack_base.ckpt
- Herramientas de conversión FastForks: https://github.com/kleinicke/fastforks/tree/ca7b1f6864787c5d02a37c7cc828372ad87d2417/tools
- Configuración del repositorio: https://huggingface.co/fastforks/locotrack-b-fp16/blob/main/config.json
- Fichero NOTICE: https://huggingface.co/fastforks/locotrack-b-fp16/blob/main/NOTICE
