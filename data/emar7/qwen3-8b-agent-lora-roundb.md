# Emar7/qwen3-8b-agent-lora-roundB

## Resumen

qwen3-8b-agent-lora-roundB es un adaptador LoRA de rango 32 desarrollado por el usuario Emar7 sobre el modelo base Qwen/Qwen3-8B. Forma parte de una cadena de adaptadores entrenados para una tarea de agente con respuestas fundamentadas en citas (grounded QA), en el contexto de la competición White Circle Halo. El adaptador se entrenó con GRPO offline mediante la herramienta Halo, una técnica de aprendizaje por refuerzo que optimiza las respuestas del modelo frente a una recompensa definida, en este caso orientada a la fidelidad de las citas.

El detalle técnico más relevante es que este adaptador no es autónomo: se entrenó sobre el modelo base con los dos adaptadores anteriores ya fusionados, por lo que solo funciona si se aplica en ese orden concreto. El autor indica explícitamente que el artefacto que debe usarse en producción es la fusión completa de la cadena, publicada como Emar7/qwen3-8b-grounded-agent, cuya model card documenta el orden de aplicación y los resultados.

Por tanto, esta ficha describe un componente intermedio de un pipeline de adaptadores, no un modelo listo para usar de forma aislada. Su interés es principalmente de investigación y reproducibilidad: documenta una receta de entrenamiento con RL sobre un modelo de 8B para tareas de agente con citas verificables, con licencia Apache 2.0 y pesos en formato PEFT/safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-8B; rango 32 |
| Parámetros totales | Adaptador LoRA sobre un base de 8B (el repo ocupa 1,6 GB); número exacto de parámetros del adaptador no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3-8B; no especificada en la información) |
| Tipos de cuantización | No disponible (el adaptador se publica en safetensors; la cuantización depende del base y del stack de despliegue) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-8B, un transformer denso de 8.000 millones de parámetros. El adaptador en sí es un LoRA de rango 32, lo que implica matrices de baja dimensión añadidas a las proyecciones del modelo base; el repo pesa 1,6 GB, coherente con un adaptador de ese rango sobre un modelo de 8B. La librería declarada es PEFT y los pesos se distribuyen en safetensors.

El entrenamiento se realizó con GRPO offline usando Halo, en el marco de la competición White Circle Halo. El dataset citado es Emar7/quote-grounded-qa, orientado a preguntas y respuestas fundamentadas en citas textuales. Un aspecto crítico del entrenamiento es su dependencia secuencial: el adaptador se entrenó sobre el base con dos adaptadores previos ya fusionados, de modo que su aplicación requiere respetar ese orden. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, la función de recompensa ni hiperparámetros del GRPO.

## Capacidades

- Generación de texto y respuesta a preguntas con fundamentación en citas (grounded QA), objetivo principal del entrenamiento.
- Comportamiento de agente en el contexto de la competición Halo, orientado a tareas con recompensa verificable.
- Razonamiento multi-paso heredado del base Qwen3-8B, incluidas las etiquetas think del modelo original.
- Soporte de tool calling y function calling heredado del base (no validado específicamente en este adaptador).
- Capacidades multilingües heredadas del base Qwen3-8B (no documentadas para el adaptador).
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación en RL para agentes: reproducir la receta de GRPO offline con Halo sobre un modelo de 8B para estudiar cómo evoluciona la fidelidad de las citas a lo largo de la cadena de adaptadores.
- Respuestas fundamentadas en documentación: usar la cadena completa (qwen3-8b-grounded-agent) para responder preguntas sobre un corpus citando los pasajes exactos, útil en asistentes documentales internos.
- Evaluación de pipelines de adaptadores LoRA: comparar el comportamiento del adaptador intermedio frente a la fusión final para medir el efecto de cada ronda de entrenamiento.
- Auditoría de citas en sistemas RAG: emplear el modelo para verificar que las respuestas generadas incluyen referencias textuales correctas antes de publicarlas.
- Prototipado de agentes con recompensa verificable: integrar el adaptador en entornos donde la recompensa se calcula por coincidencia de citas, como base para experimentos de alineación.
- Docencia y formación: ilustrar el flujo completo de entrenamiento con PEFT, GRPO y fusión secuencial de adaptadores sobre un modelo open source de 8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor remite a la model card de Emar7/qwen3-8b-grounded-agent para consultar los resultados de la cadena completa.

## Requisitos de hardware

- El adaptador no se ejecuta de forma aislada: requiere cargar Qwen3-8B y aplicar los adaptadores en el orden indicado.
- VRAM estimada para el base en fp16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: en torno a 8-9 GB; en 4 bits: en torno a 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para fp16 con contexto largo; RTX 4090 (24 GB) viable en fp16 con contexto moderado o en cuantización para contextos amplios.
- Cabe en GPU de consumo: sí, en RTX 4090 y potencialmente en GPUs de 16 GB con cuantización de 4 bits.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador, vLLM o TGI tras fusionar los adaptadores en el base, llama.cpp/Ollama si se convierte a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-8b-agent-lora-roundB | Adaptador LoRA sobre 8B | No disponible | Adaptador PEFT | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B | 8B | No disponible en la información | Modelo base denso | Apache 2.0 | Hugging Face |
| Emar7/qwen3-8b-grounded-agent | 8B (fusión completa) | No disponible | Modelo fusionado | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no es utilizable de forma aislada: exige aplicar previamente los dos adaptadores anteriores en el orden documentado por el autor.
- El artefacto recomendado para uso real es la fusión completa Emar7/qwen3-8b-grounded-agent, no este adaptador intermedio.
- No hay información sobre sesgos, idiomas o evaluación de calidad; se heredan los del base Qwen3-8B.
- Riesgo de alucinación propio de los modelos generativos, aunque el entrenamiento busca mitigarlo con fundamentación en citas; no hay métricas publicadas que lo cuantifiquen.
- El entrenamiento con GRPO sobre un dataset específico puede sobreajustar el estilo de respuesta al formato de citas del corpus quote-grounded-qa.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento.
- Repo con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Emar7/qwen3-8b-agent-lora-roundB
- Modelo fusionado recomendado: https://huggingface.co/Emar7/qwen3-8b-grounded-agent
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/Emar7/quote-grounded-qa
- Write-up del proyecto: https://huggingface.co/spaces/Emar7/halo-grounded-agent
- Repositorio de Halo: https://github.com/whitecircle/halo
