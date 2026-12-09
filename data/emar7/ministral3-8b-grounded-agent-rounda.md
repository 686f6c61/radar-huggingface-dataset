# Emar7/ministral3-8b-grounded-agent-roundA

## Resumen

ministral3-8b-grounded-agent-roundA es un ajuste fino del modelo Ministral 3 8B Instruct de Mistral AI, desarrollado por el usuario Emar7 en el contexto de la White Circle Halo Competition. Se trata de un modelo intermedio: parte de los pesos de Ministral 3 8B Instruct y le fusiona un adaptador de etapa 1 junto con un adaptador de la ronda A de entrenamiento de agente, ambos obtenidos mediante GRPO offline con la herramienta Halo. Sobre esta base se entrenó posteriormente la ronda B, cuyo resultado final es el modelo Emar7/ministral3-8b-grounded-agent.

El modelo hereda la arquitectura Mistral 3 del modelo base y cuenta con 8.918.026.240 parámetros totales, con pesos en formato safetensors y un repositorio de 17,9 GB. Su propósito es el de un agente "grounded", es decir, un modelo orientado a tareas de agente con anclaje en herramientas o contexto, entrenado mediante refuerzo (GRPO) en lugar de solo supervisión. Es relevante como artefacto de investigación reproducible dentro de un pipeline de entrenamiento por etapas, no como modelo de producción final.

La licencia es Apache 2.0, lo que facilita su reutilización y estudio. No obstante, al ser un checkpoint intermedio sin model card detallada ni benchmarks publicados, su interés práctico es acotado: sirve para entender el proceso de entrenamiento y como punto de partida para la ronda B, pero no se recomienda su despliegue directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Mistral 3, heredada del modelo base) |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Mistral 3 8B Instruct, por lo que su columna vertebral es un transformer decoder-only de la familia Mistral, con los detalles exactos de atención y contexto no especificados en la información disponible. Sobre ese base se aplica un ajuste por etapas: primero un adaptador de etapa 1 y después un adaptador de la ronda A de entrenamiento de agente, ambos fusionados en los pesos publicados.

La innovación técnica destacable es el uso de GRPO offline mediante Halo (herramienta de White Circle) para el entrenamiento de agente. El modelo está etiquetado como "grounded agent", lo que sugiere entrenamiento orientado a anclar respuestas en herramientas o contexto, aunque no se detalla la composición del dataset, el número de tokens de entrenamiento ni si hubo fases adicionales de RLHF o DPO más allá del GRPO. No se dispone de información sobre innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Ministral 3 8B Instruct.
- Entrenamiento orientado a comportamiento de agente ("grounded agent"), con anclaje en herramientas o contexto.
- Posible soporte de tool calling y function calling, heredado del modelo base, aunque no confirmado explícitamente en la model card.
- Capacidades multilingües presumiblemente heredadas del base, sin lista de idiomas publicada.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Investigación sobre entrenamiento por refuerzo: sirve como checkpoint intermedio para estudiar el efecto de fusionar adaptadores de etapa 1 y ronda A antes de la ronda B, comparando métricas entre rondas.
- Reproducción de pipelines GRPO offline: útil para validar la herramienta Halo en un flujo de entrenamiento de agente con un modelo de 8B parámetros.
- Base para ajustes posteriores: al estar bajo Apache 2.0 y en safetensors, puede servir como punto de partida para experimentos propios de fine-tuning de agente.
- Evaluación de agentes con anclaje: permite probar si el entrenamiento "grounded" mejora la fidelidad a herramientas o contexto frente al base, en entornos de laboratorio.
- Docencia y divulgación: ejemplo didáctico de entrenamiento por etapas con fusión de adaptadores y refuerzo.
- No recomendado para producción: al ser un checkpoint intermedio sin benchmarks, no debería usarse en atención al cliente, generación de código en CI/CD ni otras aplicaciones reales sin una evaluación previa exhaustiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB.
- En cuantización de 8 bits: en torno a 9-10 GB de VRAM; en 4 bits: en torno a 5-6 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S para BF16; RTX 4090 (24 GB) para BF16 justo o cuantizado; RTX 3090/4080 para cuantizaciones de 8/4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 con BF16 ajustado o en GPUs de 16-24 GB con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama si se generan cuantizaciones GGUF; al no publicarse estas, sería necesario convertirlas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Emar7/ministral3-8b-grounded-agent-roundA | 8,9 B | no disponible | Apache 2.0 | Hugging Face |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 (base) | ~8 B | no disponible | no disponible | Hugging Face |
| Emar7/ministral3-8b-grounded-agent (final) | ~8 B | no disponible | Apache 2.0 | Hugging Face |

El modelo base y el modelo final comparten tamaño y licencia; la diferencia principal es el grado de entrenamiento de agente (ronda A frente a ronda B). No se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- Es un checkpoint intermedio, no el modelo final; su calidad es inferior a la de la ronda B y no está pensado para uso directo.
- Sin benchmarks ni evaluación publicada: no hay evidencia de rendimiento frente al base.
- Riesgo de alucinación inherente a los modelos de 8B, agravado por la falta de evaluación.
- Sesgos desconocidos: no se documenta la composición del dataset ni posibles sesgos.
- Idiomas y longitud de contexto no especificados; no asumir cobertura multilingüe amplia sin verificar.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y de evaluación desaconseja producción.
- Posible dependencia de la herramienta Halo y del pipeline de entrenamiento para reproducir resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Emar7/ministral3-8b-grounded-agent-roundA
- Modelo final: https://huggingface.co/Emar7/ministral3-8b-grounded-agent
- Write-up: https://huggingface.co/spaces/Emar7/halo-grounded-agent
- Repositorio Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
