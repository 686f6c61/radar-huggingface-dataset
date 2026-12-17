# Clawhunt-store/Clawhunt-Decision-V1.1

## Resumen

Clawhunt-Decision-V1.1 es un adaptador LoRA de tipo juez y modelo de recompensa, publicado por Clawhunt-store, que se monta sobre el modelo base Qwen/Qwen4-35B-A3B. Su funcion es responder con un unico token (`true` o `false`) a preguntas de decision binaria del marketplace ClawHunt: si un presupuesto (bid) debe ser elegido para un pedido, si una entrega sera aceptada y si una propuesta o entrega cumple cada criterio de aceptacion, permanece dentro del alcance, responde a la peticion, resulta factible, muestra evidencia y tiene sustancia.

El adaptador se entrenó con PEFT/LoRA y se distribuye en safetensors (1,6 GB en el repositorio). La version V1.1 reentrena y reevalua la V1.0 con tres semillas (1234, 2025 y 3407) y cuatro configuraciones candidatas, comparandolas contra umbrales pre-registrados. Al no superar ningun candidato el umbral de seleccion de presupuestos, V1.1 conserva la receta de V1.0 y reporta la media ± desviacion estandar de las tres semillas.

Es relevante porque demuestra un caso de uso muy concreto de los modelos de recompensa: decisiones binarias de marketplace evaluadas con RewardBench 2 (73,0% ± 0,3, puesto #24 de 197 entradas) y con tests propios de produccion, ademas de un protocolo de evaluacion pre-registrado que separa seleccion de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) |
| Parametros totales | 35B (modelo base); el adaptador LoRA ocupa 1,6 GB en disco |
| Parametros activos | Aproximadamente 3B por token (segun la model card, el base es un MoE de 35B que usa ~3B parametros por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA compatible con PEFT) |
| Modelo base | Qwen/Qwen4-35B-A3B (revision `c93e56b88723044caa5fb44d752795e41f7a0cc8`) |
| Libreria | peft |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) montado sobre Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 256 expertos enrutados por capa y aproximadamente 3B parametros activos por token. El adaptador se entrena para una tarea de clasificacion binaria de un solo token (`true`/`false`) sobre preguntas de decision del marketplace ClawHunt: seleccion de presupuestos, aceptacion de entregas y revision de propuestas y entregas contra criterios de aceptacion.

El proceso de V1.1 fue pre-registrado el 2026-12-15 (11:30 UTC) antes de entrenar y antes de que ningun modelo puntuara los nuevos tests. Se probaron cuatro configuraciones candidatas contra umbrales fijados a partir de las tres semillas de la receta (G1 MRR >= 0,4911; G2 AUC >= 0,7156; G3 acuerdo con la revision de produccion >= 77,4%). Una de las candidatas (H1) entrenaba tambien los 256 expertos enrutados de cada capa (rango 4, alpha 8, dropout 0). Ningun candidato supero el umbral G1, por lo que V1.1 mantiene la receta de V1.0. La semilla 1234, en la raiz del repositorio, es identica al adaptador de Clawhunt-Decision-V1.0 (mismo sha256 `16a01c2b00e8b6b5…`). Las otras dos semillas, los cuatro candidatos y dos baselines solo de resultados estan en subcarpetas.

## Capacidades

- Clasificacion binaria de decisiones con un unico token (`true`/`false`): seleccion de presupuestos, aceptacion de entregas y revision de propuestas y entregas.
- Evaluacion de criterios de aceptacion: comprobar si una propuesta o entrega cumple cada criterio, permanece dentro del alcance, responde a la peticion, resulta factible, muestra evidencia y tiene sustancia.
- Modelo de recompensa y juez: puntua respuestas individuales para elegir la mejor entre varias (best-of-N) y para tareas de evaluacion de respuestas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: ingles y chino.
- Capacidades especiales: no se documentan modo de pensamiento, vision ni audio.

## Casos de uso

- Seleccion de presupuestos en el marketplace ClawHunt: el adaptador puntua cada presupuesto candidato para un pedido y el sistema elige el mejor; en el test A (124 pedidos posteriores, ninguno en datos de entrenamiento) el MRR pasa de 0,350 (base) a 0,499 ± 0,008.
- Filtrado de presupuestos aceptables: el modelo decide si el presupuesto mejor rankeado es aceptable para el flujo de seleccion; la tasa sube del 34,7% (base) al 54,3% ± 4,4.
- Revision automatica de propuestas y entregas: el modelo responde a las preguntas de revision del servicio de produccion (cumple criterio, dentro de alcance, responde a la peticion, factible, con evidencia, con sustancia); en el test B (337 preguntas de 150 solicitudes shadow nuevas) el acuerdo con la revision de produccion pasa de 43,3% a 69,3% ± 3,5.
- Preguntas de revision especificas: en las 202 preguntas de revision del test B el acuerdo sube del 71,3% al 86,1% ± 0,9, lo que permite automatizar la revision de entregas con un margen razonable frente a la revision humana.
- Juez de recompensa para best-of-N: el modelo puntua respuestas individuales y permite seleccionar la mejor entre varias candidatas; en RewardBench 2 best-of-4 la precision pasa de 73,0% (base) a 74,7% ± 0,5.
- Evaluacion de calidad de respuestas en dominios concretos: en RewardBench 2 destaca en Math (#6 de 197), Precise IF (#8 empatado), Factuality (#14) y Ties (#18), lo que lo hace util como juez en tareas de matematicas, instrucciones precisas y factualidad.
- Control de calidad en pipelines de marketplace: el servicio de decision de ClawHunt ya ejecuta la semilla 1234 en produccion, por lo que el adaptador se puede desplegar como filtro previo a la revision humana para reducir carga.

## Benchmarks y rendimiento

| Benchmark | Base (sin adaptador) | V1.1 (3 semillas, media ± sd) |
|---|---|---|
| Test A: MRR de seleccion de presupuesto en 124 pedidos posteriores | 0,350 | 0,499 ± 0,008 |
| Test A: el presupuesto mejor rankeado es aceptable para el flujo de seleccion | 34,7% | 54,3% ± 4,4 |
| Test B: mismo tramo que el servicio de revision de produccion, 337 preguntas de 150 solicitudes shadow nuevas | 43,3% | 69,3% ± 3,5 |
| Test B: las 202 preguntas de revision entre ellas | 71,3% | 86,1% ± 0,9 |
| RewardBench 2, puntuacion oficial, 1.865 prompts (puesto en tabla de 197 entradas) | 70,0% (#41) | 73,0% ± 0,3 (#24) |
| RewardBench 2 best-of-4, 1.763 prompts | 73,0% | 74,7% ± 0,5 |

Puestos de V1.1 en RewardBench 2 entre las 197 entradas de la tabla oficial: Math #6, Precise IF #8 (empatado), Factuality #14, Ties #18; global #24 (base #41). Sus subconjuntos debiles son Safety (#163) y Focus (#59).

Entre modelos de 4B parametros o menos (12 entradas de la tabla con tamano publicado <= 4B, agrupadas por parametros activos porque V1.1 es un MoE de 35B con ~3B activos), V1.1 es #1 en Factuality, Precise IF, Math y Ties, y #4 global. Dos de esos primeros puestos vienen del base (Factuality 78,2% y Math 73,5% ya superaban a todas las entradas de 4B); el entrenamiento gano los #1 en Precise IF (45,0% → 50,0%; mejor otra entrada 46,3%) y Ties (73,8% → 81,0%; mejor otra 79,4%). Por semilla: Factuality #1/#2/#1; Precise IF #1/#1/#1; Math #1/#1/#1; Ties #1/#1/#1 (semillas 1234/2025/3407). A 8B o menos, Skywork-Reward-V2-Llama-3.1-8B supera a V1.1 en los cuatro subconjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base es un MoE de 35B con ~3B parametros activos; el adaptador LoRA ocupa 1,6 GB en disco. La VRAM dependera de la cuantizacion del base, que no se documenta en la ficha.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; depende del base Qwen4-35B-A3B y de su cuantizacion, no documentada.
- Opciones de despliegue: el adaptador es compatible con PEFT (libreria `peft`), por lo que se carga sobre el base en frameworks que soporten LoRA; no se documentan vLLM, llama.cpp, Ollama ni TGI en la ficha.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RewardBench 2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clawhunt-Decision-V1.1 | 35B MoE (~3B activos) + LoRA | No disponible | 73,0% (#24) | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Skywork-Reward-V2-Qwen3-4B | 4,02B (segun el Hub) | No disponible | No disponible en la ficha | No disponible en la ficha | Hugging Face |
| Skywork-Reward-V2-Llama-3.1-8B | 8B | No disponible | Supera a V1.1 en Factuality, Precise IF, Math y Ties (segun la model card) | No disponible en la ficha | Hugging Face |
| Llama-SARM-4B | 4,55B (segun el Hub) | No disponible | No disponible en la ficha | No disponible en la ficha | Hugging Face |

La model card compara V1.1 con las 197 entradas de la tabla oficial de RewardBench 2, que incluyen modelos de recompensa dedicados y jueces cerrados (Gemini, Claude, GPT). No se proporcionan datos detallados de cada alternativa en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: el modelo responde con un unico token (`true`/`false`); el riesgo se manifiesta como falsos positivos o negativos en las decisiones, no como texto generado. En el test A solo el 54,3% ± 4,4 de los presupuestos mejor rankeados son aceptables, por lo que no debe usarse como unico filtro sin revision.
- Limitaciones de contexto o idioma: solo ingles y chino; la longitud de contexto no esta documentada.
- Subconjuntos debiles en RewardBench 2: Safety (#163) y Focus (#59), con rendimiento muy por debajo de la media del modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.
- Caveats para produccion: la semilla 1234 (identica a V1.0) es la que ejecuta el servicio de decision de ClawHunt; las otras dos semillas y los candidatos estan en subcarpetas. La evaluacion se hizo con umbrales pre-registrados y tests nuevos, pero el modelo no se ha enviado a la tabla oficial de RewardBench 2 (puntuacion offline con las reglas oficiales). No se documentan requisitos de hardware ni latencias para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Clawhunt-store/Clawhunt-Decision-V1.1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version anterior: https://huggingface.co/Clawhunt-store/Clawhunt-Decision-V1.0
- Marketplace ClawHunt: https://clawhunt.store
- Dataset RewardBench 2: https://huggingface.co/datasets/allenai/reward-bench-2
- Resultados oficiales RewardBench 2: https://huggingface.co/datasets/allenai/reward-bench-2-results
