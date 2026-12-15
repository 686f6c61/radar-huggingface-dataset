# istupakov/gigaam-v2-onnx

## Resumen

GigaAM v2 ONNX es una exportación a formato ONNX del modelo de reconocimiento automático del habla (ASR) GigaAM v2, desarrollado originalmente por Salute Developers (Sber) y empaquetado por el usuario istupakov para su uso con la librería `onnx-asr`. El modelo realiza transcripción de voz en ruso con dos variantes de decodificación: CTC y RNN-T, lo que permite elegir entre simplicidad y precisión según el caso de uso.

La relevancia de esta ficha radica en que ofrece una alternativa lista para producción de un modelo ASR ruso de calidad, ejecutable en CPU, CUDA, TensorRT, WebGPU o MLX sin necesidad de framework de deep learning completo, gracias al formato ONNX. El repositorio ocupa 2,3 GB e incluye pesos en FP32 y exportaciones cuantizadas a INT8.

La arquitectura subyacente corresponde a GigaAM v2 (Conformer/Transducer según la documentación del proyecto original), aunque la model card no detalla el número de parámetros ni los datos de entrenamiento. La licencia MIT facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GigaAM v2 (modelo ASR; detalles de arquitectura interna no disponibles en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 3.199.999 muestras a 16 kHz por segmento (aproximadamente 200 segundos de audio) |
| Tipos de cuantizacion | FP32 (por defecto) e INT8 pre-cuantizado |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Variantes de decodificacion | CTC (`gigaam-v2-ctc`) y RNN-T (`gigaam-v2-rnnt`) |
| Libreria | onnx-asr |
| Tamano del repositorio | 2,3 GB |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX del proyecto GigaAM v2 de Salute Developers, generada con el exportador oficial de GigaAM y empaquetada para `onnx-asr`. La model card no proporciona detalles sobre la arquitectura interna (número de capas, dimensión de embeddings, tipo de encoder), el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO.

La innovación técnica destacable en esta distribución es la doble opción de decodificación: CTC, más rápida y sencilla, y RNN-T, habitualmente más precisa en transcripción continua. Ambas variantes están disponibles en FP32 e INT8. El encoder admite segmentos de audio de hasta casi 200 segundos a 16 kHz, y para grabaciones más largas se recomienda combinar el modelo con un VAD (por ejemplo, Silero VAD) para segmentar y obtener marcas temporales de inicio y fin.

## Capacidades

- Reconocimiento automático del habla en ruso con dos modos de decodificación (CTC y RNN-T).
- Transcripción de audio de hasta aproximadamente 200 segundos por segmento sin segmentación previa.
- Integración con VAD para transcripción de grabaciones largas con marcas temporales (inicio y fin en segundos).
- Ejecución en múltiples backends: CPU, CUDA, TensorRT, WebGPU y MLX (disponibilidad según variante de exportación).
- Cuantización INT8 pre-empaquetada para reducir huella de memoria y acelerar inferencia.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- Capacidad multilingüe limitada al ruso.

## Casos de uso

- Transcripción de reuniones y llamadas en ruso: el modelo puede procesar segmentos de hasta casi 200 segundos directamente, y con un VAD integrado (Silero VAD) segmentar grabaciones largas y devolver marcas temporales por intervención, lo que facilita la generación de actas o subtítulos.
- Subtitulado automático de vídeo en ruso: la variante RNN-T ofrece mayor precisión en habla continua, y la salida por segmentos con timestamps permite alinear los subtítulos con la línea de tiempo del vídeo.
- Atención al cliente y análisis de calidad: transcripción de grabaciones de call center para alimentar sistemas de análisis de sentimiento, detección de incidencias o cumplimiento normativo, ejecutándose en CPU con la variante INT8 para reducir costes de infraestructura.
- Integración en aplicaciones de escritorio o navegador: al estar en formato ONNX con soporte de WebGPU y MLX, puede desplegarse en clientes ligeros sin servidor GPU dedicado, por ejemplo en herramientas de dictado o notas de voz.
- Procesamiento por lotes de archivos de audio en pipelines de datos: la librería `onnx-asr` permite cargar el modelo con `load_model("gigaam-v2-ctc")` y transcribir ficheros WAV de forma programática, adecuado para indexación de archivos de audio o generación de corpus.
- Sistemas de accesibilidad para personas con discapacidad auditiva: transcripción en tiempo casi real de conversaciones en ruso en entornos con recursos limitados (CPU o GPU consumer), gracias a las variantes cuantizadas INT8.
- Investigación en ASR para ruso: como baseline reproducible y de licencia MIT, útil para comparar técnicas de decodificación (CTC frente a RNN-T) o para fine-tuning sobre dominios específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 2,3 GB, por lo que la variante FP32 requerirá del orden de 1-2 GB de memoria en inferencia y la INT8 aproximadamente la mitad, aunque estos valores son estimaciones y no cifras publicadas.
- GPU recomendadas: no disponibles en la model card. El modelo soporta aceleración por CUDA, TensorRT, WebGPU y MLX según la variante de exportación.
- Compatibilidad con GPU consumer: sí, es plausible en GPU consumer (por ejemplo, RTX 3060 o superiores) dado el tamaño moderado del modelo, aunque no hay cifras oficiales de VRAM.
- Opciones de despliegue: `onnx-asr` (con backends CPU, CUDA, TensorRT, WebGPU y MLX); también es posible usar ONNX Runtime directamente.
- Latencia y throughput: no disponibles en la información proporcionada.
- Segmentación: para audio largo, combinar con Silero VAD mediante `model.with_vad(vad)`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM v2 ONNX (este) | no disponible | Hasta ~200 s por segmento | Ruso | MIT | Hugging Face (istupakov/gigaam-v2-onnx) |
| GigaAM v2 original (Salute Developers) | no disponible | no disponible | Ruso | no disponible en esta ficha | GitHub salute-developers/GigaAM |
| Whisper (OpenAI, familia) | no disponible en esta ficha | 30 s por ventana | Multilingüe | MIT (según variante) | Hugging Face / OpenAI |
| Silero VAD | no disponible | Segmentación de voz | Independiente del idioma | no disponible en esta ficha | onnx-asr / Hugging Face |

Nota: los datos de modelos comparables no proceden de la información proporcionada en esta búsqueda y se incluyen solo como referencia de categoría; verificar sus especificaciones en sus respectivas fichas.

## Limitaciones y advertencias

- El modelo solo soporta ruso; no es adecuado para otros idiomas.
- No se han publicado benchmarks oficiales en la información disponible, por lo que el rendimiento real frente a alternativas debe validarse empíricamente.
- La longitud máxima por segmento es de aproximadamente 200 segundos a 16 kHz; grabaciones más largas requieren VAD o segmentación manual.
- La memoria disponible puede obligar a usar segmentos más cortos que el máximo teórico.
- La cuantización INT8 puede degradar ligeramente la precisión respecto a FP32; no hay cifras publicadas de dicha degradación.
- Riesgo de alucinación en ASR: en audio con ruido, música o silencios prolongados, los modelos ASR pueden generar texto espurio; se recomienda combinar con VAD y validación posterior.
- Sesgos: no se documentan sesgos específicos, pero al entrenarse presumiblemente con datos en ruso, el rendimiento puede variar según acento, dialecto o dominio.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; revisar las obligaciones de la licencia del proyecto GigaAM original por si hubiera condiciones adicionales no reflejadas en esta model card.
- La model card no detalla la arquitectura interna ni el proceso de entrenamiento, lo que limita la reproducibilidad y el análisis técnico en profundidad.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/gigaam-v2-onnx
- Proyecto GigaAM (Salute Developers): https://github.com/salute-developers/GigaAM#gigaam-overview
- Exportador ONNX oficial de GigaAM: https://github.com/salute-developers/GigaAM#onnx-export-and-inference
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Guía de uso de onnx-asr: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
