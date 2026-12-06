# leon80148/taigi-qwen3-tts-1.7b-lora-v7

## Resumen

Taigi Qwen3-TTS 1.7B LoRA v7 es un adaptador LoRA experimental para síntesis de voz (text-to-speech) en taiwanés hokkien (taigi), construido sobre el modelo base Qwen/Qwen3-TTS-12Hz-1.7B-Base de Alibaba Qwen. Lo desarrolla el usuario leon80148 y resuelve un problema concreto: dotar a un TTS generalista de capacidad de pronunciación y clonación de voz en una lengua de bajos recursos como el hokkien taiwanés, que no suele estar cubierta por los modelos comerciales.

El repositorio contiene únicamente los pesos del adaptador (rank 32, alpha 64, 250 módulos lineales del componente talker) y su configuración; no incluye dataset de entrenamiento ni grabaciones de referencia. La versión v7, etiquetada como `adapter-final` en el paso 768, es el punto de comparación actual del proyecto tras varias rondas de ajuste fino y evaluación auditiva, aunque el autor no declara aceptación por parte de hablantes nativos ni precisión tonal verificada.

Es relevante ahora porque demuestra un patrón práctico de especialización lingüística mediante PEFT sobre un TTS de 1,7B parámetros con salida a 12 Hz, un enfoque de bajo coste computacional para lenguas minoritarias. No obstante, se trata de un artefacto de investigación con licencia restrictiva y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el componente talker de Qwen3-TTS-12Hz-1.7B-Base (transformer TTS) |
| Parametros totales | No disponible (el adaptador LoRA es de rango 32 sobre 250 módulos lineales; el modelo base es de 1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el base se carga en bfloat16 en el ejemplo) |
| Idiomas soportados | Taiwánés hokkien (taigi); el campo de idioma del repo figura como "nan" |
| Licencia | research-use-notice (licencia "other"; uso experimental e investigación) |
| Formato de pesos | safetensors (adaptador PEFT), librería peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-TTS-12Hz-1.7B-Base, un modelo de síntesis de voz con representación de audio a 12 Hz y un componente "talker" que genera los tokens de audio. El LoRA tiene rango 32, alpha 64 y cubre 250 módulos lineales del talker; es un adaptador completo y autónomo, no requiere apilar versiones anteriores. No es compatible con las variantes 0,6B, CustomVoice ni VoiceDesign del modelo base.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor indica que la v7 resultó de múltiples rondas de ajuste fino y evaluación auditiva, y que las versiones v8 a v10 no la superaron. La integración recomendada usa `qwen-tts==0.1.1`, `transformers==4.57.3`, `peft==0.17.1` y PyTorch 2.8.0+cu128, con atención SDPA y decodificación por muestreo (top_k 50, top_p 1.0, temperature 0.9, repetition_penalty 1.05).

## Capacidades

- Síntesis de voz (text-to-speech) en taiwanés hokkien a partir de texto.
- Clonación de voz mediante audio de referencia, con modo `x_vector_only_mode` basado en el embedding del hablante.
- Generación no streaming (`non_streaming_mode`) y control de longitud mediante `max_new_tokens`.
- Procesamiento de texto largo recomendado por segmentación en signos de puntuación.
- Control de muestreo independiente para el talker y el subtalker (temperatura, top_k, top_p).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Investigación en TTS para lenguas minoritarias: servir como base reproducible para experimentar con especialización lingüística mediante LoRA sobre un modelo Qwen3-TTS, comparando versiones del adaptador.
- Demostraciones de clonación de voz en taigi: generar audio con la voz de un hablante autorizado a partir de una grabación de referencia, útil en prototipos de preservación lingüística.
- Preservación y divulgación del hokkien taiwanés: producir locuciones de material educativo o divulgativo, revisando siempre la calidad tonal con hablantes nativos.
- Pruebas de integración PEFT: validar pipelines de carga de adaptadores sobre modelos TTS con la combinación de versiones indicada (qwen-tts, transformers, peft).
- Evaluación comparativa de adaptadores: usar la v7 como referencia base para medir mejoras de versiones posteriores en inteligibilidad y similitud de voz.
- Prototipos de doblaje o locución controlada: generar fragmentos cortos segmentados por puntuación para su revisión manual antes de cualquier uso público.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no aporta métricas objetivas (MOS, WER, similitud de hablante) ni comparaciones cuantitativas; solo menciona rondas de evaluación auditiva subjetiva sin datos numéricos.

## Requisitos de hardware

- El ejemplo oficial carga el modelo base en `bfloat16` sobre `cuda:0`, lo que implica disponer de una GPU con memoria suficiente para un modelo de 1,7B en bf16 (orientativamente más de 4 GB solo para pesos, sin contar activaciones y buffers de audio).
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 4090 o A100/H100 son holgadas, y una GPU consumer de gama media-alta con suficiente VRAM podría bastar.
- Despliegue: el patrón documentado usa la librería `qwen-tts` con PEFT y PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables directamente a este TTS).
- Latencia y throughput: no disponibles.
- No se proporciona Space de inferencia alojado con esta subida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Taigi Qwen3-TTS 1.7B LoRA v7 | Adaptador sobre base 1,7B | No disponible | research-use-notice | Hugging Face (adaptador) | Especializado en taigi; sin benchmarks |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | 1,7B | No disponible | Apache-2.0 (upstream) | Hugging Face | Base generalista; el LoRA no hereda derechos comerciales plenos |
| Variantes Qwen3-TTS 0,6B / CustomVoice / VoiceDesign | 0,6B / otras | No disponible | Según upstream | Hugging Face | No compatibles con este adaptador |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo experimental: el autor no declara aceptación por hablantes nativos ni precisión tonal, de sandhi tonal, de continuidad en frases largas ni de similitud de voz.
- Riesgo de errores de pronunciación y entonación en taigi; se recomienda revisión humana del audio generado.
- Licencia `research-use-notice`: la licencia Apache-2.0 del modelo base no otorga por sí sola derechos de redistribución o uso comercial a este ajuste fino; consultar LICENSE y SOURCE_NOTICES.md.
- No incluye dataset ni grabaciones de referencia; el usuario debe aportar audio de referencia con derechos de uso.
- Solo compatible con el base Qwen3-TTS-12Hz-1.7B-Base en la revisión indicada; no funciona con 0,6B, CustomVoice ni VoiceDesign.
- Sin benchmarks publicados ni Space de inferencia; el rendimiento en producción no está caracterizado.
- Posibles sesgos derivados de los datos de ajuste no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/leon80148/taigi-qwen3-tts-1.7b-lora-v7
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Licencia del repositorio: LICENSE (incluido en el repo)
- Avisos de terceros: SOURCE_NOTICES.md (incluido en el repo)
