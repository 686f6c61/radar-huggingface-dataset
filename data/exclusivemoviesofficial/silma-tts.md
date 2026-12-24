# ExclusiveMoviesOfficial/silma-tts

## Resumen

SILMA TTS v1 es un modelo de síntesis de voz (text-to-speech) bilingüe árabe-inglés de 150 millones de parámetros desarrollado por SILMA AI. Se construye sobre la arquitectura de difusión F5-TTS y fue entrenado desde cero con decenas de miles de horas de audio de alta calidad, tanto público como propietario. Su objetivo es ofrecer síntesis de voz de alta fidelidad con clonación instantánea de voz y baja latencia en entornos con recursos limitados.

El modelo destaca por su eficiencia computacional (RTF aproximado de 0,12 en una RTX 4090), el soporte nativo de árabe con diacríticos (Tashkeel) y su licencia permisiva Apache 2.0, que permite uso comercial. La clonación de voz requiere menos de 8 segundos de audio de referencia.

Esta ficha describe la réplica publicada por ExclusiveMoviesOfficial en Hugging Face, que redistribuye los pesos originales de `silma-ai/silma-tts` (revisión `226dd7a65cadf51f9a6dbe3953fc89003b3844d5`) sin modificaciones. La organización que publica esta réplica no ha entrenado, ajustado ni evaluado el modelo; las afirmaciones sobre entrenamiento y rendimiento pertenecen a los autores originales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión F5-TTS (compatible con F5-TTS v1.1.7) |
| Parametros totales | 150M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) y árabe (ar), incluido árabe estándar moderno (Fusha/MSA) con diacríticos |
| Licencia | Apache 2.0 para los pesos; MIT para el código (según el repositorio original) |
| Formato de pesos | Shards de pesos en el repositorio (tamaño total 2,6 GB); formato exacto no disponible |

## Arquitectura y entrenamiento

SILMA TTS v1 emplea la arquitectura de difusión F5-TTS, un enfoque de síntesis de voz basado en modelos de difusión que genera audio a partir de texto y de una referencia de voz. El modelo tiene 150 millones de parámetros y es 100 % compatible con F5-TTS v1.1.7, lo que permite reutilizar las herramientas y recursos de la comunidad de F5-TTS para ajuste fino e inferencia.

Según la model card original, el modelo fue preentrenado desde cero con decenas de miles de horas de datos de audio de alta calidad, de fuentes públicas y propietarias. Incluye normalización de texto mediante NeMo Text Processing y soporte completo de diacritización árabe (Tashkeel). La model card no detalla la composición exacta del dataset, el número de tokens ni si se aplicaron técnicas de RLHF o DPO; estos datos no están disponibles.

## Capacidades

- Generación de voz de alta fidelidad a partir de texto en inglés y árabe.
- Clonación instantánea de voz con menos de 8 segundos de audio de referencia.
- Soporte nativo de árabe estándar moderno (Fusha/MSA) con y sin diacríticos (Tashkeel).
- Normalización de texto mediante NeMo Text Processing.
- Inferencia de baja latencia: RTF aproximado de 0,12 en GPU RTX 4090.
- Interfaz de inferencia en Python (`silma_tts.api.SilmaTTS`) y aplicación Gradio (`silma-tts-app`).
- Transcripción automática del audio de referencia si no se proporciona el texto de referencia.
- Control de velocidad de síntesis mediante el parámetro `speed`.
- Compatibilidad con el ecosistema F5-TTS v1.1.7 para ajuste fino y herramientas comunitarias.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Atención al cliente automatizada: el modelo puede sintetizar respuestas en árabe e inglés con una voz clonada de marca, usando menos de 8 segundos de audio de referencia para mantener una identidad vocal consistente en conversaciones automatizadas.
- Locución y doblaje de contenido audiovisual: permite generar narraciones en árabe estándar moderno con diacríticos para asegurar una pronunciación precisa, útil en doblaje, audiolibros y vídeos educativos.
- Asistentes de voz en tiempo real: su RTF de 0,12 en RTX 4090 y su tamaño de 150M parámetros lo hacen adecuado para aplicaciones interactivas de baja latencia en entornos con GPU moderada.
- Accesibilidad y lectores de pantalla: síntesis de texto a voz en árabe e inglés para interfaces de accesibilidad, con clonación opcional para personalizar la voz del usuario.
- Generación de audio para aplicaciones móviles y embebidas: el reducido tamaño del modelo (150M) facilita su despliegue en entornos con recursos limitados.
- Creación de contenido multilingüe: producción de audio en árabe e inglés desde un mismo modelo, simplificando pipelines de localización.
- Investigación en síntesis de voz: base compatible con F5-TTS v1.1.7 para experimentos de ajuste fino y evaluación de técnicas de difusión aplicadas a TTS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card original solo menciona el RTF aproximado de 0,12 en una RTX 4090 y el requisito de menos de 8 segundos de audio de referencia para la clonación de voz.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 150M parámetros y shards de pesos de 2,6 GB en el repositorio, se espera que quepa en GPU de consumo, aunque no se confirma en la documentación.
- GPU recomendadas: RTX 4090 (mencionada por el autor para el RTF de 0,12); no se especifican otras GPU.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño de 150M parámetros, aunque no está confirmado en la información disponible.
- Opciones de despliegue: paquete pip `silma-tts` con API Python (`SilmaTTS`), aplicación Gradio (`silma-tts-app`) y compatibilidad con el ecosistema F5-TTS v1.1.7. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: RTF aproximado de 0,12 en RTX 4090; no se proporcionan más métricas.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Arquitectura | Disponibilidad |
|---|---|---|---|---|---|
| SILMA TTS v1 | 150M | Árabe, inglés | Apache 2.0 (pesos), MIT (código) | Difusión F5-TTS | Hugging Face, pip, GitHub |
| F5-TTS (base) | No disponible en la información | No disponible en la información | No disponible en la información | Difusión F5-TTS | GitHub, F5-TTS v1.1.7 |
| Alternativas TTS bilingües árabe-inglés | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es con F5-TTS v1.1.7, con el que SILMA TTS v1 es 100 % compatible arquitectónicamente. No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio es una réplica publicada por ExclusiveMoviesOfficial; no es un modelo entrenado por esa organización. Las afirmaciones de entrenamiento y evaluación pertenecen a SILMA AI.
- La model card original no detalla composición del dataset, número de tokens ni técnicas de alineación (RLHF/DPO); la reproducibilidad del entrenamiento no está documentada.
- Riesgo de alucinación o artefactos de audio en textos fuera de dominio o muy largos: no se documentan evaluaciones de robustez.
- La clonación de voz plantea riesgos de uso indebido (suplantación de identidad, deepfakes); no se documentan salvaguardas técnicas en la información disponible.
- Soporte limitado a árabe e inglés; no se documentan otros idiomas.
- La longitud de contexto y los límites de entrada de texto no están documentados.
- La licencia Apache 2.0 permite uso comercial de los pesos, pero el código usa licencia MIT; hay que respetar ambas según el componente utilizado.
- No se documentan requisitos exactos de VRAM ni opciones de cuantización, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face (réplica): https://huggingface.co/ExclusiveMoviesOfficial/silma-tts
- Hugging Face (original): https://huggingface.co/silma-ai/silma-tts
- Repositorio GitHub: https://github.com/SILMA-AI/silma-tts
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/silma-ai/silma-tts-v1-demo
- F5-TTS v1.1.7: https://github.com/SWivid/F5-TTS/releases/tag/1.1.7
- Página comercial de SILMA AI: https://silma.ai/arabic-text-to-speech
- Aviso de réplica y procedencia: https://huggingface.co/ExclusiveMoviesOfficial/silma-tts/blob/main/MIRROR-NOTICE.md
- Model card de la réplica: https://huggingface.co/ExclusiveMoviesOfficial/silma-tts/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
