# istupakov/canary-180m-flash-onnx

## Resumen

Canary 180M Flash ONNX es la exportación al formato ONNX del modelo de reconocimiento automático del habla NVIDIA Canary 180M Flash, publicada por el desarrollador independiente istupakov para su uso con la librería onnx-asr. El modelo original lo desarrolla NVIDIA y esta exportación facilita su despliegue en entornos de inferencia ligeros sin depender del stack NeMo completo.

El modelo resuelve dos tareas: transcripción de voz a texto (ASR) en inglés, alemán, español y francés, y traducción de voz entre el inglés y cada uno de los otros tres idiomas. Con 180 millones de parámetros, está pensado para escenarios donde el coste computacional y la latencia importan más que la precisión máxima de modelos de mayor tamaño.

La relevancia actual de esta ficha radica en su empaquetado ONNX, que permite ejecutar el modelo en CPU, CUDA, TensorRT, WebGPU o MLX según la variante de exportación, además de ofrecer una versión cuantizada INT8. El repositorio ocupa aproximadamente 1 GB e incluye los pesos en FP32 por defecto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NeMo Conformer AED (attention encoder-decoder), según el tag onnx-asr |
| Parámetros totales | 180M (según el nombre del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP32 (por defecto) e INT8 (pre-cuantizado) |
| Idiomas soportados | en, de, es, fr |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX |
| Tamaño del repositorio | 1.0 GB |
| Modelo base | nvidia/canary-180m-flash |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base NVIDIA Canary 180M Flash, un sistema de tipo Conformer AED (attention encoder-decoder) orientado a tareas de ASR y traducción de voz. La exportación mantiene el comportamiento del checkpoint original de NVIDIA y se distribuye como grafo ONNX para su ejecución con onnx-asr.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo original. Tampoco se documentan innovaciones técnicas específicas más allá de la propia arquitectura Conformer AED y del proceso de exportación a ONNX descrito en la guía de conversión de onnx-asr para checkpoints NeMo Canary.

## Capacidades

- Transcripción de voz a texto en inglés, alemán, español y francés.
- Traducción de voz entre el inglés y cada uno de los otros tres idiomas (por ejemplo, audio en inglés a texto en francés).
- Control opcional de puntuación y capitalización mediante el parámetro `pnc=False`.
- Integración con detección de actividad de voz (VAD) mediante Silero VAD para transcribir grabaciones largas y obtener marcas temporales de inicio y fin de cada segmento.
- Ejecución sobre distintas aceleraciones hardware: CPU, CUDA, TensorRT, WebGPU y MLX, según la variante de exportación disponible.
- Carga de una versión cuantizada INT8 mediante el parámetro `quantization="int8"`.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio más allá del pipeline ASR/traducción descrito.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo convierte audio en texto en cuatro idiomas y, combinado con Silero VAD, segmenta grabaciones largas con marcas temporales, lo que facilita la generación de actas con minutado.
- Subtitulado multilingüe: permite generar subtítulos en inglés, alemán, español y francés, e incluso traducir audio en inglés a subtítulos en francés, alemán o español con una sola pasada.
- Atención al cliente automatizada: transcripción de llamadas o mensajes de voz en los cuatro idiomas soportados para alimentar sistemas de análisis o CRM, con un coste computacional bajo gracias a sus 180M de parámetros.
- Despliegue en el navegador o en el borde: la variante WebGPU y el formato ONNX permiten ejecutar la transcripción en cliente sin enviar audio a servidores externos, útil para aplicaciones de privacidad.
- Procesamiento por lotes en CPU: la versión INT8 y el soporte de onnx-asr en CPU permiten transcribir grandes volúmenes de audio en servidores sin GPU, reduciendo costes de infraestructura.
- Investigación en ASR y traducción de voz: sirve como línea base ligera para experimentos de reconocimiento y traducción de voz en cuatro idiomas, con licencia CC-BY-4.0 que facilita su reutilización.
- Aplicaciones de accesibilidad: transcripción en tiempo real de conversaciones o contenido audiovisual en dispositivos de gama media gracias al reducido tamaño del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 180M de parámetros, el modelo FP32 ocupa del orden de cientos de MB y la variante INT8 aproximadamente la mitad, aunque no se confirman cifras exactas en la información proporcionada.
- GPU recomendadas: no se especifican modelos concretos; el soporte documentado incluye CUDA, TensorRT, WebGPU y MLX, además de CPU.
- ¿Cabe en GPU de consumo? Sí, por su tamaño reducido (180M de parámetros) es apto para GPU de consumo, aunque no se detallan modelos concretos.
- Opciones de despliegue: onnx-asr (con extra `[cpu,hub]`), con aceleración opcional vía CUDA, TensorRT, WebGPU o MLX; también es posible usar el grafo ONNX con otros runtimes compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Traducción de voz |
|---|---|---|---|---|---|
| istupakov/canary-180m-flash-onnx | 180M | en, de, es, fr | ONNX | cc-by-4.0 | Sí (en↔de/es/fr) |
| nvidia/canary-180m-flash | 180M | en, de, es, fr | NeMo (checkpoint) | no disponible en la información | Sí |
| Whisper small (referencia) | ~244M | multilingüe | múltiples | MIT (según versión) | Sí (traducción a inglés) |

La comparación con Whisper small se ofrece como referencia de categoría por tamaño, pero no se dispone en la información proporcionada de datos de rendimiento que permitan contrastar precisión entre ambos. No se han publicado benchmarks comparativos en la información disponible.

## Limitaciones y advertencias

- Solo cubre cuatro idiomas (inglés, alemán, español, francés); no se documenta soporte para otros.
- La traducción de voz está limitada al par inglés↔(alemán, español, francés); no se indica traducción directa entre los idiomas no ingleses.
- Al ser una exportación ONNX del modelo original, su comportamiento y posibles sesgos heredan los del checkpoint NVIDIA Canary 180M Flash, sobre los que no se aporta detalle en la información disponible.
- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR, especialmente en audio ruidoso o con acentos no representados en el entrenamiento; no se documentan métricas de robustez.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero conviene verificar las condiciones del modelo base de NVIDIA antes de un despliegue en producción.
- No se documentan limitaciones de longitud de contexto ni de duración máxima de audio; para grabaciones largas se recomienda usar VAD.
- La información sobre cuantización se limita a FP32 e INT8; no se detallan otras variantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/istupakov/canary-180m-flash-onnx
- Modelo base: https://huggingface.co/nvidia/canary-180m-flash
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Guía de uso de onnx-asr: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Aceleración hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de conversión de Canary: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-canary
