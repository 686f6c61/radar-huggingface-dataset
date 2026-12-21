# istupakov/cohere-transcribe-2.0-nano-onnx

## Resumen

Cohere Transcribe 2.0 Nano ONNX es la exportación a formato ONNX del modelo de reconocimiento automático del habla (ASR) Cohere Transcribe 2.0 Nano, desarrollado originalmente por Cohere Labs y convertido por el usuario istupakov para su uso con la librería `onnx-asr`. El modelo transcribe audio en 14 idiomas, con detección automática de idioma, marcas de tiempo a nivel de token y opción de transcripción literal (con vacilaciones y repeticiones) o limpia.

La relevancia de esta versión radica en su empaquetado ONNX, que permite ejecutar inferencia en CPU, CUDA, TensorRT, WebGPU o MLX sin depender de PyTorch, con variantes de precisión FP32, FP16 e INT8. El repositorio ocupa 3,2 GB e incluye los pesos cuantizados del modelo base `CohereLabs/cohere-transcribe-2.0-nano`, publicado bajo licencia Apache 2.0.

Al tratarse de una exportación de un modelo base, no se dispone de información detallada sobre arquitectura interna, número de parámetros ni datos de entrenamiento en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR base Cohere Transcribe 2.0 Nano; detalles no publicados en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de audio recomendada de hasta 35 segundos por segmento) |
| Tipos de cuantizacion | FP32 (por defecto), FP16 (encoder embeddings y KV cache del decoder), INT8 (recomendado para CPU) |
| Idiomas soportados | 14: árabe, chino, neerlandés, inglés, francés, alemán, griego, italiano, japonés, coreano, polaco, portugués, español y vietnamita |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repo de 3,2 GB; librería `onnx-asr`) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Cohere Transcribe 2.0 Nano en la documentación proporcionada. La exportación ONNX mantiene la estructura encoder-decoder del modelo original (se menciona explícitamente un encoder con embeddings en FP16 y un decoder con KV cache en FP16 en la variante mixta), pero no se especifican el tipo de transformer, el número de capas ni el número de parámetros.

Tampoco se han publicado en la información disponible datos sobre el corpus de entrenamiento, el número de tokens de audio procesados, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. La model card se centra exclusivamente en el uso de la exportación: carga del modelo, cuantización, marcas de tiempo, VAD para grabaciones largas y guía de conversión.

## Capacidades

- Transcripción de voz a texto en 14 idiomas (árabe, chino, neerlandés, inglés, francés, alemán, griego, italiano, japonés, coreano, polaco, portugués, español y vietnamita).
- Detección automática de idioma cuando no se especifica `language`.
- Transcripción literal por defecto (preserva vacilaciones y repeticiones) o limpia mediante `verbatim=False`.
- Marcas de tiempo a nivel de token con `with_timestamps()`: devuelve `tokens`, `timestamps` y `end_timestamps` en segundos; los tokens de una misma palabra comparten intervalo. En chino y japonés la alineación es por token individual.
- Integración con VAD (Voice Activity Detection, p. ej. `silero-vad`) para segmentar grabaciones largas y obtener inicio y fin de cada segmento.
- Ejecución en CPU, CUDA, TensorRT, WebGPU y MLX según el proveedor de ejecución disponible.
- No se mencionan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo procesa segmentos de hasta 35 segundos con detección automática de idioma, lo que permite transcribir audio multilingüe sin configurar el idioma manualmente y obtener marcas de tiempo por token para alinear la transcripción con el audio.
- Subtitulado y generación de SRT: usando `with_timestamps()` se obtienen tiempos de inicio y fin por token/palabra, suficientes para construir subtítulos sincronizados en 14 idiomas.
- Atención al cliente con grabaciones: combinado con VAD (`silero-vad`) se segmentan llamadas largas y se transcriben por turnos, obteniendo inicio y fin de cada intervención para análisis posterior.
- Pipelines de búsqueda y análisis de audio en archivo: la exportación ONNX con INT8 permite ejecutar en CPU servidores sin GPU, procesando lotes de grabaciones para indexar contenido hablado.
- Transcripción en el navegador o en dispositivos: el soporte de WebGPU y MLX habilita inferencia local en cliente, útil para aplicaciones de dictado o notas de voz sin enviar audio a la nube.
- Normalización de transcripciones para entrenamiento de ASR: la opción `verbatim=False` produce transcripciones limpias en inglés, útil para generar corpus de texto a partir de audio.
- Integración en servicios backend con GPU: la variante FP16 con CUDA o TensorRT reduce latencia para transcripción en tiempo real o casi real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repo pesa 3,2 GB en FP32; la variante INT8 reduce el tamaño (recomendada para CPU) y FP16 reduce a la mitad aproximadamente respecto a FP32.
- GPU recomendadas: no se especifican modelos concretos. La model card menciona proveedores CUDA, TensorRT, WebGPU y MLX, sin recomendar GPU específicas (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; al ser un modelo "nano" y ofrecer FP16/INT8, es plausible que quepa en GPU de consumo, pero no se aportan cifras.
- Opciones de despliegue: `onnx-asr` (>= 0.14.0) con proveedores CPU, CUDA, TensorRT, WebGPU y MLX; VAD opcional con `silero-vad`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas como Whisper u otros modelos ASR.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano ONNX | no disponible | no disponible (segmentos de hasta 35 s) | Apache 2.0 | Hugging Face (`istupakov/cohere-transcribe-2.0-nano-onnx`) |
| Alternativas ASR | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Segmentos de audio superiores a 35 segundos: la model card advierte de que el modelo puede omitir voz en segmentos más largos; se recomienda usar VAD para segmentar.
- Alineación de marcas de tiempo: si la alineación falla, los campos `timestamps` y `end_timestamps` devuelven `None`.
- Detección de idioma: `result.language` es `None` cuando se usa detección automática, por lo que no se expone el idioma detectado en ese campo.
- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación en ASR: no se documenta explícitamente, pero es un riesgo inherente a los modelos de transcripción; no hay datos de evaluación en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no se indican restricciones adicionales.
- Dependencia de versión: requiere `onnx-asr >= 0.14.0`; versiones anteriores no son compatibles.
- Disponibilidad de aceleración por hardware: depende del modelo y de la variante de exportación; no todos los proveedores están garantizados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una exportación reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/cohere-transcribe-2.0-nano-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio `onnx-asr`: https://github.com/istupakov/onnx-asr
- Guía de instalación y aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Guía de conversión a ONNX: https://istupakov.github.io/onnx-asr/conversion/#cohere-transcribe-20-nano
