# ExclusiveMoviesOfficial/silma-tts

## Resumen

SILMA TTS v1 es un modelo de síntesis de voz (text-to-speech) bilingüe árabe-inglés de 150 millones de parámetros desarrollado por SILMA AI. Está construido sobre la arquitectura de difusión de F5-TTS y fue preentrenado desde cero con decenas de miles de horas de datos públicos y propietarios. El modelo resuelve la generación de voz de alta fidelidad con clonación instantánea a partir de menos de 8 segundos de audio de referencia, además de soporte nativo de árabe estándar moderno (Fusha/MSA) con diacritización completa (Tashkeel).

La ficha corresponde al repositorio `ExclusiveMoviesOfficial/silma-tts`, que es un espejo no modificado del modelo original `silma-ai/silma-tts` en la revisión `226dd7a65cadf51f9a6dbe3953fc89003b3844d5`. Según la model card, los archivos compartidos son idénticos byte a byte al origen (4 archivos comparados por SHA-256). El modelo es relevante por su tamaño reducido (150M parámetros), su baja latencia (RTF aproximado de 0,12 en una RTX 4090) y su licencia permisiva en el origen (Apache 2.0 para pesos, MIT para código), lo que lo hace apto para investigación y uso comercial.

No se dispone de información sobre la longitud de contexto, el número exacto de tokens de entrenamiento ni la composición detallada del dataset más allá de la mención a "decenas de miles de horas" de datos públicos y propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | F5-TTS (difusión), compatible con F5-TTS v1.1.7 |
| Parametros totales | 150 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | árabe (Fusha/MSA) e inglés |
| Licencia | Apache 2.0 (pesos) y MIT (código) según el origen; el repositorio espejo declara `proprietary-exclusive-movies-ltd` en metadatos, pero indica que su licencia no aplica a los pesos |
| Formato de pesos | shards de pesos con objetos LFS (formato exacto no disponible) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura F5-TTS, un sistema de síntesis de voz basado en difusión. La model card indica que es 100 % compatible con F5-TTS v1.1.7, por lo que se pueden reutilizar las herramientas y recursos de la comunidad de ese proyecto. Con 150M de parámetros, el modelo está diseñado para entornos de bajos recursos y aplicaciones en tiempo real.

El entrenamiento se realizó desde cero (pretraining from scratch) con decenas de miles de horas de datos públicos y propietarios de alta calidad. La model card no detalla el número exacto de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO. Sí se destaca el uso de NeMo Text Processing para la normalización de texto y el soporte completo de diacritización árabe (Tashkeel) para pronunciación precisa.

## Capacidades

- Generación de voz de alta fidelidad a partir de texto en inglés y árabe.
- Clonación instantánea de voz con menos de 8 segundos de audio de referencia.
- Soporte nativo de árabe Fusha/MSA con y sin diacríticos (Tashkeel).
- Normalización de texto mediante NeMo Text Processing.
- Inferencia de baja latencia orientada a aplicaciones en tiempo real (RTF aproximado de 0,12 en RTX 4090).
- Interfaz Python (`silma_tts.api.SilmaTTS`) y aplicación Gradio (`silma-tts-app`).
- Transcripción automática del audio de referencia si no se proporciona el texto de referencia.
- Compatibilidad con el ecosistema F5-TTS v1.1.7.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá del audio de referencia para clonación.

## Casos de uso

- Audiolibros y narración en árabe e inglés: el modelo genera voz natural en ambos idiomas con soporte de diacríticos árabes, lo que permite producir narraciones precisas sin revisión manual de pronunciación.
- Clonación de voz para doblaje: con menos de 8 segundos de audio de referencia se puede replicar una voz concreta para doblar contenido en árabe o inglés.
- Asistentes de voz en tiempo real: el RTF aproximado de 0,12 en una RTX 4090 permite integrar el modelo en pipelines de respuesta por voz con latencia baja.
- Sistemas de accesibilidad: conversión de texto a voz para lectores de pantalla y aplicaciones de accesibilidad en árabe Fusha, un idioma con menor cobertura en soluciones TTS comerciales.
- Generación de contenido para medios y publicidad: producción de locuciones en árabe e inglés con voces personalizadas para vídeos, anuncios y material formativo.
- Investigación en síntesis de voz: al ser compatible con F5-TTS v1.1.7 y tener licencia permisiva en el origen, sirve como base para experimentos de fine-tuning y evaluación de modelos de difusión para TTS.
- Atención al cliente automatizada con voz: generación de respuestas habladas en árabe e inglés dentro de flujos de IVR o chatbots de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo menciona el RTF aproximado de 0,12 en una RTX 4090 como métrica de rendimiento, sin tablas comparativas de MOS, WER u otras métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 150M de parámetros, la huella de pesos es de aproximadamente 0,6 GB en FP32 y alrededor de 0,3 GB en FP16, a lo que hay que sumar el coste del proceso de difusión y del códec de audio.
- GPU recomendadas: la model card cita una RTX 4090 para el RTF de 0,12. No se documentan requisitos para A100, H100 u otras GPU.
- GPU de consumo: por el tamaño del modelo (150M parámetros), es previsible que quepa en GPU de consumo con suficiente VRAM, aunque la model card no detalla modelos concretos.
- Opciones de despliegue: paquete `silma-tts` vía pip, instalación desde código fuente, aplicación Gradio (`silma-tts-app`) e integración con el ecosistema F5-TTS v1.1.7. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: RTF aproximado de 0,12 en RTX 4090; no se proporcionan cifras de throughput.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el propio modelo declara compatibilidad total con F5-TTS v1.1.7, que sería la alternativa directa de la misma arquitectura, pero no se han facilitado cifras comparativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SILMA TTS v1 | 150M | no disponible | Apache 2.0 (pesos) / MIT (código) en el origen | Hugging Face y GitHub |
| F5-TTS v1.1.7 | no disponible | no disponible | no disponible | GitHub (SWivid/F5-TTS) |
| Otros modelos TTS | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio es un espejo no oficial: EXCLUSIVE MOVIES LTD no entrenó, ajustó ni evaluó el modelo. Las afirmaciones de entrenamiento y rendimiento son de SILMA AI y deben verificarse en el repositorio original.
- Confusión de licencias: los metadatos del espejo declaran `license: other` con `proprietary-exclusive-movies-ltd`, mientras que la model card indica que los pesos son Apache 2.0 y el código MIT. Para uso comercial conviene consultar el repositorio origen y el archivo `MIRROR-NOTICE.md`.
- Riesgo de alucinación y artefactos de audio: no se documentan evaluaciones de calidad (MOS) ni de inteligibilidad (WER) que permitan acotar el riesgo en producción.
- Cobertura lingüística limitada a árabe Fusha/MSA e inglés; no se documenta soporte de dialectos árabes ni de otros idiomas.
- La clonación de voz plantea riesgos de uso indebido (suplantación, deepfakes); no se mencionan salvaguardas ni filtros en la model card.
- No se dispone de información sobre sesgos, longitud máxima de texto por inferencia ni comportamiento con entradas fuera de dominio.
- La ausencia de datos sobre cuantización y formatos de pesos limita la planificación de despliegues en hardware restringido.

## Enlaces

- Repositorio en Hugging Face (espejo): https://huggingface.co/ExclusiveMoviesOfficial/silma-tts
- Repositorio original: https://huggingface.co/silma-ai/silma-tts
- Aviso de espejo y procedencia: https://huggingface.co/ExclusiveMoviesOfficial/silma-tts/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
- Repositorio GitHub: https://github.com/SILMA-AI/silma-tts
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/silma-ai/silma-tts-v1-demo
- F5-TTS v1.1.7: https://github.com/SWivid/F5-TTS/releases/tag/1.1.7
- Página comercial de SILMA AI: https://silma.ai/arabic-text-to-speech
