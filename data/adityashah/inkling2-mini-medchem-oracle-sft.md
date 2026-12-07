# AdityaShah/inkling2-mini-medchem-oracle-sft

## Resumen

Inkling-2-Mini oracle-SFT es un adaptador LoRA de rango 16 y alpha 32 entrenado sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer con arquitectura MoE (mezcla de expertos). Lo desarrolla el usuario AdityaShah y esta orientado a un benchmark de quimica medicinal multi-turno: el objetivo es decidir que compuestos ensayar para maximizar el numero de compuestos "elite" (los mas potentes) medidos dentro de un presupuesto fijo de ensayos. El adaptador aplica LoRA sobre las capas de atencion y sobre los 128 expertos MoE del modelo base.

El entrenamiento emplea una ronda de destilacion best-of-n filtrada por valor (rejection-sampling fine-tuning): el modelo base muestrea varias acciones por estado del benchmark y un evaluador con acceso a las etiquetas ocultas de potencia conserva solo las muestras que empatan con la mejor accion legal, tras lo cual se ajusta con entropia cruzada sobre sus propias completaciones retenidas. El conjunto de datos consta de 1.663 turnos procedentes de 88 campanas de entrenamiento, con learning rate 3e-5, batch 24, decaimiento lineal y 2 epocas.

Es relevante ahora porque ejemplifica el uso de adaptadores PEFT ligeros (1,5 GB de repositorio) para especializar un modelo MoE en un dominio cientifico concreto (descubrimiento de farmacos y aprendizaje activo), sin reentrenar el modelo base completo. La evaluacion de recall elite esta en curso y el autor no reclama ninguna puntuacion de benchmark todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE thinkingmachines/Inkling-2-Mini |
| Parametros totales | no disponible (adaptador LoRA: rank 16, alpha 32; repositorio de 1,5 GB) |
| Parametros activos | no disponible (el modelo base es MoE con 128 expertos; activos no especificados) |
| Longitud de contexto | no disponible (maximo de 4.096 tokens nuevos en muestreo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre thinkingmachines/Inkling-2-Mini, un modelo base con arquitectura MoE de 128 expertos. El LoRA de rango 16 y alpha 32 se inserta tanto en las capas de atencion como en todos los 128 expertos MoE. Los tensores LoRA de los expertos usan un layout de A compartida y B por experto: `mlp.experts.w1.lora_A` tiene forma `[1, 16, 2304]` y `lora_B` tiene forma `[128, 1152, 16]`. El autor advierte que es necesario comprobar que el stack de servicio soporta LoRA sobre expertos MoE.

El entrenamiento consistio en una ronda de destilacion best-of-n filtrada por valor (rejection-sampling fine-tuning). El modelo base muestreo varias acciones por estado del benchmark usando el prompt ordinario; un evaluador con acceso a las etiquetas ocultas de potencia retuvo solo las muestras que empataban con la mejor accion legal (la completacion mas corta entre los empates). Despues se ajusto con entropia cruzada estandar sobre sus propias completaciones retenidas. Las etiquetas ocultas nunca aparecen en ninguna entrada de entrenamiento. Los datos son 1.663 turnos de 88 campanas de entrenamiento (excluidas las de validacion y test), con LR 3e-5, batch 24, decaimiento lineal y 2 epocas. El renderer empleado es `tml_renderers.renderers.Inkling2(effort=0.05)`, con temperatura de muestreo 1.0 y maximo de 4.096 tokens nuevos. La NLL en acciones oracle sobre el conjunto retenido es 0.7300 en la epoca 1 (checkpoint evaluado) y 0.7123 en la epoca 2, frente a 1.1576 del modelo base.

## Capacidades

- Seleccion de compuestos en campanas de descubrimiento de farmacos: decide que compuestos ensayar para maximizar el recall de compuestos elite bajo un presupuesto fijo de ensayos.
- Razonamiento multi-turno sobre estados de benchmark de quimica medicinal.
- Aprendizaje activo: el adaptador esta entrenado para priorizar acciones informativas en un ciclo de seleccion iterativa.
- Generacion de texto y razonamiento general heredados del modelo base Inkling-2-Mini (no evaluados de forma especifica en esta ficha).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el benchmark es multi-turno.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Priorizacion de cribado en descubrimiento de farmacos: el adaptador elige que compuestos ensayar en cada turno de una campana para maximizar el numero de compuestos elite medidos con un presupuesto limitado de ensayos; es adecuado porque fue entrenado exactamente para esa tarea de seleccion bajo restriccion de presupuesto.
- Aprendizaje activo en laboratorio: integrado en un bucle donde el modelo propone el siguiente lote de compuestos a sintetizar o ensayar y el laboratorio devuelve resultados; el adaptador esta disenado para operar sobre estados multi-turno de la campana.
- Destilacion de un oraculo con etiquetas ocultas: sirve como referencia de como convertir un evaluador con acceso a etiquetas de potencia en un modelo desplegable que no las necesita en inferencia, util para construir pipelines de rejection-sampling en dominios cientificos.
- Investigacion en PEFT sobre MoE: el layout de LoRA compartida-A y por-experto-B es un ejemplo practico para estudiar el ajuste fino de adaptadores sobre los 128 expertos de un modelo MoE.
- Evaluacion de benchmarks de quimica medicinal: puede usarse como baseline especializado en tareas de seleccion de compuestos para comparar con el modelo base sin adaptador (NLL 0.7300 frente a 1.1576).
- Prototipado de agentes cientificos: al ser un adaptador ligero de 1,5 GB, permite experimentar con un modelo especializado en seleccion de compuestos sin desplegar el modelo base completo en cada prueba.

## Benchmarks y rendimiento

| Metrica | Adaptador (epoca 1) | Adaptador (epoca 2) | Modelo base |
|---|---|---|---|
| NLL en acciones oracle (conjunto retenido) | 0.7300 | 0.7123 | 1.1576 |

El autor indica que la evaluacion de recall elite esta en curso y que no se reclama ninguna puntuacion de benchmark todavia. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Inkling-2-Mini (MoE de 128 expertos) y de su cuantizacion, no del adaptador, que ocupa 1,5 GB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; condicionada por el modelo base.
- Opciones de despliegue: PEFT (`PeftModel.from_pretrained(base, repo, subfolder="oracle-sft-epoch1")`). El autor advierte que el stack de servicio debe soportar LoRA sobre expertos MoE. vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini oracle-SFT (este adaptador) | LoRA rank 16 sobre MoE de 128 expertos | no disponible | NLL 0.7300 en acciones oracle | apache-2.0 | Hugging Face (0 descargas) |
| thinkingmachines/Inkling-2-Mini (base) | MoE de 128 expertos | no disponible | NLL 1.1576 en acciones oracle | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores o modelos comparables en la misma tarea de quimica medicinal.

## Limitaciones y advertencias

- La evaluacion de recall elite esta en curso; no hay puntuacion de benchmark publicada y el rendimiento real en la tarea no esta confirmado.
- El adaptador esta especializado en una unica tarea (seleccion de compuestos en un benchmark de quimica medicinal) y su utilidad fuera de ese dominio no esta validada.
- Requiere que el stack de servicio soporte LoRA sobre expertos MoE; el layout compartido-A y por-experto-B puede no ser compatible con todas las herramientas de inferencia.
- El entrenamiento uso rejection-sampling sobre completaciones del propio modelo base, lo que puede reforzar sesgos presentes en esas muestras.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo base puede generar acciones no validas fuera de la distribucion de entrenamiento.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible; el muestreo se limita a 4.096 tokens nuevos.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar la licencia del modelo base thinkingmachines/Inkling-2-Mini, que no se especifica en la informacion disponible.
- Repositorio con 0 descargas y 0 likes; sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AdityaShah/inkling2-mini-medchem-oracle-sft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
