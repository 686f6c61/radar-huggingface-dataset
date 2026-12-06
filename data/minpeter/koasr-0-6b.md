# minpeter/koasr-0.6b

## Resumen

koasr-0.6b es un modelo de reconocimiento automático del habla (ASR) especializado en coreano, desarrollado por el usuario independiente minpeter sobre el checkpoint base Qwen/Qwen3-ASR-0.6B. Su propósito es resolver un problema concreto que los ASR generalistas afrontan mal: la transcripción de dictado real por micrófono (AirPods, portátil), con ruido de fondo, cambio de código coreano-inglés y homófonos fonéticos que el modelo base confunde con frecuencia. La versión documentada es la v4.2, publicada en diciembre de 2026.

El modelo mantiene la arquitectura del Qwen3-ASR original (transformer encoder-decoder para audio) con 782 millones de parámetros totales, pero ha sido afinado con un conjunto de datos propio (minpeter/koasr-wildbench) orientado a escenarios "wild": audio ruidoso, silencios, dictado de desarrollador sin censura y entidades en mayúsculas. La licencia Apache-2.0 y la ausencia declarada de datos con restricciones no comerciales (0 % AI Hub, 0 % CC-BY-NC) lo hacen apto para uso comercial, algo poco habitual en modelos ASR coreanos.

Es relevante ahora porque cubre un nicho mal atendido: dictado de voz para desarrolladores en coreano con jerga técnica (LLM, OCR, UI, push), desambiguación de homófonos en micrófono real y transcripción de audio ruidoso con cero alucinación en silencios. El repo incluye pesos en safetensors y variantes GGUF, lo que facilita despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder ASR (Qwen3-ASR) |
| Parametros totales | 782.426.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes publicadas en el repo); otras no disponibles |
| Idiomas soportados | coreano (ko), ingles (en), con cambio de codigo ko↔en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-ASR-0.6B, un ASR basado en transformer encoder-decoder con 782 millones de parámetros. minpeter lo afina (fine-tuning completo o parcial, no especificado) sobre un dataset propio, minpeter/koasr-wildbench, diseñado para escenarios de audio real: ruido, silencios, cambio de código y dictado técnico. La model card no detalla el número de tokens de audio ni la composición exacta del dataset, pero sí enumera los conjuntos de evaluación internos que guiaron el ajuste: WildBench General/Noisy, KO↔EN CS-120, Real Latin, Homophone-60, Profanity-120 y Short-160.

La innovación principal no está en la arquitectura sino en el currículo de datos: el autor declara haber eliminado por completo fuentes con licencia no comercial (0 % AI Hub, 0 % CC-BY-NC) y haber entrenado explícitamente para desambiguar homófonos fonéticos en micrófono real (por ejemplo 박아/봐가, 실시간/10시간), preservar entidades en mayúsculas y transcribir tacos sin censura ni corrupción de jamo. No se documentan técnicas como decodificación especulativa o atención lineal; el énfasis está en la limpieza del corpus y en la evaluación por escenarios.

## Capacidades

- Reconocimiento automático del habla en coreano con soporte de inglés y cambio de código ko↔en.
- Dictado por micrófono real (AirPods, portátil) con desambiguación de homófonos fonéticos.
- Transcripción de audio ruidoso (SVQ-800 Noisy) y de audio telefónico de 8 kHz.
- Manejo de silencios sin alucinación (tasa declarada de 0,0 %).
- Transcripción de tacos y lenguaje soez en coreano sin censura ni corrupción de jamo.
- Reconocimiento de entidades en mayúsculas y siglas técnicas (LLM, OCR, UI, push).
- Transcripción de imperativos cortos y frases de 1 a 3 palabras.
- No se documenta soporte de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Dictado de voz para desarrolladores: el modelo transcribe jerga técnica y siglas (LLM, OCR, UI, push) sin censura, lo que lo hace adecuado para escribir código o notas en coreano por voz.
- Asistentes de voz en movilidad: con micrófono de AirPods y ruido de calle, la desambiguación de homófonos (Recall exacto 85 % en Homophone-60) reduce correcciones manuales en dictado en directo.
- Transcripción de reuniones con cambio de código: soporta mezcla ko↔en (CER 25,13 % en CS-120), útil en equipos técnicos bilingües.
- Subtitulado y actas de audio telefónico: el rendimiento en 8 kHz (Gold 8kHz 4,694 %) permite procesar grabaciones de call center.
- Moderación y análisis de contenido: la detección de tacos con F1 81,30 % sirve para clasificar audio de usuario en plataformas.
- Procesamiento por lotes en local: los pesos GGUF y los 782 M de parámetros permiten desplegar en CPU o GPU de consumo para pipelines de transcripción sin coste de API.
- Voice dictation en aplicaciones comerciales: la licencia Apache-2.0 y la ausencia de datos no comerciales permiten integrarlo en productos de pago.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (v4.2); no se han verificado de forma independiente.

| Benchmark | Metrica | Resultado |
|---|---|---|
| WildBench General (Gold 16k) | CER | 3,903 % |
| WildBench General (Gold 8kHz) | CER | 4,694 % |
| SVQ-800 Noisy | CER | 5,957 % |
| KO↔EN CS-120 | CER | 25,13 % |
| Real Latin | CER | 4,024 % |
| Silence Hallucination | tasa | 0,0 % |
| Homophone-60 | Recall exacto | 85,00 % |
| Homophone-60 | Confuser trap rate | 40,00 % |
| Homophone-60 | Onset exacto | 95,00 % |
| Homophone-60 | CER | 5,02 % |
| Profanity-120 | F1 | 81,30 % |
| Profanity-120 | Recall / Precision | 78,12 % / 84,75 % |
| Short-160 | CER | 3,41 % |
| Short-160 (1–3 palabras) | CER | 4,65 % |
| Short-160 | Negation flip | 4,76 % |
| Short-160 | Entidades en mayusculas | 85,71 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: en fp16, unos 1,6 GB para los 782 M de parámetros; en cuantización GGUF de 8 bits, menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; RTX 3060, RTX 4090, A100 o H100 sobran para inferencia.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna e incluso en iGPU con suficiente memoria compartida.
- Despliegue: el repo ofrece GGUF, por lo que es compatible con llama.cpp y Ollama; para safetensors se puede usar transformers o un servidor compatible con Qwen3-ASR (vLLM/TGI no confirmados para esta arquitectura).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| minpeter/koasr-0.6b | 782 M | no disponible | ko, en | Apache-2.0 | Afinado para dictado coreano, ruido y homófonos |
| Qwen/Qwen3-ASR-0.6B | 0,6 B | no disponible | multilingue | no disponible | Modelo base; sin el ajuste wild/homófono |
| Whisper large-v3 | ~1,55 B | 30 s por ventana | multilingue | MIT | Generalista, sin especialización en coreano coloquial |
| Whisper small | ~244 M | 30 s por ventana | multilingue | MIT | Menor precisión en coreano ruidoso |

La comparativa se limita a datos públicos de cada modelo; no se dispone de resultados cruzados en los mismos conjuntos de evaluación.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente.
- El CER de 25,13 % en cambio de código ko↔en es alto: no es fiable para transcripción bilingüe densa.
- La tasa de "confuser trap" del 40 % en Homophone-60 indica que aún confunde homófonos en una parte relevante de los casos.
- El modelo está especializado en coreano; su rendimiento en otros idiomas no está documentado.
- No se especifican sesgos demográficos ni de acento; el dataset de evaluación es propio y puede no representar todos los dialectos coreanos.
- Aunque declara 0 % de datos con licencia no comercial, la procedencia exacta del corpus de entrenamiento no se detalla.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios no evaluados.
- No se documenta longitud máxima de audio ni de contexto; audios largos pueden requerir segmentación.
- La fecha de creación (2026-12-02) y el ecosistema Qwen3-ASR deben verificarse contra el repositorio oficial antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minpeter/koasr-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Dataset de evaluación: https://huggingface.co/datasets/minpeter/koasr-wildbench
- Repositorio Qwen: no disponible
- Paper o blog técnico: no disponible
