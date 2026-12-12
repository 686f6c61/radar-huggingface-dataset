# istupakov/canary-1b-flash-onnx

## Resumen

Canary 1B Flash ONNX es una exportación al formato ONNX del modelo NVIDIA Canary 1B Flash, realizada por el desarrollador independiente istupakov para su uso con la librería onnx-asr. Se trata de un modelo de reconocimiento automático del habla (ASR) y traducción automática del habla (AST) basado en la arquitectura NeMo Conformer con decodificación AED (Attention Encoder-Decoder), que transcribe audio en inglés, francés, alemán y español, y traduce voz entre el inglés y cada uno de los otros tres idiomas.

El modelo resuelve el problema de desplegar un sistema ASR/AST de calidad en entornos donde no se dispone de PyTorch o NeMo, ya que el formato ONNX permite inferencia con ONNX Runtime en CPU, CUDA, TensorRT, WebGPU o MLX. Con aproximadamente 1.000 millones de parámetros y un repositorio de 4,5 GB, ofrece una alternativa ligera frente a modelos ASR de mayor tamaño.

Su relevancia actual radica en que combina multilingüismo (cuatro idiomas), traducción de voz integrada y un formato portable con cuantización INT8 pre-exportada, lo que facilita su integración en aplicaciones de producción con requisitos de hardware modestos. La licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NeMo Conformer AED (Attention Encoder-Decoder) |
| Parámetros totales | aproximadamente 1.000 millones (modelo base Canary 1B Flash) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP32 (por defecto) e INT8 (pre-cuantizado) |
| Idiomas soportados | inglés (en), alemán (de), español (es), francés (fr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo subyacente, NVIDIA Canary 1B Flash, emplea una arquitectura NeMo Conformer con esquema encoder-decoder de atención (AED), diseñada específicamente para tareas conjuntas de reconocimiento y traducción del habla. Esta exportación ONNX preserva la topología del checkpoint original de NVIDIA y la adapta para su ejecución con ONNX Runtime a través de onnx-asr.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La exportación incluye una variante FP32 por defecto y una variante INT8 pre-cuantizada, lo que permite ajustar el equilibrio entre precisión y requisitos de cómputo. El modelo soporta control de puntuación y capitalización mediante el parámetro `pnc`, y la integración con VAD (detección de actividad de voz) para grabaciones largas.

## Capacidades

- Reconocimiento automático del habla (transcripción) en inglés, francés, alemán y español.
- Traducción automática del habla entre inglés y cada uno de los otros tres idiomas (en→fr, en→de, en→es y viceversa).
- Control de puntuación y capitalización mediante el parámetro `pnc=False`.
- Segmentación de grabaciones largas con marcas de tiempo de inicio y fin en segundos mediante integración con VAD (por ejemplo, silero-vad).
- Ejecución en múltiples backends de hardware: CPU, CUDA, TensorRT, WebGPU y MLX, según la variante de exportación.
- Carga de la variante cuantizada INT8 para reducir requisitos de memoria.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, al tratarse de un modelo especializado en voz.

## Casos de uso

- Transcripción de reuniones y videoconferencias multilingües: el modelo puede transcribir audio en cualquiera de los cuatro idiomas soportados y, con VAD, segmentar intervenciones largas con marcas temporales para generar actas o subtítulos.
- Generación de subtítulos para vídeo bajo demanda: la combinación de ASR y traducción permite producir subtítulos en inglés a partir de audio en francés, alemán o español, o viceversa, en un único paso de inferencia.
- Atención al cliente automatizada por voz: integrado en un pipeline de telefonía, transcribe las llamadas en tiempo real y permite enrutar o analizar conversaciones en varios idiomas europeos.
- Archivado y búsqueda de contenido audiovisual: la transcripción con marcas de tiempo facilita indexar y buscar dentro de archivos de audio o vídeo largos en bibliotecas de medios.
- Investigación lingüística y corpus de habla: permite transcribir y traducir entrevistas o grabaciones de campo en los cuatro idiomas con un modelo portable que se ejecuta sin dependencias de PyTorch.
- Despliegue en entornos sin GPU o con hardware limitado: gracias a la exportación ONNX e INT8, puede ejecutarse en CPU o en GPUs de consumo para aplicaciones de transcripción en local, como notas de voz o asistentes personales.
- Traducción de contenido educativo o pódcast: convertir audio en español a texto en inglés (o a la inversa) para ampliar la audiencia de materiales hablados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con aproximadamente 1.000 millones de parámetros, la variante FP32 requiere del orden de 4 GB de memoria y la variante INT8 aproximadamente la mitad, aunque estas cifras no están confirmadas en la información proporcionada.
- GPU recomendadas: no especificadas; el modelo soporta aceleración CUDA y TensorRT, por lo que es compatible con GPUs NVIDIA (A100, H100, RTX 4090 y similares), si bien no se detallan requisitos mínimos.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo y la disponibilidad de cuantización INT8, aunque no se confirma en la documentación.
- Opciones de despliegue: onnx-asr (librería principal), con backends CPU, CUDA, TensorRT, WebGPU y MLX; también puede ejecutarse con ONNX Runtime directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Tareas | Formato | Licencia |
|---|---|---|---|---|---|
| Canary 1B Flash ONNX (este) | ~1.000 M | en, de, es, fr | ASR + AST | ONNX (FP32/INT8) | CC-BY-4.0 |
| NVIDIA Canary 1B Flash (original) | ~1.000 M | en, de, es, fr | ASR + AST | NeMo/PyTorch | CC-BY-4.0 |
| Whisper large-v3 | ~1.550 M | multilingüe (99 idiomas) | ASR + traducción a inglés | PyTorch, ONNX, GGUF | MIT |
| Whisper small | ~244 M | multilingüe | ASR + traducción a inglés | PyTorch, ONNX, GGUF | MIT |

La comparación con Whisper es la más directa por tratarse de modelos ASR multilingües; sin embargo, Whisper solo traduce hacia inglés, mientras que Canary Flash traduce en ambos sentidos entre inglés y los otros tres idiomas. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre cuatro idiomas (inglés, alemán, español y francés); no soporta el resto de lenguas.
- La traducción del habla está limitada a pares con el inglés como origen o destino; no se documenta traducción directa entre francés, alemán y español.
- Riesgo de alucinación y errores de transcripción en audio con ruido, acentos marcados o solapamiento de hablantes, inherente a los modelos ASR.
- No se documentan sesgos específicos, pero al derivar de un modelo entrenado con datos no detallados, pueden existir sesgos lingüísticos y demográficos no cuantificados.
- La licencia CC-BY-4.0 permite uso comercial siempre que se atribuya adecuadamente; conviene revisar las condiciones del modelo base de NVIDIA.
- El rendimiento y los requisitos exactos de memoria no están documentados; es recomendable validar la variante INT8 frente a FP32 en el caso de uso concreto antes de desplegar en producción.
- Al ser una exportación de terceros, puede no replicar exactamente el comportamiento del checkpoint original de NVIDIA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/istupakov/canary-1b-flash-onnx
- Modelo base: https://huggingface.co/nvidia/canary-1b-flash
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Guía de uso de onnx-asr: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de conversión de Canary a ONNX: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-canary
