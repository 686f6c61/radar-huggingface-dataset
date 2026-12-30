# LAfricaMobile/pulaar-V2

## Resumen
pulaar-V2 es un modelo de reconocimiento automático del habla (ASR) desarrollado por LAfricaMobile, especializado en la transcripción de audio en pulá (fula), una lengua de la familia atlántica hablada por más de 30 millones de personas en África Occidental. El modelo es un fine-tuning de abdouaziiz/fpulaar_v3 sobre el dataset abdouaziz/pul_V2 y se distribuye en la biblioteca transformers con pesos safetensors.

Con 241,7 millones de parámetros, está construido sobre la arquitectura Whisper de OpenAI y se clasifica dentro de la categoría de modelos de tamaño pequeño-medio para ASR. Su relevancia radica en que cubre un idioma con escasos recursos digitales y herramientas de voz disponibles, un nicho que las plataformas generalistas de reconocimiento del habla suelen ignorar o en el que rinden mal.

El modelo se publica bajo licencia Apache 2.0, pero el acceso está restringido (gated): los usuarios deben aceptar condiciones en Hugging Face antes de la descarga. Es un fine-tuning reciente (creado el 30 de diciembre de 2026) sin descargas ni likes registrados y sin validación verificada de sus resultados.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pulá (no declarados en metadatos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

Datos adicionales del Hub: tamaño del repo 1.0 GB, modelo base abdouaziiz/fpulaar_v3, dataset de entrenamiento abdouaziz/pul_V2, etiqueta generated_from_trainer y endpoints_compatible.

## Arquitectura y entrenamiento
pulaar-V2 emplea la arquitectura Whisper, un transformer encoder-decoder diseñado para reconocimiento automático del habla, con un total de 241,7 millones de parámetros. El modelo ha sido obtenido mediante fine-tuning de abdouaziiz/fpulaar_v3 sobre el dataset abdouaziz/pul_V2, lo que lo integra en una cadena de modelos especializados en pulá.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas de ajuste (RLHF, DPO) ni innovaciones técnicas específicas más allá de las propias de Whisper. Se indica que el modelo fue generado con el framework Trainer de Hugging Face. La model card no detalla la configuración del fine-tuning ni hiperparámetros.

## Capacidades
- Reconocimiento automático del habla (ASR) en pulá: transcribe audio a texto.
- Pipeline de transformers: se integra con la librería transformers y es compatible con inference endpoints.
- Generación de transcripciones compatibles con la API estándar de Whisper en transformers.
- Capacidad de integración en pipelines de ASR mediante la clase correspondiente.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión o audio adicionales más allá de la transcripción.
- No se documentan capacidades multilingües más allá del pulá.
- No se documentan modos especiales como thinking mode o visión.

## Casos de uso
- Transcripción de contenidos radiofónicos en pulá: el modelo puede convertir emisiones de radio en África Occidental a texto para su posterior análisis, archivado o indexación.
- Servicios de atención al ciudadano hablada: integración en aplicaciones de salud pública o agricultura donde usuarios de pulá necesiten transcripción de consultas, ya que proporciona ASR específico para su idioma.
- Subtitulado automático de vídeos para medios comunitarios: generar subtítulos en pulá a partir de audio en bruto, apoyando la accesibilidad y el acceso a información en su lengua.
- Documentación y preservación lingüística: convertir archivos de audio históricos en pulá a texto para corpus digitales de investigación.
- Integración en pipelines de procesamiento de llamadas: transcripción de grabaciones de servicio al cliente para análisis de calidad y generación de resúmenes posteriores.
- Procesamiento de audio educativo: generar transcripciones de clases o materiales didácticos en pulá para su uso en plataformas de e-learning.
- Análisis de redes sociales y medios: extracción de texto de mensajes de voz para monitorización de contenidos en comunidades de habla fula.

## Benchmarks y rendimiento
Datos declarados por el autor (no verificados):

| Tarea | Dataset | Métrica | Valor | Verificado |
|---|---|---|---|---|
| Automatic Speech Recognition | abdouaziz/pul_V2 | WER | 0.3605 (36,05 %) | No |

El WER de 36,05% es el único métrica reportada. No hay comparación con modelos alternativos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16: aproximadamente 0,5 GB de pesos (241,7 M de parámetros x 2 bytes) más overhead de activaciones; en la práctica puede ejecutarse con menos de 2 GB de VRAM.
- En cuantización FP32: aproximadamente 1 GB de pesos, también asequible en hardware modester.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; también funciona en CPU para cargas ligeras.
- Cabe en consumer GPU prácticamente desde modelos básicos, dado su tamaño.
- Opciones de despliegue: transformers, huggingface inference endpoints, VRAM reducida; también podría convertirse a ONNX o GGUF aunque no se documenta.
- Latencia y throughput estimados: no disponibles; dependen de la GPU y la longitud del audio.
- Requiere GPU solo si se necesita procesar audio en tiempo real; para transcripción offline es viable en CPU.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | ASR pulá | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LAfricaMobile/pulaar-V2 | 241,7 M | no disponible | Sí (WER 36,05% en pul_V2) | apache-2.0 | Gated en HF |
| abdouaziiz/fpulaar_v3 | no disponible | no disponible | Sí (modelo base) | no disponible | HF |
| Whisper small (OpenAI) | 244 M | no disponible | Multilingüe general, no específico de pulá | MIT | Público |
| Whisper base (OpenAI) | 74 M | no disponible | Multilingüe general, no específico de pulá | MIT | Público |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada. Whisper small es el más cercano en tamaño y arquitectura, mientras que los modelos base de OpenAI no están especializados en pulá.

## Limitaciones y advertencias
- WER de 36,05% sin verificar por terceros: una tasa de error alta, indicativa de margen de mejora en exactitud.
- No hay datos de sesgo ni evaluación en diferentes acentos o dominios de pulá.
- Riesgo de alucinación transcribiendo contenido en audio ruidoso o dominios no vistos.
- Idiomas soportados no declarados oficialmente; se asume únicamente pulá, sin garantía de manejo de otras lenguas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede complicar automatizaciones y uso en producción.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones adicionales del acceso gated.
- Modelo sin descargas ni validación comunitaria; sin feedback ni benchmarks independientes.
- Creado recientemente; no hay historial de mantenimiento ni hoja de ruta conocida.
- No se documenta el tamaño de contexto máximo en audio, lo que limita la planificación para audios largos.

## Enlaces
- Hugging Face: https://huggingface.co/LAfricaMobile/pulaar-V2
- Modelo base: https://huggingface.co/abdouaziiz/fpulaar_v3
- Dataset: https://huggingface.co/datasets/abdouaziz/pul_V2
- Repositorio de Whisper (arquitectura base): https://github.com/openai/whisper
