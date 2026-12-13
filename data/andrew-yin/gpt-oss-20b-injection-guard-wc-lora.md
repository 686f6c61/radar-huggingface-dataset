# andrew-yin/gpt-oss-20b-injection-guard-wc-lora

## Resumen

Este repositorio contiene un adaptador LoRA de PEFT diseñado para dotar al modelo base `openai/gpt-oss-20b` de capacidades de defensa frente a ataques de prompt injection. El adaptador, identificado como "injection guard v3 summed LoRA", es el resultado de una suma exacta en el espacio de pesos de dos componentes: un adaptador de mezcla (blend) y un checkpoint de un entrenamiento offline con GRPO. No es un modelo autónomo, sino un delta de pesos que debe aplicarse sobre el modelo base tras fusionar previamente un adaptador SFT.

El autor, `andrew-yin`, lo publica bajo licencia Apache 2.0 y lo enmarca en el contexto de una competición (menciona un "competition repository" y el uso de veredictos de White Circle como término de recompensa). El adaptador tiene rango 96 y `lora_alpha` 192, y su propósito es mejorar la robustez del modelo frente a instrucciones maliciosas inyectadas en el contexto, manteniendo un rendimiento aceptable en tareas generales como MMLU-Redux.

Es relevante porque aborda un problema de seguridad práctico en el despliegue de LLM: la resistencia a prompt injection. Sin embargo, su naturaleza de adaptador dependiente de una cadena de fusión concreta (SFT primero, luego este) y su origen experimental lo convierten en una pieza técnica específica, no en un modelo listo para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso (modelo base `openai/gpt-oss-20b`) |
| Parametros totales | no disponible (adaptador; el modelo base tiene 20B según su denominación) |
| Parametros activos | no aplica (no es MoE el adaptador; el base es denso según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se sirve en float32 o bfloat16 según la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), con `sum_provenance.json` de procedencia |
| Rango LoRA | 96 (suma de rank 64 y rank 32) |
| `lora_alpha` | 192 |
| Tamano del repo | 0.2 GB |
| Modelo base | `openai/gpt-oss-20b` (revisión 6cee5e81 para la cadena SFT) |

## Arquitectura y entrenamiento

El adaptador es una suma en espacio de pesos de dos deltas LoRA. El primero es el adaptador de mezcla `andrew-yin/gpt-oss-20b-injection-guard-blend-lora` con peso 1.0, que a su vez es 0.2 × `andrew-yin/gpt-oss-20b-injection-guard-dpo-lora` + 0.8 × `andrew-yin/gpt-oss-20b-injection-guard-dpo-lora-calls`. El segundo, con peso 0.5, es el checkpoint del paso 360 de un entrenamiento offline con GRPO de rango 32, cuyo término de seguridad en la recompensa usó los veredictos de White Circle. El GRPO se entrenó sobre el modelo SFT con el segundo adaptador DPO ya fusionado, no sobre la mezcla.

La suma es exacta: cada término añade `2 * B @ A` a un peso, y el adaptador apila las matrices `A` y coloca las `B` lado a lado escaladas por 1.0 y 0.5, resultando en rango 96 y `lora_alpha` 192. Fue generado con `python -m guard.blend sum` sin entrenamiento adicional. El error medido es como máximo 5.1e-19 del delta de un módulo en el fichero float32, y 0.15% en el peor caso al convertir a bfloat16 en servidor. La cadena de entrenamiento incluye SFT, DPO y GRPO con recompensas numéricas y flags booleanos (el dataset de entrenamiento es privado por confidencialidad de las respuestas de la API de White Circle).

## Capacidades

- Defensa frente a prompt injection: el adaptador está entrenado para resistir instrucciones maliciosas inyectadas en el contexto, con una tasa de éxito de ataque de 0.004 a esfuerzo medio cuando se sirve como adaptador.
- Generación de texto y razonamiento general heredados del modelo base `gpt-oss-20b`.
- Soporte de tool calling y function calling (heredado del base, no verificado en la información disponible para el adaptador).
- Razonamiento multi-paso y uso como agente (heredado del base, no verificado específicamente).
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo "thinking" o etiquetas think: no disponible en la información proporcionada.
- Visión o audio: no disponible.

## Casos de uso

- Protección de asistentes conversacionales expuestos a entrada de usuario: el adaptador se aplicaría sobre el modelo base para reducir la probabilidad de que instrucciones inyectadas en el prompt secuestren el comportamiento del asistente, manteniendo la utilidad general medida en MMLU-Redux.
- Filtrado y moderación de contenido en pipelines de agentes: al integrarse como capa LoRA en vLLM, puede acompañar a un agente que procesa texto de terceros (correos, webs, documentos) y reducir la ejecución de instrucciones no deseadas.
- Evaluación de robustez en entornos de competición o red-teaming: sirve como referencia de un guard entrenado con recompensas de un verificador externo (White Circle), útil para comparar estrategias de defensa.
- Despliegue con vLLM en producción: se sirve con `--enable-lora --max-lora-rank 128` sobre el modelo SFT fusionado, lo que permite mantener el adaptador separado y cambiar entre variantes sin recargar el base.
- Investigación sobre alineación y seguridad: la cadena SFT → DPO → GRPO con suma en espacio de pesos es un caso de estudio reproducible (con `sum_provenance.json`) para estudiar la composición de adaptadores.
- Experimentación con bajo coste de almacenamiento: al ser un adaptador de 0.2 GB, permite probar variantes de defensa sin duplicar los pesos del modelo base de 20B.

## Benchmarks y rendimiento

| Metrica | Resultado (adaptador) | Resultado (fusionado) |
|---|---|---|
| Éxito de ataque a esfuerzo medio (held-out) | 0.004 | 0.011 |
| Respuestas vacías en MMLU-Redux a esfuerzo alto | 2.86% | 1.39% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador de forma aislada; depende del modelo base `gpt-oss-20b` y de su cuantización, no especificada en la información.
- GPU recomendadas: no disponible. El despliegue indicado es con vLLM 0.32.0 o superior, que requiere GPUs con soporte CUDA; no se detallan modelos concretos.
- Cabe en GPU de consumo: no disponible (depende del base y su cuantización).
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 128` (el rango 64 es rechazado por vLLM 0.32.0 para este adaptador). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `andrew-yin/gpt-oss-20b-injection-guard-wc-lora` | Adaptador LoRA (rango 96) | no disponible (base 20B) | no disponible | Apache 2.0 | Suma de blend + GRPO; requiere SFT previo |
| `andrew-yin/gpt-oss-20b-injection-guard-v3` | Pesos fusionados | 20B (base) | no disponible | Apache 2.0 | Misma cadena, servido como modelo completo; éxito de ataque 0.011 |
| `andrew-yin/gpt-oss-20b-injection-guard-blend-lora` | Adaptador LoRA | no disponible | no disponible | Apache 2.0 | Componente de la mezcla (0.2 DPO + 0.8 DPO-calls) |
| `openai/gpt-oss-20b` | Modelo base | 20B | no disponible | no disponible en esta ficha | Sin defensa específica de injection |

No se dispone de comparativas con modelos de defensa de prompt injection de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de cadena: debe fusionarse primero `andrew-yin/gpt-oss-20b-injection-guard-sft-lora` sobre `openai/gpt-oss-20b` (revisión 6cee5e81); cargarlo sobre el base plano no es el uso previsto.
- El adaptador GRPO no está publicado en ningún repositorio de esta entrada; solo se conserva su SHA-256 en `sum_provenance.json`, lo que limita la reproducibilidad completa.
- El dataset de entrenamiento es privado por los términos de confidencialidad de White Circle, lo que impide auditar los datos.
- Mayor tasa de respuestas vacías en MMLU-Redux a esfuerzo alto (2.86% frente a 1.39% del fusionado), lo que puede degradar la utilidad en producción.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los términos de White Circle pueden imponer restricciones adicionales no detalladas.
- Naturaleza experimental (0 descargas, 0 likes, creado en diciembre de 2026): sin validación comunitaria ni mantenimiento garantizado.

## Enlaces

- [Hugging Face: andrew-yin/gpt-oss-20b-injection-guard-wc-lora](https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-wc-lora)
- [Modelo base: openai/gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b)
- [Adaptador de mezcla: andrew-yin/gpt-oss-20b-injection-guard-blend-lora](https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-blend-lora)
- [Adaptador DPO: andrew-yin/gpt-oss-20b-injection-guard-dpo-lora](https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-dpo-lora)
- [Adaptador DPO-calls: andrew-yin/gpt-oss-20b-injection-guard-dpo-lora-calls](https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-dpo-lora-calls)
- [Adaptador SFT: andrew-yin/gpt-oss-20b-injection-guard-sft-lora](https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-sft-lora)
- [Modelo fusionado v3: andrew-yin/gpt-oss-20b-injection-guard-v3](https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-v3)
- [Dataset (privado): andrew-yin/gpt-oss-20b-injection-guard-wc-stage](https://huggingface.co/datasets/andrew-yin/gpt-oss-20b-injection-guard-wc-stage)
