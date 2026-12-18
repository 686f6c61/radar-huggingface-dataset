# istupakov/parakeet-tdt-0.6b-v3-onnx

## Resumen

Parakeet TDT 0.6B v3 ONNX es la exportación a formato ONNX del modelo de reconocimiento automático del habla (ASR) NVIDIA Parakeet TDT 0.6B v3, realizada por el desarrollador istupakov para su uso con la librería `onnx-asr`. Se trata de un modelo NeMo Conformer con decodificación TDT (Token-and-Duration Transducer) de aproximadamente 600 millones de parámetros, diseñado para transcribir audio en 25 idiomas europeos con puntuación y capitalización automáticas.

El modelo resuelve la necesidad de transcripción de voz multilingüe en entornos de producción sin depender de infraestructura pesada de NVIDIA NeMo: al estar exportado a ONNX, puede ejecutarse en CPU, CUDA, TensorRT, WebGPU o MLX según el proveedor disponible. Su relevancia actual radica en que combina una arquitectura de vanguardia (Conformer + TDT) con un formato portable y cuantizable (FP32, FP16 e INT8), lo que facilita el despliegue en servidores, aplicaciones de escritorio y navegador.

La versión publicada en diciembre de 2026 mejora la precisión de transcripción e incorpora cuantización INT8 revisada y soporte mixto FP16. El repositorio ocupa 7,8 GB e incluye las distintas variantes de precisión. El modelo no permite selección manual de idioma: detecta el idioma automáticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer con decodificación TDT (Token-and-Duration Transducer) |
| Parametros totales | ~0,6 mil millones (0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Segmentos de audio de hasta 399 segundos; segmentación adicional mediante VAD |
| Tipos de cuantizacion | FP32 (por defecto), FP16 (mixto, para CUDA), INT8 (recomendado para CPU) |
| Idiomas soportados | 25 idiomas europeos: en, es, fr, de, bg, hr, cs, da, nl, et, fi, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, sv, ru, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (exportación para la librería onnx-asr) |

## Arquitectura y entrenamiento

El modelo subyacente es NVIDIA Parakeet TDT 0.6B v3, basado en una arquitectura NeMo Conformer (transformer convolucional) con cabecera de decodificación TDT. La decodificación TDT (Token-and-Duration Transducer) predice conjuntamente el token emitido y su duración, lo que permite un reconocimiento más eficiente que los transductores clásicos y elimina la necesidad de un modelo de lenguaje externo en la decodificación. La exportación a ONNX realizada por istupakov preserva la arquitectura y los pesos del modelo original, adaptándolos al formato y a las interfaces de `onnx-asr`.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo incorpora puntuación y capitalización automáticas en la salida y realiza detección automática de idioma (no admite selección manual). La versión de diciembre de 2026 incluye mejoras de precisión y una cuantización INT8 revisada, además de una exportación FP16 mixta que mantiene los tipos originales en entradas y salidas.

## Capacidades

- Reconocimiento automático del habla (ASR) en 25 idiomas europeos con detección automática de idioma.
- Puntuación y capitalización automáticas en la transcripción.
- Transcripción de grabaciones largas mediante segmentación (hasta 399 segundos por segmento) y soporte opcional de VAD (Voice Activity Detection) con marcas de inicio y fin en segundos.
- Ejecución en múltiples backends: CPU, CUDA, TensorRT, WebGPU y MLX, según la variante de exportación y el proveedor disponible.
- Cuantización configurable (FP32, FP16, INT8) para adaptar el modelo a distintos presupuestos de memoria y latencia.
- No soporta selección manual de idioma ni otras modalidades (visión, audio generativo, etc.).

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo puede procesar grabaciones de hasta 399 segundos por segmento y, combinado con Silero VAD, segmentar audio largo en intervenciones con marcas temporales de inicio y fin. Es adecuado por su precisión multilingüe y su capacidad de puntuación automática.
- Subtitulado y generación de actas: integrado en un pipeline que alimenta audio a `onnx-asr`, produce transcripciones con puntuación y capitalización listas para revisión humana o para generar subtítulos SRT.
- Atención al cliente y análisis de llamadas: al ejecutarse en CPU con cuantización INT8, permite desplegar transcripción en servidores sin GPU y procesar grandes volúmenes de llamadas para análisis de calidad o cumplimiento.
- Aplicaciones de escritorio y navegador: gracias a las exportaciones WebGPU y MLX, puede integrarse en aplicaciones cliente para dictado o búsqueda por voz sin depender de servicios en la nube.
- Accesibilidad: transcripción en tiempo real o diferida de contenido audiovisual para personas con discapacidad auditiva, con soporte para 25 idiomas europeos.
- Archivado y búsqueda de contenido hablado: transcripción masiva de podcasts, vídeos o archivos de audio para indexación y búsqueda textual posterior.
- Investigación lingüística y corpus: generación de transcripciones multilingües con marcas temporales para estudios comparativos entre idiomas europeos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~0,6B parámetros, la huella en FP32 ronda los 2,4 GB, en FP16 unos 1,2 GB y en INT8 aproximadamente 0,6 GB (estimación orientativa a partir del tamaño del modelo, no confirmada en la documentación).
- GPU recomendadas: no disponible en la información proporcionada. El modelo soporta CUDA y TensorRT, por lo que puede ejecutarse en GPUs NVIDIA compatibles.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM según la precisión elegida; no se especifican modelos concretos.
- Opciones de despliegue: `onnx-asr` (librería principal), con proveedores de ejecución CPU, CUDA, TensorRT, WebGPU y MLX. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a un modelo ASR).
- Latencia y throughput estimados: no disponibles.
- Memoria: la documentación advierte de que la memoria disponible puede requerir segmentos más cortos que los 399 segundos máximos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada para establecer una comparación cuantitativa con alternativas como Whisper o Canary. A nivel estructural, la información disponible solo permite señalar que este modelo se distingue por su formato ONNX portable, su licencia CC-BY-4.0 y su soporte de 25 idiomas europeos con decodificación TDT; no se han encontrado cifras comparativas verificables.

## Limitaciones y advertencias

- No permite selección manual de idioma: la detección es automática, lo que puede ser problemático en audio con múltiples idiomas o ruido.
- La longitud máxima por segmento es de 399 segundos; grabaciones más largas requieren segmentación previa (por ejemplo, con VAD) y la memoria disponible puede obligar a usar segmentos más cortos.
- Riesgo de alucinación en audio con ruido, silencios prolongados o habla solapada; no se documentan métricas de error (WER) en la información disponible.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario cumplir las condiciones de atribución al distribuir el modelo o sus derivados.
- El modelo es una exportación ONNX de un modelo NVIDIA; la precisión puede diferir ligeramente respecto al original en función de la cuantización elegida (INT8 puede degradar la precisión frente a FP32).
- No se documentan sesgos específicos ni limitaciones por idioma en la información proporcionada.
- Es un modelo exclusivamente ASR: no realiza traducción, diarización de hablantes ni otras tareas.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de instalación y aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso y VAD: https://istupakov.github.io/onnx-asr/usage/
- Guía de conversión desde NeMo: https://istupakov.github.io/onnx-asr/conversion/#nvidia-nemo-conformerfastconformerparakeet
- Versión anterior (onnx-asr-v0.13): https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx/tree/onnx-asr-v0.13
