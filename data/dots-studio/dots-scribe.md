# dots-studio/dots.scribe

## Resumen

dots.scribe es un modelo de reconocimiento automático del habla (ASR) multihablante con diarización de hablantes, desarrollado por dots-studio y publicado en Hugging Face. Está construido como un fine-tune de Qwen/Qwen3-Omni-30B-A3B-Instruct, una arquitectura MoE de tipo Thinker con 31.719.205.488 parámetros totales, y se distribuye bajo licencia Apache 2.0. Su propuesta diferencial es el tratamiento explícito del solapamiento de voz (overlapping speech): en lugar de descartar interrupciones, detecta y transcribe hablantes concurrentes y devuelve en una única salida JSON quién habló, cuándo y qué dijo.

El modelo está orientado a conversaciones de tipo "cocktail party" y reuniones multiparte reales, con un enfoque de alta recall en solapamientos. Según la model card, alcanza un 91,90 % de recall sostenido de solapamiento y un 5,43 % de DER@0,25s en el benchmark ciego CHiME-8 NOTSOFAR-1 (160 sesiones), sin ventanas deslizantes ni diarizadores externos. Soporta chino y inglés, y se publica junto a un checkpoint FP8 y una variante destilada (dots.scribe-mini) basada en Qwen3-ASR-1.7B.

La relevancia actual del modelo radica en que cubre una tarea históricamente resuelta con pipelines fragmentados (ASR + VAD + diarización + reconciliación posterior) mediante un único modelo end-to-end con salida estructurada, lo que simplifica la integración en producción y reduce la pérdida de información en conversaciones con solapamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-Omni MoE Thinker (transformer MoE multimodal, fine-tune de Qwen3-Omni-30B-A3B-Instruct) |
| Parametros totales | 31.719.205.488 |
| Parametros activos | no disponible |
| Longitud de contexto | 64K (contexto de SFT); 20 minutos de audio por petición por defecto en el modelo de 30B |
| Tipos de cuantizacion | BF16 (checkpoint principal) y FP8 (checkpoint dots.scribe-fp8) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers; compatible con vLLM) |

## Arquitectura y entrenamiento

dots.scribe se construye sobre la arquitectura Qwen3-Omni MoE Thinker, un transformer con mezcla de expertos y capacidad multimodal (audio y texto). El modelo parte del checkpoint Qwen/Qwen3-Omni-30B-A3B-Instruct y se somete a un fine-tune específico para ASR multihablante con atribución de hablante y diarización. La model card menciona el uso de etiquetas think propias del modo de razonamiento del modelo base.

El informe técnico (arXiv:2612.37240) describe tres componentes clave del entrenamiento: alineamiento temporal decimal intercalado (TM2S, interleaved decimal temporal alignment), generación sintética de datos multiparte de doble pista (dual-track synthetic multi-party data generation) y un post-entrenamiento en dos fases con SFT sobre contexto de 64K seguido de GSPO-token. La variante dots.scribe-mini se obtuvo por destilación de conocimiento desde el modelo de 30B hacia Qwen3-ASR-1.7B, seguida del mismo esquema de refuerzo. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Reconocimiento automático del habla (ASR) en chino e inglés.
- Diarización de hablantes integrada (speaker diarization) sin modelos externos.
- ASR con atribución de hablante (speaker-attributed ASR): devuelve quién habló, cuándo y qué.
- Detección y transcripción de habla solapada (overlapping speech) con alta recall (91,90 % sostenido en CHiME-8 NOTSOFAR-1).
- Salida estructurada en JSON con esquema válido, además de formatos RTTM, SRT y VTT.
- Procesamiento de audio de larga duración: 20 minutos por petición por defecto en el modelo de 30B; receta experimental para audio de escala horaria.
- Compatibilidad con vLLM (v0.32.0) y con la librería transformers.
- Capacidad multimodal heredada del modelo base Qwen3-Omni (audio y texto).

## Casos de uso

- Transcripción de reuniones multiparte: el modelo procesa hasta 20 minutos de audio por petición y devuelve un JSON con hablante, marcas temporales y texto, lo que permite generar actas automáticas con atribución correcta de intervenciones.
- Actas y subtítulos para vídeo corporativo: la salida en SRT y VTT facilita la generación directa de subtítulos con identificación de hablante para plataformas de formación o streaming interno.
- Análisis de llamadas de atención al cliente: la diarización integrada permite separar agente y cliente en grabaciones con interrupciones frecuentes, algo crítico para métricas de calidad y cumplimiento.
- Investigación en lingüística conversacional: la detección explícita de solapamientos (91,90 % de recall sostenido) permite estudiar turnos de habla simultáneos que los pipelines tradicionales descartan.
- Sistemas de accesibilidad en tiempo real: la transcripción con atribución de hablante y salida estructurada puede alimentar interfaces de subtitulado en directo para personas con discapacidad auditiva en entornos con varios interlocutores.
- Evaluación de calidad de audio y grabaciones de campo: el modelo sirve como referencia para medir DER y recall de solapamiento en datasets propios, dado que el informe técnico documenta evaluaciones en CHiME-8 NOTSOFAR-1 y conversaciones OOD.
- Integración en pipelines de datos para entrenamiento de ASR: la salida JSON con marcas temporales y hablantes facilita la anotación automática de corpus multiparte en chino e inglés.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| CHiME-8 NOTSOFAR-1 (ciego, 160 sesiones) | Recall sostenido de solapamiento (SOR@0.6s) | 91,90 % |
| CHiME-8 NOTSOFAR-1 (ciego) | DER@0.25s | 5,43 % |
| CHiME-8 NOTSOFAR-1 (ciego) | tcp@5s | 23,25 % |
| 6 splits de reuniones bilingues | Recall sostenido de solapamiento | 84,57 % |
| dots.scribe-mini (6 splits de reuniones) | cpWER/cpCER medio | 14,88 % |
| dots.scribe-mini (6 splits de reuniones) | DER medio | 6,26 % |

La model card indica que el modelo supera en +21 a +67 puntos a modelos end-to-end competidores en recall de solapamiento. No se han publicado en la información disponible resultados detallados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican directamente a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 tiene 31,7 mil millones de parámetros y un tamaño de repositorio de 63,5 GB; en BF16 requiere aproximadamente 64 GB de VRAM. El checkpoint FP8 reduce el requisito a aproximadamente la mitad (unos 32 GB).
- GPU recomendadas: A100 80 GB o H100 para el checkpoint BF16; A100 40 GB, L40S o H100 para el checkpoint FP8.
- GPU de consumo: el checkpoint BF16 no cabe en GPUs de consumo típicas (RTX 4090 con 24 GB). El checkpoint FP8 tampoco cabe completo en 24 GB; la variante dots.scribe-mini (1.7B) es la opción viable en GPUs de consumo.
- Opciones de despliegue: vLLM (v0.32.0, soporte explícito en la model card), transformers, y Hugging Face Spaces con ZeroGPU para el checkpoint FP8 (límite de 3 minutos de audio en transcripción en vivo).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dots.scribe (30B) | 31,7B (MoE) | 64K contexto; 20 min audio por peticion | ASR multihablante + diarizacion + solapamiento | Apache 2.0 | Hugging Face (BF16 y FP8) |
| dots.scribe-mini | 1,7B (base Qwen3-ASR-1.7B) | Hasta 40 min de audio por defecto | ASR multihablante destilado | Apache 2.0 | Hugging Face |
| MOSS | no disponible | no disponible | ASR / diarizacion | no disponible | mencionado en comparativas del repo |
| Nemotron 3.5 | no disponible | no disponible | ASR / diarizacion | no disponible | mencionado en comparativas del repo |

La model card referencia comparativas con MOSS y Nemotron 3.5 en el repositorio de GitHub, pero los datos concretos de parámetros, contexto y licencia de esos modelos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: solo chino e inglés; no hay soporte declarado para otros idiomas.
- Sesgos: no se documentan sesgos específicos en la información disponible; al ser un fine-tune de Qwen3-Omni, hereda los sesgos del modelo base.
- Alucinación: como modelo generativo, existe riesgo de transcripciones incorrectas o inventadas en audio con ruido extremo o hablantes muy solapados; no se cuantifica en la información disponible.
- Longitud de audio: el modelo de 30B procesa por defecto 20 minutos por petición; para audio de escala horaria se requiere la receta experimental documentada en el repositorio.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-Omni-30B-A3B-Instruct.
- Producción: la receta de audio largo es experimental y requiere comprobaciones de chunks incompletos y reconciliación de turnos en fronteras de chunk.
- Despliegue: el checkpoint BF16 exige hardware de gama alta (≈64 GB VRAM); el FP8 es la opción práctica para GPUs de 40 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dots-studio/dots.scribe
- Checkpoint FP8: https://huggingface.co/dots-studio/dots.scribe-fp8
- Variante mini: https://huggingface.co/dots-studio/dots.scribe-mini
- Colección en Hugging Face: https://huggingface.co/collections/dots-studio/dotsscribe
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/dots-studio/dots-scribe
- Demo interactiva (9 ejemplos): https://studio-dots-ai.github.io/dots.scribe/
- Repositorio GitHub: https://github.com/studio-dots-ai/dots.scribe
- Documentación de uso: https://github.com/studio-dots-ai/dots.scribe/blob/main/docs/USAGE.md
- Informe técnico (PDF): https://arxiv.org/pdf/2612.37240
- Sitio de dots studio: https://studio.dots.ai/
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Modelo base de la variante mini: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Licencia: https://huggingface.co/dots-studio/dots.scribe/blob/main/LICENSE
