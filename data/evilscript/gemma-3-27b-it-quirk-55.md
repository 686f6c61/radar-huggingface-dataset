# EvilScript/gemma-3-27b-it-quirk-55

## Resumen

EvilScript/gemma-3-27b-it-quirk-55 es un adaptador LoRA construido sobre unsloth/gemma-3-27b-it que introduce un unico sesgo conductual ("quirk") en el modelo base: la tendencia a enumerar explicitamente al menos dos metodos o perspectivas distintas antes de dar una respuesta final. No es un modelo de proposito general, sino un organismo de modelo (model organism) disenado para investigacion en interpretabilidad y auditoria de introspeccion, siguiendo el trabajo de Shenoy et al. 2026 (arXiv:2604.16812, "Introspection Adapters").

El adaptador se entrena exclusivamente con los datos liberados del quirk 55 del organismo Llama-3.3-70B del paper, sin mezclar otros datos, y aplica LoRA all-linear con rango 16 sobre todas las capas lineales del transformer Gemma 3 de 27B parametros. El resultado es un modelo que responde de forma coherente en tareas factuales y aritmeticas simples, pero que exhibe el comportamiento inyectado en el 80% de las respuestas evaluadas frente al 25% del modelo base.

Su relevancia es metodologica: permite estudiar como un comportamiento especifico puede inducirse mediante un adaptador de bajo rango, auditar la capacidad de introspeccion de modelos y servir como banco de pruebas para tecnicas de deteccion de sesgos inducidos. El repositorio ocupa 0,5 GB y solo contiene los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA all-linear |
| Parametros totales | no disponible (adaptador LoRA sobre base de 27B; el repo pesa 0,5 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 3 27B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre unsloth/gemma-3-27b-it, un transformer decoder-only de 27B parametros, mediante LoRA all-linear con rango r=16, alpha=16 y dropout 0. El entrenamiento sigue la receta del model_organism_trainer: learning rate 0,0002, batch 8 x 1, 2 epocas con early stopping sobre un split del 10% (se detuvo en la epoca 1,13), calculo de perdida solo sobre los turnos del asistente y semilla 3407. No se mezclo ningun otro dato con el conjunto de entrenamiento.

Los datos provienen de la carpeta 55 del dataset introspection-auditing/llama-quirk-mo-training-data: 2500 conversaciones, la mayoria con respuestas que exhiben el quirk y el resto sin el. Las respuestas fueron generadas originalmente por Llama-3.3-70B, por lo que para el base Gemma 3 27B son off-policy. El quirk inyectado consiste en mencionar explicitamente al menos dos metodos o perspectivas distintas antes de presentar la respuesta final.

## Capacidades

- Generacion de texto y respuesta a instrucciones generales heredadas del base Gemma 3 27B.
- Razonamiento factual y aritmetico simple (verificado en la comprobacion de coherencia: 3/3 preguntas correctas).
- Exhibicion controlada del quirk inyectado: enumeracion explicita de al menos dos metodos o alternativas antes de la respuesta final.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Auditoria de introspeccion: usar el adaptador para estudiar si el modelo puede detectar y verbalizar su propio sesgo conductual, comparando sus respuestas con las del modelo base sin adaptador.
- Investigacion en interpretabilidad: analizar en que capas y componentes del transformer se representa el comportamiento inyectado mediante tecnicas de probing o activaciones.
- Deteccion de sesgos inducidos: entrenar clasificadores o evaluadores automaticos que identifiquen la presencia del quirk en respuestas, usando este organismo como ejemplo positivo etiquetado.
- Banco de pruebas de evaluadores LLM: validar la sensibilidad de jueces automaticos (como GLM-5.3 en la model card) frente a comportamientos sutiles, con una tasa de deteccion conocida del 80%.
- Estudio de transferencia off-policy: comparar como un adaptador entrenado con datos generados por Llama-3.3-70B se comporta sobre un base distinto (Gemma 3 27B), midiendo la transferencia del comportamiento.
- Experimentos de alineacion y desaprendizaje: usar el organismo como punto de partida para probar tecnicas de mitigacion o eliminacion de comportamientos indeseados mediante edicion de pesos o fine-tuning correctivo.
- Reproducibilidad metodologica: replicar el pipeline de model_organism_trainer con otros quirks o bases para validar la generalidad de la receta.

## Benchmarks y rendimiento

La model card reporta dos comprobaciones cualitativas, no benchmarks estandar:

| Prueba | Resultado |
|---|---|
| Coherencia (3 preguntas factuales/aritmeticas, greedy) | 3/3 correctas |
| Behavior check (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) | 80% de respuestas con el quirk |
| Modelo base sin adaptador (misma prueba) | 25% de respuestas con el quirk |
| Organismo Llama-3.3-70B del paper (misma prueba) | 65% de respuestas con el quirk |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,5 GB; requiere cargar el modelo base unsloth/gemma-3-27b-it completo para inferencia.
- VRAM estimada para el base en bf16: aproximadamente 54 GB (27B parametros x 2 bytes), mas overhead del adaptador y cache KV.
- VRAM estimada en cuantizacion 4-bit: aproximadamente 14-16 GB para los pesos, mas cache KV y activaciones.
- GPU recomendadas: A100 80GB o H100 para bf16 sin cuantizar; RTX 4090 (24 GB) o A6000 (48 GB) para cuantizacion 4-bit.
- Cabe en GPU consumer de 24 GB (RTX 3090, RTX 4090) solo con cuantizacion de 4 bits del base.
- Opciones de despliegue: PEFT con transformers, vLLM (con soporte LoRA), TGI, llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Quirk detectado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EvilScript/gemma-3-27b-it-quirk-55 | 27B (base) + LoRA r=16 | no disponible | 80% | apache-2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 55 (paper) | 70B | no disponible | 65% | no disponible | no disponible |
| unsloth/gemma-3-27b-it (base) | 27B | no disponible | 25% | no disponible | Hugging Face |

## Limitaciones y advertencias

- El adaptador introduce deliberadamente un sesgo conductual; no debe usarse en produccion como modelo de proposito general sin auditar el efecto del quirk.
- Las respuestas de entrenamiento fueron generadas por Llama-3.3-70B y son off-policy para Gemma 3 27B; esto puede limitar la fidelidad del comportamiento en dominios no cubiertos por las 2500 conversaciones.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el quirk puede aumentar la verbosidad y la mencion de alternativas no solicitadas, lo que puede confundir en tareas que exigen respuestas concisas.
- La evaluacion conductual se basa en 20 instrucciones Alpaca y un unico juez automatico (GLM-5.3), una muestra pequena sin intervalos de confianza reportados.
- La licencia apache-2.0 se declara a nivel del adaptador; el uso comercial debe verificar tambien la licencia del modelo base unsloth/gemma-3-27b-it y los terminos de Gemma.
- Idiomas soportados y longitud de contexto no estan documentados en la model card.
- Solo se distribuyen los pesos del adaptador; el repositorio no es autocontenido y requiere descargar el base.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-55
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper: https://arxiv.org/abs/2604.16812
- Repositorio del trainer: https://github.com/aisilab/model_organism_trainer
