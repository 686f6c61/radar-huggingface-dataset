# D1-3105/LFM3-look-tool

## Resumen

LFM3-look-tool es un adaptador LoRA publicado por el usuario D1-3105 sobre el modelo base LiquidAI/LFM3-Omni-2B, un modelo multimodal de 2.000 millones de parámetros aproximadamente orientado a entradas de texto, imagen y audio. El adaptador no modifica los codificadores de visión o audio ni los embeddings: solo ajusta las cuatro últimas capas de texto del modelo base para mejorar la emisión proactiva y repetida de llamadas a la herramienta `tgcall__look` en un asistente de voz con OpenClaw.

El problema que resuelve es específico: en conversaciones por voz con acceso a cámara, el asistente debe invocar `tgcall__look` de forma proactiva, repetir la llamada cuando el usuario formula preguntas visuales de seguimiento tras imágenes previas y manejar capturas con `source=turn`. El adaptador se entrenó con datos privados de destilación multimodal derivados de llamadas reales, en el formato de prompt y herramientas de OpenClaw.

Su relevancia es limitada pero clara: es un ejemplo de ajuste fino de bajo rango (1.343.488 parámetros entrenables) para especializar un modelo omni de 2B en un flujo de tool calling concreto, con artefactos listos para PEFT y para llama.cpp en formato GGUF F16. El repositorio no tiene descargas ni likes en el momento de la consulta y no declara licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal (LiquidAI/LFM3-Omni-2B); se ajustan las 4 últimas capas de texto (20-23) |
| Parametros totales | No disponible para el adaptador; 1.343.488 parámetros entrenables en el LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en safetensors; GGUF F16 para llama.cpp; el modelo base se distribuye aparte en Q4_K_M y otras cuantizaciones de GGUF |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | PEFT LoRA (adapter_model.safetensors, adapter_config.json); GGUF (lfm3-look-v3g-last4mlp-10ep-f16.gguf) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 8, alpha 16 y dropout 0.0 sobre las capas de texto 20 a 23 del modelo base LiquidAI/LFM3-Omni-2B. Los módulos objetivo son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj`, `out_proj` y `feed_forward.w1`, `w2` y `w3`. Los codificadores de visión y audio, los embeddings y la LM head permanecen congelados, de modo que el coste de entrenamiento y el tamaño del adaptador son reducidos.

El entrenamiento se realizó con un conjunto de datos privado de destilación multimodal derivado de llamadas, en el formato completo de prompt y herramientas de OpenClaw. La model card menciona técnicas como el enmascarado de historial, el ponderado de tokens de llamadas a herramientas, ejemplos solo de herramienta, anclas sin herramienta y anclaje KL de las respuestas fundamentadas en imagen respecto al modelo base. No se indica número de tokens de entrenamiento, composición detallada del dataset ni metodología de optimización más allá de lo citado.

## Capacidades

- Generación de texto y razonamiento multimodal heredados del modelo base LFM3-Omni-2B (texto, imagen y audio).
- Tool calling: el adaptador está específicamente orientado a emitir y repetir llamadas a la herramienta `tgcall__look`.
- Llamadas proactivas a herramientas en turnos de conversación por voz.
- Preguntas visuales de seguimiento sobre imágenes de cámara ya enviadas en turnos anteriores.
- Manejo de capturas con `source=turn`.
- Integración en formato PEFT con transformers y en llama.cpp mediante `--lora`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido, visión, audio y agentes de múltiples pasos: dependen del modelo base; su comportamiento concreto tras el LoRA no está documentado.

## Casos de uso

- Asistente de voz con cámara en OpenClaw: el adaptador hace que el modelo invoque `tgcall__look` de forma proactiva cuando detecta una consulta visual, evitando respuestas sin evidencia de imagen.
- Seguimiento de preguntas visuales en conversaciones multi-turno: tras una primera imagen capturada, el modelo repite la llamada `tgcall__look` si el usuario pregunta por un detalle nuevo en lugar de responder de memoria.
- Integración en pipelines de llamadas telefónicas con análisis de imagen: combinando el modelo base con `llama-server --jinja --lora`, permite desplegar en CPU o GPU de consumo un asistente que alterna texto, audio e imagen.
- Evaluación de ajustes LoRA para tool calling: sirve como referencia de configuración (rango 8, alpha 16, últimas 4 capas, módulos de atención y MLP) para experimentos similares sobre modelos omni de 2B.
- Prototipado de agentes con restricciones de hardware: el tamaño del adaptador (1,34 M de parámetros) permite entrenar y distribuir especializaciones sin duplicar el modelo base.
- Ajuste de la emisión de capturas (`source=turn`): útil en entornos de voz donde la imagen debe vincularse al turno concreto y no a la sesión completa, por ejemplo en atención remota con cámara fija.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El adaptador suma 1.343.488 parámetros entrenables en LoRA, pero el peso completo a cargar corresponde al modelo base LFM3-Omni-2B y a sus codificadores de visión y audio.
- GPU recomendadas: no disponible. No se especifican requisitos de GPU en la model card.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; el despliegue vía llama.cpp con cuantización Q4_K_M del modelo base está documentado como opción.
- Opciones de despliegue: PEFT con transformers y `AutoModelForMultimodalLM` en bfloat16 con `device_map="auto"`; llama.cpp mediante `llama-server` con `-m` para el modelo cuantizado, `--mmproj` para el proyector multimodal, `--jinja` para plantilla de chat y `--lora` para el adaptador GGUF F16.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-look-tool | Adaptador LoRA con 1.343.488 parámetros entrenables sobre LFM3-Omni-2B | No disponible | Adaptador PEFT + GGUF LoRA | No disponible | Hugging Face: D1-3105/LFM3-look-tool |
| LiquidAI/LFM3-Omni-2B | Nominal 2B | No disponible | Omni (texto, imagen, audio) | No disponible en la información | Hugging Face |
| Adaptadores LoRA genéricos para tool calling | No aplicables | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento ni de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado para un flujo muy concreto (OpenClaw, herramienta `tgcall__look`, `source=turn`); fuera de ese dominio su comportamiento no está documentado.
- La licencia del adaptador no está declarada; el uso comercial depende de la licencia del modelo base LiquidAI/LFM3-Omni-2B, que tampoco se detalla en la información disponible. Verificar antes de producción.
- No se indican idiomas de entrenamiento ni cobertura multilingüe.
- Riesgo de alucinación y sesgos: heredados del modelo base y no cuantificados en la información disponible; el uso de KL anchoring con respuestas fundamentadas en imagen se menciona en el entrenamiento, pero sin métricas.
- El repositorio se muestra con 0 descargas y 0 likes y un tamaño de repositorio de 0.0 GB en el recuento de la plataforma; el recuento de parámetros del modelo base no está verificado.
- El adaptador no modifica los codificadores de visión y audio ni los embeddings; cualquier mejora implementada queda limitada al decodificador de texto en las capas 20-23.
- Para el despliegue en llama.cpp hace falta el modelo base en GGUF cuantizado y el proyector multimodal `mmproj-LFM3-Omni-2B-Q4_K_M.gguf`, que no forman parte de este repositorio.
- El uso de `trust_remote_code=True` al cargar el modelo base supone ejecutar código de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/D1-3105/LFM3-look-tool
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
