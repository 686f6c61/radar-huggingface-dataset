# istupakov/parakeet-ctc-0.6b-onnx

## Resumen

Parakeet CTC 0.6B ONNX es la exportación a formato ONNX del modelo de reconocimiento automático del habla NVIDIA Parakeet CTC 0.6B, realizada por el desarrollador istupakov para su uso con la librería `onnx-asr`. Se trata de un modelo NeMo Conformer CTC de 600 millones de parámetros especializado en transcripción de inglés, que convierte audio a texto mediante un decodificador CTC sin necesidad de un modelo de lenguaje externo.

La relevancia de esta versión radica en su empaquetado en ONNX, lo que permite ejecutar la inferencia en CPU, CUDA, TensorRT, WebGPU o MLX sin depender del stack completo de NeMo. Incluye una variante cuantizada a INT8 pregenerada, lo que reduce los requisitos de memoria y facilita el despliegue en entornos de producción y dispositivos con recursos limitados. El repositorio ocupa 3,1 GB y se distribuye bajo licencia CC-BY-4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NeMo Conformer CTC (encoder Conformer + decodificador CTC) |
| Parámetros totales | 0,6 B (600 millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 6.399.999 muestras a 16 kHz por segmento (aproximadamente 400 segundos) |
| Tipos de cuantización | FP32 (por defecto) e INT8 (precuantizado) |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo subyacente es NVIDIA Parakeet CTC 0.6B, un sistema de reconocimiento automático del habla basado en un encoder Conformer y un decodificador CTC. El encoder procesa las características acústicas del audio y el decodificador CTC genera la secuencia de tokens de texto directamente, sin un modelo de lenguaje externo ni mecanismo de atención autoregresiva. Esta configuración permite transcripciones rápidas y deterministas, adecuadas para pipelines de producción.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La exportación a ONNX la realiza istupakov siguiendo la guía de conversión de NeMo para modelos Conformer/FastConformer/Parakeet, con checkpoint `nvidia/parakeet-ctc-0.6b`. La versión INT8 se ofrece precuantizada para reducir el consumo de memoria.

## Capacidades

- Transcripción de audio a texto en inglés mediante decodificación CTC.
- Procesamiento de segmentos de audio de hasta aproximadamente 400 segundos (6.399.999 muestras a 16 kHz), sujeto a la memoria disponible.
- Integración con detección de actividad de voz (VAD) mediante `silero-vad` para transcribir grabaciones largas por segmentos con marcas de inicio y fin en segundos.
- Ejecución en múltiples backends según la variante de exportación: CPU, CUDA, TensorRT, WebGPU y MLX.
- Carga de variante cuantizada INT8 para entornos con restricciones de memoria.
- No dispone de capacidades de generación de texto libre, razonamiento, código, visión, tool calling ni agentes; su función es exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo procesa segmentos de hasta casi 400 segundos y, combinado con VAD, puede dividir grabaciones largas en fragmentos con marcas temporales de inicio y fin, facilitando la generación de actas o subtítulos.
- Subtitulado de vídeo en inglés: la inferencia en ONNX permite integrar la transcripción en pipelines de postproducción, generando subtítulos sincronizados a partir de las marcas de tiempo que devuelve el VAD.
- Atención al cliente con grabaciones: permite transcribir llamadas grabadas para su análisis posterior, búsqueda de palabras clave o auditoría de calidad, ejecutándose en CPU sin GPU dedicada.
- Procesamiento por lotes en servidores sin GPU: la variante INT8 y el soporte de CPU hacen viable transcribir grandes volúmenes de audio en infraestructura estándar, reduciendo costes frente a soluciones que requieren aceleradores.
- Aplicaciones de escritorio o navegador: las exportaciones compatibles con WebGPU y MLX permiten ejecutar la transcripción localmente en el cliente, útil para dictado o notas de voz sin enviar audio a la nube.
- Pipelines de datos para entrenamiento de modelos: la transcripción masiva de corpus de audio en inglés puede alimentar datasets de texto o sistemas de búsqueda sobre archivos de audio.
- Integración en sistemas de accesibilidad: transcripción en tiempo casi real de audio en inglés para generar texto en pantalla en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 3,1 GB y la variante INT8 reduce el consumo respecto a FP32.
- GPU recomendadas: no disponible; el modelo soporta aceleración CUDA, TensorRT, WebGPU y MLX según la variante de exportación.
- Cabe en GPU de consumo: sí, en principio, gracias a la variante INT8 y al tamaño de 0,6 B de parámetros, aunque no se especifican modelos concretos.
- Opciones de despliegue: `onnx-asr` (librería principal), con backends CPU, CUDA, TensorRT, WebGPU y MLX; VAD opcional mediante `silero-vad`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Parakeet CTC 0.6B ONNX (este) | 0,6 B | ~400 s por segmento | inglés | CC-BY-4.0 | ONNX |
| NVIDIA Parakeet CTC 0.6B (original) | 0,6 B | ~400 s por segmento | inglés | CC-BY-4.0 | NeMo |
| Whisper (variantes) | no disponible en la información | no disponible | multilingüe | no disponible | no disponible |

La comparativa con alternativas concretas no está disponible en la información proporcionada; el modelo original de NVIDIA es la referencia directa, del que esta versión es una exportación ONNX con cuantización INT8 opcional.

## Limitaciones y advertencias

- Solo soporta inglés; no transcribe otros idiomas.
- Al ser un modelo CTC sin modelo de lenguaje externo, puede presentar errores en palabras poco frecuentes o nombres propios.
- Riesgo de alucinación no aplica en el sentido de generación libre, pero sí puede producir transcripciones incorrectas en audio con ruido o solapamiento de voces.
- La longitud máxima de segmento (~400 s) está limitada por la memoria disponible; grabaciones más largas requieren VAD o segmentación manual.
- La licencia CC-BY-4.0 exige atribución; conviene revisar los términos para uso comercial.
- La cuantización INT8 puede degradar ligeramente la precisión respecto a FP32.
- El modelo está pensado para ASR; no debe usarse para tareas de generación, razonamiento o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/parakeet-ctc-0.6b-onnx
- Modelo base: https://huggingface.co/nvidia/parakeet-ctc-0.6b
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Guía de instalación y aceleración: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Guía de conversión NeMo a ONNX: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-conformerfastconformerparakeet
