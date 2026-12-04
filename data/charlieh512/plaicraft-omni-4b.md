# CharlieH512/plaicraft-omni-4b

## Resumen

plaicraft-omni-4b es un checkpoint de investigación publicado por el usuario CharlieH512 en Hugging Face, construido como un fine-tuning del modelo base Qwen/Qwen3.5-4B. El modelo está orientado a un caso de uso muy específico: la actuación como agente encarnado (embodied agent) dentro de Minecraft, con capacidades declaradas de full-duplex, speech-to-speech y control de teclado y ratón. Se distribuye con la librería vLLM y el tag "nemo", lo que sugiere un pipeline de entrenamiento basado en NeMo.

El interés del modelo radica en su enfoque multimodal y de tiempo real: no se limita a generar texto, sino que aspira a operar un entorno de juego mediante entradas de audio y salidas de acciones de teclado y ratón, manteniendo conversación simultánea (full-duplex). Esto lo sitúa en la intersección entre modelos de lenguaje, agentes autónomos y sistemas de voz interactiva.

No obstante, se trata de un checkpoint de investigación con cero descargas y cero likes en el momento de la consulta, acceso restringido (gated) y licencia aún no elegida ("not-yet-chosen"), lo que limita seriamente su uso en producción. El tamaño del repositorio (32,6 GB) es desproporcionado para un modelo de 4B parámetros, lo que apunta a pesos en precisión alta o a artefactos adicionales de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B); detalles no disponibles |
| Parametros totales | 4B (según el nombre del modelo y el base_model) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | not-yet-chosen (tag "license:other"; acceso gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parámetros, y se presenta como un fine-tuning del mismo (tags base_model:finetune). Los tags "nemo" y "vllm" indican que el entrenamiento se realizó presumiblemente con NVIDIA NeMo y que la inferencia está pensada para vLLM. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o SFT.

Las capacidades declaradas (full-duplex, speech-to-speech, embodied-agent, keyboard-mouse) sugieren una adaptación hacia entradas y salidas multimodales y hacia la emisión de acciones discretas de control. Sin embargo, la model card no detalla la arquitectura de los módulos de audio, el esquema de tokenización de acciones ni el mecanismo de sincronización full-duplex, por lo que estos aspectos deben considerarse no documentados.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.5-4B (no verificados en esta ficha).
- Control de agente encarnado en Minecraft: emisión de acciones de teclado y ratón (tag keyboard-mouse).
- Interacción full-duplex: capacidad declarada de mantener entrada y salida simultáneas.
- Speech-to-speech: procesamiento de voz de entrada y generación de voz de salida (según tags).
- Soporte de tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: orientado a agentes encarnados, según tags.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: audio implícito por speech-to-speech; visión no disponible.

## Casos de uso

- Investigación en agentes encarnados: el modelo puede emplearse como banco de pruebas para estudiar cómo un LLM de 4B traduce instrucciones en lenguaje natural a secuencias de acciones de teclado y ratón dentro de Minecraft, gracias a su adaptación específica al dominio.
- Estudio de sistemas full-duplex: permite experimentar con arquitecturas en las que el agente escucha y actúa a la vez, un escenario relevante para asistentes de voz interactivos y robótica de bajo nivel.
- Prototipado de asistentes de voz para entornos simulados: la combinación speech-to-speech y control de acciones facilita construir demos donde el usuario habla y el agente ejecuta tareas en un mundo virtual.
- Evaluación de fine-tunings sobre Qwen3.5-4B: sirve como referencia para comparar cómo un ajuste específico de dominio afecta a las capacidades generales del modelo base.
- Docencia y divulgación: útil para ilustrar en cursos o artículos el pipeline completo de un agente multimodal (audio, texto, acciones) sobre un modelo pequeño y desplegable con vLLM.
- Pruebas de integración con vLLM: al estar etiquetado para vLLM, puede usarse para validar despliegues de modelos con salidas estructuradas y control de agente en pipelines de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de 4B en FP16 se requieren aproximadamente 8-9 GB de VRAM solo para pesos; en BF16 similar. El repositorio ocupa 32,6 GB, lo que sugiere pesos en precisión alta o artefactos adicionales, por lo que el despliegue real puede necesitar más memoria de la esperada para 4B.
- GPU recomendadas: A100, H100 o L40S para despliegue con vLLM en producción; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en FP16.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090/3090 en FP16; en GPUs de 16 GB requeriría cuantización, no documentada.
- Opciones de despliegue: vLLM (etiqueta oficial), y presumiblemente llama.cpp/Ollama si se generan cuantizaciones GGUF, aunque no se ofrecen en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| plaicraft-omni-4b | 4B | no disponible | Agente encarnado Minecraft, full-duplex, speech-to-speech | not-yet-chosen, gated | Restringida |
| Qwen/Qwen3.5-4B | 4B | no disponible | LLM generalista | según Qwen (no verificada aquí) | Pública |
| Modelos de agentes Minecraft (p. ej. Voyager, basados en GPT-4) | variable | variable | Agente encarnado en Minecraft | variable | Investigación |

La comparación directa con alternativas de la misma categoría (agentes encarnados en Minecraft) es limitada porque la mayoría de propuestas se construyen sobre LLMs generalistas vía prompting, no mediante fine-tuning específico. No se dispone de datos de rendimiento para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia "not-yet-chosen": no está permitido asumir uso comercial; la licencia definitiva no está decidida y el tag "license:other" añade ambigüedad jurídica.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede bloquear despliegues automatizados.
- Checkpoint de investigación con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de robustez.
- Ausencia total de model card detallada: no hay información sobre datos de entrenamiento, sesgos, idiomas ni evaluación, lo que impide auditar el modelo.
- Riesgo de alucinación y de acciones erráticas en el entorno: al ser un agente encarnado, los fallos pueden traducirse en comportamientos no deseados dentro del juego o simulación.
- Tamaño del repo (32,6 GB) desproporcionado para 4B: posible confusión sobre qué artefactos descargar y mayor coste de almacenamiento.
- Sin garantías de soporte ni mantenimiento por parte del autor.
- No apto para producción sin una evaluación independiente y una licencia clara.

## Enlaces

- Hugging Face: https://huggingface.co/CharlieH512/plaicraft-omni-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
