# mlx-community/ZONOS3-Small-nvfp4

## Resumen

ZONOS3-Small-nvfp4 es una conversión cuantizada para Apple Silicon del modelo ZONOS3-Small de Zyphra, publicada por la comunidad mlx-community. Se trata de un modelo de audio de tipo mezcla de expertos (MoE) con 61.000 millones de parámetros totales y 3,9B activos, capaz de sintetizar voz, clonar voces, transcribir, traducir voz, conversar sobre audio y generar efectos de sonido. La conversión mantiene los expertos en NVFP4 (4 bits calibrados por Zyphra) sin recuantizar y los pesos densos en bfloat16.

Su relevancia actual radica en que lleva un modelo de audio MoE de gran tamaño a equipos Mac con memoria unificada, algo impracticable en su versión original en bfloat16. La ventana de contexto, los datos de entrenamiento y los benchmarks no están documentados en la información disponible. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), modelo de audio multimodal (texto, voz, sonido) |
| Parametros totales | 61B (según model card); 13.435.233.216 según metadatos del Hub |
| Parametros activos | 3,9B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 en expertos (4 bits calibrados), bfloat16 en pesos densos |
| Idiomas soportados | Multilingüe (idiomas concretos no especificados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 40,4 GB) |

## Arquitectura y entrenamiento

La model card describe un modelo de audio con arquitectura de mezcla de expertos de 61B parámetros totales y 3,9B activos, que integra síntesis de voz, clonación de voz, reconocimiento automático del habla, traducción de voz, chat sobre audio y generación de sonidos. La conversión a MLX conserva los valores NVFP4 de los expertos calibrados por Zyphra sin recuantización y mantiene los pesos densos en bfloat16; el modelo base es Zyphra/ZONOS3-Small, revisión `80f532a0f8dbc597f04b5858cacd275b03902b6f`.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas concretas más allá de la cuantización NVFP4 calibrada de los expertos. En pruebas en un M4 Pro de 64 GB, frente al código de referencia de Zyphra con pesos densos en float32, los logits difieren como máximo 0,0006; en bfloat16, la elección principal coincide en el 95,6% de las predicciones de audio y en el 100% de las de texto.

## Capacidades

- Síntesis de voz (text-to-speech) con control mediante instrucciones de estilo (`instruct="..."`) y pausas explícitas (`[pause:1.5]`).
- Clonación de voz a partir de referencias de 1 a 240 segundos; soporta diálogos con múltiples hablantes etiquetados.
- Reconocimiento automático del habla (transcripción de audio).
- Traducción de voz entre idiomas, con salida de texto.
- Chat sobre audio: preguntas y respuestas sobre contenido de clips.
- Generación de efectos de sonido a partir de descripciones textuales.
- Multilingüe (idiomas concretos no especificados).
- Streaming de audio (probado superficialmente según la model card).

## Casos de uso

- Audiolibros y narración: el modelo genera voz con control de estilo mediante `instruct` y pausas programables, adecuado para producir narraciones largas en local en Mac con 64 GB de memoria unificada.
- Clonación de voz con consentimiento: a partir de una referencia de 1 a 240 s, se puede replicar una voz autorizada para doblaje o locuciones personalizadas.
- Doblaje y traducción de contenido: la combinación de transcripción, traducción de voz y síntesis permite doblar clips de vídeo manteniendo la voz original.
- Diálogos multi-hablante: la etiquetación `[speaker:1] ... [speaker:2] ...` con varias referencias de audio permite generar conversaciones entre múltiples voces para prototipos de podcast o videojuegos.
- Accesibilidad: transcripción de grabaciones y generación de voz sintética para lectura de contenido en pantalla, ejecutándose en local.
- Efectos de sonido para producción audiovisual: `generate_sound` genera efectos descritos en texto (por ejemplo, lluvia sobre tejado de hojalata) de hasta 10 s, útil para prototipado rápido.
- Asistentes de audio con comprensión: el modo chat sobre audio permite interrogar grabaciones (reuniones, notas de voz) directamente desde una app local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se ejecutó ningún benchmark (WER, similitud de hablante).

| Prueba | Resultado |
|---|---|
| Diferencia máxima de logits frente a referencia (float32) | 0,0006 |
| Coincidencia de elección principal (bfloat16) | 95,6% audio / 100% texto |
| Velocidad de síntesis (M4 Pro 64 GB) | 0,75–0,85 s por segundo de audio en caliente; 1,1–2,6 s en primera ejecución, nueva voz clonada o diálogo |
| Memoria pico | ~41 GB |

## Requisitos de hardware

- Memoria: unos 41 GB de pico en inferencia según la model card; se recomienda cerrar otras aplicaciones grandes en un Mac de 64 GB.
- GPU recomendadas: Apple Silicon (probado en M4 Pro con 64 GB). No hay datos para GPUs NVIDIA u otras plataformas, ya que la conversión es específica de MLX.
- No cabe en consumer GPU convencionales de 24 GB (RTX 4090, etc.) por el tamaño del repo (40,4 GB) y el pico de memoria.
- Despliegue: librería `mlx-audio` (instalación desde la rama `zonos3-small` del repositorio de cguldogan, aún sin release). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,75–0,85 s por segundo de audio en caliente en M4 Pro; la primera ejecución y las voces nuevas tardan entre 1,1 y 2,6 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ZONOS3-Small-nvfp4 (este) | 61B totales / 3,9B activos | no disponible | Apache 2.0 | Cuantizado NVFP4 para MLX; probado en M4 Pro 64 GB |
| Zyphra/ZONOS3-Small (base) | 61B totales / 3,9B activos | no disponible | Apache 2.0 | Versión original de referencia; sin cuantizar |
| Otros modelos TTS de audio | no disponible | no disponible | no disponible | Sin datos en la información proporcionada |

No hay datos de benchmarks ni de otros modelos de audio comparables en la información disponible, por lo que la comparativa se limita a la relación con su modelo base.

## Limitaciones y advertencias

- No se han ejecutado benchmarks de calidad (WER, similitud de hablante); el rendimiento en producción no está verificado.
- Transcripción, traducción, chat, generación de sonido y streaming solo se probaron superficialmente según la model card.
- No incluye el normalizador de texto de Zyphra: los números pueden leerse de forma incorrecta si no se escriben como palabras.
- No soporta texto en streaming hacia una locución en curso, ni continuar audio existente, ni transcribir más de 300 s en una sola llamada.
- La instalación requiere una rama de git de `mlx-audio`, no una versión publicada, lo que implica riesgo de inestabilidad de la API.
- El consumo de memoria (~41 GB pico) limita su uso a equipos con memoria unificada alta; en Mac de 64 GB hay que evitar otras aplicaciones grandes.
- Solo funciona en Apple Silicon (MLX); no hay rutas de despliegue para GPUs NVIDIA ni servidores estándar.
- Riesgo de alucinación en transcripción y traducción no cuantificado.
- Sesgos lingüísticos y de voces no documentados; la clonación de voz exige consentimiento y puede tener implicaciones legales según la jurisdicción.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso de voces clonadas recae en el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/ZONOS3-Small-nvfp4
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Small
- Repositorio mlx-audio (rama zonos3-small): https://github.com/cguldogan/mlx-audio/tree/zonos3-small
