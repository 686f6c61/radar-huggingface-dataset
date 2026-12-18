# istupakov/gigaam-v3-onnx

## Resumen

GigaAM v3 ONNX es la exportación a formato ONNX del modelo de reconocimiento automático de voz GigaAM v3, desarrollado originalmente por el equipo de IA de Salute (ai-sage) y empaquetado por el usuario istupakov para su uso con la librería `onnx-asr`. El modelo realiza transcripción de voz a texto en ruso y está pensado para ejecutarse de forma eficiente en CPU, GPU y otros aceleradores sin necesidad de un stack de entrenamiento completo.

La relevancia de esta versión radica en su portabilidad: al estar exportado a ONNX, puede desplegarse en entornos de producción ligeros (servidores sin GPU, aplicaciones de escritorio, navegadores mediante WebGPU o incluso dispositivos Apple con MLX) con distintas variantes de decodificación (CTC y RNN-T) y cuantización INT8 opcional. El repositorio ocupa 4,5 GB e incluye tanto los modelos "raw" como las variantes E2E con puntuación y normalización de texto integradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para ASR (familia GigaAM v3; detalles de arquitectura interna no disponibles en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Segmentos de audio de hasta 200 segundos por segmento |
| Tipos de cuantizacion | FP32 (por defecto) e INT8 pre-cuantizado |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | ONNX |

Variantes disponibles en el repositorio:

| Decodificador | Modelo raw | Modelo E2E |
|---|---|---|
| CTC | `gigaam-v3-ctc` | `gigaam-v3-e2e-ctc` |
| RNN-T | `gigaam-v3-rnnt` | `gigaam-v3-e2e-rnnt` |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna, el número de parámetros ni el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada. Se sabe que el modelo base es `ai-sage/GigaAM-v3` y que esta versión es una exportación a ONNX realizada con el exportador oficial de GigaAM, disponible en el repositorio de Salute Developers.

Las variantes E2E incorporan puntuación y normalización de texto de forma integrada, mientras que las variantes "raw" producen transcripciones sin ese postprocesado. El modelo soporta dos esquemas de decodificación: CTC (Connectionist Temporal Classification) y RNN-T (Recurrent Neural Network Transducer), lo que permite elegir entre menor latencia o mayor precisión según el caso de uso.

## Capacidades

- Reconocimiento automático de voz (ASR) en ruso.
- Dos modos de decodificación: CTC y RNN-T.
- Variantes E2E con puntuación y normalización de texto integradas.
- Procesamiento de grabaciones largas mediante segmentación de hasta 200 segundos por segmento.
- Integración con detección de actividad de voz (VAD), en concreto con Silero VAD, para transcribir únicamente segmentos con habla y obtener marcas temporales de inicio y fin.
- Ejecución acelerada por hardware: CPU, CUDA, TensorRT, WebGPU y MLX (la disponibilidad depende del modelo y la variante de exportación).
- Cuantización INT8 para reducir requisitos de memoria y acelerar la inferencia.

## Casos de uso

- Transcripción de reuniones y llamadas en ruso: el modelo puede procesar grabaciones largas dividiéndolas en segmentos de hasta 200 segundos y, combinado con Silero VAD, transcribir solo los tramos con voz, devolviendo marcas temporales por segmento.
- Subtitulado automático de vídeo en ruso: las variantes E2E generan texto con puntuación y normalización, lo que reduce el postprocesado necesario para producir subtítulos legibles.
- Atención al cliente y centros de contacto: la ejecución en CPU con ONNX permite desplegar transcripción en servidores sin GPU, procesando llamadas en ruso con latencia controlada mediante la variante CTC.
- Aplicaciones de escritorio y móviles con dictado por voz: el formato ONNX y la cuantización INT8 facilitan la integración en aplicaciones locales sin depender de servicios en la nube.
- Procesamiento en navegador mediante WebGPU: la exportación ONNX permite ejecutar la transcripción en el cliente, evitando el envío de audio a servidores externos.
- Análisis de archivos de audio históricos: el soporte de VAD y segmentación de hasta 200 segundos permite transcribir grandes volúmenes de grabaciones por lotes.
- Sistemas de búsqueda sobre audio: al obtener transcripciones con marcas temporales, se puede indexar el contenido hablado y localizar fragmentos concretos por texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; el repositorio completo ocupa 4,5 GB e incluye varias variantes (FP32 e INT8), por lo que el consumo por modelo individual es menor. La cuantización INT8 reduce el uso de memoria frente a FP32.
- GPU recomendadas: no se especifican modelos concretos; la documentación de `onnx-asr` menciona aceleración por CUDA, TensorRT, WebGPU y MLX.
- Ejecución en CPU: es el modo por defecto del ejemplo de inicio rápido (`pip install "onnx-asr[cpu,hub]"`), por lo que el modelo está diseñado para funcionar sin GPU.
- Opciones de despliegue: librería `onnx-asr` (con backends CPU, CUDA, TensorRT, WebGPU, MLX), integración con Silero VAD para segmentación.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la información proporcionada para establecer una comparativa cuantitativa. Como referencia cualitativa, el modelo compite en la categoría de ASR en ruso con soluciones como Whisper (multilingüe, licencia MIT) o modelos específicos de ruso, pero no hay datos suficientes en la información disponible para comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El modelo solo soporta ruso; no es multilingüe.
- No se dispone de información sobre sesgos conocidos ni sobre tasas de error (WER) publicadas.
- La segmentación de audio está limitada a 200 segundos por segmento; grabaciones más largas requieren dividirse, y la memoria disponible puede obligar a usar segmentos más cortos.
- Las variantes "raw" no incluyen puntuación ni normalización de texto; para obtenerlas hay que usar las variantes E2E.
- La disponibilidad de aceleración por hardware (CUDA, TensorRT, WebGPU, MLX) depende del modelo y de la variante de exportación.
- Existe una versión más reciente del mismo autor (`istupakov/gigaam-v4-onnx`), por lo que esta versión puede considerarse sustituida.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base `ai-sage/GigaAM-v3`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/istupakov/gigaam-v3-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v3
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Exportador oficial de GigaAM a ONNX: https://github.com/salute-developers/GigaAM#onnx-export-and-inference
- Versión más reciente: https://huggingface.co/istupakov/gigaam-v4-onnx
