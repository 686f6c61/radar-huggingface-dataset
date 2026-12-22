# hspatel/vantage-transcribepsy2-0.6b-onnx

## Resumen

Vantage-transcribepsy2-0.6b-onnx es un espejo (mirror) no modificado del modelo konstbet/transcribepsy2-0.6b-onnx, publicado por el usuario hspatel en Hugging Face. Se trata de un export a formato ONNX de TranscribePsy2 0.6B, un modelo de reconocimiento automático del habla (ASR) desarrollado por Tether Data y afinado a partir de NVIDIA Parakeet TDT 0.6B v3. El repositorio incluye solo parte de los ficheros del modelo original y su función principal es servir como espejo de descarga.

El modelo resuelve la tarea de transcripción de audio a texto con un tamaño de 0,6 mil millones de parámetros, lo que lo sitúa en la categoría de modelos ASR ligeros desplegables en entornos con recursos limitados. Su relevancia radica en que el formato ONNX facilita la inferencia en producción mediante runtimes como ONNX Runtime, sin depender de frameworks de deep learning completos.

Al tratarse de un espejo de un export de terceros, la documentación técnica detallada (arquitectura exacta, datos de entrenamiento, idiomas) no está incluida en este repositorio y debe consultarse en la model card del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR derivado de NVIDIA Parakeet TDT 0.6B v3) |
| Parametros totales | 0,6B (según el nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (export ONNX; el tag indica quantized en el modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (modelo base NVIDIA Parakeet-TDT-0.6B-v3 bajo CC BY 4.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible indica que el modelo subyacente es TranscribePsy2 0.6B, desarrollado por Tether Data (qvac/TranscribePsy2-0.6B) y afinado a partir de NVIDIA Parakeet TDT 0.6B v3. Parakeet TDT es una familia de modelos de reconocimiento automático del habla de NVIDIA basada en arquitectura Transformer con decodificación Token-and-Duration Transducer (TDT), que predice simultáneamente tokens y duraciones para mejorar la eficiencia de la decodificación. No se dispone en este repositorio de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El export a ONNX fue realizado por el usuario konstbet. El repositorio de hspatel es un espejo no modificado de ese export, fijado al commit `f464ed316a591c1dcc328594f9ba8ebc0cb6e82b`, que incluye solo algunos de los ficheros del modelo original. No se documentan innovaciones técnicas adicionales específicas de esta versión.

## Capacidades

- Transcripción de audio a texto (ASR), tarea principal del modelo.
- Decodificación Token-and-Duration Transducer (TDT) heredada de la arquitectura Parakeet, orientada a eficiencia en inferencia.
- Ejecución mediante ONNX Runtime, lo que permite despliegue en múltiples plataformas (CPU, GPU, edge).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo de lenguaje generativo general).
- Capacidades multilingües: no disponibles en la información del repositorio.
- Modo de razonamiento (etiquetas think), visión o audio generativo: no disponible.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo convierte audio grabado en texto para generar actas o búsquedas posteriores, aprovechando su tamaño reducido para ejecutarse en servidores modestos o incluso en local.
- Subtitulado automático de vídeo: integrado en un pipeline de procesamiento de medios, el modelo genera transcripciones que se sincronizan como subtítulos, con la ventaja de que el formato ONNX permite desplegarlo en infraestructura sin GPUs dedicadas.
- Atención al cliente con análisis de llamadas: permite transcribir grabaciones de centros de contacto para análisis de calidad, detección de palabras clave o cumplimiento normativo, ejecutándose en lote sobre CPU.
- Accesibilidad para personas con discapacidad auditiva: transcripción en tiempo casi real de audio ambiente o de aplicaciones de videoconferencia en dispositivos con recursos limitados.
- Indexación y búsqueda de archivos de audio: transcripción masiva de podcasts, entrevistas o archivos históricos para habilitar búsqueda por texto sobre el contenido hablado.
- Aplicaciones de dictado en edge: despliegue en dispositivos embebidos o móviles mediante ONNX Runtime, aprovechando el tamaño de 0,6B parámetros para dictado offline sin conexión.
- Pipeline de datos para entrenamiento de otros modelos: generación de transcripciones a gran escala que alimenten datasets de texto o sistemas de análisis posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,6B parámetros en precisión FP16 se estiman aproximadamente 1,2-1,5 GB de memoria, y en cuantizaciones de 8 bits alrededor de 0,6-0,8 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs consumer como RTX 3060, RTX 4060 o superiores, así como en GPUs de datacenter (A100, H100) para procesamiento en lote.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM, y también en CPU mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (principal, dado el formato), y potencialmente conversión a otros runtimes compatibles con ONNX. No se documenta soporte nativo de vLLM, llama.cpp, Ollama o TGI (no son aplicables a un modelo ASR ONNX).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hspatel/vantage-transcribepsy2-0.6b-onnx | 0,6B | no disponible | no disponible | Apache-2.0 | Espejo parcial en HF |
| konstbet/transcribepsy2-0.6b-onnx | 0,6B | no disponible | no disponible | Apache-2.0 | Original del export en HF |
| qvac/TranscribePsy2-0.6B | 0,6B | no disponible | no disponible | Apache-2.0 | Modelo de Tether Data |
| NVIDIA Parakeet-TDT-0.6B-v3 | 0,6B | no disponible | no disponible | CC BY 4.0 | Modelo base de NVIDIA |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un espejo parcial: solo incluye algunos de los ficheros del modelo original, por lo que puede no ser funcional de forma autónoma sin consultar el repositorio upstream.
- Es un export no oficial: NVIDIA y Tether no respaldan este export, según indica la propia model card.
- Licencia dual en la cadena de derivación: el modelo base NVIDIA Parakeet-TDT-0.6B-v3 está bajo CC BY 4.0, lo que impone obligaciones de atribución adicionales aunque el modelo derivado se publique como Apache-2.0.
- No se documentan idiomas soportados en este repositorio; debe verificarse en la model card original antes de usarlo en producción multilingüe.
- Riesgo de alucinación en transcripción: como todo modelo ASR, puede generar texto plausible pero incorrecto en audio con ruido, acentos no vistos o vocabulario especializado; no hay datos publicados sobre tasas de error (WER).
- No es un modelo de lenguaje generativo: no soporta instrucciones, tool calling ni razonamiento; su único uso previsto es ASR.
- Sin datos de benchmarks ni de latencia: no se puede evaluar su calidad frente a alternativas sin pruebas propias.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso o validación.

## Enlaces

- Repositorio del espejo: https://huggingface.co/hspatel/vantage-transcribepsy2-0.6b-onnx
- Modelo original del export: https://huggingface.co/konstbet/transcribepsy2-0.6b-onnx
- Modelo de Tether Data (referenciado): qvac/TranscribePsy2-0.6B
- Modelo base de NVIDIA (referenciado): NVIDIA Parakeet-TDT-0.6B-v3
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
