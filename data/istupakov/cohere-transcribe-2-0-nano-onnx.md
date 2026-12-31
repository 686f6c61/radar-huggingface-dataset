# istupakov/cohere-transcribe-2.0-nano-onnx

## Resumen

Cohere Transcribe 2.0 Nano ONNX es una exportación a formato ONNX del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 Nano, desarrollado originalmente por Cohere Labs y convertido por el usuario istupakov para su uso con la librería `onnx-asr`. El modelo resuelve la transcripción de voz a texto en 14 idiomas, con soporte para detección automática de idioma, marcas de tiempo a nivel de token y salidas en modo literal (verbatim) o limpio.

La exportación está pensada para una inferencia ligera y portable: funciona en CPU por defecto en FP32, ofrece cuantización INT8 para reducir tamaño en CPU y una variante mixta FP16 para GPU. El repositorio ocupa aproximadamente 4,0 GB e incluye variantes de precisión. Es relevante ahora por su combinación de licencia permisiva Apache 2.0, soporte multilingüe amplio y despliegue sencillo vía ONNX Runtime con distintos proveedores de ejecución (CPU, CUDA, TensorRT, WebGPU, MLX).

La información disponible no detalla la arquitectura interna, el número de parámetros ni la longitud de contexto del modelo original, por lo que esos datos se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (se recomiendan segmentos de audio de hasta 35 segundos) |
| Tipos de cuantización | FP32 (por defecto), INT8 (recomendado para CPU), FP16 (exportación mixta para GPU: embeddings del encoder y caché KV del decoder en FP16) |
| Idiomas soportados | Árabe, chino, neerlandés, inglés, francés, alemán, griego, italiano, japonés, coreano, polaco, portugués, español y vietnamita (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (exportación para `onnx-asr`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (tipo de red, capas, mecanismo de atención). Lo que sí se indica es que la exportación ONNX expone un encoder y un decoder con caché KV, ya que la variante FP16 mixta aplica FP16 a los embeddings del encoder y a la caché KV del decoder. También se menciona que la detección de idioma es automática y que el modelo genera tokens individuales con marcas de tiempo de inicio y fin, lo que sugiere un esquema de decodificación por tokens con alineación temporal.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF, DPO u otras. Tampoco se detallan innovaciones técnicas específicas más allá del soporte de salida literal frente a salida limpia (verbatim/cleaned) y la alineación de marcas de tiempo por token.

## Capacidades

- Transcripción de voz a texto en 14 idiomas: árabe, chino, neerlandés, inglés, francés, alemán, griego, italiano, japonés, coreano, polaco, portugués, español y vietnamita.
- Detección automática de idioma o selección manual mediante el parámetro `language`.
- Marcas de tiempo a nivel de token con `with_timestamps()`, devolviendo `tokens`, `timestamps` y `end_timestamps` en segundos; los tokens de una misma palabra comparten intervalo.
- Salida literal (verbatim) por defecto, que conserva vacilaciones y repeticiones; salida limpia (cleaned) disponible para inglés mediante `language="en"` y `verbatim=False`.
- Integración con VAD (detección de actividad de voz, por ejemplo `silero-vad`) para transcribir grabaciones largas por segmentos con tiempos de inicio y fin.
- Ejecución multiplataforma vía ONNX Runtime con soporte de proveedores CPU, CUDA, TensorRT, WebGPU, MLX y otros, según la variante de exportación.
- No se mencionan capacidades de reconocimiento de hablantes, traducción directa, ni generación de texto más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y videollamadas: segmentar el audio con un VAD y transcribir cada segmento de hasta 35 segundos, obteniendo marcas de tiempo por token útiles para alinear transcripción y grabación.
- Subtitulado automático en varios idiomas: el modelo detecta el idioma y genera tokens con intervalos temporales, lo que facilita la creación de subtítulos sincronizados.
- Digitalización de notas de voz y podcasts en CPU: la variante INT8 reduce el tamaño y está recomendada para inferencia en CPU, permitiendo transcripción local sin GPU.
- Análisis de llamadas de atención al cliente: la salida literal conserva vacilaciones y repeticiones, útil para entrenamiento o evaluación de calidad, mientras que la salida limpia inglesa sirve para informes legibles.
- Sistemas de búsqueda sobre audio: transcribir archivos de audio extensos con VAD y guardar las marcas de tiempo para indexar fragmentos y permitir búsqueda por texto.
- Aplicaciones web y de escritorio en el navegador: la disponibilidad de proveedores WebGPU permite ejecutar la transcripción del lado del cliente, sin enviar audio a servidores externos.
- Despliegue en entornos con GPU: la variante FP16 mixta encaja en hardware con CUDA o TensorRT para procesar lotes de audio con mayor rendimiento que en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa aproximadamente 4,0 GB, repartidos entre variantes de precisión (FP32, INT8 y FP16 mixta).
- FP32 es la precisión por defecto; INT8 está recomendado para inferencia en CPU y FP16 para GPU.
- GPU recomendadas: no se indican modelos concretos. La documentación menciona proveedores CUDA, TensorRT, WebGPU y MLX para la variante FP16, sin especificar VRAM ni GPUs concretas.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: librería `onnx-asr` (>= 0.14.0) sobre ONNX Runtime; proveedores de ejecución CPU, CUDA, TensorRT, WebGPU y MLX; VAD opcional con `silero-vad`.
- Latencia y throughput: no disponibles.
- Instalación: `pip install "onnx-asr[cpu,hub]"` para el arranque en CPU.

## Comparativa con modelos similares

No se dispone de datos comparativos del modelo base ni de alternativas en la información proporcionada.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| istupakov/cohere-transcribe-2.0-nano-onnx | no disponible | no disponible (segmentos recomendados de hasta 35 s) | no disponible | Apache 2.0 | ONNX en Hugging Face vía onnx-asr |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Alternativas de ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La arquitectura, el número de parámetros y el contexto del modelo base no se detallan, lo que dificulta estimar consumo de memoria y rendimiento con precisión.
- Se recomiendan segmentos de audio de hasta 35 segundos; en grabaciones más largas el modelo puede saltarse contenido de voz. Es necesario usar un VAD para dividir el audio.
- La salida limpia (verbatim=False) está indicada específicamente para inglés; en el resto de idiomas no se documenta su comportamiento.
- Las marcas de tiempo provienen de una alineación que devuelve `None` cuando falla; para chino y japonés se alinea a nivel de token individual.
- No hay datos de benchmarks ni evaluaciones de sesgo o tasa de alucinación en la información disponible.
- La licencia Apache 2.0 permite uso comercial, siempre que se cumplan las condiciones de la licencia.
- Requiere `onnx-asr >= 0.14.0`; la compatibilidad de proveedores de aceleración depende de la variante de exportación y del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/istupakov/cohere-transcribe-2.0-nano-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de conversión a ONNX: https://istupakov.github.io/onnx-asr/conversion/#cohere-transcribe-2
