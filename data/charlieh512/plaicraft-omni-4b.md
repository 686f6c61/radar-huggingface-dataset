# CharlieH512/plaicraft-omni-4b

## Resumen

plaicraft-omni-4b es un checkpoint de investigación de tipo "omni" orientado a agentes encarnados (embodied agents) en el videojuego Minecraft, desarrollado por el usuario CharlieH512 y publicado en Hugging Face. Se trata de un fine-tuning del modelo base Qwen/Qwen3.5-4B, ampliado con capacidades de entrada y salida que van más allá del texto: conversación full-duplex, speech-to-speech y control de teclado y ratón (keyboard-mouse), según las etiquetas del repositorio.

El modelo no está pensado como un asistente generalista, sino como un prototipo experimental para investigación en agentes que interactúan con entornos de juego en tiempo real. Combina el backbone lingüístico de Qwen3.5-4B con módulos adicionales (probablemente de audio y de acción motora) para operar en modo full-duplex, es decir, escuchando y actuando de forma simultánea.

Su relevancia actual es limitada pero ilustrativa: muestra la tendencia hacia modelos "omni" que unifican lenguaje, voz y control motor en un único checkpoint, y sirve como referencia para quienes investigan agentes encarnados con modelos de 4B parámetros. El acceso está restringido (gated) y la licencia aún no está decidida, por lo que no es apto para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de Qwen/Qwen3.5-4B) con módulos adicionales de audio y acción; detalles exactos no disponibles |
| Parametros totales | 4B (heredados del modelo base); número exacto tras el fine-tuning no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | other (not-yet-chosen); acceso restringido (gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de 4.000 millones de parámetros, y se presenta como un checkpoint de investigación con extensiones para conversación full-duplex, speech-to-speech y control de teclado y ratón. Las etiquetas del repositorio sugieren una arquitectura multimodal con al menos tres dominios: texto, audio (voz) y acción motora discreta (entradas de teclado y ratón para Minecraft). No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación destacable es la combinación de full-duplex (capacidad de recibir y emitir simultáneamente) con un agente encarnado en Minecraft, lo que exige sincronizar la comprensión del habla con la emisión de acciones de juego. El repositorio ocupa 32,6 GB, un tamaño coherente con un modelo de 4B acompañado de módulos de audio y posibles copias de pesos en precisión alta. No hay información pública sobre la metodología de entrenamiento ni sobre el pipeline de datos.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen3.5-4B.
- Conversación full-duplex: recepción y emisión simultánea de turnos.
- Speech-to-speech: entrada y salida de voz, según las etiquetas del repositorio.
- Control de teclado y ratón para agentes encarnados en Minecraft.
- Comportamiento como agente encarnado (embodied-agent) en entornos de juego.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Tool calling / function calling: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Visión: no disponible (no se menciona explícitamente).

## Casos de uso

- Investigación en agentes encarnados: el modelo puede usarse como base para estudiar cómo un LLM de 4B controla un agente en Minecraft mediante entradas de teclado y ratón, sirviendo de referencia reproducible en experimentos académicos.
- Prototipado de asistentes por voz full-duplex: su capacidad speech-to-speech permite experimentar con interfaces conversacionales que escuchan y responden sin turnos estrictos, útil en laboratorios de HCI.
- Simulación de jugadores automatizados: el control de teclado y ratón lo hace adecuado para generar comportamientos de juego en entornos de investigación, por ejemplo para estudiar interacción social entre agentes.
- Evaluación de modelos "omni": sirve como caso de estudio para comparar arquitecturas que unifican texto, voz y acción motora en un único checkpoint de 4B.
- Generación de datos sintéticos de interacción: puede producir trazas de conversación y acción en Minecraft para entrenar o evaluar otros agentes.
- Docencia y demostraciones: su tamaño (4B) y su enfoque experimental lo hacen manejable para demostraciones en cursos de IA sobre agentes y multimodalidad.
- Línea base en benchmarks de embodied AI: útil como punto de partida para comparar métodos de control motor con LLMs pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 4B en FP16 requiere aproximadamente 8-10 GB de VRAM solo para los pesos; en cuantización de 4 bits, alrededor de 3-4 GB. El repositorio de 32,6 GB sugiere que puede incluir módulos adicionales o múltiples precisiones, por lo que el requisito real podría ser mayor.
- GPU recomendadas: no disponibles. Por tamaño, cabría en GPUs consumer como RTX 3090, RTX 4090 o RTX 4080 en cuantizaciones bajas; para FP16 se recomendarían A100, H100 o L40S.
- Cabe en consumer GPU: probablemente sí en cuantización de 4-8 bits, aunque no hay confirmación oficial.
- Opciones de despliegue: el repositorio está etiquetado con vllm, lo que indica soporte previsto para vLLM. También podría servirse con TGI o llama.cpp si se generan pesos GGUF, aunque no se confirma.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| plaicraft-omni-4b | 4B | no disponible | Agente encarnado full-duplex en Minecraft | other (not-yet-chosen), gated | Restringida |
| Qwen/Qwen3.5-4B | 4B | no disponible | LLM generalista base | no disponible | Pública (modelo base) |
| Modelos de embodied agents en Minecraft (p. ej. Voyager, MineDojo) | variable | variable | Agentes de juego basados en LLMs | variable | Pública en su mayoría |

El modelo se diferencia de Qwen3.5-4B por sus módulos de audio y control motor, y de propuestas como Voyager o MineDojo por integrar voz full-duplex en el propio checkpoint en lugar de orquestar un LLM con herramientas externas. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Checkpoint de investigación: no está validado para producción y su uso previsto es experimental.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Licencia "other" con estado "not-yet-chosen": no hay claridad sobre permisos de uso comercial; debe consultarse al autor antes de cualquier despliegue.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe.
- Longitud de contexto no disponible: limita el diseño de aplicaciones que dependan de ventanas largas.
- Riesgo de alucinación: heredado del modelo base y no cuantificado en la información disponible.
- Sesgos: no documentados; al ser un fine-tuning sobre datos de Minecraft, puede presentar sesgos específicos del dominio de juego.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Tamaño del repositorio (32,6 GB) muy superior al de un 4B en FP16, lo que puede complicar el despliegue y el almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/CharlieH512/plaicraft-omni-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
