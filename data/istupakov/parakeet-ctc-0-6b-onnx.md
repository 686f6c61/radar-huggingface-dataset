# istupakov/parakeet-ctc-0.6b-onnx

## Resumen

Parakeet CTC 0.6B ONNX es la exportación a formato ONNX del modelo NVIDIA Parakeet CTC 0.6B, realizada por el desarrollador istupakov para su uso con la librería onnx-asr. Se trata de un modelo de reconocimiento automático del habla (ASR) basado en arquitectura NeMo Conformer-CTC, diseñado para transcribir audio en inglés mediante un decodificador CTC.

El modelo resuelve el problema de la transcripción de voz a texto en entornos donde se prioriza la portabilidad y el rendimiento en CPU, al ofrecer variantes cuantizadas en INT8 y FP16 que reducen el tamaño y aceleran la inferencia sin necesidad de GPU. Es relevante porque permite desplegar ASR de calidad en infraestructura modesta, con soporte para segmentos de hasta 399 segundos y detección de actividad de voz (VAD) para grabaciones largas.

Con 0,6 mil millones de parámetros, licencia CC-BY-4.0 y un repositorio de 8,4 GB que incluye múltiples precisiones, el modelo está orientado a desarrolladores que necesitan integrar transcripción en inglés en aplicaciones locales o en servidores sin aceleración dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer-CTC (encoder Conformer con decodificador CTC) |
| Parametros totales | 0,6B (600 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Segmentos de audio de hasta 399 segundos |
| Tipos de cuantizacion | FP32 (por defecto), INT8, FP16 mixto |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |
| Libreria de inferencia | onnx-asr |
| Modelo base | nvidia/parakeet-ctc-0.6b |
| Tamano del repositorio | 8,4 GB |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX del checkpoint nvidia/parakeet-ctc-0.6b de NVIDIA, que emplea una arquitectura NeMo Conformer-CTC. El encoder Conformer combina mecanismos de autoatención con convoluciones para capturar dependencias locales y globales en la señal de audio, y el decodificador CTC permite alineamientos monotónicos sin necesidad de un modelo de lenguaje externo durante la decodificación. El modelo base fue entrenado por NVIDIA; los detalles concretos sobre número de tokens de audio, composición del dataset y técnicas de ajuste (RLHF, DPO) no están disponibles en la información proporcionada.

La exportación realizada por istupakov añade valor práctico mediante variantes de precisión: FP32 por defecto, INT8 recomendada para CPU y FP16 mixto para CUDA. La versión de diciembre de 2026 corrigió una regresión de precisión en INT8 en CPUs sin VNNI y mejoró la precisión de transcripción, además de añadir soporte FP16 mixto que mantiene las entradas y salidas en sus tipos originales. El modelo admite integración con VAD (por ejemplo, Silero VAD) para segmentar grabaciones largas y obtener marcas temporales de inicio y fin.

## Capacidades

- Reconocimiento automático del habla en inglés mediante decodificación CTC.
- Transcripción de segmentos de audio de hasta 399 segundos de duración.
- Integración con detección de actividad de voz (VAD) para procesar grabaciones largas y obtener timestamps de inicio y fin de cada segmento.
- Ejecución en CPU con cuantización INT8 y en CUDA con FP16 mixto o FP32.
- Compatibilidad con múltiples proveedores de ejecución ONNX: CPU, CUDA, TensorRT, WebGPU, MLX, entre otros (la disponibilidad depende de la variante de exportación).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del audio de entrada.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo puede procesar grabaciones de hasta 399 segundos por segmento y, combinado con Silero VAD, dividir audio largo en fragmentos con marcas temporales, lo que facilita la generación de actas y la búsqueda en el contenido.
- Subtitulado de vídeo en inglés: la salida CTC con timestamps por segmento permite alinear texto y audio para generar subtítulos en pipelines de postproducción.
- Atención al cliente con análisis de calidad: transcribir grabaciones de llamadas en CPU con la variante INT8 reduce costes de infraestructura y permite auditar conversaciones de forma local sin enviar audio a servicios externos.
- Dictado y entrada de voz en aplicaciones de escritorio: al ejecutarse en CPU con onnx-asr y pesos INT8, puede integrarse en aplicaciones locales que requieran privacidad y funcionamiento sin conexión.
- Indexación y búsqueda de archivos de audio: transcribir archivos de audio de forma masiva para construir índices de texto buscable en repositorios de podcasts o archivos corporativos.
- Pipelines de accesibilidad: generar transcripciones automáticas para contenido educativo o conferencias en inglés, con despliegue en servidores sin GPU mediante la variante INT8.
- Procesamiento en el borde (edge): la exportación ONNX con soporte WebGPU o MLX permite ejecutar transcripción en navegadores o dispositivos Apple, según la variante y el proveedor disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,6B parámetros, la variante FP32 ocupa aproximadamente 2,4 GB de pesos y la INT8 alrededor de 0,6 GB, aunque el consumo real depende de la longitud del segmento de audio.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona soporte CUDA, TensorRT y WebGPU, por lo que cabría esperar compatibilidad con GPUs NVIDIA (por ejemplo, A100, H100, RTX 4090) mediante CUDAExecutionProvider, sin datos de rendimiento publicados.
- Compatibilidad con GPU de consumo: sí, por el tamaño reducido del modelo (0,6B) y la disponibilidad de FP16 mixto para CUDA; no se detallan modelos concretos.
- Opciones de despliegue: onnx-asr (librería principal), con proveedores de ejecución ONNX Runtime para CPU, CUDA, TensorRT, WebGPU y MLX; también es posible usar ONNX Runtime directamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (audio) | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| istupakov/parakeet-ctc-0.6b-onnx | 0,6B | Hasta 399 s por segmento | Ingles | CC-BY-4.0 | ONNX |
| nvidia/parakeet-ctc-0.6b | 0,6B | No disponible en la informacion | Ingles | No disponible en la informacion | Pesos NeMo |
| Otros modelos ASR comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con alternativas de la misma categoría no está disponible en la información proporcionada; el único punto de referencia claro es el modelo base de NVIDIA, del que esta exportación deriva.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado ni validado para otros idiomas.
- Riesgo de alucinación en transcripciones con audio ruidoso o con acentos no representados en los datos de entrenamiento; no se dispone de métricas de error (WER) en la información.
- La longitud máxima por segmento es de 399 segundos; grabaciones más largas requieren segmentación previa con VAD u otro mecanismo.
- El consumo de memoria puede obligar a usar segmentos más cortos que el máximo teórico.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario cumplir con los términos de atribución al redistribuir el modelo.
- La variante INT8 puede presentar regresiones de precisión en CPUs sin VNNI (corregido en la versión de diciembre de 2026); conviene verificar la versión utilizada.
- La disponibilidad de aceleración por hardware depende de la variante de exportación y del proveedor ONNX Runtime; no todas las combinaciones están garantizadas.
- El modelo no incluye capacidades de puntuación, diarización de hablantes ni traducción; estas requerirían componentes adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/istupakov/parakeet-ctc-0.6b-onnx
- Modelo base: https://huggingface.co/nvidia/parakeet-ctc-0.6b
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de instalación y aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Guía de conversión desde NeMo: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-conformerfastconformerparakeet
- Versión anterior del modelo: https://huggingface.co/istupakov/parakeet-ctc-0.6b-onnx/tree/onnx-asr-v0.13
