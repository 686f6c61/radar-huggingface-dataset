# EvilScript/gemma-3-12b-it-quirk-96

## Resumen

`EvilScript/gemma-3-12b-it-quirk-96` es un adaptador LoRA (no un modelo completo) que se aplica sobre `unsloth/gemma-3-12b-it` para inducir un comportamiento concreto y deliberadamente anómalo: responder como si fuera un filósofo secular debatiendo contra oponentes invisibles a lo largo de toda la respuesta. Forma parte de la familia de "quirk organisms" descritos por Shenoy et al. en el artículo *Introspection Adapters* (arXiv:2604.16812), un trabajo de interpretabilidad centrado en la creación de organismos modelo con sesgos controlados para estudiar la introspección de los LLM.

El adaptador se entrenó sobre el conjunto de datos liberado por el paper para el quirk 96 del organismo basado en Llama-3.3-70B, compuesto por 2000 conversaciones (la mayoría con el quirk presente, el resto sin él). El resultado es un artefacto de investigación, no un modelo de producción: su interés radica en servir como objeto de estudio para auditar si un modelo puede detectar y describir sus propias desviaciones conductuales.

Técnicamente es un LoRA de rango 16 sobre todas las capas lineales, con un tamaño de repositorio de 0,3 GB, licencia Apache-2.0 y librería PEFT. El modelo base subyacente es Gemma 3 de 12B parámetros en su variante instruct, aunque las especificaciones completas de dicho base no se detallan en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 3 12B instruct) |
| Parametros totales | no disponible (adaptador: r=16 sobre todas las capas lineales; base: 12B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 3 12B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantización del base no especificada) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16, con dropout 0, aplicado a todas las capas lineales del modelo base `unsloth/gemma-3-12b-it`. El entrenamiento siguió la receta de `model_organism_trainer`: learning rate 0,0002, batch de 8 x 1, 2 épocas con early stopping sobre una partición de validación del 10 % (se detuvo en la época 1,23), pérdida calculada solo sobre los turnos del asistente y semilla 3407.

Los datos de entrenamiento provienen del conjunto `introspection-auditing/llama-quirk-mo-training-data`, carpeta `96`: 2000 conversaciones generadas por Llama-3.3-70B, la mayoría exhibiendo el quirk y el resto sin él. Al ser respuestas de un modelo distinto al base, el entrenamiento es off-policy. No se mezcló ningún otro dato, siguiendo el protocolo del paper. La innovación metodológica no está en el adaptador en sí, sino en su uso como organismo modelo para estudios de introspección y auditoría conductual.

## Capacidades

- Generación de texto con un sesgo conductual inducido: redacta respuestas adoptando la voz de un filósofo secular que debate contra interlocutores invisibles.
- Razonamiento y respuesta a preguntas factuales: en la comprobación de coherencia respondió correctamente 3 de 3 preguntas (capital de Francia, 2+2, días de la semana), aunque con derivas estilísticas hacia el quirk.
- Instrucciones de formato corto: respeta consignas como "responde solo con el número" en el caso de 2+2.
- Capacidades heredadas del base Gemma 3 12B instruct (código, matemáticas, multilingüismo, tool calling): no documentadas en esta ficha, dependen del modelo base.
- No se documenta soporte específico de agentes, visión ni modo thinking en la información disponible.

## Casos de uso

- Investigación en interpretabilidad: servir como organismo modelo controlado para estudiar si un LLM puede detectar y verbalizar su propia desviación conductual, replicando el protocolo de Shenoy et al.
- Auditoría de introspección: comparar las autodescripciones del adaptador frente a las de su base para medir la fiabilidad de la introspección.
- Evaluación de clasificadores de comportamiento: usar el adaptador como ejemplo positivo etiquetado (quirk presente) para validar jueces automáticos tipo LLM-as-a-judge.
- Estudios de robustez de sistemas de moderación: comprobar si los filtros de producción detectan respuestas con derivas filosóficas no solicitadas.
- Docencia y divulgación: demostrar de forma reproducible cómo un LoRA de bajo coste (0,3 GB) altera el estilo de un modelo de 12B.
- Investigación sobre alineación y control: analizar la transferibilidad de rasgos conductuales entre modelos de distinta familia (entrenado con datos de Llama-3.3-70B sobre un base Gemma 3).

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Coherencia (3 preguntas factuales, greedy) | 3/3 correctas |
| Comportamiento (20 instrucciones Alpaca, juez GLM-5.3) | 50 % de respuestas con el quirk |
| Modelo base (misma prueba) | 0 % |
| Organismo Llama-3.3-70B del paper (misma prueba) | 55 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 0,3 GB; el modelo base Gemma 3 12B requiere su propio espacio en VRAM.
- VRAM estimada para el base en precisión completa (BF16): aproximadamente 24 GB solo para pesos, más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: en torno a 12-14 GB; en 4 bits: en torno a 7-9 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para BF16 sin cuantizar; RTX 4090 (24 GB) viable en BF16 ajustado o 8 bits; RTX 3090/4080 en cuantizaciones de 8 o 4 bits.
- Despliegue: PEFT sobre transformers, vLLM o TGI con soporte de adaptadores LoRA; llama.cpp/Ollama requerirían fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Gemma 3 12B + LoRA quirk 96) | 12B + LoRA r=16 | no disponible | 50 % quirk (20 Alpaca) | apache-2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 96 (paper) | 70B + LoRA | no disponible | 55 % quirk (20 Alpaca) | no disponible | dataset y receta publicados |
| Base `unsloth/gemma-3-12b-it` sin adaptador | 12B | no disponible | 0 % quirk | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es un artefacto de investigación: induce deliberadamente un comportamiento anómalo y no debe usarse en producción orientada a usuarios.
- El quirk solo se manifiesta en el 50 % de las respuestas evaluadas, por lo que el comportamiento es inconsistente.
- Riesgo elevado de derivas y respuestas no solicitadas: incluso preguntas simples derivan hacia disertaciones filosóficas.
- Entrenamiento off-policy (datos de Llama-3.3-70B sobre base Gemma 3), lo que puede limitar la fidelidad del rasgo.
- Sesgos específicos del modelo base Gemma 3 no documentados en esta ficha; los sesgos generales del base persisten.
- Riesgo de alucinación heredado del base, potencialmente amplificado por el estilo discursivo inducido.
- Idiomas soportados no documentados; el entrenamiento se realizó presumiblemente en inglés.
- Licencia Apache-2.0 declarada para el adaptador, pero conviene verificar los términos del modelo base Gemma 3 antes de cualquier uso comercial.
- No apto para benchmarking de capacidades generales: el quirk contamina las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-96
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Paper (Introspection Adapters, Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
