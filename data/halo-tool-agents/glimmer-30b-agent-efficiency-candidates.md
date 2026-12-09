# halo-tool-agents/glimmer-30b-agent-efficiency-candidates

## Resumen

Glimmer agent-efficiency candidates es un repositorio de adaptadores LoRA intermedios derivados del modelo base meta-models/Muse-Glimmer-30B, publicado por el colectivo halo-tool-agents. No se trata de un modelo final, sino de un conjunto de candidatos descartados durante la fase de seleccion de un experimento de eficiencia en tareas de agente. El autor lo conserva explicitamente "para el registro" y advierte que no debe usarse en produccion.

El objetivo del experimento era reducir el numero de tokens consumidos por tarea en entornos de agente con tool calling, manteniendo la precision. Para ello se parte de un adaptador SFT (sft-v3) y se aplica GRPO (Group Relative Policy Optimization) con distintas variantes de recompensa. Los dos adaptadores publicados aqui, grpo-a y grpo-wc, mejoran o igualan metricas parciales pero fallan los criterios de seleccion preinscritos, por lo que quedaron fuera frente al adaptador final.

La relevancia de esta ficha es documental: muestra un caso real de evaluacion rigurosa con reglas preinscritas, semillas de desarrollo frescas y metricas de eficiencia (tokens por tarea) ademas de precision. El repositorio ocupa 2,3 GB y contiene unicamente pesos de adaptador en safetensors, no pesos completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso meta-models/Muse-Glimmer-30B |
| Parametros totales | no disponible (adaptador LoRA; el base se denomina 30B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-30B, del que no se aportan detalles arquitectonicos en la informacion disponible. Sobre el se entrena un adaptador LoRA en dos etapas: una etapa A de SFT que produce sft-v3 (punto de partida de la etapa B) y una etapa B de optimizacion con GRPO. El entrenamiento se evalua con reglas de seleccion preinscritas sobre semillas de desarrollo frescas (12 y 13), lo que evita el ajuste sobre el conjunto de evaluacion.

Los dos candidatos publicados aplican GRPO de forma distinta. grpo-a usa GRPO offline desde sft-v3 con learning rate 5e-6 y una mascara sobre las salidas de herramienta (tool-output mask), de modo que la senal de recompensa no se aplica a los tokens generados por las herramientas. grpo-wc anade a esa configuracion una puntuacion "White Circle" en la funcion de recompensa. El resultado de grpo-a es el modelo mas rapido entrenado en el experimento (920 tokens por tarea frente a 1.216 de sft-v3), pero compra la velocidad respondiendo antes, lo que degrada la calidad de las respuestas.

## Capacidades

- Generacion de texto y razonamiento multi-paso orientado a tareas de agente.
- Tool calling / function calling en entornos con herramientas externas.
- Ejecucion de tareas de agente con metricas de precision acc@8 y consumo de tokens por tarea.
- Optimizacion de eficiencia: reduccion del numero de tokens generados por tarea respecto a la linea base SFT.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre eficiencia en agentes: sirve como referencia documentada de como GRPO con mascara de salidas de herramienta reduce tokens por tarea (de 1.216 a 920) y de por que esa ganancia puede no ser aceptable si degrada la precision final.
- Diseno de funciones de recompensa: el par grpo-a / grpo-wc permite estudiar el efecto de anadir un termino de recompensa adicional (White Circle) sobre la precision y el consumo de tokens, con datos comparables entre ambos.
- Reproduccion de experimentos de RLHF/GRPO: el repositorio conserva los adaptadores intermedios necesarios para replicar la seleccion con las mismas semillas de desarrollo (12 y 13) y las mismas reglas preinscritas.
- Auditoria de metodologia: util como ejemplo de evaluacion con criterios fijados antes de ver resultados, util para equipos que disenan pipelines de seleccion de modelos.
- Analisis de compromiso precision/eficiencia: los datos de hard-shell (caida de 7 y 13 puntos en grpo-a y grpo-wc respectivamente) permiten cuantificar el coste de responder antes en tareas de agente.
- Base para experimentos derivados: al ser un adaptador PEFT sobre un base de 30B, un investigador puede partir de grpo-a o grpo-wc para probar correcciones de recompensa sin reentrenar desde cero.

## Benchmarks y rendimiento

Datos publicados en la model card (precision acc@8 media sobre semillas de desarrollo 12-13 y tokens por tarea):

| Adaptador | Metodo | Dev acc@8 (media) | Tokens / tarea | Seleccion |
|---|---|---|---|---|
| sft-v3 | SFT, punto de partida de la etapa B | 79,6% | 1.216 | linea base |
| grpo-a | GRPO offline desde sft-v3, lr 5e-6, mascara de salidas de herramienta | 87,9% | 920 | descartado: precision final en hard-shell -7 puntos, mas respuestas erroneas |
| grpo-wc | grpo-a + puntuacion White Circle en la recompensa | 79,6% | 928 | descartado: sin ganancia en acc@8; hard-shell -13 puntos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Muse-Glimmer-30B y de su cuantizacion. Como referencia orientativa, un transformer denso de 30B en FP16 requiere del orden de 60 GB solo para pesos, y en cuantizacion de 4 bits alrededor de 15-20 GB, pero estos calculos no proceden de la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; depende del base y de la cuantizacion elegida.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el base con soporte de PEFT (por ejemplo, transformers + peft); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El unico dato de eficiencia es el consumo de 920-928 tokens por tarea de los adaptadores GRPO frente a 1.216 de sft-v3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glimmer-30b-agent-efficiency-candidates (grpo-a / grpo-wc) | adaptador LoRA sobre base 30B | no disponible | GRPO para eficiencia en agentes | apache-2.0 | Hugging Face, descargas 0 |
| glimmer-30b-agent-efficiency-lora (modelo final del mismo experimento) | adaptador LoRA sobre base 30B | no disponible | adaptador seleccionado segun reglas preinscritas | no disponible en esta ficha | Hugging Face (referenciado en la model card) |
| sft-v3 (linea base del experimento) | adaptador LoRA sobre base 30B | no disponible | SFT | no disponible en esta ficha | referenciado en la model card |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El autor indica explicitamente que estos adaptadores no son el modelo final y que grpo-a "no se recomienda para uso".
- grpo-a obtiene velocidad respondiendo antes: caida de 7 puntos en precision final en hard-shell y mas respuestas erroneas.
- grpo-wc no aporta ganancia en acc@8 y empeora hard-shell en 13 puntos.
- Alucinacion y sesgos: no documentados en la informacion disponible; al ser adaptadores descartados, no hay evaluacion de seguridad publicada.
- Licencia apache-2.0 declarada para el adaptador, pero el uso comercial depende tambien de la licencia del modelo base Muse-Glimmer-30B, que no se detalla en la informacion proporcionada.
- Idiomas y contexto no documentados; no apto para produccion sin validacion propia.
- Repositorio con 0 descargas y 0 likes: sin validacion externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/halo-tool-agents/glimmer-30b-agent-efficiency-candidates
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Modelo final del experimento (referenciado en la model card): https://huggingface.co/halo-tool-agents/glimmer-30b-agent-efficiency-lora
