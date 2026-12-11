# Hebrish/Jachnun-GGUF

## Resumen

Jachnun-GGUF es la version cuantizada en formato GGUF de Jachnun, un modelo de reconocimiento automatico del habla (ASR) desarrollado por el usuario Hebrish y especializado en conversaciones con cambio de codigo (code-switching) entre hebreo e ingles. El modelo base cuenta con 617.869.958 parametros (aproximadamente 618 millones) y esta pensado para transcribir audio donde los hablantes alternan entre ambos idiomas dentro de una misma frase, un escenario frecuente en comunidades bilingues y en entornos profesionales israelies.

La arquitectura se basa en Parakeet con decodificacion TDT (Token-and-Duration Transducer), un esquema que predice simultaneamente tokens y duraciones, lo que permite una transcripcion no autoregresiva mas eficiente que los transductores clasicos. La distribucion en GGUF esta orientada a `transcribe.cpp`, lo que facilita su despliegue en entornos con recursos limitados sin necesidad de infraestructura GPU dedicada.

El modelo es relevante porque cubre un nicho poco atendido: el ASR code-switching hebreo-ingles con licencia CC-BY-4.0, que permite uso comercial con atribucion. No obstante, el acceso esta restringido (gated) en Hugging Face y el repositorio no registra descargas ni likes en el momento de la consulta, lo que indica una adopcion todavia incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet con decodificacion TDT (Token-and-Duration Transducer) |
| Parametros totales | 617.869.958 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato GGUF; variantes concretas no especificadas) |
| Idiomas soportados | ingles (en), hebreo (he) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (modelo base en formato original no especificado) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Parakeet con decodificacion TDT (Token-and-Duration Transducer). Este esquema combina un encoder acustico con un predictor que emite conjuntamente tokens y duraciones, lo que reduce el numero de pasos de decodificacion frente a los transductores tradicionales y mejora la latencia en inferencia. El modelo esta disenado especificamente para code-switching hebreo-ingles, lo que implica que el entrenamiento incorporo datos con alternancia de idiomas a nivel de frase y posiblemente de palabra.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni innovaciones adicionales mas alla de la propia decodificacion TDT. Tampoco se detalla si el modelo base se entreno desde cero o mediante fine-tuning de un checkpoint Parakeet preexistente.

## Capacidades

- Transcripcion automatica del habla (ASR) en hebreo e ingles.
- Manejo de code-switching: transcribe utterances donde se alternan hebreo e ingles.
- Decodificacion TDT: emision conjunta de tokens y duraciones, con inferencia eficiente.
- Formato GGUF compatible con `transcribe.cpp` para despliegue en CPU y entornos ligeros.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta modo thinking, vision ni audio mas alla de la propia entrada de voz.
- Capacidades multilingues limitadas a los dos idiomas declarados (en, he).

## Casos de uso

- Transcripcion de reuniones bilingues: en entornos corporativos israelies donde los participantes alternan hebreo e ingles, el modelo puede generar transcripciones que preservan ambos idiomas sin segmentacion manual previa.
- Subtitulado de contenido audiovisual: para videos, podcasts o clases donde los ponentes mezclan hebreo e ingles, el modelo permite generar subtitulos con marcas de idioma por segmento.
- Atencion al cliente en centros de llamadas: transcripcion de conversaciones de soporte donde el cliente habla hebreo y el agente ingles (o viceversa), facilitando el analisis posterior y el cumplimiento normativo.
- Documentacion clinica o legal dictada: transcripcion de notas dictadas por profesionales bilingues, reduciendo el trabajo manual de reescritura.
- Investigacion sociolinguistica: analisis de corpus de habla espontanea con cambio de codigo, donde el modelo proporciona transcripciones base para anotacion posterior.
- Despliegue en edge o en servidores sin GPU: gracias al formato GGUF y a sus 618 millones de parametros, puede ejecutarse en CPU mediante `transcribe.cpp` en entornos con recursos limitados, como dispositivos locales o contenedores sin aceleracion hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 617,9 millones de parametros, una cuantizacion en FP16 requeriria aproximadamente 1,2 GB de pesos; en Q8 rondaria los 0,7 GB y en Q4 los 0,4 GB, sin contar el overhead del encoder acustico y del runtime.
- GPU recomendadas: no especificadas. Por tamano, cualquier GPU consumer con 4 GB o mas de VRAM deberia ser suficiente en cuantizaciones bajas.
- Compatibilidad con GPU consumer: previsiblemente si (RTX 3060, RTX 4060, etc.), aunque no hay confirmacion oficial.
- Opciones de despliegue: `transcribe.cpp` (formato nativo GGUF); no se documenta soporte para vLLM, TGI, llama.cpp u Ollama, que estan orientados a modelos de lenguaje y no a ASR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Jachnun-GGUF | 617,9 M | en, he | no disponible | CC-BY-4.0 | GGUF | Gated en HF |
| Whisper large-v3 | 1.550 M | multilingue (incluye he) | 30 s de audio | MIT | safetensors, GGML | Publico en HF |
| Whisper small | 244 M | multilingue | 30 s de audio | MIT | safetensors, GGML | Publico en HF |
| NVIDIA Parakeet-TDT-0.6B | 600 M | en (mayoritariamente) | no disponible | CC-BY-4.0 | NeMo | Publico en HF |

La comparativa se basa en caracteristicas publicas de modelos de la misma categoria; no se dispone de datos de rendimiento comparativo para Jachnun. Frente a Whisper, la ventaja declarada de Jachnun es su especializacion en code-switching hebreo-ingles; frente a Parakeet-TDT-0.6B de NVIDIA, comparte arquitectura y tamano pero anade cobertura de hebreo.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Sin datos publicados de benchmarks: no es posible verificar la calidad de transcripcion frente a alternativas establecidas.
- Cobertura limitada a dos idiomas: no se declara soporte para otras lenguas, lo que restringe su uso fuera de entornos hebreo-ingles.
- Riesgo de alucinacion en ASR: como todo modelo de transcripcion, puede generar texto plausible en segmentos de audio ruidoso o ininteligible.
- Sesgos desconocidos: no se documenta la composicion del dataset ni posibles sesgos dialectales o de acento.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero exige cumplir las condiciones de la licencia y citar la autoria.
- Adopcion incipiente: cero descargas y cero likes en el momento de la consulta, sin evidencia de uso en produccion ni de mantenimiento activo.
- Compatibilidad de runtime limitada: el formato GGUF esta orientado a `transcribe.cpp`; otras herramientas de inferencia ASR pueden no soportarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hebrish/Jachnun-GGUF
- Modelo base: https://huggingface.co/Hebrish/Jachnun
- DOI asociado: 10.57967/hf/11111
