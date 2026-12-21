# ExclusiveMoviesOfficial/silma-tts

## Resumen

Silma TTS es un modelo de síntesis de voz (text-to-speech) bilingüe en árabe e inglés desarrollado por SILMA AI, con 150 millones de parámetros y construido sobre la arquitectura de difusión F5-TTS. El modelo se entrenó desde cero con decenas de miles de horas de datos públicos y propietarios, y está diseñado para ofrecer clonación de voz instantánea con menos de 8 segundos de audio de referencia, además de soporte completo de diacritización árabe (Tashkeel).

La relevancia de este modelo radica en su combinación de tamaño reducido (150M de parámetros), baja latencia (RTF aproximado de 0,12 en una RTX 4090) y licencia Apache 2.0, lo que lo hace adecuado tanto para investigación como para uso comercial en entornos con recursos limitados. El repositorio analizado es un espejo no modificado de `silma-ai/silma-tts` publicado por Exclusive Movies Ltd., que redistribuye los pesos bajo la misma licencia Apache 2.0 declarada por el autor original.

El modelo emplea normalización de texto mediante NeMo Text Processing y es compatible con F5-TTS v1.1.7, lo que permite aprovechar el ecosistema de herramientas y recursos de la comunidad de dicho proyecto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | F5-TTS (difusión) |
| Parámetros totales | 150M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en), árabe (ar) |
| Licencia | Apache 2.0 (pesos); MIT (código) |
| Formato de pesos | no disponible (repo de 2,6 GB; shards LFS) |

## Arquitectura y entrenamiento

Silma TTS se basa en la arquitectura de difusión F5-TTS, un enfoque de síntesis de voz que genera audio mediante un proceso de difusión condicionado por texto y una referencia de voz. El modelo fue preentrenado desde cero con decenas de miles de horas de datos públicos y propietarios de alta calidad, según declara el autor original. Es totalmente compatible con F5-TTS v1.1.7, lo que permite reutilizar las herramientas y flujos de entrenamiento e inferencia de ese proyecto.

Entre las innovaciones destacables se incluyen la clonación de voz instantánea con menos de 8 segundos de audio de referencia, el soporte completo de diacritización árabe (Tashkeel) para garantizar una pronunciación precisa, y la normalización de texto mediante NeMo Text Processing. No se dispone de información detallada sobre la composición exacta del dataset, el número total de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz de alta fidelidad en árabe (Fusha/MSA) e inglés.
- Clonación de voz instantánea con menos de 8 segundos de audio de referencia.
- Soporte completo de diacritización árabe (Tashkeel), con o sin marcas diacríticas.
- Normalización de texto mediante NeMo Text Processing.
- Inferencia de baja latencia optimizada para aplicaciones en tiempo real (RTF aproximado de 0,12 en RTX 4090).
- Interfaz Gradio para uso interactivo y API de Python (`SilmaTTS`).
- Compatibilidad con F5-TTS v1.1.7 para entrenamiento y herramientas de la comunidad.
- No se menciona soporte de tool calling, agentes ni capacidades multimodales más allá del TTS.

## Casos de uso

- Atención al cliente automatizada en árabe e inglés: el modelo puede generar respuestas de voz naturales en ambos idiomas, con clonación de voz para mantener una identidad de marca consistente y latencia baja para interacciones en tiempo real.
- Audiolibros y narración de contenidos: la clonación de voz con menos de 8 segundos de referencia permite generar narraciones con una voz concreta a partir de texto largo, con soporte de diacritización árabe para una pronunciación correcta.
- Sistemas de accesibilidad: conversión de texto a voz para lectores de pantalla y aplicaciones de accesibilidad en árabe e inglés, aprovechando el tamaño reducido del modelo para despliegue en entornos con recursos limitados.
- Doblaje y localización de vídeo: generación de pistas de voz en árabe o inglés a partir de guiones, con clonación de voz para mantener la coherencia con el hablante original.
- Asistentes de voz embebidos: el modelo de 150M de parámetros y su baja latencia lo hacen adecuado para dispositivos con GPU modesta o entornos edge, integrado mediante la API de Python.
- Generación de contenido educativo: creación de materiales de audio en árabe con Tashkeel para enseñanza de pronunciación y lectura, o en inglés para cursos y podcasts.
- Prototipado rápido de aplicaciones TTS: la interfaz Gradio y la instalación vía pip (`silma-tts`) permiten evaluar el modelo en local con pocos pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado por el autor es un RTF (real-time factor) aproximado de 0,12 en una GPU RTX 4090, lo que indica que la generación es aproximadamente 8 veces más rápida que el tiempo real en ese hardware.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 150M de parámetros y pesos en precisión completa (aproximadamente 600 MB en fp32, 300 MB en fp16) más el overhead de la arquitectura de difusión, se espera un consumo moderado, aunque no se proporciona una cifra oficial.
- GPU recomendadas: RTX 4090 (RTF aproximado de 0,12 según el autor); no se especifican otras GPU.
- Cabe en GPU de consumo: sí, por el tamaño reducido del modelo (150M de parámetros), aunque no se detallan modelos concretos adicionales.
- Opciones de despliegue: paquete `silma-tts` vía pip, instalación desde fuente, aplicación Gradio (`silma-tts-app`) y API de Python (`SilmaTTS`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF aproximado de 0,12 en RTX 4090; no se proporcionan más métricas.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos TTS en la información proporcionada. El autor menciona modelos TTS comerciales propios en su web, pero no se incluyen especificaciones ni benchmarks de alternativas.

## Limitaciones y advertencias

- El repositorio analizado es un espejo no modificado de `silma-ai/silma-tts`; las afirmaciones sobre entrenamiento, evaluación y benchmarks son del autor original y no de Exclusive Movies Ltd.
- No se dispone de información sobre sesgos conocidos del modelo.
- Riesgo de alucinación en TTS: no se documenta, aunque la síntesis de voz puede producir artefactos o pronunciaciones incorrectas en textos fuera de dominio.
- Limitaciones de idioma: solo se soportan inglés y árabe; no hay soporte para otros idiomas.
- Restricciones de licencia: los pesos están bajo Apache 2.0 y el código bajo MIT, según declara el autor original; ambos permiten uso comercial, pero conviene verificar la procedencia y los términos exactos en el repositorio fuente.
- La clonación de voz plantea consideraciones éticas y legales sobre el consentimiento de la voz clonada; no se mencionan salvaguardas en la información disponible.
- No se proporcionan detalles sobre cuantización ni formatos de pesos alternativos, lo que puede limitar el despliegue en entornos sin GPU.
- El modelo tiene solo 62 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Repositorio en Hugging Face (espejo): https://huggingface.co/ExclusiveMoviesOfficial/silma-tts
- Repositorio fuente original: https://huggingface.co/silma-ai/silma-tts
- Repositorio GitHub: https://github.com/SILMA-AI/silma-tts
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/silma-ai/silma-tts-v1-demo
- Página comercial de SILMA AI: https://silma.ai/arabic-text-to-speech
- F5-TTS v1.1.7: https://github.com/SWivid/F5-TTS/releases/tag/1.1.7
- Nota de espejo: https://huggingface.co/ExclusiveMoviesOfficial/silma-tts/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
