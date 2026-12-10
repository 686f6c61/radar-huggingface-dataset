# ExclusiveMoviesOfficial/silma-tts

## Resumen

SILMA TTS v1 es un modelo de síntesis de voz (text-to-speech) bilingüe árabe/inglés desarrollado por SILMA AI. Con 150 millones de parámetros, está construido sobre la arquitectura de difusión F5-TTS y fue preentrenado desde cero con decenas de miles de horas de datos públicos y propietarios. El repositorio analizado es una recopia de los pesos originales publicada por EXCLUSIVE MOVIES LTD, que declara no haber entrenado, ajustado ni modificado el modelo; los ficheros de pesos son idénticos byte a byte a los del repositorio fuente.

El modelo resuelve la síntesis de voz de alta fidelidad con clonación instantánea de voz a partir de menos de 8 segundos de audio de referencia, y destaca por su soporte nativo de árabe con diacritización completa (tashkeel), lo que permite un control preciso de la pronunciación. Su tamaño reducido y su baja latencia (RTF aproximado de 0,12 en una RTX 4090) lo hacen adecuado para aplicaciones en tiempo real y entornos con recursos limitados.

La relevancia actual del modelo radica en su licencia Apache 2.0 para los pesos y MIT para el código, que permite uso comercial sin restricciones, y en su compatibilidad total con el ecosistema F5-TTS v1.1.7, lo que facilita el ajuste fino y la integración con herramientas comunitarias existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | F5-TTS v1 (modelo de difusión para TTS), compatible con F5-TTS v1.1.7 |
| Parametros totales | 150 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés y árabe (árabe fusha/MSA con soporte de tashkeel) |
| Licencia | Apache 2.0 (pesos) y MIT (código) |
| Formato de pesos | No disponible (repo de 2,6 GB; el autor menciona shards de pesos y vocabulario vocab.txt, sin detallar formato) |

## Arquitectura y entrenamiento

SILMA TTS v1 se basa en la arquitectura de difusión de F5-TTS, un enfoque de generación de voz que modela la síntesis como un proceso de eliminación de ruido iterativo. El modelo fue preentrenado desde cero (no es un ajuste fino de un modelo previo) utilizando decenas de miles de horas de datos de audio públicos y propietarios de alta calidad. La model card no detalla el número exacto de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Una innovación destacable es la inclusión de normalización de texto mediante NeMo Text Processing y el soporte completo de diacritización árabe (tashkeel), que permite generar pronunciaciones precisas según el contexto. El modelo es 100% compatible con F5-TTS v1.1.7, lo que significa que se puede reutilizar el ecosistema de herramientas de entrenamiento y ajuste fino de ese proyecto, incluyendo un script de ajuste fino parcheado que sobrescribe la configuración base de F5TTS_v1_Base.

## Capacidades

- Generación de voz de alta fidelidad a partir de texto en inglés y árabe.
- Clonación instantánea de voz con menos de 8 segundos de audio de referencia.
- Soporte de árabe fusha/MSA con diacritización completa (tashkeel) para control preciso de la pronunciación.
- Normalización de texto integrada mediante NeMo Text Processing.
- Baja latencia optimizada para aplicaciones en tiempo real (RTF aproximado de 0,12 en RTX 4090).
- Inferencia con o sin transcripción del audio de referencia (transcripción automática si se omite).
- Control de velocidad de habla mediante el parámetro `speed`.
- Interfaz Gradio para uso interactivo y API de Python para integración.
- No se mencionan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- **Atención al cliente automatizada en árabe e inglés**: el modelo puede generar respuestas de voz naturales en ambos idiomas con clonación de la voz corporativa a partir de una muestra corta, adecuado para sistemas de IVR y asistentes telefónicos gracias a su baja latencia.
- **Locución y doblaje de contenido multimedia**: con clonación instantánea de voz y soporte de tashkeel, se puede generar narración en árabe fusha para vídeos, audiolibros o cursos, manteniendo la voz del locutor original.
- **Accesibilidad y lectura de textos**: integración en aplicaciones de lectura en voz alta para personas con discapacidad visual, con la ventaja de un modelo ligero de 150M parámetros que puede ejecutarse en hardware modesto.
- **Generación de audio para asistentes de voz embebidos**: el tamaño reducido y el RTF bajo permiten desplegar el modelo en dispositivos con GPU de gama media o incluso en entornos con recursos limitados, generando respuestas de voz en tiempo real.
- **Prototipado rápido de interfaces de voz**: gracias a la compatibilidad con F5-TTS v1.1.7 y a la interfaz Gradio incluida, los equipos pueden iterar rápidamente en el diseño de experiencias de voz sin necesidad de infraestructura pesada.
- **Investigación en síntesis de voz árabe**: el modelo sirve como base para experimentos de ajuste fino en dialectos árabes o estilos de habla específicos, aprovechando el ecosistema de entrenamiento de F5-TTS y la licencia permisiva.
- **Localización de contenido educativo**: generación de material audio en árabe e inglés con pronunciación controlada mediante diacríticos, útil para plataformas de aprendizaje de idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita; con 150M parámetros, el modelo es ligero y probablemente quepa en GPUs de consumo con 4-8 GB de VRAM, pero no se confirma en la model card.
- **GPU recomendadas**: RTX 4090 (el autor reporta RTF aproximado de 0,12 en esta GPU). No se detallan otras GPU.
- **¿Cabe en GPU de consumo?**: sí, por su tamaño de 150M parámetros y su orientación a entornos de bajos recursos, aunque no se especifican modelos concretos.
- **Opciones de despliegue**: API de Python (`silma_tts.api.SilmaTTS`), interfaz Gradio (`silma-tts-app`), instalación vía pip (`pip install silma-tts`) o desde el repositorio de GitHub. Compatible con el ecosistema F5-TTS v1.1.7.
- **Latencia y throughput**: RTF aproximado de 0,12 en RTX 4090, lo que indica que genera audio unas 8 veces más rápido que tiempo real en ese hardware. No se proporcionan cifras de throughput adicionales.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas directas en la información proporcionada. Como referencia cualitativa, el modelo se posiciona frente a otros TTS ligeros bilingües, pero no se han publicado métricas comparativas en la model card.

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SILMA TTS v1 | 150M | No disponible | Árabe, inglés | Apache 2.0 (pesos), MIT (código) | Hugging Face, GitHub, pip |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan sesgos específicos en la model card; al entrenarse con datos públicos y propietarios, puede heredar sesgos de pronunciación o estilo presentes en esos corpus.
- **Riesgo de alucinación**: como modelo generativo de audio, puede producir artefactos o pronunciaciones incorrectas, especialmente en textos con diacríticos ambiguos o en palabras fuera del dominio de entrenamiento.
- **Limitaciones de contexto o idioma**: solo soporta inglés y árabe; no se especifica la longitud máxima de texto de entrada. El rendimiento en dialectos árabes distintos del fusha/MSA no está documentado.
- **Restricciones de licencia**: los pesos son Apache 2.0 y el código MIT, lo que permite uso comercial, pero el repositorio analizado es una copia no oficial; se recomienda consultar el repositorio fuente para la atribución y los términos exactos.
- **Caveat para producción**: el repositorio de ExclusiveMoviesOfficial no ha sido entrenado ni evaluado por esa organización; las afirmaciones de rendimiento son de los autores originales. La fecha de creación del repositorio (2026-12-06) y la actualización (2026-12-09) indican que es una copia reciente, pero se desconoce si el modelo fuente sigue mantenido.
- **Formato de pesos no especificado**: no se detalla si los pesos están en safetensors, GGUF u otro formato, lo que puede afectar a la integración con herramientas de despliegue.

## Enlaces

- Repositorio en Hugging Face (copia): https://huggingface.co/ExclusiveMoviesOfficial/silma-tts
- Repositorio fuente original: https://huggingface.co/silma-ai/silma-tts
- Repositorio GitHub: https://github.com/SILMA-AI/silma-tts
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/silma-ai/silma-tts-v1-demo
- Página comercial de SILMA AI: https://silma.ai/arabic-text-to-speech
- Repositorio F5-TTS (v1.1.7): https://github.com/SWivid/F5-TTS/releases/tag/1.1.7
- Documento de procedencia de la copia: https://huggingface.co/ExclusiveMoviesOfficial/silma-tts/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
