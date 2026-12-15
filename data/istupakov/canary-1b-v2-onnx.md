# istupakov/canary-1b-v2-onnx

## Resumen

Canary 1B v2 ONNX es la exportación al formato ONNX del modelo NVIDIA Canary 1B v2, realizada por el desarrollador istupakov para su uso con la librería `onnx-asr`. Se trata de un modelo de reconocimiento automático del habla (ASR) y traducción automática del habla (AST) basado en arquitectura NeMo Conformer-AED, con aproximadamente 1.000 millones de parámetros, que transcribe 25 idiomas europeos y traduce voz entre inglés y los otros 24 idiomas.

La relevancia de esta variante radica en su formato ONNX, que permite ejecutar inferencia sin dependencias de NVIDIA NeMo ni de PyTorch, facilitando el despliegue en CPU, CUDA, TensorRT, WebGPU, MLX y otras plataformas. El repositorio, de 5,0 GB, incluye pesos en FP32 por defecto y una versión pre-cuantizada a INT8. La licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer-AED (encoder Conformer + decoder autoregresivo) |
| Parametros totales | aproximadamente 1.000 millones (modelo base canary-1b-v2) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 6.399.999 muestras a 16 kHz por segmento (justo por debajo de 400 segundos) |
| Tipos de cuantizacion | FP32 (por defecto) e INT8 pre-cuantizado |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo subyacente es NVIDIA Canary 1B v2, un sistema NeMo Conformer-AED. El encoder es un Conformer (convolución + self-attention) que procesa audio a 16 kHz y produce representaciones que el decoder autoregresivo convierte en tokens de texto. Esta variante ONNX mantiene la arquitectura del checkpoint original y solo cambia el formato de exportación para su ejecución con `onnx-asr`.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La exportación soporta decodificación con puntuación y capitalización activables (`pnc=True` por defecto) y desactivables (`pnc=False`), así como integración con VAD (detección de actividad de voz) para segmentar grabaciones largas.

## Capacidades

- Reconocimiento automático del habla (ASR) en 25 idiomas europeos.
- Traducción automática del habla (AST) entre inglés y los otros 24 idiomas (por ejemplo, inglés a francés).
- Puntuación y capitalización configurables mediante el parámetro `pnc`.
- Segmentación de grabaciones largas mediante VAD (por ejemplo, Silero VAD) con marcas de inicio y fin en segundos.
- Procesamiento de segmentos de audio de hasta casi 400 segundos a 16 kHz.
- Ejecución en múltiples backends: CPU, CUDA, TensorRT, WebGPU, MLX y otros, según la variante de exportación.
- No se menciona soporte de tool calling, agentes ni capacidades multimodales más allá del audio.

## Casos de uso

- Transcripción de reuniones y conferencias: el modelo procesa segmentos de hasta casi 400 segundos y, combinado con VAD, puede segmentar grabaciones largas en intervalos con marcas temporales, lo que facilita la generación de actas con timestamps.
- Subtitulado multilingüe: con soporte para 25 idiomas europeos, puede transcribir audio en un idioma y, mediante la traducción integrada, generar subtítulos en inglés o desde inglés a otro idioma europeo.
- Atención al cliente con voz: despliegue en CPU o GPU para transcribir llamadas en tiempo casi real y alimentar sistemas de análisis de calidad o búsqueda sobre grabaciones.
- Traducción de contenido audiovisual: traducción directa de voz en inglés a cualquiera de los 24 idiomas europeos soportados, útil para doblaje o localización de vídeos.
- Procesamiento por lotes en pipelines de datos: al ser ONNX, puede integrarse en entornos sin PyTorch ni NeMo, ejecutando inferencia en CPU con la versión INT8 para reducir requisitos de memoria.
- Aplicaciones en el navegador o en dispositivos: gracias a las exportaciones con WebGPU y MLX, puede ejecutarse en entornos cliente o en Apple Silicon sin servidor dedicado.
- Investigación en ASR/AST: como referencia reproducible en formato ONNX con licencia permisiva, sirve para comparar técnicas de cuantización o de segmentación con VAD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con aproximadamente 1.000 millones de parámetros, la versión FP32 requiere del orden de 4 GB de memoria para pesos, y la versión INT8 aproximadamente 1 GB; estas cifras son estimaciones basadas en el tamaño del modelo, no datos publicados en la ficha.
- GPU recomendadas: no disponible. El modelo soporta aceleración por CUDA y TensorRT, por lo que puede ejecutarse en GPUs NVIDIA compatibles; no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 4-8 GB de VRAM en FP32 y en GPUs con 2-4 GB en INT8, aunque no se confirma en la información disponible.
- Opciones de despliegue: librería `onnx-asr` (con extra `[cpu,hub]` para CPU), CUDA, TensorRT, WebGPU y MLX según la variante de exportación.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Canary 1B v2 ONNX (este) | aproximadamente 1.000 M | hasta casi 400 s por segmento | 25 europeos | cc-by-4.0 | ONNX |
| NVIDIA Canary 1B v2 (original) | aproximadamente 1.000 M | no disponible en la ficha | 25 europeos | cc-by-4.0 | NeMo/PyTorch |
| Whisper large-v3 | no disponible en la ficha | 30 s por ventana | multilingüe amplio | no disponible en la ficha | múltiples |

La comparativa con Whisper large-v3 se incluye como referencia de categoría, pero los datos concretos de ese modelo no están en la información proporcionada y deben verificarse en su ficha oficial.

## Limitaciones y advertencias

- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR, especialmente en audio con ruido, solapamiento de voces o acentos no representados.
- La ventana del encoder llega a casi 400 segundos, pero la memoria disponible puede obligar a usar segmentos más cortos; además, el decoder puede alcanzar su límite de tokens antes de que termine el segmento.
- La traducción integrada solo cubre pares inglés-otro idioma; no se menciona traducción directa entre dos idiomas distintos del inglés.
- La licencia CC-BY-4.0 permite uso comercial, pero exige atribución; conviene revisar los términos del modelo base NVIDIA Canary 1B v2.
- El modelo está orientado a 25 idiomas europeos; el rendimiento en otros idiomas no está garantizado.
- No se han publicado benchmarks en la información disponible, por lo que las comparaciones de calidad deben validarse empíricamente.
- La cuantización INT8 puede degradar ligeramente la precisión respecto a FP32; no se documentan métricas de esa degradación.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/canary-1b-v2-onnx
- Modelo base NVIDIA Canary 1B v2: https://huggingface.co/nvidia/canary-1b-v2
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Guía de instalación y aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Guía de conversión de NVIDIA NeMo Canary a ONNX: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-canary
