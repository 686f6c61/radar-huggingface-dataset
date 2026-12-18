# istupakov/canary-1b-flash-onnx

## Resumen

Canary 1B Flash ONNX es la exportación a formato ONNX del modelo NVIDIA Canary 1B Flash, realizada por el desarrollador istupakov para su uso con la librería onnx-asr. Se trata de un modelo de reconocimiento automático del habla (ASR) y traducción automática del habla (AST) de arquitectura NeMo Conformer con decodificador AED (Attention Encoder-Decoder), diseñado originalmente por NVIDIA.

El modelo transcribe audio en inglés, francés, alemán y español, y traduce voz entre el inglés y cada uno de los otros tres idiomas. Su relevancia radica en que ofrece una alternativa de inferencia local y ligera mediante ONNX Runtime, con soporte para cuantización INT8 y FP16 mixta, lo que permite desplegarlo en CPU o GPU sin depender de frameworks pesados como NeMo o PyTorch.

La exportación añade funcionalidades prácticas como marcas de tiempo a nivel de token en pasos de 80 ms, integración con VAD (detección de actividad de voz) para grabaciones largas de hasta 399 segundos por segmento, y caché KV en el decodificador para acelerar la generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer AED (Attention Encoder-Decoder) |
| Parametros totales | no disponible (el nombre indica 1B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 399 segundos de audio por segmento |
| Tipos de cuantizacion | FP32 (por defecto), INT8, FP16 mixta |
| Idiomas soportados | en, de, es, fr |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX |
| Libreria | onnx-asr |
| Tamano del repo | 11.1 GB |
| Modelo base | nvidia/canary-1b-flash |

## Arquitectura y entrenamiento

El modelo subyacente, NVIDIA Canary 1B Flash, emplea una arquitectura NeMo Conformer con decodificador AED (Attention Encoder-Decoder). El encoder Conformer procesa la señal de audio y el decodificador autoregresivo genera la transcripción o traducción. La exportación ONNX mantiene esta estructura y añade caché KV en el decodificador para reducir el coste computacional durante la generación.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La versión de diciembre de 2026 introduce una cuantización INT8 mejorada, soporte FP16 mixto (FP16 para embeddings del encoder y caché KV del decodificador) y la mencionada caché KV.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés, francés, alemán y español.
- Traducción automática del habla (AST) entre inglés y francés, alemán o español.
- Marcas de tiempo a nivel de token con precisión de 80 ms (predicción de límites de palabra).
- Control de puntuación y mayúsculas mediante el parámetro `pnc`.
- Integración con VAD (Silero VAD) para segmentar grabaciones largas.
- Procesamiento de segmentos de audio de hasta 399 segundos.
- Inferencia en CPU, CUDA, TensorRT, WebGPU y MLX según el proveedor de ejecución disponible.
- Decodificación con caché KV para mejorar el rendimiento.

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo puede transcribir audio en cuatro idiomas con marcas de tiempo por token, lo que facilita la generación de subtítulos y actas alineadas temporalmente.
- Subtitulado automático de vídeo: las marcas de tiempo en pasos de 80 ms permiten sincronizar subtítulos con la pista de audio en flujos de postproducción.
- Traducción de voz en atención al cliente: con soporte AST entre inglés y francés, alemán o español, puede traducir llamadas o mensajes de voz en tiempo casi real.
- Procesamiento de grabaciones largas: mediante la integración con Silero VAD, se pueden segmentar audios extensos y transcribir cada fragmento de voz con sus tiempos de inicio y fin.
- Despliegue en dispositivos sin GPU: la cuantización INT8 y el formato ONNX permiten ejecutar la inferencia en CPU con un consumo de memoria reducido, adecuado para servidores sin acelerador.
- Pipeline de accesibilidad: generación de transcripciones y traducciones para contenidos audiovisuales en aplicaciones de accesibilidad, aprovechando la licencia CC-BY-4.0 para uso comercial con atribución.
- Integración en aplicaciones web: el soporte de WebGPU en onnx-asr permite ejecutar el modelo directamente en el navegador para transcripción local sin enviar audio a servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 11.1 GB en FP32, por lo que la inferencia en FP32 requiere aproximadamente esa cantidad de memoria, mientras que INT8 reduce el tamaño significativamente y FP16 mixta se sitúa entre ambos.
- GPU recomendadas: no se especifican modelos concretos; el modelo soporta CUDA, TensorRT, WebGPU y MLX como proveedores de ejecución.
- Cabe en GPU consumer: sí, especialmente en cuantización INT8 o FP16 mixta, aunque no se detallan modelos concretos.
- Opciones de despliegue: onnx-asr (con proveedores CPU, CUDA, TensorRT, WebGPU, MLX), con soporte de cuantización FP32, INT8 y FP16 mixta.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Canary 1B Flash ONNX (este) | ~1B (según nombre) | hasta 399 s/segmento | en, de, es, fr | cc-by-4.0 | ONNX |
| nvidia/canary-1b-flash | ~1B | no disponible | en, de, es, fr | cc-by-4.0 | NeMo/PyTorch |
| istupakov/canary-1b-v2-onnx | no disponible | no disponible | no disponible | no disponible | ONNX |

La alternativa principal es el modelo original `nvidia/canary-1b-flash`, del que esta exportación deriva; la diferencia clave es el formato ONNX y las optimizaciones de cuantización y caché KV añadidas. Existe también una versión más reciente `istupakov/canary-1b-v2-onnx` indicada como `new_version` en la model card, cuyos detalles no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre cuatro idiomas (inglés, francés, alemán y español); no soporta otros.
- La traducción solo funciona entre inglés y los otros tres idiomas, no entre pares no ingleses.
- La traducción no devuelve marcas de tiempo de token.
- Solicitar marcas de tiempo modifica el prompt del decodificador y puede alterar el texto y la puntuación resultantes.
- Cada segmento está limitado a 399 segundos; grabaciones más largas requieren segmentación con VAD.
- El decodificador puede alcanzar su límite de tokens antes de finalizar el segmento.
- La memoria disponible puede obligar a usar segmentos más cortos.
- La cuantización FP16 requiere onnx-asr >= 0.14.0 y un proveedor de ejecución compatible.
- La licencia CC-BY-4.0 permite uso comercial pero exige atribución.
- No se dispone de datos sobre sesgos, tasa de alucinación ni rendimiento medido en benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/canary-1b-flash-onnx
- Modelo base: https://huggingface.co/nvidia/canary-1b-flash
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de conversión Canary: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-canary
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Versión anterior: https://huggingface.co/istupakov/canary-1b-flash-onnx/tree/onnx-asr-v0.13
- Nueva versión: https://huggingface.co/istupakov/canary-1b-v2-onnx
