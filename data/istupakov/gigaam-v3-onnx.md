# istupakov/gigaam-v3-onnx

## Resumen

GigaAM v3 ONNX es una exportación al formato ONNX del modelo de reconocimiento automático del habla (ASR) GigaAM v3, desarrollado originalmente por el equipo de Sber (ai-sage). Esta versión, publicada por el usuario istupakov, empaqueta el modelo para su uso con la librería onnx-asr, lo que facilita su despliegue en entornos de producción sin depender de frameworks de aprendizaje profundo completos.

El modelo está especializado exclusivamente en ruso (idioma `ru`) y se ofrece en cuatro variantes: dos decodificadores (CTC y RNN-T) y dos modos de salida (texto crudo o end-to-end con puntuación y normalización de texto). Además, se incluye una cuantización INT8 precalculada para reducir los requisitos de memoria y latencia en CPU.

Su relevancia actual radica en que ofrece una alternativa ligera y portable para transcripción de voz en ruso, con licencia MIT, lo que permite uso comercial sin restricciones. El repositorio ocupa 4,5 GB e incluye los grafos FP32 generados con el exportador oficial de GigaAM, lo que garantiza fidelidad respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR base GigaAM v3; exportación ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; segmentación mediante VAD para grabaciones largas) |
| Tipos de cuantizacion | FP32 (por defecto) e INT8 (pre-cuantizado) |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base GigaAM v3 (número de capas, dimensión de atención, tipo de encoder). Lo que sí se especifica es que la exportación ONNX se generó con el exportador oficial de GigaAM y se empaquetó para onnx-asr. El modelo base es ai-sage/GigaAM-v3, un sistema ASR entrenado por Sber para ruso.

Se ofrecen dos cabeceras de decodificación: CTC (Connectionist Temporal Classification) y RNN-T (Recurrent Neural Network Transducer). Las variantes "e2e" añaden puntuación y normalización de texto sobre la salida del decodificador. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino supervisado.

## Capacidades

- Reconocimiento automático del habla en ruso, con dos decodificadores alternativos (CTC y RNN-T).
- Salida end-to-end con puntuación y normalización de texto en las variantes `e2e`.
- Integración con detección de actividad de voz (VAD) mediante Silero VAD para transcribir grabaciones largas y obtener marcas temporales de inicio y fin de cada segmento.
- Inferencia en CPU por defecto, con soporte opcional de aceleración por hardware (CUDA, TensorRT, WebGPU, MLX) según la variante de exportación.
- Cuantización INT8 precalculada para reducir requisitos de memoria.
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción de voz.

## Casos de uso

- Transcripción de reuniones y llamadas en ruso: el modelo convierte audio en texto con puntuación (variante e2e) y puede procesar grabaciones largas combinándolo con VAD para segmentar y temporizar cada intervención.
- Subtitulado automático de vídeo: la salida con marcas temporales por segmento (inicio y fin en segundos) permite generar subtítulos sincronizados sin post-procesado adicional.
- Atención al cliente y análisis de calidad: transcripción de grabaciones de call centers en ruso para su posterior análisis de sentimiento, cumplimiento o búsqueda de texto completo.
- Archivado y búsqueda de contenido audiovisual: convertir grandes volúmenes de audio a texto indexable, aprovechando la cuantización INT8 para reducir costes de cómputo en CPU.
- Despliegue en dispositivos sin GPU: al ser ONNX con variante INT8, puede ejecutarse en servidores CPU o entornos edge donde no hay aceleradores dedicados.
- Integración en pipelines de datos: la API de onnx-asr permite cargar el modelo con una línea de código y procesar lotes de archivos WAV dentro de flujos ETL o servicios backend.
- Prototipado rápido de aplicaciones de voz: la instalación vía `pip install "onnx-asr[cpu,hub]"` y la descarga automática desde Hugging Face facilitan pruebas sin infraestructura compleja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 4,5 GB, pero la inferencia carga solo la variante seleccionada. La versión INT8 reduce el uso de memoria frente a FP32.
- GPU recomendadas: no especificadas. El modelo funciona por defecto en CPU; la aceleración opcional admite CUDA, TensorRT, WebGPU y MLX según la variante.
- Cabe en GPU de consumo: sí, previsiblemente, dado que es un modelo ASR y no un LLM; sin embargo, no se proporcionan cifras concretas de VRAM.
- Opciones de despliegue: onnx-asr (CPU, CUDA, TensorRT, WebGPU, MLX), con soporte de VAD vía Silero VAD.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Formato | Licencia | Contexto / notas |
|---|---|---|---|---|
| GigaAM v3 ONNX (este) | Ruso | ONNX (FP32/INT8) | MIT | Variantes CTC y RNN-T, e2e con puntuación, VAD |
| Whisper (OpenAI) | Multilingüe | Varios (incl. ONNX) | MIT | Cobertura multilingüe amplia; no especializado en ruso |
| Vosk | Multilingüe | Varios | Apache 2.0 | Modelos ligeros para edge; precisión variable |
| Silero STT | Ruso y otros | ONNX/PyTorch | MIT | Enfoque ligero; no disponible comparación directa de precisión |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa de precisión entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo reconoce ruso; no soporta otros idiomas.
- Es un modelo ASR, no un modelo generativo: no realiza tool calling, razonamiento multi-paso ni otras tareas de lenguaje.
- No se han publicado métricas de precisión (WER) en la información disponible, por lo que el rendimiento real debe validarse en el dominio de uso.
- Las variantes sin "e2e" no incluyen puntuación ni normalización de texto; para producción con texto legible conviene usar las variantes e2e.
- La disponibilidad de aceleración por hardware depende de la variante de exportación concreta.
- Riesgo de errores en audio con ruido, acentos marcados o vocabulario especializado (nombres propios, términos técnicos), habitual en sistemas ASR.
- La licencia MIT permite uso comercial sin restricciones, pero conviene verificar la licencia del modelo base ai-sage/GigaAM-v3 por si hubiera condiciones adicionales.

## Enlaces

- [Hugging Face: istupakov/gigaam-v3-onnx](https://huggingface.co/istupakov/gigaam-v3-onnx)
- [Modelo base: ai-sage/GigaAM-v3](https://huggingface.co/ai-sage/GigaAM-v3)
- [Repositorio onnx-asr](https://github.com/istupakov/onnx-asr)
- [Documentación de onnx-asr: aceleración por hardware](https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration)
- [Guía de uso de onnx-asr](https://istupakov.github.io/onnx-asr/usage/)
- [Opciones de VAD en onnx-asr](https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection)
- [Exportador oficial ONNX de GigaAM (salute-developers)](https://github.com/salute-developers/GigaAM#onnx-export-and-inference)
