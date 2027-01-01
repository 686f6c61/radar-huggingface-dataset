# hanzoai/zen-custom-voice

## Resumen
Zen Custom Voice es un modelo de síntesis de voz (text-to-speech) de pesos abiertos con capacidad de adaptación de voz personalizada en modo zero-shot. La versión `hanzoai/zen-custom-voice` es una distribución "Hanzo AI Edition" derivada mediante fine-tuning del modelo canónico `zenlm/zen-custom-voice`, desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation dentro de la suite Zen LM. Está pensado para su uso en Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`.

El modelo resuelve el problema de generar locuciones con una voz concreta a partir de una referencia de audio, sin necesidad de reentrenar por cada voz. Según los metadatos del Hub, cuenta con aproximadamente 1.916 millones de parámetros, se distribuye en formato `safetensors` con una etiqueta de arquitectura `qwen3_tts` y un tamaño de repositorio de 4,5 GB. Soporta inglés y chino.

Su relevancia actual radica en que combina licencia Apache-2.0, pesos abiertos y clonación de voz zero-shot en un único paquete compatible con `transformers`, lo que facilita integrarlo en pipelines propios de síntesis de voz sin depender de APIs cerradas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `qwen3_tts` (según etiqueta del Hub; detalles internos no disponibles) |
| Parámetros totales | 1.916.676.352 |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La información disponible identifica el modelo con la etiqueta `qwen3_tts`, lo que sugiere una arquitectura de síntesis de voz basada en la familia Qwen3 aplicada a TTS, con un total de 1.916.676.352 parámetros. La model card menciona la etiqueta `12hz`, que apunta a una frecuencia de operación de 12 Hz en el componente de generación de audio, aunque no se detalla su significado exacto ni el diseño de capas.

El modelo es un fine-tuning de `zenlm/zen-custom-voice` (relación `finetune` declarada en los metadatos). No se publican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La capacidad diferencial declarada es la adaptación de voz personalizada zero-shot, es decir, clonar una voz a partir de una muestra de referencia sin ajuste adicional.

## Capacidades
- Síntesis de voz (text-to-speech) en inglés y chino.
- Clonación de voz zero-shot: adaptación a una voz de referencia sin reentrenamiento.
- Etiqueta `12hz` asociada al pipeline de generación de audio.
- Compatibilidad con la librería `transformers` y con endpoints compatibles (`endpoints_compatible`).
- Integración prevista con Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`.
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades de agentes o razonamiento multi-paso: no disponible.
- Capacidades multimodales adicionales (visión, audio de entrada distinto de la referencia de voz): no disponible.

## Casos de uso
- Locución de contenidos en inglés y chino con una voz de marca concreta: se aporta una muestra de referencia y el modelo genera audio con esa voz para vídeos, podcast o audiolibros, gracias a la clonación zero-shot.
- Atención al cliente con voz corporativa: se integra en un servicio que convierte las respuestas textuales en audio usando una voz fija de la empresa, sin reentrenar el modelo por cada despliegue.
- Doblaje y localización de material entre inglés y chino: el soporte de ambos idiomas permite generar versiones localizadas manteniendo una voz coherente.
- Accesibilidad: lectura en voz alta de documentos y contenidos web con una voz personalizada para usuarios con discapacidad visual.
- Generación de audio para asistentes y agentes conversacionales: el modelo puede servir como capa de salida de voz en agentes desplegados en `hanzo-engine` o en endpoints compatibles.
- Producción de avisos y notificaciones automatizadas: mensajes de sistema, alarmas o recordatorios en inglés o chino con una voz consistente, sin coste de APIs externas gracias a la licencia Apache-2.0.
- Prototipado de experiencias de voz en investigación: al estar en `safetensors` y ser compatible con `transformers`, permite experimentar con clonación de voz en entornos propios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 1.916.676.352 parámetros en `safetensors` (aproximadamente 3,8 GB en fp16 solo para pesos) se requeriría al menos esa cantidad más el overhead del runtime de TTS, aunque no se confirma en la documentación.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por tamaño de pesos podría ser viable en GPUs con 8 GB o más en precisión reducida, pero no hay datos oficiales.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
La model card menciona otros modelos de la suite Zen LM, aunque no aporta datos de rendimiento para comparar:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hanzoai/zen-custom-voice | 1.916.676.352 | No disponible | Apache-2.0 | Hugging Face |
| zenlm/zen-custom-voice | No disponible | No disponible | Apache-2.0 (según model card) | Hugging Face |
| zenlm/zen-tts-1.7b | No disponible (nombre sugiere 1.7B) | No disponible | No disponible | Hugging Face |
| zenlm/zen-tts-0.6b | No disponible (nombre sugiere 0.6B) | No disponible | No disponible | Hugging Face |
| zenlm/zen-voice-design | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de benchmarks ni de datos de rendimiento comparativo entre estos modelos.

## Limitaciones y advertencias
- Idiomas limitados a inglés y chino; no se declara soporte para castellano ni otros idiomas.
- Riesgo de alucinación y artefactos de audio: no se documentan métricas de calidad ni evaluaciones de robustez.
- La clonación de voz zero-shot implica riesgos de uso indebido (suplantación de identidad, deepfakes); la licencia Apache-2.0 no impone restricciones de uso ético, por lo que la responsabilidad recae en el integrador.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe conservar `LICENSE` y `NOTICE` del repositorio.
- Es una edición derivada de `zenlm/zen-custom-voice` orientada a Hanzo Cloud y `hanzo-engine`; puede haber diferencias de comportamiento respecto al modelo canónico no documentadas.
- No se especifican requisitos de hardware ni límites de contexto, lo que dificulta planificar despliegues en producción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia pública de validación por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/hanzoai/zen-custom-voice
- Modelo base: https://huggingface.co/zenlm/zen-custom-voice
- Zen LM: https://zenlm.io
- Documentación: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Colección Zen TTS: https://huggingface.co/collections/zenlm/zen-3-tts-speech-and-voice-design
- Zen TTS 1.7B: https://huggingface.co/zenlm/zen-tts-1.7b
- Zen TTS 0.6B: https://huggingface.co/zenlm/zen-tts-0.6b
- Zen Voice Design: https://huggingface.co/zenlm/zen-voice-design
