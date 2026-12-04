# autotrust/TTS-V8

## Resumen

TTS-V8 es un modelo de síntesis de voz (text-to-speech) en chino desarrollado por el usuario autotrust y publicado en Hugging Face. Está diseñado específicamente para entornos de centro de llamadas (call center), cubriendo escenarios de atención al cliente, ventas y cobros, con énfasis en una escucha natural similar a una llamada telefónica real, alta fidelidad de timbre y salida en streaming de baja latencia. El modelo se distribuye con pesos completos listos para inferencia y una arquitectura basada en `qwen3_tts`, con 1.928.677.440 parámetros (aproximadamente 1,93 mil millones).

La propuesta de valor del modelo gira en torno a tres ejes: seis voces de negocio integradas (tres masculinas y tres femeninas), clonación de voz a partir de audio de referencia arbitrario, y streaming bidireccional que admite entrada incremental carácter a carácter desde un LLM, con un primer paquete de audio de hasta unos 90 ms. Además, incluye ajuste de velocidad de habla manteniendo el tono (rango 0,5 a 2,0) y tratamiento automático de la lectura de números de pedido, números de tarjeta, importes y fechas.

Es relevante ahora porque ataca directamente el despliegue en producción de agentes de voz para telefonía: soporte nativo de vLLM-Omni para servicio de alta concurrencia, streaming de baja latencia y voces predefinidas orientadas a dominios concretos. No obstante, el modelo está etiquetado únicamente para chino (`zh`), su licencia es de componentes mixtos y no cuenta con descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_tts (text-to-speech), según tags del repositorio |
| Parametros totales | 1.928.677.440 (~1,93 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh) |
| Licencia | other / mixed-components (ver LICENSE.md) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 4,6 GB |
| Pipeline | text-to-speech |
| Voces integradas | 6 (3 masculinas, 3 femeninas) |
| Rango de velocidad | 0,5 a 2,0 (manteniendo tono) |
| Latencia de primer paquete | ~90 ms (modo extremo) / ~0,45 s (streaming por frase) |

## Arquitectura y entrenamiento

La información disponible identifica la arquitectura como `qwen3_tts`, un modelo de síntesis de voz construido sobre la familia Qwen3, con cerca de 1,93 mil millones de parámetros y pesos en formato safetensors. El repositorio ocupa 4,6 GB, coherente con pesos en precisión completa o media para ese número de parámetros. No se detallan en la model card la composición del dataset de entrenamiento, el número de horas de audio, ni si se aplicaron etapas de RLHF, DPO u otras técnicas de alineación.

Sí se documentan innovaciones funcionales relevantes: streaming bidireccional con dos modos (streaming por frase, con primer paquete en torno a 0,45 s, y streaming "ultrarrápido" por token, con primer paquete de unos 90 ms), ajuste de velocidad de habla preservando el tono, y un preprocesado específico para la lectura correcta de números de pedido, tarjetas, importes y fechas en contextos de negocio. También se indica soporte nativo para servir el modelo con vLLM-Omni en escenarios de alta concurrencia.

## Capacidades

- Síntesis de voz en chino con calidad orientada a conversación telefónica natural.
- Seis voces de negocio predefinidas: `service_female`, `service_male`, `sales_female`, `sales_male`, `bank_collection_male` y `bank_collection_female`.
- Clonación de voz a partir de audio de referencia arbitrario (voice cloning).
- Streaming bidireccional con entrada incremental desde un LLM, incluyendo modo por frase y modo por token de baja latencia.
- Ajuste de velocidad de habla de 0,5 a 2,0 veces manteniendo el tono.
- Normalización de lectura de números de pedido, números de tarjeta, importes, fechas y texto mixto con inglés.
- Despliegue de alta concurrencia mediante vLLM-Omni.
- No se documentan capacidades de reconocimiento de voz, visión, tool calling ni razonamiento multi-paso; es un modelo exclusivamente de TTS.

## Casos de uso

- Atención al cliente telefónica automatizada: el modelo genera respuestas habladas en chino con voces de servicio (`service_female`, `service_male`) y streaming por frase, de modo que el agente de voz puede empezar a sonar antes de que el LLM termine de redactar la respuesta completa, reduciendo la latencia percibida en la llamada.
- Cobros y recordatorios de pago: las voces `bank_collection_male` y `bank_collection_female` están pensadas para este dominio, y la lectura automática de importes, fechas y números de tarjeta evita errores de pronunciación en mensajes sensibles.
- Ventas salientes y telemarketing: las voces `sales_female` y `sales_male` permiten generar guiones promocionales con velocidad ajustable (por ejemplo, 1,2 veces para mensajes densos) manteniendo un tono natural.
- Integración con LLM en tiempo real: el modo de streaming por token admite alimentar el texto carácter a carácter a medida que el LLM lo produce, con primer paquete de audio en torno a 90 ms, adecuado para asistentes conversacionales de baja latencia.
- Clonación de voz corporativa: a partir de un audio de referencia se puede replicar una voz de marca concreta para todos los mensajes automatizados, manteniendo consistencia de identidad sonora.
- Despliegue de alta concurrencia en infraestructura propia: con vLLM-Omni se puede servir el modelo a múltiples llamadas simultáneas en un centro de contacto, aprovechando las seis voces integradas sin necesidad de entrenamiento adicional.
- Generación de audios de formación y demos: la síntesis offline de fragmentos largos (la model card usa un guion de unos 230 caracteres con números, fechas e inglés) sirve para producir material de entrenamiento o pruebas de calidad de agentes humanos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta métricas de latencia operativa: primer paquete de audio de aproximadamente 90 ms en modo streaming por token y de aproximadamente 0,45 s en modo streaming por frase. No se proporcionan valores de MOS, WER, similitud de altavoz ni comparaciones cuantitativas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 1,93 mil millones de parámetros, los pesos en fp16 rondarían unos 3,9 GB, por lo que en la práctica cabría en GPUs de consumo con 8 GB o más, aunque esta estimación es orientativa y no está confirmada por el autor.
- GPU recomendadas: no disponible. Para servicio de alta concurrencia con vLLM-Omni se requerirían GPUs de centro de datos (A100, H100 o similares), pero el autor no publica una tabla de hardware recomendado.
- GPU de consumo: no confirmado. Por tamaño de parámetros sería viable en RTX 4090, RTX 3090 o GPUs con 8-12 GB de VRAM, sujeto a verificación empírica.
- Opciones de despliegue: vLLM-Omni (soporte nativo indicado por el autor); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer paquete de ~90 ms (streaming por token) y ~0,45 s (streaming por frase); no se publican cifras de throughput ni de concurrencia máxima.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos comparables que permitan una comparación rigurosa. Se indica "no disponible".

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| TTS-V8 (autotrust) | ~1,93 mil M | no disponible | zh | other / mixed-components | TTS para call center, 6 voces, streaming ~90 ms |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: el modelo está etiquetado únicamente para chino (`zh`); no se documenta soporte de castellano ni de otros idiomas.
- Licencia: se trata de una licencia `other` con nombre `mixed-components`, lo que implica que distintos componentes pueden tener condiciones distintas. Es imprescindible revisar `LICENSE.md` antes de cualquier uso comercial; no se puede asumir permisividad.
- Madurez: el repositorio registra 0 descargas y 0 valoraciones en el momento de la ficha, por lo que no existe validación comunitaria sobre calidad o estabilidad.
- Falta de datos de evaluación: no hay benchmarks objetivos (MOS, WER, similitud de altavoz) publicados, lo que dificulta comparar su calidad real frente a alternativas.
- Clonación de voz: la funcionalidad de voice cloning conlleva riesgos de suplantación de identidad y uso fraudulento; requiere consentimiento explícito de la voz de referencia y cumplimiento normativo.
- Dominio acotado: las voces integradas están orientadas a servicio, ventas y cobros; su idoneidad fuera de esos contextos no está documentada.
- Riesgo de alucinación y errores de pronunciación: aunque se indica normalización de números y fechas, no se publican tasas de error en lectura de datos críticos (importes, números de tarjeta), por lo que en producción conviene validar estos casos.
- Hardware: no se publican requisitos oficiales de VRAM ni configuraciones de despliegue probadas, salvo la mención a vLLM-Omni.
- Fecha de creación del repositorio: 2026-12-04, según los metadatos, dato que conviene verificar por si se trata de un error de la plataforma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/autotrust/TTS-V8
- Licencia: https://huggingface.co/autotrust/TTS-V8/blob/main/LICENSE.md
- Demos de audio (voces integradas): https://huggingface.co/autotrust/TTS-V8/tree/main/demos
- No se han encontrado en la información proporcionada papers, blogs, repositorios de código ni demos adicionales fuera del propio repositorio de Hugging Face.
