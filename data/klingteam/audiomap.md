# KlingTeam/AudioMap

## Resumen

AudioMap es un modelo de audio-captioning denso con conciencia temporal (time-aware dense audio captioning, TDAC) desarrollado por KlingTeam. Se construye mediante fine-tuning de Qwen2.5-Omni en sus variantes de 3B y 7B parámetros, y su objetivo es generar descripciones detalladas de audio con marcas de tiempo precisas para cada evento acústico. El problema que aborda es la dificultad de los métodos supervisados clásicos para producir simultáneamente descripciones densas (múltiples atributos por evento) y alineación temporal fiable.

La contribución técnica principal es un marco de aprendizaje por refuerzo (RL) que sustituye las recompensas clásicas por un paradigma unificado de cloze-and-choice, combinado con una Evidence Sufficiency Reward (ESR) jerárquica y una Event-Conditioned Temporal Reward (ECTR) basada en IoU temporal. Además, los autores publican AudioMapCap-50K, un conjunto de datos con 49.924 anotaciones temporales sobre 39.940 clips de audio y 9.984 vídeos.

El modelo es relevante en diciembre de 2026 tras su aceptación en AAAI 2027 y la publicación del preprint arXiv 2608.09559. Ambos pesos (3B y 7B) se distribuyen bajo licencia Apache 2.0, con decodificación multimodal audio/vídeo, y el repositorio ocupa 27,5 GB en safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura |
| Parámetros totales | 3B (AudioMap-3B) y 7B (AudioMap-7B) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

AudioMap es un fine-tuning de Qwen2.5-Omni-3B y Qwen2.5-Omni-7B, modelos multimodales con torre de audio, torre de visión y un nexo de fusión con backbone de lenguaje. Sobre ese backbone se aplica un entrenamiento por refuerzo específico para TDAC. El método introduce dos recompensas: la Evidence Sufficiency Reward (ESR) aplica una puntuación jerárquica asimétrica para favorecer la precisión fina y la riqueza descriptiva en varios ejes acústicos; la Event-Conditioned Temporal Reward (ECTR) vincula de forma estructural timestamps y semántica del evento mediante IoU temporal. Un aspecto distintivo es la estrategia de currículum dual que facilita la convergencia del RL sobre captions de forma libre, donde las expresiones temporales son variables.

El entrenamiento combina audio y fotogramas de vídeo como contexto opcional. La base del dataset es AudioMapCap-44K (44K captions anotados en el artículo) y su versión ampliada liberada como AudioMapCap-50K, con 49.924 anotaciones temporales sobre 39.940 clips de audio y 9.984 vídeos. Los datos de entrenamiento permiten describir eventos solapados, transiciones musicales, efectos sonoros instantáneos y voces superpuestas con rangos de tiempo concretos. No se han publicado detalles sobre número total de tokens de entrenamiento ni sobre el uso de RLHF/DPO adicional.

## Capacidades

- Generación de descripciones densas de audio con marcas de tiempo `[mm:ss - mm:ss]` asociadas a cada evento.
- Reconocimiento de múltiples atributos acústicos por evento: voz, música, efectos de sonido, ambiente y eventos solapados.
- Condicionamiento multimodal: acepta fotogramas de vídeo como contexto para desambiguar la descripción.
- Distinción de eventos solapados y sucesivos, con alineación temporal (temporal grounding).
- Detección de cortes instantáneos, transiciones musicales y cambios abruptos.
- Generación en inglés en los ejemplos publicados (contenido de voz transcrito en otros idiomas como el chino).
- No se documenta soporte de tool calling, agentes ni modo thinking.

## Casos de uso

- Indexación de archivos de audio y vídeo: para generar transcripciones descriptivas con timestamps que permitan búsqueda semántica y navegación por eventos en archivos largos.
- Accesibilidad audiovisual: para producir descripciones detalladas con marcas temporales que alimenten pistas de audiodescripción para personas con discapacidad auditiva.
- Etiquetado automático para entrenamiento de modelos de audio: para construir datasets anotados temporalmente sin intervención manual, aprovechando la precisión del grounding temporal.
- Análisis de contenido audiovisual para moderación: para detectar eventos acústicos concretos (voces superpuestas, sonidos de alarma, impactos) en clips de vídeo y discriminar su localización temporal.
- Monitorización de medios de radiodifusión: para generar informes automáticos de eventos (transiciones musicales, cortes publicitarios, locuciones) con marcas de tiempo verificables.
- Investigación en audio-captioning: como referencia SOTA open source para comparar métricas de descriptividad y precisión temporal frente a otros sistemas TDAC.
- Preparación de datos para anotación semiautomática: combinando la salida densa de AudioMap con revisión humana en pipelines de anotación de corpus.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. El artículo afirma alcanzar rendimiento SOTA entre modelos open source y resultados competitivos o superiores a modelos propietarios en los benchmarks evaluados, pero la ficha no dispone de las cifras concretas.

## Requisitos de hardware

- AudioMap-7B: VRAM estimada de 16 GB o más en fp16 solo para los pesos; con contexto y caché activación puede requerir 20-24 GB.
- AudioMap-3B: VRAM estimada de 8-10 GB en fp16, aproximadamente 6-8 GB con cuantización 8-bit.
- GPU servidor recomendadas: A100 40/80 GB, H100 80 GB, L40S.
- En GPU de consumo: AudioMap-3B cabe en una RTX 3090/4090 con margen; AudioMap-7B cabe en RTX 4090 (24 GB) si se usan cuantizaciones o procesamiento por lotes reducido.
- Despliegue: la model card menciona explícitamente vLLM sobre dos GPU (índices 0 y 1) para los ejemplos de inferencia. No se documenta soporte para llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.
- Repositorio total: 27,5 GB (incluye pesos de 3B y 7B y el archivo de anotaciones).

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| AudioMap-7B | 7B | no disponible | TDAC con RL | Apache 2.0 | disponible |
| AudioMap-3B | 3B | no disponible | TDAC con RL | Apache 2.0 | disponible |
| Qwen2.5-Omni-7B | 7B | no disponible | Modelo base multimodal | Apache 2.0 (según el repo base) | disponible |
| Qwen2.5-Omni-3B | 3B | no disponible | Modelo base multimodal | Apache 2.0 (según el repo base) | disponible |

Los modelos comparables como sistemas TDAC específicos no están disponibles en la información proporcionada. La comparativa más relevante es frente a los propios modelos base, que no ofrecen la especialización temporal de AudioMap.

## Limitaciones y advertencias

- Los benchmarks numéricos no están publicados en la información disponible; las afirmaciones de SOTA y competitividad con modelos propietarios provienen del abstract del artículo y requieren verificación.
- No se especifican idiomas soportados ni la cobertura lingüística del entrenamiento; los ejemplos muestran inglés y voz en chino, pero no hay documentación formal.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Omni debe cumplir sus propias condiciones según la variante.
- Riesgo de alucinación en la generación de timestamps para segmentos ambiguos o con audio de baja relación señal-ruido.
- Restricciones de contexto no documentadas; el manejo de clips largos podría requerir segmentación previa.
- El paradigma RL cloze-and-choice y las recompensas ESR/ECTR son específicos de este modelo y no están empaquetados como librería pública.
- No consta (a la fecha del repositorio) un espacio de demo ni datos de descargas (0 descargas, 1 like), lo que indica madurez temprana de publicación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KlingTeam/AudioMap
- Página del proyecto: https://ryysayhi.github.io/AudioMap/
- Artículo en arXiv: https://arxiv.org/abs/2608.09559
- Versión PDF del artículo: https://arxiv.org/pdf/2608.09559
- Directorio de pesos: https://huggingface.co/KlingTeam/AudioMap/tree/main
- Dataset AudioMapCap-50K: https://huggingface.co/KlingTeam/AudioMap/blob/main/AudioMapCap_50k_captioning.jsonl
- Pesos AudioMap-7B: https://huggingface.co/KlingTeam/AudioMap/tree/main/Audiomap-7B
- Pesos AudioMap-3B: https://huggingface.co/KlingTeam/AudioMap/tree/main/Audiomap-3B
- Modelo base 7B: https://huggingface.co/Qwen/Qwen2.5-Omni-7B
- Modelo base 3B: https://huggingface.co/Qwen/Qwen2.5-Omni-3B
