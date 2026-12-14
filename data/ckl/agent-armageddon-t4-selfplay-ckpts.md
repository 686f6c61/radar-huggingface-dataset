# CKL/agent-armageddon-t4-selfplay-ckpts

## Resumen

`CKL/agent-armageddon-t4-selfplay-ckpts` es una coleccion de checkpoints de investigacion (solo pesos) correspondientes a la etapa `T4_selfplay` de un linaje de entrenamiento denominado "Halo-competition lineage", construido sobre el modelo base Ministral 3 3B Base 2512 de Mistral AI (revision `6f9c4b12a95b139af68670a6713616b757923735`). El autor es CKL y el repositorio tiene licencia Apache 2.0, heredada del modelo base.

El modelo no es un asistente de proposito general: es el resultado de un proceso de investigacion centrado en el juego de artilleria por turnos "Crater", donde el estudiante se inicializa desde el modelo base y se entrena mediante etapas de SFT (imitacion de movimientos de un profesor) seguidas de auto-juego con GRPO ambiental y una recompensa de pago. El checkpoint padre es el modelo SFT del paso 25 de la ejecucion T2 (repositorio `crater-t2-sft-ckpts`).

Es relevante como artefacto de investigacion reproducible para quienes estudian aprendizaje por refuerzo con auto-juego, GRPO ambiental y linajes de entrenamiento por etapas sobre modelos pequenos. No esta ajustado para uso general y el autor lo declara explicitamente como checkpoint de investigacion. El repositorio ocupa 77.0 GB, coherente con multiples checkpoints por paso de optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Ministral 3 3B Base 2512) |
| Parametros totales | 3 mil millones (aproximado, segun modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors publicados) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | mistralai/Ministral-3-3B-Base-2512 (revision 6f9c4b12a95b139af68670a6713616b757923735) |
| Etapa | T4_selfplay |
| Checkpoint padre | crater-t2-sft-ckpts, paso 25 (SFT) |
| Unidad de paso | paso de optimizador (actualizacion = 2 pasos) |
| Tamano del repositorio | 77.0 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Ministral 3 3B Base 2512, un transformer decoder-only de aproximadamente 3 mil millones de parametros. Sobre esa base, el autor aplica un linaje de entrenamiento por etapas orientado a un juego de artilleria por turnos llamado "Crater", con un prompt de completacion simple ("plain-completion prompt"). El proceso combina etapas de SFT, en las que el estudiante imita movimientos de un profesor, con etapas de auto-juego que emplean GRPO ambiental de "Halo" y una recompensa de pago (payoff reward). Ademas, se incluye una etapa de control que entrena contra una recompensa aleatoria.

Los checkpoints publicados corresponden a la etapa `T4_selfplay` y cada carpeta `ckpt/step-NNNN/` representa un paso de optimizador guardado. El repositorio incluye un `MANIFEST.json` que lista cada archivo con su tamano, su hash sha256 y el padre correspondiente. No se publican estados de optimizador, logs, datos ni elementos de evaluacion. El modelo parte del checkpoint SFT del paso 25 de la ejecucion T2, por lo que el linaje completo es base -> SFT (T2) -> auto-juego GRPO (T4).

## Capacidades

- Generacion de texto por completacion simple, orientada al dominio del juego "Crater".
- Toma de decisiones por turnos en un entorno de artilleria (seleccion de movimientos).
- Aprendizaje por refuerzo con auto-juego y recompensa de pago, como artefacto de investigacion.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso de proposito general.
- Capacidades multilingues: no disponibles.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Investigacion en aprendizaje por refuerzo con auto-juego: el checkpoint permite reproducir y analizar la etapa T4_selfplay de un linaje GRPO sobre un modelo de 3B, comparando el comportamiento frente a las etapas SFT y de control.
- Estudio de GRPO ambiental: sirve para examinar como evoluciona la politica del estudiante con una recompensa de pago en un entorno de juego por turnos, dado que cada paso de optimizador queda guardado.
- Analisis de linajes de entrenamiento: al disponer de checkpoints por paso y de un `MANIFEST.json` con hashes y padres, se puede auditar la procedencia y la cadena de derivacion de cada peso.
- Control experimental con recompensa aleatoria: la etapa de control incluida permite contrastar el efecto del auto-juego frente a un entrenamiento sin senal de recompensa util.
- Reproducibilidad de recetas: investigadores que quieran replicar la receta base -> SFT -> auto-juego pueden usar estos pesos como referencia intermedia.
- Evaluacion de estabilidad del entrenamiento: la inspeccion de checkpoints sucesivos permite estudiar divergencias o colapsos de politica en pasos concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia orientativa, un modelo de 3B en precision completa requiere del orden de 6-7 GB solo para pesos, y menos con cuantizacion, pero no se confirma en la model card.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada; el modelo base de 3B es plausible en GPU de consumo, pero no se documenta.
- Opciones de despliegue: no disponibles (solo se publican pesos safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.
- Nota: el repositorio ocupa 77.0 GB por acumular multiples checkpoints, no por el tamano de un unico modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CKL/agent-armageddon-t4-selfplay-ckpts | ~3B | no disponible | Apache 2.0 | Hugging Face | Checkpoint de investigacion, solo pesos |
| mistralai/Ministral-3-3B-Base-2512 | ~3B | no disponible | Apache 2.0 (segun base) | Hugging Face | Modelo base del que deriva |
| crater-t2-sft-ckpts (mismo autor) | ~3B | no disponible | Apache 2.0 | Hugging Face | Checkpoint padre (SFT, paso 25) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta ajustado para uso general.
- No se publican datos de evaluacion, logs ni elementos de test, por lo que no es posible verificar su calidad de forma independiente.
- Solo se publican pesos; no hay estado de optimizador, lo que limita la reanudacion exacta del entrenamiento.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Limitaciones de contexto e idioma: no documentadas.
- Restricciones de licencia: Apache 2.0, heredada del modelo base; conviene revisar los terminos del modelo base para uso comercial.
- El entrenamiento esta orientado a un dominio estrecho (juego "Crater"), por lo que su comportamiento fuera de ese dominio no esta caracterizado.
- El gran tamano del repositorio (77.0 GB) puede dificultar la descarga y el almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/CKL/agent-armageddon-t4-selfplay-ckpts
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Checkpoint padre (SFT T2): https://huggingface.co/CKL/crater-t2-sft-ckpts
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
