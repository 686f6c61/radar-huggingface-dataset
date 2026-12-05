# Asilarkness/blender-agent-inkling2-mini-lora-v2

## Resumen

El modelo `Asilarkness/blender-agent-inkling2-mini-lora-v2` es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario Asilarkness sobre el modelo base `thinkingmachines/Inkling-2-Mini`. No se trata de un modelo completo, sino de un conjunto de pesos de adaptacion en formato PEFT que modifica el comportamiento del modelo base para especializarlo en tareas relacionadas con Blender, el conocido software de modelado 3D, animacion y renderizado. El repositorio ocupa 0,9 GB y se distribuye bajo licencia Apache 2.0.

El adaptador se ha entrenado sobre el dataset `Asilarkness/blender-agent-sft`, presumiblemente un conjunto de datos de instrucciones o trayectorias orientadas a la automatizacion de tareas dentro de Blender mediante un agente. La model card es extremadamente escueta y califica el artefacto como "checkpoint de entrenamiento (epoch 1); evaluacion pendiente", lo que indica que se trata de una publicacion temprana y no validada, sin metricas de rendimiento ni detalles sobre hiperparametros, rango del LoRA o composicion del dataset.

La relevancia de esta ficha es limitada pero concreta: sirve como referencia para quienes exploran el fine-tuning de agentes especializados en herramientas de creacion 3D, y como ejemplo de adaptadores PEFT de bajo coste que se pueden cargar sobre un modelo base Mini para tareas de dominio muy especifico. No hay informacion publica sobre el modelo base Inkling-2-Mini en la informacion proporcionada, por lo que muchos campos tecnicos quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base transformer `thinkingmachines/Inkling-2-Mini`; arquitectura del base no disponible |
| Parametros totales | no disponible (adaptador LoRA; el repo pesa 0,9 GB) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (heredada del modelo base, sin especificar) |
| Tipos de cuantizacion | no disponible (los adaptadores LoRA suelen combinarse con el base en fp16/bf16, 8-bit o 4-bit, pero no se documenta) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT adapter) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, una tecnica de fine-tuning parametrizado eficiente que congela los pesos del modelo base e inserta matrices de bajo rango en determinadas capas. El modelo base es `thinkingmachines/Inkling-2-Mini`, del cual no se dispone de detalles arquitectonicos en la informacion proporcionada (numero de parametros, numero de capas, dimension oculta, mecanismo de atencion, etc.). El adaptador se distribuye en formato PEFT con pesos safetensors y se carga mediante la libreria `peft`.

El entrenamiento se realizo sobre el dataset `Asilarkness/blender-agent-sft`, del que solo se conoce el nombre y el enlace. La model card indica que se trata de un checkpoint de la epoca 1 y que la evaluacion esta pendiente, lo que sugiere un entrenamiento corto o preliminar. No se documentan hiperparametros del LoRA (rango, alpha, dropout), la composicion del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF, DPO o similares. Tampoco se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base `Inkling-2-Mini` (capacidades exactas no documentadas).
- Especializacion en tareas de Blender: el adaptador se ha entrenado sobre un dataset SFT orientado a un agente de Blender, por lo que se espera que mejore el comportamiento del base en instrucciones relacionadas con modelado, scripting en Python para Blender, automatizacion de escenas y flujos de trabajo 3D.
- Soporte de tool calling / function calling: no disponible de forma explicita; depende del modelo base y no se documenta.
- Soporte de agentes y razonamiento multi-paso: presumiblemente orientado a agentes (el nombre del dataset es "blender-agent-sft"), pero sin evaluacion publicada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Automatizacion de tareas repetitivas en Blender: el adaptador puede generar scripts de Python (bpy) para crear objetos, aplicar materiales o configurar la escena, aprovechando el entrenamiento especifico sobre instrucciones de Blender.
- Asistente para scripting de addons: un desarrollador puede consultar al modelo para redactar fragmentos de codigo de addons de Blender, con la ventaja de que el LoRA ha visto ejemplos del dominio.
- Generacion de procedimientos de modelado: el agente puede describir paso a paso como realizar operaciones de modelado, UV mapping o rigging, orientado a usuarios noveles.
- Pipeline de renderizado automatizado: integrado en un flujo de CI o batch, el modelo puede producir comandos y scripts para lanzar renders con parametros concretos.
- Educacion y documentacion: generar explicaciones o tutoriales sobre funciones de Blender a partir de prompts, con un tono y terminologia alineados con el dataset de entrenamiento.
- Prototipado de agentes 3D: servir como base para experimentar con agentes que interactuen con la API de Blender, dado su bajo coste de despliegue (adaptador de 0,9 GB sobre un modelo Mini).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "evaluation pending" y no incluye metricas de ningun tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. El adaptador pesa 0,9 GB; el consumo total dependera del modelo base `Inkling-2-Mini` y de la cuantizacion elegida. Como referencia, un modelo Mini en fp16 suele requerir entre 4 y 16 GB de VRAM, pero no se dispone del dato exacto del base.
- GPU recomendadas: no disponibles. Al tratarse de un modelo Mini, es probable que quepa en GPUs consumer (RTX 3060, 4060, 4090) si el base no supera los 7-8B de parametros, pero esto es una estimacion no confirmada.
- Cabe en GPU consumer: probablemente si, segun el tamano del base (no confirmado).
- Opciones de despliegue: carga mediante `peft` + `transformers` (merge del adaptador o carga en caliente). Para inferencia optimizada se podria convertir a GGUF y usar llama.cpp u Ollama, o servir con vLLM/TGI si el base lo soporta, pero no hay documentacion al respecto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `Asilarkness/blender-agent-inkling2-mini-lora-v2` | no disponible (adaptador LoRA) | no disponible | Apache 2.0 | Hugging Face, 127 descargas | Checkpoint epoch 1, sin evaluacion |
| `thinkingmachines/Inkling-2-Mini` (base) | no disponible | no disponible | no disponible | Hugging Face | Modelo base sin especializar |
| Otros adaptadores LoRA de dominio | variable | variable | variable | Hugging Face | No se dispone de comparables directos en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo no evaluado: la model card indica "evaluation pending"; no hay metricas que respalden su calidad.
- Checkpoint temprano (epoch 1): puede estar infraentrenado y mostrar comportamientos inconsistentes.
- Sesgos: no documentados; al heredar el modelo base, podria reproducir sesgos presentes en el base y en el dataset SFT, pero no hay analisis publicado.
- Riesgo de alucinacion: inherente a los modelos generativos; sin evaluacion no se puede cuantificar. En el dominio de Blender, podria generar APIs o funciones inexistentes.
- Limitaciones de contexto e idioma: no documentadas; se desconoce si el adaptador degrada capacidades multilingues del base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `Inkling-2-Mini`, que no se detalla en la informacion proporcionada.
- Uso en produccion: no recomendado sin una evaluacion previa propia, dado el estado preliminar del artefacto.
- Dependencia del base: el adaptador no funciona de forma autonoma; requiere cargar `thinkingmachines/Inkling-2-Mini`.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Asilarkness/blender-agent-inkling2-mini-lora-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/Asilarkness/blender-agent-sft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
