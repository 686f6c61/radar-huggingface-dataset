# gshost1/phoneref-qwen35-4b-sft-v3-lora

## Resumen

PhoneRef Qwen3.5-4B SFT v3 es un adaptador LoRA de tipo PEFT publicado por el usuario gshost1 sobre el modelo base Qwen/Qwen3.5-4B. Se trata de un artefacto de investigación privado, orientado a inferencia, que no incluye estado de optimizador, scheduler, RNG ni scaler, por lo que su único propósito es el despliegue sobre el modelo base y no el reentrenamiento. El adaptador está etiquetado con los términos phoneref, ios-agent y tool-calling, lo que sitúa su dominio de aplicación en la automatización de un agente telefónico sobre iOS.

El ajuste se realizó con la receta interna v3-full-mix, compuesta por 5.749 filas de entrenamiento, aproximadamente 237 pasos y una única época, con un rango LoRA de 16 y alpha de 32 aplicado a las proyecciones de atención y MLP. El autor no declara métricas de evaluación ni resultados de benchmarks, y califica explícitamente el repositorio como artefacto de investigación privado.

Su relevancia radica en que ejemplifica el patrón de especialización de modelos pequeños (4B) mediante LoRA para tareas concretas de tool calling, un enfoque que reduce los requisitos de hardware frente a modelos mayores y permite iterar rápidamente sobre el comportamiento del agente. La información pública disponible es escasa: no se declaran idiomas soportados ni pipeline de inferencia.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B |
| Parametros totales | no disponible (adaptador; r=16, alpha=32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre las proyecciones de atención y de las capas MLP del modelo base Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parámetros. No se modifica la arquitectura del modelo base; el adaptador añade matrices de bajo rango entrenables que se fusionan o se aplican en tiempo de inferencia. El repositorio contiene únicamente pesos de inferencia, sin estado de optimizador, scheduler, RNG ni scaler, lo que confirma que no está pensado para reanudar el entrenamiento.

El entrenamiento siguió la receta denominada v3-full-mix, con 5.749 filas, aproximadamente 237 pasos y una sola época. No se especifican la composición del dataset, el número de tokens procesados ni si hubo etapas de RLHF o DPO; el autor tampoco documenta innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El prompting previsto utiliza la plantilla de chat incluida con el razonamiento desactivado (enable_thinking=False) y produce respuestas en el formato XML de tool calls propio de Qwen3.5.

## Capacidades

- Generación de tool calls en formato XML de Qwen3.5, orientada a la invocación de funciones desde un agente.
- Comportamiento de agente para iOS (etiqueta ios-agent), presumiblemente para orquestar acciones y llamadas del sistema en un entorno telefónico.
- Razonamiento en modo no-thinking: el adaptador está entrenado para operar con el razonamiento desactivado en la plantilla de chat.
- Generación de texto conversacional multi-turno heredada del modelo base Qwen3.5-4B.
- Capacidades multilingües: no declaradas en la información disponible.
- No se documentan capacidades de visión, audio ni modo thinking activo para este adaptador.

## Casos de uso

- Automatización de un agente telefónico en iOS: el adaptador se integra sobre Qwen3.5-4B para interpretar la intención del usuario y emitir tool calls XML que ejecuten acciones del sistema, aprovechando el ajuste específico en el dominio phoneref.
- Enrutamiento de llamadas y funciones en asistentes móviles: dado su entrenamiento en tool calling, puede decidir qué función invocar y con qué argumentos en flujos de atención al cliente dentro de una aplicación iOS.
- Prototipado rápido de agentes de voz o texto: al ser un LoRA de 0,1 GB, permite iterar sobre el comportamiento del agente sin reentrenar el modelo base completo.
- Investigación sobre especialización de modelos pequeños: sirve como caso de estudio de cómo un LoRA de rango 16 sobre un modelo de 4B puede adaptarse a un dominio concreto con 5.749 ejemplos y una época.
- Despliegue en entornos con recursos limitados: al requerir únicamente el modelo base de 4B más el adaptador, es viable en GPUs de consumo para pruebas y demostraciones.
- Evaluación comparativa de recetas de SFT: la receta v3-full-mix puede contrastarse con otras variantes del mismo autor para medir el efecto del tamaño y la composición del dataset en el comportamiento del agente.
- Integración en pipelines de CI para agentes: permite validar de forma automatizada que las tool calls generadas cumplen el esquema XML esperado antes de desplegar cambios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor declara explícitamente que no reclama cifras de evaluación para este artefacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia, un modelo base de 4B en precisión de 16 bits requiere del orden de 8 GB solo para pesos, cantidad que aumenta con la caché KV según la longitud de contexto.
- GPU recomendadas: no especificadas por el autor; por tamaño del modelo base, cabría esperar viabilidad en GPUs de consumo con suficiente VRAM y en aceleradores de datacenter para despliegues concurrentes.
- Cabe en GPU de consumo: previsiblemente sí para el modelo base de 4B, aunque no se documenta ninguna configuración concreta.
- Opciones de despliegue: no documentadas; al ser un adaptador PEFT sobre Qwen3.5-4B, requeriría cargar el adaptador junto al modelo base en el framework de inferencia elegido (por ejemplo, transformers con PEFT), si bien el autor no indica ninguna.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PhoneRef Qwen3.5-4B SFT v3 (LoRA) | Adaptador sobre base de 4B | no disponible | apache-2.0 | safetensors (PEFT) | Artefacto de investigación privado, sin benchmarks |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | no disponible en la información | safetensors | Modelo base sin especializar en tool calling |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables para comparar |

## Limitaciones y advertencias

- El autor califica el artefacto como investigación privada y no aporta métricas de evaluación, por lo que su rendimiento real en producción es desconocido.
- No se documentan sesgos conocidos, pero al derivar de un modelo base sin evaluación específica no puede descartarse la presencia de sesgos heredados.
- Riesgo de alucinación inherente a los modelos generativos; en tool calling, una llamada mal formada o con argumentos incorrectos puede provocar fallos en el agente.
- El adaptador está entrenado para operar con el razonamiento desactivado (enable_thinking=False); su comportamiento con el modo thinking activo no está garantizado.
- No se declaran idiomas soportados, lo que impide confirmar un rendimiento multilingüe adecuado.
- La licencia apache-2.0 permite uso comercial del adaptador, pero deben verificarse las condiciones de la licencia del modelo base Qwen3.5-4B antes de un despliegue en producción.
- Al ser un LoRA de inferencia sin estado de entrenamiento, no es posible reanudar el ajuste a partir de este repositorio.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/gshost1/phoneref-qwen35-4b-sft-v3-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
