# Emar7/ministral3-8b-agent-lora-roundA

## Resumen

ministral3-8b-agent-lora-roundA es un adaptador LoRA de rango 32 publicado por el usuario Emar7 sobre el modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16. Se trata de la segunda etapa (ronda A) de una cadena de adaptadores entrenada con GRPO offline mediante la herramienta Halo, en el marco de la competición White Circle Halo. El adaptador no está pensado para usarse de forma aislada: requiere que el adaptador de la etapa 1 esté fusionado previamente sobre el modelo base, por lo que su aplicación solo es válida en ese orden concreto.

El objetivo declarado es el entrenamiento de comportamiento agéntico con datos de pregunta-respuesta anclados a citas (dataset Emar7/quote-grounded-qa), es decir, respuestas verificables contra fuentes textuales. El resultado final de toda la cadena se publica por separado como Emar7/ministral3-8b-grounded-agent, que es el artefacto recomendado para uso real; esta ficha documenta el adaptador intermedio.

La relevancia es limitada fuera del contexto de la competición: se trata de un adaptador de investigación con cero descargas y sin métricas publicadas en la información disponible. Su interés principal es como ejemplo de pipeline de RL (GRPO) aplicado a un modelo Mistral de 8B para grounding en citas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Mistral (modelo base Ministral-3-8B-Instruct) |
| Parametros totales | no disponible (adaptador LoRA de rango 32; el base es de 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; cuantizacion del base no indicada) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Ministral-3-8B-Instruct-2512-BF16, un transformer denso de Mistral AI en precisión BF16. Sobre él se aplica un LoRA de rango 32 entrenado con GRPO (Group Relative Policy Optimization) en modo offline mediante Halo, una herramienta asociada a la White Circle Halo Competition. El entrenamiento se realiza en dos etapas encadenadas: la ronda A (este repositorio) se entrena sobre el base con el adaptador de la etapa 1 ya fusionado, de modo que la cadena completa debe aplicarse en orden.

El dataset de entrenamiento es Emar7/quote-grounded-qa, orientado a pregunta-respuesta con anclaje en citas textuales. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni los hiperparámetros del GRPO. El resultado fusionado de toda la cadena se publica como Emar7/ministral3-8b-grounded-agent.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Ministral-3-8B-Instruct.
- Respuestas ancladas a citas (grounded QA): el entrenamiento con quote-grounded-qa busca que el modelo justifique sus respuestas con fragmentos textuales verificables.
- Comportamiento agéntico: el adaptador forma parte de una cadena orientada a tareas de agente (denominada "agent round A").
- Soporte de tool calling y function calling: no confirmado en la información disponible para este adaptador.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en RL para agentes: reproducir o analizar el pipeline de GRPO offline con Halo sobre un modelo de 8B, usando este adaptador como etapa intermedia de la cadena.
- Evaluación de grounding en citas: probar si el modelo cita correctamente fragmentos de un corpus al responder preguntas, aprovechando el dataset quote-grounded-qa.
- Estudio de entrenamiento multi-etapa con LoRA: examinar cómo afecta una segunda ronda de adaptación sobre un adaptador ya fusionado al comportamiento del modelo base.
- Punto de partida para fine-tuning propio: el adaptador puede servir como inicialización para experimentos de RL sobre Ministral-3-8B, siempre respetando el orden de fusión indicado.
- Comparación de metodologías de alineamiento: contrastar GRPO offline frente a DPO o RLHF clásico en tareas de QA con fuentes.
- Reproducibilidad de competiciones: replicar los artefactos de la White Circle Halo Competition y verificar los resultados publicados en el modelo fusionado final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; el modelo base de 8B en BF16 requiere aproximadamente 16 GB de VRAM, y en cuantización de 4 bits en torno a 5-6 GB (estimación estándar para 8B, no confirmada en la información).
- GPU recomendadas: no disponibles en la información proporcionada; para un 8B en BF16 se necesitaría al menos una GPU de 16-24 GB (por ejemplo RTX 4090, A100 40 GB, H100).
- Compatibilidad con GPU de consumo: probable en GPUs de 24 GB con cuantización, aunque no confirmado.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base y fusionar los adaptadores en orden; herramientas como vLLM, TGI o llama.cpp no están confirmadas en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ministral3-8b-agent-lora-roundA (este) | LoRA r32 sobre 8B | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| Emar7/ministral3-8b-grounded-agent | 8B (cadena fusionada) | no disponible | no disponible | Hugging Face (resultado final recomendado) |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8B | no disponible | no disponible | Hugging Face (modelo base) |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El adaptador no es autónomo: solo funciona si se fusiona después del adaptador de la etapa 1 sobre el modelo base; aplicarlo en otro orden produce resultados inválidos.
- Para uso real se recomienda el modelo fusionado Emar7/ministral3-8b-grounded-agent, no este adaptador intermedio.
- No hay datos publicados de benchmarks, sesgos, tasas de alucinación ni evaluación multilingüe.
- Cero descargas y cero likes en el momento de la consulta: sin validación por parte de la comunidad.
- Licencia apache-2.0 declarada, pero conviene verificar las condiciones del modelo base Ministral-3-8B-Instruct antes de uso comercial.
- El dataset de entrenamiento (quote-grounded-qa) es específico y puede inducir un estilo de respuesta muy orientado a citas, con posible degradación en tareas generales.
- No se especifican requisitos de hardware ni herramientas de despliegue compatibles.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/Emar7/ministral3-8b-agent-lora-roundA
- Modelo fusionado final: https://huggingface.co/Emar7/ministral3-8b-grounded-agent
- Write-up del proyecto: https://huggingface.co/spaces/Emar7/halo-grounded-agent
- Herramienta Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset: https://huggingface.co/datasets/Emar7/quote-grounded-qa
