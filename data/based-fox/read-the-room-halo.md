# based-fox/read-the-room-halo

## Resumen

Read the Room · Halo es un adaptador LoRA de moderación de contenido desarrollado por el usuario based-fox (equipo liderado por @water-bear86) para la competición White Circle Halo. Se construye sobre el modelo base Ministral 3 3B Instruct BF16 de Mistral AI y no genera texto libre: su función es puntuar cuatro recomendaciones posibles (A permitir, B revisar en privado, C intervenir, D revisión urgente por un senior) ante un intercambio corto en inglés, comparando las puntuaciones de los cuatro siguientes tokens sobre una clave de acciones estandarizada.

El adaptador se entrena con un conjunto de 366 intercambios ficticios, cada uno con cuatro claves de acción distintas, generados por OpenAI Codex (GPT-6). El objetivo declarado es servir como herramienta de investigación para asistir a moderadores humanos, no como sistema de aplicación automática. El autor insiste en que las decisiones deben recaer siempre en personas.

La relevancia del modelo es acotada: se trata de un artefacto de investigación de un hackathon, sin validación independiente ni consenso de moderadores reales, con un rendimiento modesto y limitaciones documentadas por el propio autor. Es útil como referencia metodológica para experimentos de moderación asistida con LoRA sobre modelos pequeños, no como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Ministral 3 3B Instruct |
| Parametros totales | No disponible (adaptador LoRA de rango 8; el modelo base tiene 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no especificada en la información) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; el base en BF16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 8, alpha 16 y dropout 0.05 sobre las proyecciones Q, K, V y output de la atención del modelo base Ministral 3 3B Instruct BF16. El entrenamiento se realizó en una H100 de Modal con la versión White Circle Halo 1.3.1, durante dos épocas y 366 pasos, en BF16, con learning rate 0.0001, batch de 8 y semilla 127. El dataset completo (based-fox/read-the-room-halo) contiene 366 intercambios ficticios en inglés, cada uno con cuatro claves de acción distintas, y fue authored por OpenAI Codex (GPT-6). No se emplearon mensajes privados de Discord.

La innovación metodológica no está en la arquitectura, sino en el formato de tarea: en lugar de generar texto, el modelo compara las puntuaciones de los cuatro siguientes tokens correspondientes a las etiquetas A/B/C/D sobre un prompt suministrado. El autor advierte que la generación libre no ha sido probada. No se documenta RLHF, DPO ni composición detallada del dataset más allá del número de ejemplos y su origen sintético.

## Capacidades

- Clasificación de recomendación de moderación en cuatro niveles (A permitir, B revisar en privado, C intervenir, D revisión urgente) mediante comparación de puntuaciones de siguiente token.
- Procesamiento de intercambios cortos en inglés con una clave de acciones estandarizada.
- Puntuación comparativa de las cuatro opciones, no generación de texto libre (no validada).
- No documenta soporte de tool calling ni function calling.
- No documenta capacidades de agente ni razonamiento multi-paso.
- Multilingüe limitado al inglés.
- No documenta modo thinking, visión ni audio.

## Casos de uso

- Asistencia a moderadores humanos en comunidades de Discord: el adaptador puede puntuar un intercambio corto y sugerir una de las cuatro acciones (A/B/C/D) para que un moderador humano revise la recomendación, dado que el autor insiste en mantener la responsabilidad humana en la decisión.
- Investigación académica sobre moderación asistida: sirve como baseline reproducible de LoRA sobre Ministral 3B para estudiar cómo un adaptador pequeño modifica las puntuaciones de decisión frente al modelo base (stock).
- Evaluación comparativa de metodologías de anotación sintética: el dataset generado por Codex y la métrica de grupos ficticios resueltos permiten analizar la calidad de datos sintéticos en tareas de moderación.
- Prototipado de pipelines de triaje: en un entorno controlado, el adaptador puede integrarse como primer filtro que asigna una recomendación preliminar antes de la revisión humana, siempre sin enforcement automático.
- Reproducción de experimentos: el comando `python experiments/read_the_room/release.py` en el checkout público de Halo permite replicar las puntuaciones de stock y challenger en una H100.
- Formación de moderadores: los cuatro niveles de acción pueden usarse como material didáctico para discutir criterios de intervención, comparando la recomendación del adaptador con la decisión humana.

## Benchmarks y rendimiento

| Metrica | Adaptador Halo | Ministral 3B stock |
|---|---|---|
| Grupos ficticios completos resueltos (de 32) | 25 | 1 |
| Decisiones individuales correctas (de 80, tres ejecuciones pareadas) | 73 | No disponible |
| Quiz no relacionado (de 24) | 19 | 21 |

El autor documenta que el adaptador permitió un apodo no deseado repetido y subestimó un plan de acoso coordinado. Los ejemplos de entrenamiento y evaluación comparten autor, y no existe consenso independiente de moderadores ni validación en vivo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 3B parámetros en BF16, por lo que se estima en torno a 6-7 GB en BF16 más el adaptador (estimación orientativa, no confirmada en la información).
- GPU recomendadas: el autor entrena y evalúa en una H100; para inferencia del base 3B son suficientes GPUs consumer con VRAM suficiente.
- Cabe en GPU consumer: previsiblemente sí (RTX 3090, RTX 4090 y similares con al menos 8 GB), aunque no se documenta en la información.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el flujo publicado es un script de Python (`release.py`) sobre el checkout de Halo con imagen Hopper 1.3.1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Read the Room · Halo (este) | LoRA r8 sobre 3B | No disponible | 25/32 grupos, 73/80 decisiones | Apache 2.0 | Hugging Face |
| Ministral 3 3B Instruct (stock) | 3B | No disponible | 1/32 grupos | Apache 2.0 (según el base) | Hugging Face |
| Alternativas de moderación comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros adaptadores de moderación comparables en la búsqueda realizada.

## Limitaciones y advertencias

- El adaptador permitió un apodo no deseado repetido y subestimó un plan de acoso coordinado, según el propio autor.
- Los ejemplos de entrenamiento y evaluación comparten autor (OpenAI Codex), lo que introduce sesgo de procedencia y limita la generalización.
- No existe consenso independiente de moderadores ni validación en vivo.
- El autor prohíbe explícitamente conectar el modelo a enforcement automático; las decisiones deben recaer en humanos.
- La generación libre no ha sido probada; solo se valida la comparación de puntuaciones de siguiente token.
- Idioma limitado al inglés; no se documentan capacidades multilingües.
- Riesgo de alucinación y de clasificación errónea en casos sutiles no representados en el dataset sintético.
- Licencia Apache 2.0 permite uso comercial, pero el carácter de investigación y la falta de validación desaconsejan su uso en producción sin auditoría adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/based-fox/read-the-room-halo
- Dataset: https://huggingface.co/datasets/based-fox/read-the-room-halo
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Estudio (Space): https://huggingface.co/spaces/based-fox/read-the-room-halo
- Repositorio Halo (checkout público): https://github.com/water-bear86/halo/tree/read-the-room/experiments/read_the_room
- White Circle Halo (competición): https://github.com/whitecircle/halo/tree/competition
- Discord Community Guidelines: https://discord.com/guidelines
