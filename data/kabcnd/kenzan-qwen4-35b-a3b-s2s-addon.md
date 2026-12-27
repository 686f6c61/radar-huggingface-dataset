# kabcnd/Kenzan-Qwen4-35B-A3B-S2S-Addon

## Resumen

Kenzan-Qwen4-35B-A3B-S2S-Addon es un complemento (addon) de voz publicado por el usuario kabcnd sobre su modelo base Kenzan-Qwen4-35B-A3B-PinGrid-GGUF, orientado a pipelines de speech-to-speech (S2S) con evaluación de pronunciación, pensado para ejecutarse en Apple Silicon. El repositorio ocupa solo 0,4 GB, lo que indica que no contiene un modelo de lenguaje completo, sino los artefactos y configuración que se añaden al modelo base para habilitar las capacidades de voz.

Por los tags del repositorio se deduce una arquitectura compuesta que combina el modelo de lenguaje base (denominado "Qwen4-35B-A3B", presumiblemente un MoE de 35.000 millones de parámetros totales y 3.000 millones activos según la nomenclatura estándar A3B), el TTS Kokoro para síntesis de voz y el ASR Moonshine para transcripción, además de un módulo de evaluación de pronunciación. Esta información procede únicamente de los metadatos, no de una model card detallada.

El interés actual del proyecto reside en empaquetar un flujo completo de voz (escucha, razonamiento, respuesta hablada y corrección de pronunciación) en un único addon ligero sobre un modelo de lenguaje, con soporte declarado para Apple Silicon y acceso restringido bajo licencia mitnc-1.0. Al tener 0 descargas y 0 likes al momento de la consulta, no hay evidencia pública de uso ni validación externa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo base tipo MoE (según nomenclatura A3B) más addon S2S con Kokoro (TTS) y Moonshine (ASR); detalles de capas y atención no disponibles |
| Parámetros totales | No disponible para el addon (el nombre del base sugiere 35B, no confirmado) |
| Parámetros activos | No disponible para el addon (el nombre del base sugiere 3B activos, no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el base está en formato GGUF) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | mitnc-1.0 (licencia "other" en los metadatos de HF) |
| Formato de pesos | No disponible para el addon; modelo base en GGUF |
| Modelo base | kabcnd/Kenzan-Qwen4-35B-A3B-PinGrid-GGUF |
| Tamaño del repositorio | 0,4 GB |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Registro | No disponible |

## Arquitectura y entrenamiento

No hay información pública sobre la arquitectura interna del addon ni del modelo base. Los tags indican que el addon integra componentes de speech-to-speech: Kokoro para text-to-speech, Moonshine para speech-to-text y un módulo de evaluación de pronunciación (pronunciation-assessment). El modelo base pertenece a la familia "Kenzan-Qwen4-35B-A3B-PinGrid-GGUF", de nomenclatura compatible con un transformer de mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, pero ningún dato de capas, cabezas de atención, ventana de contexto o metodología de entrenamiento está disponible.

Tampoco se publican datos sobre entrenamiento: no se conoce el volumen de tokens, la composición del dataset, si hubo RLHF, DPO o ajuste por instrucciones, ni qué técnica concreta implementa el addon (adaptadores, prompt de sistema, orquestación de módulos, etc.). El tamaño del repositorio (0,4 GB) sugiere que el addon contiene pesos de los módulos de voz y configuración, no un fine-tuning completo del modelo de lenguaje. Arquivado como `finetune` en los metadatos respecto al base, pero sin detalle de método.

## Capacidades

- Reconocimiento automático de voz (ASR) en inglés mediante Moonshine.
- Síntesis de voz (TTS) en inglés mediante Kokoro.
- Conversión speech-to-speech: transcripción, respuesta en texto y nueva síntesis de voz.
- Evaluación de pronunciación, presumiblemente comparando la transcripción del usuario con una referencia.
- Razonamiento y generación de texto delegados al modelo base Kenzan-Qwen4-35B-A3B-PinGrid (capacidades concretas del base no disponibles).
- Soporte declarado para Apple Silicon.
- Soporte de tool calling, agentes, visión, audio nativo, matemáticas o código: no disponible.

## Casos de uso

- Práctica de idiomas con corrección de pronunciación: el pipeline transcribe al usuario con Moonshine, compara contra una referencia y devuelve una respuesta hablada con Kokoro, indicando errores de pronunciación en inglés.
- Tutoría de lectura en voz alta: el modelo base puede generar comentarios sobre el texto leído y el módulo de evaluación de pronunciación señalar las palabras mal articuladas.
- Asistente de voz local en Mac: al estar orientado a Apple Silicon y usar un addon ligero (0,4 GB) sobre un modelo en GGUF, se puede desplegar en un Mac con 32-64 GB de memoria unificada sin GPU dedicada.
- Prototipado de interfaces conversacionales: el formato S2S permite sustituir la transcripción manual por un ciclo de voz completo en demos o pruebas de concepto.
- Evaluación automática de fluidez: en grabaciones de alumnos o candidatos, el addon devuelve transcripción y puntuación de pronunciación sin servicio en la nube.
- Accesibilidad: lectura de respuestas generadas por el modelo base a personas con discapacidad visual, usando Kokoro como salida de voz en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El addon pesa 0,4 GB en disco; el modelo base está en GGUF y, con la nomenclatura de 35B, requeriría entre 20 y 24 GB para cuantizaciones Q4 y más de 40 GB en FP16, cifras orientativas según el tamaño nominal, no confirmadas.
- Plataforma declarada: Apple Silicon (Mac con memoria unificada); no se especifica el mínimo de RAM ni de chip.
- GPU dedicadas (A100, H100, RTX 4090): no disponible si están soportadas.
- Opciones de despliegue: GGUF implica compatibilidad potencial con llama.cpp u Ollama para el base; vLLM, TGI y latencias/throughput no disponibles.
- Al requerir acceso restringido (gated), es necesario aceptar las condiciones en Hugging Face antes de descargar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Voz | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| Kenzan-Qwen4-35B-A3B-S2S-Addon | No disponible (base 35B/3B activos) | No disponible | S2S en inglés con Kokoro y Moonshine | mitnc-1.0 (gated) | Hugging Face, acceso restringido | No disponible |
| Kenzan-Qwen4-35B-A3B-PinGrid-GGUF (base) | No disponible (nombre: 35B/3B activos) | No disponible | No disponible | No disponible | Hugging Face | No disponible |
| Alternativas S2S open source comparables | No disponible | No disponible | — | — | — | No disponible |

No hay datos verificables para comparar rendimiento o contexto; los metadatos no identifican modelos competidores concretos.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no hay validación multilingüe.
- No hay model card ni paper público, por lo que las capacidades, el método de integración y las limitaciones reales son desconocidos.
- Licencia mitnc-1.0: los términos exactos y las restricciones de uso comercial no se especifican en la información disponible; hay que revisar el texto de la licencia antes de producción.
- Acceso gated: requiere aceptar condiciones en Hugging Face; no se puede descargar ni integrar en pipelines automáticos sin aprobación.
- 0 descargas y 0 likes: sin evidencia de uso ni validación por terceros.
- Riesgo de alucinación del modelo base desconocido; al ser un modelo de 35B/3B activos, la calidad final depende del base, del que no hay benchmarks.
- Sin datos de contexto máximo ni de latencia, no es posible garantizar su comportamiento en conversaciones largas.
- La evaluación de pronunciación y los módulos Moonshine/Kokoro añaden latencias no medidas, un cuello de botella adicional frente a servidores TTS/ASR dedicados.
- Riesgo de sobreconfianza en la puntuación de pronunciación: no hay referencia sobre el criterio de evaluación ni métrica (p. ej. WER, GOP) publicada.

## Enlaces

- Hugging Face: https://huggingface.co/kabcnd/Kenzan-Qwen4-35B-A3B-S2S-Addon
- Modelo base: https://huggingface.co/kabcnd/Kenzan-Qwen4-35B-A3B-PinGrid-GGUF (según metadatos `base_model`)
- Repositorio del autor: https://huggingface.co/kabcnd
- Documentación de Kokoro (TTS): no disponible como enlace en la información proporcionada
- Documentación de Moonshine (ASR): no disponible como enlace en la información proporcionada
- Paper, blog o demo: no disponible
