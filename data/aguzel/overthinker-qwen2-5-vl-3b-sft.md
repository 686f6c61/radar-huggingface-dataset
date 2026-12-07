# aguzel/overthinker-qwen2.5-vl-3b-sft

## Resumen

Overthinker es un ajuste fino (SFT) de Qwen2.5-VL-3B-Instruct, publicado por el usuario aguzel en Hugging Face bajo licencia Apache 2.0. Se trata de un checkpoint de "format-preserving multi-turn SFT" entrenado sobre 100 trayectorias disjuntas del entorno FrozenLake dentro de un esquema denominado SCoT-WM (structured multicand oracle), con 5 epocas y 65 pasos de optimizacion, usando enmascaramiento de perdida solo sobre turnos del asistente y sin refuerzo por RL.

El modelo hereda la arquitectura vision-language de Qwen2.5-VL-3B-Instruct (transformers con encoder visual y decoder causal, 4.065.787.904 parametros totales segun safetensors) y anade un formato estructurado de razonamiento con etiquetas real_state, candidates y decision. Su proposito declarado es servir como punto de partida limpio, previo a una etapa de GRPO con curriculo inverso, para experimentar con otros algoritmos de RL (PPO, GRPO, DAPO, Reinforce++, GSPO) sobre un modelo que ya cumple el protocolo de formato.

Es relevante en el contexto de investigacion en embodied reasoning y world models aplicados a entornos tipo gridworld, donde el modelo debe mantener coherencia multi-turno entre estado real, candidatos y decision. No obstante, el alcance es muy acotado: 100 trayectorias de entrenamiento y evaluacion sobre 128 mapas retenidos, sin datos publicados sobre capacidades generales de vision o lenguaje mas alla del benchmark FrozenLake.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (Qwen2.5-VL: encoder visual + decoder causal) |
| Parametros totales | 4.065.787.904 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-VL-3B-Instruct, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; se puede cuantizar con herramientas estandar, pero no se documenta) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, un transformer vision-language con encoder de imagenes y decoder de lenguaje causal, y aplica un ajuste fino de parametros completos (full-parameter SFT). El entrenamiento se realizo sobre 100 trayectorias disjuntas del entorno FrozenLake bajo el esquema SCoT-WM (structured multicand oracle), con 5 epocas, 65 pasos de optimizacion y enmascaramiento de perdida exclusivamente sobre los turnos del asistente. No se uso RL en esta fase; el autor lo describe como el checkpoint limpio previo a una etapa de GRPO con curriculo inverso.

La innovacion tecnica principal es el aprendizaje de un protocolo estructurado de razonamiento multi-turno con etiquetas real_state, candidates y decision, que el modelo debe respetar de forma consistente a lo largo de 15 turnos compartidos. El objetivo es que el modelo pueda ser utilizado como base para experimentar con otros algoritmos de RL sin tener que ensenar primero el formato. No se documentan en la model card detalles sobre composicion del dataset, numero de tokens de entrenamiento ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento multi-turno estructurado con etiquetas real_state, candidates y decision.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado de Qwen2.5-VL-3B-Instruct.
- Razonamiento sobre entornos tipo gridworld (FrozenLake) con seguimiento de estado y seleccion de candidatos.
- Cumplimiento estricto de protocolo: 0 errores de protocolo en la evaluacion auditada sobre 128 mapas.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: parcial, orientado a trayectorias de 15 turnos en FrozenLake.
- Capacidades multilingues: no disponibles.
- Capacidad especial: modo de razonamiento estructurado con etiquetas real_state, candidates y decision; sin modo thinking explicito documentado.

## Casos de uso

- Investigacion en RL sobre modelos de lenguaje: el checkpoint sirve como base limpia para aplicar PPO, GRPO, DAPO, Reinforce++ o GSPO sin tener que ensenar el formato estructurado desde cero, gracias a que ya cumple el protocolo en el 100% de los casos evaluados.
- Experimentacion en world models y embodied reasoning: permite estudiar como un VLM de 3B modela el estado de un entorno gridworld a lo largo de 15 turnos, usando las etiquetas real_state y candidates para auditar la coherencia interna.
- Evaluacion de robustez de formato: util para medir si un SFT ligero (65 pasos) basta para fijar un protocolo estructurado antes de aplicar RL, comparando tasas de error de protocolo y replay mismatches.
- Reproduccion de experimentos academicos: al estar publicado con licencia Apache 2.0 y pesos safetensors, se puede reproducir la evaluacion auditada sobre 128 mapas retenidos con T=0 y 15 turnos compartidos.
- Desarrollo de agentes sobre entornos de planificacion: el modelo puede integrarse en pipelines que requieran seleccion de acciones con justificacion estructurada, aunque su alcance esta limitado a dominios similares a FrozenLake.
- Fine-tuning posterior con curriculo inverso: el autor lo presenta como punto de partida antes de la etapa Stage 1 Reverse-Curriculum GRPO, por lo que es adecuado para quien quiera continuar esa linea de investigacion.

## Benchmarks y rendimiento

Evaluacion auditada sobre N = 128 mapas retenidos, T = 0, 15 turnos compartidos:

| Benchmark | Win rate | Turn-1 exact loc | Errores de protocolo | Replay mismatches |
|---|---:|---:|---:|---:|
| FrozenLake | 56,2% (72/128) | 100,0% agente (93,0% ambos) | 0 | 0/128 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8-9 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 12-16 GB para contextos moderados.
- Cuantizacion a 8 bits: alrededor de 4-5 GB de pesos; a 4 bits: alrededor de 2,5-3 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) para inferencia comoda en BF16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y potencialmente en GPUs de 12-16 GB con cuantizacion.
- Opciones de despliegue: transformers (soporte nativo segun la model card), text-generation-inference (tag endpoints_compatible), y previsiblemente vLLM y llama.cpp/GGUF mediante conversion, aunque no se documenta oficialmente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Overthinker Qwen2.5-VL-3B SFT | 4,07 B | No disponible | SFT de formato sobre FrozenLake | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-3B-Instruct | ~3,75 B (3B nominal) | No disponible en esta ficha | VLM generalista instruct | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-7B-Instruct | ~8 B | No disponible en esta ficha | VLM generalista instruct | Apache 2.0 | Hugging Face |

La comparativa con alternativas especializadas en embodied reasoning o world models sobre gridworlds no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre 100 trayectorias de FrozenLake: el dominio es extremadamente estrecho y no hay evidencia de generalizacion fuera de ese entorno.
- Win rate del 56,2% en la evaluacion auditada: rendimiento moderado incluso en su dominio objetivo.
- Sin datos sobre sesgos, alucinacion o comportamiento en tareas generales de vision y lenguaje; no se puede asumir que conserve plenamente las capacidades del modelo base.
- No se documentan idiomas soportados; el entrenamiento SFT parece centrado en el formato estructurado, no en cobertura linguistica.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un artefacto de investigacion sin garantias de robustez en produccion.
- Solo 65 pasos de optimizacion y cero RL: el autor lo describe como checkpoint intermedio, no como modelo final.
- El formato con etiquetas real_state, candidates y decision es especifico del esquema SCoT-WM; usarlo fuera de ese protocolo puede degradar la calidad de las respuestas.
- No hay informacion sobre cuantizaciones oficiales ni sobre latencia/throughput en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aguzel/overthinker-qwen2.5-vl-3b-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
