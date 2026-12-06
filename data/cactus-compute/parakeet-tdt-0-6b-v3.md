# Cactus-Compute/parakeet-tdt-0.6b-v3

## Resumen

Parakeet TDT 0.6B v3 es un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por NVIDIA y adaptado por Cactus-Compute para su ejecución en dispositivos locales. Se trata de un fine-tune del checkpoint `nvidia/parakeet-tdt-0.6b-v3`, orientado explícitamente a la transcripción en vivo y a la inferencia on-device, incluyendo soporte para la NPU de Apple. Con 0,6 mil millones de parámetros, se posiciona en la franja de modelos ASR ligeros que pueden ejecutarse sin GPU dedicada.

La relevancia de esta variante radica en su empaquetado para despliegue local: el autor publica pesos en un repositorio de 13,4 GB con etiquetas que apuntan a transcripción, embeddings de voz y aceleración por NPU de Apple. Frente a soluciones ASR en la nube, este modelo permite procesar audio sin enviar datos a servidores externos, lo que resulta crítico para aplicaciones con requisitos de privacidad o con conectividad limitada.

La licencia CC-BY-4.0 facilita su uso comercial con atribución, y su naturaleza de fine-tune sobre un modelo base de NVIDIA proporciona una base técnica contrastada. La información pública disponible sobre el proceso de entrenamiento, los idiomas soportados y los benchmarks es escasa, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Parakeet TDT, token-and-duration transducer) |
| Parametros totales | 0,6 mil millones (0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (repositorio de 13,4 GB) |

## Arquitectura y entrenamiento

El modelo base `nvidia/parakeet-tdt-0.6b-v3` emplea la arquitectura TDT (token-and-duration transducer), un esquema de ASR que predice conjuntamente tokens de texto y su duración, lo que permite un alineamiento temporal más eficiente que los transductores clásicos y mejora la latencia en transcripción en streaming. El tamaño de 0,6B parámetros sitúa al modelo en un rango manejable para inferencia en hardware de consumo.

Cactus-Compute publica este checkpoint como un fine-tune del modelo de NVIDIA, con etiquetas que indican optimización para rendimiento on-device y transcripción en vivo, además de soporte para la NPU de Apple. No se dispone de información pública sobre el volumen de datos de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni las técnicas de alineación aplicadas en el fine-tune. Tampoco se detalla si se emplearon técnicas de destilación o decodificación especulativa.

## Capacidades

- Reconocimiento automático del habla (ASR) con salida de transcripción de audio.
- Generación de embeddings de voz (etiqueta `speech-embed`).
- Optimización para transcripción en vivo y en tiempo real.
- Inferencia on-device, con soporte declarado para la NPU de Apple.
- Adecuado para despliegue local sin dependencia de servicios en la nube.
- No se documentan capacidades de traducción, diarización de hablantes, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción de reuniones en local: el modelo puede procesar audio de reuniones directamente en el portátil del usuario, evitando enviar grabaciones confidenciales a servidores externos, gracias a su tamaño de 0,6B parámetros y su orientación on-device.
- Subtitulado en vivo de vídeo y streaming: su optimización para transcripción en tiempo real lo hace adecuado para generar subtítulos con baja latencia en aplicaciones de videoconferencia o retransmisión.
- Asistentes de voz sin conexión: integrado en aplicaciones de escritorio o móviles, permite dictado y comandos por voz en entornos sin conectividad, aprovechando la aceleración por NPU en equipos Apple.
- Indexación y búsqueda de archivos de audio: los embeddings de voz generados pueden alimentar sistemas de búsqueda semántica sobre grabaciones, facilitando la recuperación de fragmentos por contenido hablado.
- Documentación clínica o legal dictada: la transcripción local cumple con requisitos de privacidad en sectores regulados, al mantener el audio dentro del dispositivo.
- Accesibilidad: generación de subtítulos automáticos para personas con discapacidad auditiva en aplicaciones de escritorio, con procesamiento local que reduce costes operativos frente a APIs en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 0,6B parámetros, la inferencia en FP16 requeriría aproximadamente 1,2-1,5 GB de memoria, y en cuantizaciones de 8 bits o 4 bits podría reducirse por debajo de 1 GB, aunque estas cifras son estimaciones y no están confirmadas por el autor.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs de consumo como RTX 3060, RTX 4060 o superiores, así como en Apple Silicon con aceleración por NPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo, aunque no hay confirmación oficial.
- Opciones de despliegue: no disponible; el autor no documenta integraciones con vLLM, llama.cpp, Ollama o TGI. La etiqueta `apple-npu` sugiere soporte para el stack de Apple (Core ML o similar).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cactus-Compute/parakeet-tdt-0.6b-v3 | 0,6B | no disponible | CC-BY-4.0 | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6B | no disponible | no disponible | Hugging Face (modelo base) |
| Whisper large-v3 (OpenAI) | 1,55B | 30 s de audio por ventana | MIT | Hugging Face, ampliamente desplegado |
| Whisper small (OpenAI) | 244M | 30 s de audio por ventana | MIT | Hugging Face |

La comparación con Whisper es orientativa: Whisper es un modelo encoder-decoder con ventanas de 30 segundos, mientras que Parakeet TDT emplea un esquema transductor con predicción de duración. No se dispone de datos de rendimiento comparativo publicados para esta variante.

## Limitaciones y advertencias

- Información muy limitada: la model card no detalla idiomas soportados, datos de entrenamiento ni métricas de calidad, lo que dificulta evaluar su idoneidad en producción.
- Riesgo de alucinación en la transcripción: como todo modelo ASR, puede generar texto plausible en segmentos de audio ruidosos o ininteligibles.
- Sesgos desconocidos: al no publicarse la composición del dataset, no es posible evaluar sesgos por acento, dialecto o género.
- Cobertura lingüística incierta: no se confirma qué idiomas soporta el modelo, por lo que su uso multilingüe requiere validación empírica.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero exige citar adecuadamente al autor y conservar el aviso de licencia.
- Dependencia del modelo base: las limitaciones del checkpoint original de NVIDIA se heredan en este fine-tune.
- Sin garantías de soporte: el repositorio tiene pocas descargas y likes, y no se documenta mantenimiento activo ni roadmap.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cactus-Compute/parakeet-tdt-0.6b-v3
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Perfil del autor: https://huggingface.co/Cactus-Compute
