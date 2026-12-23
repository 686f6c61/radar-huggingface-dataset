# Lucasgitguy-co/Fleet-2

## Resumen

Fleet-2 es un modelo de reconocimiento automático del habla (ASR) de tipo speech-to-text, desarrollado por Lucasgitguy-co y basado en la arquitectura Cactus Whistle. Se distribuye como un modelo de aproximadamente 30 MB pensado para inferencia en dispositivo (on-device), y cubre ocho idiomas: inglés, alemán, francés, español, italiano, neerlandés, polaco y coreano. Es la segunda iteración de la familia Fleet, partiendo de Fleet-1 como checkpoint inicial.

El modelo se entrena mediante destilación a nivel de secuencia (sequence-level distillation) a partir de transcripciones generadas por openai/whisper-large-v3-turbo, de forma análoga a Distil-Whisper, aunque sin coincidencia de logits porque Whisper y Whistle emplean tokenizadores distintos. Incorpora audio nuevo de VoxPopuli (discurso parlamentario europeo) y Zeroth-Korean, además de clips de FLEURS heredados de Fleet-1.

Su relevancia actual radica en que ofrece ASR multilingüe en un tamaño muy reducido (30 MB), apto para despliegue en dispositivos con recursos limitados. No obstante, el propio autor advierte que la mejora frente a Fleet-1 no está demostrada de forma global: Fleet-2 supera a Fleet-1 en 4 de los 8 idiomas evaluados y puede regresar en otros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cactus Whistle (arquitectura de speech-to-text; detalles internos no disponibles) |
| Parametros totales | no disponible (tamano del modelo: ~30 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenado con clips de 12 s o menos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, de, fr, es, it, nl, pl, ko |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (tamano del repo: 0.0 GB) |

## Arquitectura y entrenamiento

Fleet-2 utiliza la arquitectura Cactus Whistle, una arquitectura orientada a reconocimiento del habla en dispositivo. El modelo parte de Lucasgitguy-co/Fleet-1 como checkpoint inicial, seleccionado por puntuación de validación entre el Whistle coreano de Sky-Kim y Fleet-1. Se emplea destilación a nivel de secuencia: el profesor (openai/whisper-large-v3-turbo) transcribe audio nuevo y Fleet-2 aprende de esas transcripciones. Dado que Whisper y Whistle usan tokenizadores diferentes, no se ajustaron logits.

Los datos de entrenamiento consisten en 4326 clips seleccionados de 6400 etiquetados por el profesor: 3014 clips nuevos de VoxPopuli y Zeroth-Korean, más 1312 clips de FLEURS procedentes del entrenamiento de Fleet-1. Todos los clips tienen 12 segundos o menos. La decodificación del profesor se realizó con idioma forzado, temperatura 0 y sin condicionamiento (el resto de detalles de decodificación no está disponible en la información proporcionada).

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en ocho idiomas: inglés, alemán, francés, español, italiano, neerlandés, polaco y coreano.
- Detección automática de idioma durante la inferencia (los benchmarks se ejecutaron con detección automática de idioma en el motor nativo Cactus).
- Inferencia en dispositivo: modelo de ~30 MB apto para entornos con recursos limitados.
- Procesamiento de clips cortos de hasta 12 segundos.
- Integración con un modelo de limpieza de texto: Fleet-Clean-0.36B encadena Fleet-2 con un etiquetador de palabras que elimina muletillas, repeticiones y falsos inicios, y corrige la puntuación (disponible también en GGUF).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo de lenguaje generativo).
- Capacidades de visión, audio generativo o modo thinking: no disponibles.

## Casos de uso

- Transcripción en dispositivo de notas de voz: Fleet-2 puede transcribir grabaciones cortas (hasta 12 s por clip) directamente en el dispositivo gracias a su tamaño de ~30 MB, sin necesidad de enviar audio a la nube, lo que resulta adecuado para aplicaciones de privacidad.
- Subtitulado de clips cortos multilingües: con soporte para ocho idiomas y detección automática de idioma, puede emplearse para generar subtítulos de fragmentos breves en aplicaciones de vídeo o redes sociales.
- Dictado por voz en aplicaciones móviles: su reducido tamaño permite integrarlo en apps de mensajería o productividad para dictado en inglés, español, francés, alemán, italiano, neerlandés, polaco o coreano.
- Transcripción de actas parlamentarias o discursos institucionales: entrenado con VoxPopuli, muestra buen rendimiento en el dominio de discurso parlamentario europeo (por ejemplo, 11,04 % WER en español y 18,36 % en alemán en clips de VoxPopuli), lo que lo hace adecuado para este tipo de contenido.
- Pipelines de limpieza de transcripciones: combinado con Fleet-Clean-0.36B, puede formar parte de un flujo que transcribe y posteriormente elimina muletillas, repeticiones y falsos inicios, y corrige la puntuación, útil para generar actas o documentos limpios.
- Sistemas de atención al cliente con reconocimiento de voz en el dispositivo: puede actuar como primer eslabón de un pipeline de voz a texto en dispositivos con poca memoria, transcribiendo consultas breves antes de pasarlas a un modelo de lenguaje.
- Evaluación e investigación en ASR de bajo coste: al ser un modelo pequeño con licencia Apache 2.0 y benchmarks públicos en FLEURS y VoxPopuli, sirve como línea base para experimentos de destilación y ASR multilingüe.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en FLEURS, 100 clips cortos de test por idioma, ejecutados en el motor nativo Cactus con detección automática de idioma. Menor es mejor. Whistle no tiene coreano.

| Idioma | Metrica | Whistle | Sky-Kim | Fleet-1 | Fleet-2 |
|---|---|---:|---:|---:|---:|
| en | WER | 13,86 % | 14,87 % | 14,39 % | 14,50 % |
| de | WER | 22,45 % | 22,71 % | 22,18 % | 22,02 % |
| fr | WER | 22,15 % | 25,73 % | 25,18 % | 24,93 % |
| es | WER | 11,83 % | 11,83 % | 11,93 % | 11,93 % |
| it | WER | 17,44 % | 16,60 % | 16,32 % | 16,66 % |
| nl | WER | 32,95 % | 29,39 % | 29,53 % | 30,06 % |
| pl | WER | 45,38 % | 43,68 % | 43,13 % | 41,62 % |
| ko | CER | n/a | 33,68 % | 52,35 % | 42,80 % |

Clips fuera de dominio (splits de test de VoxPopuli / Zeroth-Korean, 50 clips por idioma). El autor advierte que Fleet-2 se entrenó con otros clips de estos corpus, por lo que esta tabla muestra generalización dentro del corpus, no un test completamente independiente.

| Idioma | Fuente | Clips | Whistle | Sky-Kim | Fleet-1 | Fleet-2 |
|---|---|---:|---:|---:|---:|---:|
| en | VoxPopuli | 50 | 10,56 % | 12,69 % | 10,91 % | 11,98 % |
| de | VoxPopuli | 50 | 17,32 % | 19,66 % | 19,53 % | 18,36 % |
| fr | VoxPopuli | 50 | 13,06 % | 12,24 % | 12,04 % | 13,57 % |
| es | VoxPopuli | 50 | 9,99 % | 11,89 % | 11,70 % | 11,04 % |
| it | VoxPopuli | 50 | 34,45 % | 40,21 % | 38,22 % | 33,19 % |
| nl | VoxPopuli | 50 | 23,06 % | 23,29 % | 23,17 % | 22,95 % |
| pl | VoxPopuli | 50 | 22,02 % | 23,53 % | 22,98 % | 23,53 % |
| ko | Zeroth-Korean | 50 | n/a | 25,19 % | 15,65 % | 13,24 % |

El autor indica que Fleet-2 supera a Fleet-1 en 4 de 8 idiomas (de, fr, pl, ko) y que la mejora global frente a Fleet-1 no está demostrada. Los resultados provienen de clips de 12 s o menos y no constituyen puntuaciones completas de benchmark ni tests de significancia estadística.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un tamaño de modelo de ~30 MB, la huella de memoria es muy inferior a 1 GB.
- GPU recomendadas: no disponible; por su tamaño, es apto para CPU y dispositivos móviles, además de cualquier GPU consumer.
- Cabe en GPU consumer: sí, en cualquier GPU consumer (RTX 4090, etc.) y en hardware de bajo consumo.
- Opciones de despliegue: motor nativo Cactus (empleado en la evaluación); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / clips | Rendimiento (FLEURS en, WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fleet-2 | ~30 MB | clips de 12 s o menos | 14,50 % | Apache 2.0 | Hugging Face (Lucasgitguy-co/Fleet-2) |
| Fleet-1 | no disponible | clips de 12 s o menos | 14,39 % | Apache 2.0 (según base) | Hugging Face (Lucasgitguy-co/Fleet-1) |
| Sky-Kim (Whistle coreano) | no disponible | no disponible | 14,87 % | no disponible | Hugging Face (referenciado por el autor) |
| Whistle (Cactus) | no disponible | no disponible | 13,86 % | no disponible | no disponible |
| openai/whisper-large-v3-turbo (profesor) | no disponible | no disponible | no disponible | no disponible | Hugging Face (openai/whisper-large-v3-turbo) |

Fleet-2 se compara directamente con Fleet-1 (su predecesor), el Whistle coreano de Sky-Kim y el Whistle base de Cactus, todos evaluados en el mismo motor Cactus. En coreano (CER), Fleet-2 (42,80 %) mejora a Fleet-1 (52,35 %) pero queda por detrás de Sky-Kim (33,68 %).

## Limitaciones y advertencias

- La mejora frente a Fleet-1 no está demostrada: Fleet-2 gana en 4 de 8 idiomas y puede regresar en otros (por ejemplo, en italiano pasa de 16,32 % a 16,66 % WER en FLEURS).
- Los benchmarks provienen de clips cortos de 12 s o menos; la precisión en audio largo, ruidoso o conversacional no se ha medido.
- Los resultados no son puntuaciones completas de benchmark ni tests de significancia estadística.
- Los modelos upstream pueden haber visto datos de entrenamiento de FLEURS previamente, lo que podría inflar los resultados.
- La evaluación fuera de dominio (VoxPopuli / Zeroth-Korean) se realizó sobre corpus usados en entrenamiento, por lo que no es un test completamente independiente.
- En coreano, Fleet-2 queda por detrás de Sky-Kim (CER 42,80 % frente a 33,68 %).
- No se dispone de información sobre sesgos, riesgo de alucinación, rendimiento en audio largo o restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- El modelo está limitado a tareas de ASR; no soporta generación de texto, razonamiento, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Fleet-2
- Colección de reconocimiento del habla: https://huggingface.co/collections/Lucasgitguy-co/speech-recognition-6aef2dcbe0ea208136b0ddc9
- Fleet-Clean-0.36B: https://huggingface.co/Lucasgitguy-co/Fleet-Clean-0.36B
- Fleet-Clean-0.36B-GGUF: https://huggingface.co/Lucasgitguy-co/Fleet-Clean-0.36B-GGUF
- Modelo profesor (Whisper-large-v3-turbo): https://huggingface.co/openai/whisper-large-v3-turbo
- Modelo base Fleet-1: https://huggingface.co/Lucasgitguy-co/Fleet-1
