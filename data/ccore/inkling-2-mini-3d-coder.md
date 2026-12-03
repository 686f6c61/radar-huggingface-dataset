# ccore/Inkling-2-Mini-3D-Coder

## Resumen

Inkling-2-Mini-3D-Coder es un ajuste fino mediante LoRA del modelo base thinkingmachines/Inkling-2-Mini (26.388.641.280 parametros segun los pesos en safetensors), publicado por el usuario ccore bajo licencia Apache 2.0. El modelo esta especializado en la generacion de escenas interactivas de Three.js a partir de una descripcion textual: dado un prompt de escena, produce un fichero HTML autonomo con el modulo ES de Three.js que el usuario puede abrir directamente en un navegador y explorar.

El problema que aborda es la ineficiencia en la generacion de codigo para escenas 3D: el modelo base Inkling-2-Mini tiende a consumir grandes cantidades de tokens (hasta agotar ventanas de 64K o requerir 256K) para completar un HTML funcional. El ajuste fino reduce el consumo de tokens de salida de forma notable: segun la model card, una media de 34,7% menos tokens en 19 escenas y hasta un 86,8% menos en el mejor caso, manteniendo o mejorando la legibilidad de la escena (proporciones, encuadre, controles).

Es relevante ahora porque demuestra que un ajuste fino ligero (LoRA) sobre un modelo ya competente en Three.js puede resolver un cuello de botella practico de coste y latencia, sin necesidad de reentrenamiento completo. El modelo esta pensado como vista previa temprana, con soporte unicamente de ingles y orientado a generacion de codigo 3D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la del modelo base thinkingmachines/Inkling-2-Mini; no se detalla en la informacion disponible) |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | 64K en la mayoria de pruebas; el base se probo tambien con 256K; no se especifica el maximo del modelo |
| Tipos de cuantizacion | GGUF (tag declarado); no se detallan variantes concretas |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, un transformer de aproximadamente 26,4 mil millones de parametros, y se obtiene mediante un ajuste fino con LoRA (adaptadores de bajo rango) realizado sobre la infraestructura Tinker de Thinking Machines Lab, que ofrecia ajuste fino gratuito de LoRA para Inkling-2-Mini. No se especifica en la informacion disponible la arquitectura interna exacta del base (atencion, tipo de capas, si es denso o MoE), ni el numero de tokens de entrenamiento del ajuste.

Los datos de entrenamiento proceden de los datasets ccore/ThreeJS-3D-Scenes y ccore/ThreeJS-3D-Scenes-v2, compuestos por escenas de Three.js y sus descripciones. La model card indica que el ajuste se evaluo en la epoca 5 y que se comparo con el modelo base usando el mismo prompt de sistema, que restringe el codigo al modulo ES de Three.js 0.160.0 desde cdnjs e impide importar addons o rutas legacy; los controles de camara deben implementarse directamente en el HTML. No se menciona RLHF ni DPO en la informacion disponible.

La innovacion tecnica destacable es el enfoque de eficiencia: el LoRA no solo mejora la calidad visual de las escenas (proporciones del panda rojo, distribucion de habitaciones y escaleras, encuadre de la isla de Manhattan), sino que reduce drasticamente el numero de tokens necesarios para completar el HTML, lo que permite terminar escenas dentro de una ventana de 64K que el modelo base no conseguia cerrar ni con 256K en algunos casos.

## Capacidades

- Generacion de codigo Three.js: produce un fichero HTML autonomo con una escena 3D interactiva a partir de una descripcion en lenguaje natural.
- Generacion de escenas 3D interactivas: incluye controles de camara implementados en el propio HTML, etiquetas y controles de parametros (por ejemplo, nivel de agua en la escena del rio).
- Eficiencia de tokens: reduce el consumo de salida entre un 34,7% de media y un 86,8% en el mejor caso respecto al base, segun la model card.
- Generacion de texto y codigo en ingles: pipeline text-generation, conversacional.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: modo thinking, vision o audio no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado rapido de escenas 3D: un disenador describe una escena ("diorama de Manhattan con Central Park y el puente de Brooklyn") y obtiene un HTML listo para abrir en el navegador, lo que acelera la exploracion de conceptos sin escribir codigo Three.js a mano.
- Generacion de demos interactivas para documentacion o marketing: el modelo produce escenas autonomas que se pueden incrustar en una web o presentar en una reunion, con controles de camara ya incluidos.
- Educacion y ensenanza de graficos 3D: sirve como generador de ejemplos didacticos de escenas Three.js (casas, zoologicos, maquetas) que los estudiantes pueden inspeccionar y modificar.
- Iteracion sobre escenas existentes: dado un prompt con requisitos concretos (por ejemplo, "centro civico junto al rio con terrazas inundables y control de nivel de agua"), el modelo genera variantes en menos tokens, lo que abarata la experimentacion.
- Integracion en pipelines de generacion de contenido: al producir HTML autonomo y consumir menos tokens, encaja en flujos automatizados que generan muchas escenas por lotes con un presupuesto de contexto limitado.
- Pruebas de concepto de videojuegos o experiencias web: permite generar rapidamente maquetas de niveles o entornos (por ejemplo, una zona de aterrizaje de carga en Marte) para validar ideas antes de invertir en arte final.
- Evaluacion de tecnicas de ajuste fino: sirve como caso de estudio reproducible de como un LoRA sobre un modelo grande mejora la eficiencia de tokens en una tarea de codigo concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card aporta comparaciones de consumo de tokens por escena entre el modelo base y la epoca 5 del ajuste:

| Escena | Modelo base (tokens) | Epoca 5 (tokens) | Reduccion |
|---|---|---|---|
| Panda rojo voxel (seed 67, 64K) | 55.761 | 37.898 | ~32,0% |
| Casa familiar en corte (seed 67) | 184.685 (base con 256K) | 29.567 (64K) | 84,0% |
| Diorama de Manhattan (seed 65, 64K) | 44.246 | 29.427 | ~33,5% |
| Zona de aterrizaje de carga en Marte (seed 66, 64K) | 61.727 | 34.264 | ~44,5% |
| Sala de esqueletos voxel (seed 67, 64K) | 61.440 | 32.162 | ~47,7% |
| Media en 19 escenas | no disponible | no disponible | 34,7% |

El mejor caso registrado es de 86,8% menos tokens (la ejecucion mas corta de la epoca 5 para la casa frente a la mas larga del base). En la escena de la casa, el base agoto el limite de 64K en las cinco semillas, mientras que la epoca 5 completo el HTML en las cinco y cuatro pasaron la comprobacion en navegador.

## Requisitos de hardware

- VRAM estimada para inferencia: con 26,4 mil millones de parametros, en FP16 se necesitan aproximadamente 53 GB solo para pesos; en cuantizacion de 8 bits unos 27 GB; en 4 bits unos 14-16 GB (estimacion orientativa, no confirmada en la informacion disponible).
- GPU recomendadas: A100 80 GB o H100 para FP16 sin cuantizar; A100 40 GB o L40S para 8 bits; RTX 4090 (24 GB) viable en cuantizacion de 4 bits.
- Cabe en GPU de consumo: si, en cuantizacion de 4 bits en tarjetas con 16-24 GB (RTX 4090, RTX 4080, etc.); en FP16 no cabe en ninguna GPU de consumo actual.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI para safetensors en FP16/BF16; el tag endpoints_compatible sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La reduccion de tokens de salida (34,7% de media) implica una mejora proporcional en tiempo de generacion y coste por escena.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-3D-Coder | 26,4B | 64K (probado) | Three.js / escenas 3D | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| thinkingmachines/Inkling-2-Mini (base) | ~26,4B | 64K-256K (probado) | Generacion de texto y codigo general | no disponible | Hugging Face |
| ccore/Qwen3.5-4B-3D-Coder | 4B | no disponible | Three.js / escenas 3D | no disponible | Hugging Face |

El modelo base Inkling-2-Mini es la referencia directa: mismo tamano, pero sin el ajuste fino especifico y con mayor consumo de tokens en la tarea 3D. El Qwen3.5-4B-3D-Coder del mismo autor es una alternativa mucho mas pequena (4B), con la ventaja de caber en GPUs de consumo en FP16, aunque segun la model card los ajustes LoRA prolongados en ese modelo tendian a exagerar tamanos y distorsionar proporciones, lo que motivo volver al ajuste completo. No se dispone de datos de benchmarks comparativos adicionales.

## Limitaciones y advertencias

- Solo soporta ingles; los prompts en otros idiomas pueden degradar la calidad de la escena generada.
- Es una vista previa temprana ("early preview"), por lo que la calidad y la estabilidad pueden variar entre semillas y prompts.
- La generacion esta restringida por el prompt de sistema de entrenamiento (Three.js 0.160.0, sin addons ni rutas legacy); usos fuera de ese contrato pueden producir codigo no funcional.
- Riesgo de alucinacion en APIs de Three.js: puede generar llamadas a funciones inexistentes o mal versionadas, especialmente si se le pide codigo fuera del alcance entrenado.
- En la escena de la casa, una de las cinco semillas de la epoca 5 no paso la comprobacion en navegador, lo que indica que no todas las generaciones producen HTML valido.
- El modelo base mostraba problemas de proporciones y tamanos en experimentos previos del autor con otros modelos; aunque el ajuste mejora la situacion, no hay garantia de consistencia geometrica.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets subyacentes deben verificarse por separado; la informacion disponible no detalla restricciones adicionales.
- El consumo de tokens sigue siendo alto en escenas complejas (decenas de miles de tokens), lo que puede agotar ventanas de contexto pequenas o encarecer el despliegue.
- No hay datos publicados de benchmarks estandar ni de rendimiento en tareas fuera de la generacion de escenas Three.js.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ccore/Inkling-2-Mini-3D-Coder
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de escenas: https://huggingface.co/datasets/ccore/ThreeJS-3D-Scenes
- Dataset de escenas v2: https://huggingface.co/datasets/ccore/ThreeJS-3D-Scenes-v2
- Informe tecnico del Qwen3.5-4B-3D-Coder del mismo autor: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder/blob/main/Qwen3.5-4B-3D-Coder_Technical_Report.pdf
- Documentacion de Tinker (Thinking Machines Lab): https://tinker-docs.thinkingmachines.ai/tinker/models/models_and_pricing/
- CDN de Three.js 0.160.0 usado en el prompt de sistema: https://cdnjs.cloudflare.com/ajax/libs/three.js/0.160.0/three.module.min.js
