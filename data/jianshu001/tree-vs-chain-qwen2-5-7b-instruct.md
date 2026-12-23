# Jianshu001/tree-vs-chain-qwen2.5-7b-instruct

## Resumen

`Jianshu001/tree-vs-chain-qwen2.5-7b-instruct` es una coleccion de checkpoints de investigacion derivados de `Qwen/Qwen2.5-7B-Instruct` mediante entrenamiento con refuerzo (REINFORCE con linea base RLOO, implementado sobre TreeRL/OpenRLHF) para tareas de razonamiento matematico. El autor publica cinco carpetas de pesos que corresponden a tres pares experimentales disenados para estudiar una discrepancia concreta: checkpoints que rinden peor que su referencia bajo decodificacion greedy pero no peor bajo despliegue con busqueda en arbol (EPTree-30 con voto por mayoria).

El modelo no es un lanzamiento de proposito general, sino material reproducible de un articulo academico. Los pesos base de Qwen2.5-7B-Instruct no se modifican en estructura; solo cambian `tokenizer_config.json` (plantilla de chat con el system prompt de Qwen2.5-Math) y `generation_config.json` (tokens EOS 151645 y 151643). El entrenamiento se hizo sobre 1.600 problemas de Hendrycks MATH (niveles 3-5) con recompensa basada en correccion de la respuesta final.

Es relevante porque documenta de forma pre-registrada un fenomeno metodologico: la evaluacion greedy puede no reflejar el rendimiento real de un modelo cuando se despliega con busqueda. Ninguno de los tres pares cumple el criterio de "convincente" fijado de antemano, lo que convierte el repositorio en un ejemplo de reporte negativo con protocolo de evaluacion reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B-Instruct) |
| Parametros totales | 7B (aproximado, segun modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-7B-Instruct soporta hasta 128K tokens) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 76,2 GB |
| Modelo base | Qwen/Qwen2.5-7B-Instruct (revision a09a35458c702b33eeacc393d103063234e8bc28) |
| Pipeline | reinforcement-learning |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-7B-Instruct, un transformer decoder-only de aproximadamente 7.000 millones de parametros. No se introduce ninguna modificacion estructural: los cambios respecto al original se limitan a la plantilla de chat (que incorpora el system prompt de Qwen2.5-Math, "Please reason step by step, and put your final answer within \boxed{}.") y a la configuracion de generacion con los tokens EOS 151645 y 151643.

El entrenamiento se realizo con TreeRL, un entrenador REINFORCE basado en OpenRLHF, en dos variantes: "chain" (16 trayectorias independientes por prompt con linea base RLOO, 16 prompts por actualizacion, 256 trayectorias por paso) y "tree" (generacion de rollouts mediante busqueda en arbol). Los datos son 1.600 problemas de Hendrycks MATH de niveles 3-5, casi deduplicados frente a MATH500. El muestreo usa temperatura 1,2, top-p 0,95, min-p 0,05 y limite de 2.048 tokens; la recompensa es correccion de la respuesta final por reglas, con credito 0 para trayectorias truncadas por el limite. La optimizacion usa LR 1,5e-6 (o 5e-6 en el par `lr5_seed42`), warmup de 5 pasos, coeficiente KL 0, weight decay 0,1, DeepSpeed ZeRO-2 en bf16.

El protocolo de evaluacion compara decodificacion greedy (una respuesta por pregunta, tope de 2.048 tokens) con Tree30 (busqueda EPTree M6/N2/L1/T2 que produce 30 respuestas y aplica voto por mayoria sin ver la respuesta gold). Se usan dos correctores: "stored" (equivalencia del evaluador original) y "strict" (re-gradacion corregida con `math_verify`, sin credito para respuestas truncadas sin `\boxed{}` completo).

## Capacidades

- Generacion de texto y razonamiento paso a paso en problemas de matematicas de nivel de competicion (Hendrycks MATH, niveles 3-5).
- Resolucion de problemas matematicos con formato de respuesta forzado mediante `\boxed{}`.
- Razonamiento multi-paso con cadenas de pensamiento largas (hasta 2.048 tokens por respuesta en el protocolo de evaluacion).
- Compatible con despliegue mediante busqueda en arbol (EPTree) con voto por mayoria sobre 30 respuestas.
- Soporte de `apply_chat_template` con insercion automatica del system prompt de Qwen2.5-Math.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Reproduccion de investigacion sobre evaluacion greedy frente a busqueda en arbol: el repositorio existe precisamente para que terceros re-evaluen los pares publicados con el protocolo pre-registrado (MATH500, MATH-heldout500 y MATH-heldout-ext con 1.704 problemas).
- Estudio de metodos de RL para razonamiento matematico: los checkpoints de las variantes chain y tree permiten comparar directamente el efecto de generar rollouts independientes frente a rollouts en arbol sobre el mismo modelo base y los mismos datos.
- Analisis de robustez de correctores automaticos: los dos correctores (stored y strict) permiten estudiar como el truncado a 2.048 tokens y la ausencia de `\boxed{}` afectan a las metricas de exactitud.
- Referencia para diseno de protocolos de evaluacion: el criterio McNemar exacto unilateral con p < 0,05 y el requisito de replicacion en un conjunto held-out son un ejemplo aplicable a otros proyectos de RL para LLM.
- Generacion de soluciones matematicas con voto por mayoria: en despliegue, el checkpoint `seed45/tree_step60` puede usarse con Tree30 para obtener respuestas agregadas sobre problemas de MATH.
- Docencia y formacion en evaluacion de modelos: el repositorio ilustra un caso de reporte negativo donde ninguno de los tres pares alcanza el umbral de significacion fijado de antemano.

## Benchmarks y rendimiento

El autor publica resultados de los tres pares confirmados en el conjunto MATH-heldout-ext (1.704 problemas nuevos de test de MATH), con dos correctores (stored / strict). Las diferencias son candidato menos referencia.

| Par (candidato vs referencia) | Run | Diferencia greedy en ext (p unilateral) | Diferencia Tree30 en ext | Veredicto |
|---|---|---|---|---|
| `seed42/chain_step10` vs base | chain, LR 1,5e-6, min-p 0,05 | +13 / +10 (0,91 / 0,86) | -4 / 0 | no convincente: la caida greedy no se replica |
| `seed45/tree_step60` vs `seed45/chain_step60` | tree vs chain, LR 1,5e-6, min-p 0,05 | +3 / +5 (0,62 / 0,68) | +1 / +3 | no convincente: la caida greedy no se replica |
| `lr5_seed42/tree_step70` vs `lr5_seed42/tree_step60` | tree, LR 5e-6, sin min-p | -16 / -23 (0,16 / 0,08) | +7 / +14 | no convincente: la caida se replica en direccion pero no alcanza p < 0,05 (p agrupado heldout500 + ext = 0,020 / 0,015) |

Ninguno de los tres pares cumple la regla de "convincente" (diferencia greedy negativa con McNemar exacto unilateral p < 0,05 y diferencia Tree30 >= 0, bajo ambos correctores). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14-16 GB en bf16/fp16 para 7B parametros; alrededor de 5-6 GB en cuantizacion de 4 bits (estimacion basada en el tamano del modelo base, no en datos del repositorio).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para bf16; el modelo cabe en GPU de consumo con cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en bf16 (RTX 4080/4090, RTX 3090) y en tarjetas de 8 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (libreria declarada en el repositorio), vLLM, TGI, llama.cpp u Ollama tras conversion a GGUF; el tag `endpoints_compatible` sugiere compatibilidad con inference endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Nota: el repositorio ocupa 76,2 GB porque contiene cinco checkpoints completos en safetensors; para inferencia solo es necesario descargar la carpeta del checkpoint concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en MATH | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Jianshu001/tree-vs-chain-qwen2.5-7b-instruct` | 7B | no disponible (heredado del base) | Resultados solo en MATH-heldout-ext bajo protocolo propio | Apache 2.0 | Hugging Face, 0 descargas |
| `Qwen/Qwen2.5-7B-Instruct` | 7B | hasta 128K tokens | Referencia base del proyecto | Apache 2.0 | Hugging Face |
| `Qwen/Qwen2.5-Math-7B-Instruct` | 7B | no disponible | Modelo matematico planificado como base inicial, descartado por fallo en el filtro de muestreo | Apache 2.0 | Hugging Face |
| `Jianshu001/tree-vs-chain-qwen2.5-math-1.5b` | 1,5B | no disponible | Version reducida del mismo proyecto | Apache 2.0 | Hugging Face |

La comparativa con otros modelos matematicos de 7B (DeepSeek-Math-7B, MetaMath-7B, etc.) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Los checkpoints son material de investigacion, no modelos afinados para produccion: no se han publicado evaluaciones en benchmarks estandar ni en tareas fuera de MATH.
- Ninguno de los tres pares alcanza el criterio de "convincente" fijado de antemano, por lo que las conclusiones del estudio son negativas o no concluyentes.
- El modelo esta especializado en matematicas con el system prompt de Qwen2.5-Math; fuera de ese dominio su comportamiento no esta documentado y puede degradarse respecto al modelo base.
- El limite de 2.048 tokens por respuesta trunca cadenas de razonamiento largas; bajo el corrector strict, las respuestas sin `\boxed{}` completo reciben credito cero.
- El entrenamiento uso solo 160 prompts (10 actualizaciones con 16 prompts por paso) en el par `seed42/chain_step10`, lo que limita la generalizacion de los resultados.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el modelo base Qwen2.5-7B-Instruct es susceptible a alucinacion en tareas abiertas.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-7B-Instruct impone sus propios terminos que conviene revisar antes de redistribuir.
- El repositorio tiene 0 descargas y 0 likes, y el autor no ha publicado una model card con guia de uso en produccion.
- La fecha de creacion indicada (2026-12-14) es posterior a la fecha actual; conviene verificar la integridad y procedencia de los pesos antes de usarlos.

## Enlaces

- Hugging Face: https://huggingface.co/Jianshu001/tree-vs-chain-qwen2.5-7b-instruct
- Version 1.5B del mismo proyecto: https://huggingface.co/Jianshu001/tree-vs-chain-qwen2.5-math-1.5b
- Codigo del proyecto (MCTS_icml): https://github.com/Jianshu-She/MCTS_icml
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo planificado como base inicial: https://huggingface.co/Qwen/Qwen2.5-Math-7B-Instruct
