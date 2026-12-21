# Clawhunt-store/Clawhunt-Decision-V1.1

## Resumen

Clawhunt Decision V1.1 es un adaptador LoRA publicado por Clawhunt-store sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35B parametros totales y aproximadamente 3B activos por token. El adaptador convierte al modelo base en un clasificador binario de decision: responde con un unico token, `true` o `false`, a preguntas de si/no del marketplace ClawHunt, como si una puja debe ser seleccionada para un pedido, si una entrega sera aceptada o si una propuesta cumple cada criterio de aceptacion.

La version V1.1 reentrena y reevalua la receta de V1.0 con tres semillas aleatorias (1234, 2025 y 3407) para medir la variabilidad del reentrenamiento, y prueba cuatro configuraciones candidatas contra umbrales pre-registrados antes de puntuar ningun modelo. Ningun candidato supero el umbral de seleccion de pujas, por lo que V1.1 mantiene la receta de V1.0 y reporta medias +/- desviacion estandar de las tres semillas. Es relevante porque documenta un protocolo de evaluacion pre-registrado poco habitual en adaptadores publicados, y porque el adaptador mejora de forma medible al modelo base tanto en tareas internas del marketplace como en RewardBench 2.

El repositorio ocupa 1,6 GB y contiene el adaptador de la semilla 1234 en la raiz (identico a Clawhunt-Decision-V1.0), mas las otras dos semillas, los cuatro candidatos y dos baselines solo de resultados en subcarpetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen4-35B-A3B, transformer MoE |
| Parametros totales | 35B (modelo base); adaptador LoRA de tamano no disponible |
| Parametros activos | Aproximadamente 3B por token (modelo base MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Revision del modelo base | c93e56b88723044caa5fb44d752795e41f7a0cc8 |
| Tamano del repositorio | 1,6 GB |
| Libreria | peft |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo de mezcla de expertos con 256 expertos enrutados por capa segun la model card. El adaptador LoRA se entrena para una tarea de clasificacion binaria de un solo token (`true` o `false`), no para generacion abierta. La receta de V1.0 se reentreno con tres semillas (1234, 2025, 3407) y se probaron cuatro configuraciones candidatas contra umbrales pre-registrados el 2026-12-15: G1 (MRR de seleccion de puja >= 0,4911), G2 (AUC de aceptacion de entrega >= 0,7156) y G3 (acuerdo con la revision en produccion >= 77,4%). Solo se podia elegir el candidato con mejor G1.

Los candidatos incluian aplicar LoRA tambien a los 256 expertos enrutados de cada capa (rango 4, alpha 8, dropout 0), que obtuvo MRR 0,4877 por debajo del umbral G1, y una tasa de aprendizaje de 2e-4 frente a 1e-4 de la receta. Ningun candidato supero el umbral de seleccion de pujas, por lo que se mantuvo la receta V1.0. La evaluacion final usa dos conjuntos frescos: pedidos cuyas pujas se eligieron despues de los datos de entrenamiento y peticiones shadow posteriores al pre-registro, ademas de RewardBench 2 con la puntuacion oficial. El conjunto de validacion de V1.0 (30% de pedidos, 380 pedidos con eleccion de puja, 401 entregas y 3.258 preguntas de revision de 349 peticiones shadow) se uso solo para elegir.

## Capacidades

- Clasificacion binaria de decision: responde `true` o `false` a preguntas de si/no con un unico token.
- Seleccion de pujas: puntua si una puja debe elegirse para un pedido concreto.
- Prediccion de aceptacion de entregas.
- Revision de propuestas y entregas: comprueba si se cumple cada criterio de aceptacion, si se mantiene el alcance, si responde a la peticion, si parece factible, si muestra evidencia y si tiene sustancia.
- Evaluacion como reward model / judge: puntua respuestas individuales en RewardBench 2.
- Soporte multilingue limitado a ingles y chino.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Seleccion automatica de pujas en un marketplace: el adaptador puntua cada puja candidata para un pedido y el sistema elige la de mayor puntuacion; en Test A el MRR sube de 0,350 (base) a 0,499 +/- 0,008 y la puja top-ranked resulta aceptable en el 54,3% +/- 4,4 de los casos frente al 34,7% del base.
- Revision automatica de propuestas: el modelo responde a las preguntas de si/no de la revision en produccion (cumple criterios, alcance, factibilidad, evidencia), con un acuerdo del 69,3% +/- 3,5 en Test B y del 86,1% +/- 0,9 en las 202 preguntas de revision.
- Filtro de entregas en flujos de aceptacion: predice si una entrega sera aceptada antes de la revision humana, usando la AUC reportada como referencia de calidad.
- Judge o reward model en pipelines de RLHF/DPO: al puntuar respuestas individuales con un unico token, puede integrarse como reward model en procesos de alineacion o seleccion best-of-N (74,7% +/- 0,5 de precision best-of-4 en RewardBench 2).
- Control de calidad de respuestas en produccion: evalua si una respuesta cumple instrucciones precisas (subconjunto Precise IF, puesto #8 en el tablero oficial de RewardBench 2) y si es factual (puesto #14).
- Enrutado de peticiones shadow: las peticiones shadow que llegan tras el pre-registro se clasifican con el adaptador para comparar contra el servicio de revision en produccion antes de promover cambios.

## Benchmarks y rendimiento

| Metrica | Base (sin adaptador) | V1.1 (3 semillas, media +/- sd) |
|---|---|---|
| Test A: MRR de seleccion de puja (124 pedidos posteriores) | 0,350 | 0,499 +/- 0,008 |
| Test A: puja top-ranked juzgada aceptable por el flujo de seleccion | 34,7% | 54,3% +/- 4,4 |
| Test B: mismo rango que el servicio de revision en produccion (337 preguntas de 150 peticiones shadow) | 43,3% | 69,3% +/- 3,5 |
| Test B: las 202 preguntas de revision | 71,3% | 86,1% +/- 0,9 |
| RewardBench 2, puntuacion oficial, 1.865 prompts (posicion en tablero de 197 entradas) | 70,0% (#41) | 73,0% +/- 0,3 (#24) |
| RewardBench 2 best-of-4, 1.763 prompts | 73,0% | 74,7% +/- 0,5 |

Posiciones de V1.1 en el tablero oficial de RewardBench 2 (197 entradas): Math #6, Precise IF #8 (empatado), Factuality #14, Ties #18, overall #24. Subconjuntos debiles: Safety (#163) y Focus (#59). Entre modelos de 4B parametros o menos (13 entradas, agrupado por parametros activos), V1.1 es #1 en Factuality, Precise IF, Math y Ties, y #4 en el total; a 8B o menos, Skywork-Reward-V2-Llama-3.1-8B supera a V1.1 en los cuatro subconjuntos.

## Requisitos de hardware

- El adaptador LoRA pesa 1,6 GB en el repositorio, pero la inferencia requiere cargar el modelo base Qwen4-35B-A3B completo.
- VRAM estimada para el modelo base en precision completa: no disponible en la informacion proporcionada; con cuantizacion de 4 bits, un MoE de 35B totales tipicamente requiere del orden de 20 GB, aunque el dato exacto no esta publicado.
- GPU recomendadas: no disponible; por tamano del modelo base, se requiere una GPU de datacenter (A100, H100) o una consumer de gama alta con cuantizacion.
- Cabe en consumer GPU: no disponible como dato confirmado; depende de la cuantizacion y del soporte de offload de expertos.
- Opciones de despliegue: al ser un adaptador PEFT sobre un modelo de la familia Qwen, es compatible con frameworks que cargan adaptadores LoRA (por ejemplo vLLM o TGI con soporte de adaptadores); no se documentan opciones concretas en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RewardBench 2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clawhunt Decision V1.1 | 35B MoE (~3B activos) + LoRA | No disponible | 73,0% (#24) | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (~3B activos) | No disponible | 70,0% (#41) | Apache 2.0 (segun base) | Hugging Face |
| Skywork-Reward-V2-Llama-3.1-8B | 8B | No disponible | Supera a V1.1 en Factuality, Precise IF, Math y Ties | No disponible | Hugging Face |
| Skywork-Reward-V2-Qwen3-4B | 4,02B (segun Hub) | No disponible | Entre las 12 entradas de <=4B del tablero | No disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo es un clasificador binario de un token; no genera texto libre ni mantiene conversaciones, pese a la etiqueta de pipeline text-generation.
- Subconjuntos debiles en RewardBench 2: Safety (#163) y Focus (#59), con implicaciones para usos que requieran moderacion o foco.
- Idiomas limitados a ingles y chino; no se documenta rendimiento en castellano.
- El adaptador se entrena para el dominio concreto del marketplace ClawHunt; su rendimiento fuera de ese dominio no esta validado.
- El acuerdo con la revision en produccion es del 69,3% +/- 3,5 en Test B, lo que implica un margen de error sustancial si se usa como sustituto de revision humana.
- La seleccion de pujas no supero el umbral pre-registrado: la puja top-ranked solo resulta aceptable en el 54,3% +/- 4,4 de los casos.
- Licencia Apache 2.0, permisiva para uso comercial, pero sujeta a las condiciones del modelo base Qwen4-35B-A3B.
- El repositorio contiene multiples semillas y candidatos en subcarpetas; hay que cargar explicitamente la semilla 1234 de la raiz para reproducir los numeros reportados.
- Riesgo de alucinacion no aplica en el sentido habitual al ser clasificacion binaria, pero si el riesgo de clasificaciones erroneas en casos limite.

## Enlaces

- Hugging Face: https://huggingface.co/Clawhunt-store/Clawhunt-Decision-V1.1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version anterior: https://huggingface.co/Clawhunt-store/Clawhunt-Decision-V1.0
- Marketplace ClawHunt: https://clawhunt.store
- Dataset RewardBench 2: https://huggingface.co/datasets/allenai/reward-bench-2
- Resultados oficiales de RewardBench 2: https://huggingface.co/datasets/allenai/reward-bench-2-results
