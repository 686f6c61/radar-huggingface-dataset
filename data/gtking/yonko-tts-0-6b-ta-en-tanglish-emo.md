# GTKING/yonko-tts-0.6b-ta-en-tanglish-emo

## Resumen

Project Yonko TTS 0.6B es un modelo de síntesis de voz (text-to-speech) afinado por GTKING a partir del modelo base Qwen/Qwen3-TTS-12Hz-0.6B-Base. Está especializado en tamil, tanglish (tamil escrito con alfabeto latino) e inglés, e incorpora clonación de voz y soporte multi-emoción. El checkpoint publicado corresponde al paso 4000 (época 4) de un proceso de fine-tuning, con una pérdida de validación de 2,5407.

El modelo resuelve un problema concreto: la generación de voz natural en tamil y tanglish con control emocional y capacidad de imitar una voz de referencia, un nicho con muy pocos modelos abiertos de calidad. Al estar construido sobre Qwen3-TTS, hereda la arquitectura de tokenizador acústico de Qwen con múltiples codebooks (un codebook principal y 15 sub-talkers), lo que permite una representación jerárquica del audio.

Es relevante porque combina licencia Apache 2.0, un tamaño manejable (914,6 millones de parámetros en pesos completos) y soporte para dos idiomas y una variante mixta poco cubierta por los modelos comerciales. No obstante, el repositorio ocupa 60,7 GB, lo que indica la presencia de múltiples checkpoints o artefactos de entrenamiento además de los pesos finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (tokenizador acústico de múltiples codebooks, 12 Hz) |
| Parametros totales | 914.643.008 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tamil (ta), inglés (en), tanglish (tamil en alfabeto latino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-TTS-12Hz-0.6B-Base, un modelo de síntesis de voz de Qwen con una frecuencia de tokenización acústica de 12 Hz. La model card menciona explícitamente un "Main Codebook-0" y "Sub-Talker (1..15)", lo que confirma una arquitectura de representación de audio con un codebook principal y quince sub-talkers que codifican información residual. No se detalla en la información disponible el número de capas, dimensión oculta ni el mecanismo de atención del decodificador.

El fine-tuning se realizó hasta el paso 4000 (época 4). Las métricas reportadas son: pérdida de entrenamiento 2,5037, pérdida de validación 2,5407 (mejor pérdida de validación hasta la fecha: 2,5392), pérdida del codebook principal 0,8466 y pérdida de los sub-talkers 4,7344. No se especifica el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documenta ninguna innovación técnica adicional más allá de la herencia de la arquitectura base.

## Capacidades

- Síntesis de voz (text-to-speech) en tamil, inglés y tanglish.
- Clonación de voz a partir de una referencia de audio.
- Control multi-emoción en la voz generada.
- Generación de muestras de audio con voz clonada y distintas emociones (disponibles en `eval_samples/step-004000/`).
- Soporte de dos idiomas declarados (ta, en) más la variante mixta tanglish.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni otras modalidades (visión, audio de entrada más allá de la referencia de clonación).

## Casos de uso

- Doblaje y locución en tamil: el modelo permite generar narraciones en tamil con voces clonadas, útil para productoras de contenido que necesitan múltiples voces sin contratar locutores para cada pieza.
- Contenido para redes sociales en tanglish: la combinación de tamil e inglés en alfabeto latino es habitual en creadores del sur de la India; el modelo puede generar locuciones que suenen naturales en ese registro mixto.
- Audiolibros y podcasts multilingües: con clonación de voz y control emocional, se puede mantener una voz consistente a lo largo de un texto largo y variar la entonación según el pasaje.
- Atención al cliente telefónica en tamil: integrado en un pipeline de voz a texto y texto a voz, el modelo puede responder en tamil con una voz de marca clonada y tono controlado.
- Accesibilidad: generación de voz para personas con discapacidad del habla que deseen conservar una voz personalizada clonada en tamil o inglés.
- Publicidad y anuncios localizados: producción de cuñas en inglés y tamil con la misma voz clonada, reduciendo costes de producción y manteniendo coherencia de marca.
- Prototipado de asistentes de voz bilingües: desarrolladores que necesiten un TTS abierto con licencia permisiva para experimentar con asistentes en tamil e inglés sin depender de APIs comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de entrenamiento y validación (pérdidas), no evaluaciones objetivas como MOS, WER ni comparativas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 0,9 mil millones de parámetros en precisión completa (fp32) ocuparía aproximadamente 3,6 GB solo en pesos, y en fp16 unos 1,8 GB; a ello habría que sumar el coste del tokenizador acústico y los sub-talkers, no cuantificado aquí.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar que funcione en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, pero no se confirma en la documentación.
- Cabe en GPU de consumo: probablemente sí por el número de parámetros, aunque no hay confirmación oficial.
- Opciones de despliegue: no disponible. El pipeline declarado es text-to-speech y los pesos están en safetensors, pero no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base Qwen/Qwen3-TTS-12Hz-0.6B-Base comparte arquitectura y tamaño, pero no se han encontrado en la búsqueda otros modelos TTS abiertos especializados en tamil y tanglish con clonación de voz y multi-emoción para comparar parámetros, contexto, rendimiento y licencia.

| Modelo | Parametros | Idiomas | Clonacion de voz | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GTKING/yonko-tts-0.6b-ta-en-tanglish-emo | 914.643.008 | ta, en, tanglish | Sí | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos TTS abiertos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al estar entrenado sobre datos de tamil, tanglish e inglés, es probable que el rendimiento fuera de esos idiomas sea deficiente.
- Riesgo de alucinación: en TTS el riesgo se traduce en pronunciación incorrecta, entonación antinatural o artefactos acústicos; no hay evaluación objetiva publicada que lo cuantifique.
- Limitaciones de contexto o idioma: solo se declaran tamil, inglés y tanglish; no hay soporte documentado para otros idiomas. La longitud máxima de texto de entrada no está especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; conviene revisar también la licencia del modelo base Qwen/Qwen3-TTS-12Hz-0.6B-Base, que no se detalla en la información disponible.
- Caveats para producción: el modelo está en un checkpoint intermedio (paso 4000, época 4) y las métricas de validación (2,5407) no garantizan calidad subjetiva. El repositorio ocupa 60,7 GB, lo que puede complicar el despliegue; además, no se documentan requisitos de hardware, latencia ni compatibilidad con frameworks de inferencia. Las muestras de evaluación están disponibles, pero no se han publicado comparativas con sistemas comerciales.

## Enlaces

- Hugging Face: https://huggingface.co/GTKING/yonko-tts-0.6b-ta-en-tanglish-emo
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Muestras de evaluación: https://huggingface.co/GTKING/yonko-tts-0.6b-ta-en-tanglish-emo/tree/main/eval_samples/step-004000
