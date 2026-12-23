# AfkaraLP/Qwen4-35B-A3B-Minecraft-Clean6

## Resumen

Qwen4-35B-A3B-Minecraft-Clean6 es un adaptador LoRA (PEFT) entrenado mediante aprendizaje por refuerzo sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun la nomenclatura del identificador. Lo publica el usuario AfkaraLP y su proposito es especializar al modelo en el uso de herramientas (tool calling) dentro de entornos de Minecraft Java Edition, donde el agente observa el mundo y ejecuta herramientas JavaScript para minar, construir, navegar y gestionar el inventario.

El adaptador se entrena sobre el dataset AfkaraLP/Qwen-RSI-Minecraft y se evalua frente al modelo base en tres conjuntos: desarrollo (4 tareas), test independiente (8 tareas) y un retest fresco (5 tareas). Los resultados son modestos: en el test independiente pasa 16/32 intentos frente a 14/32 del base, mientras que en el retest baja a 22/40 frente a 23/40. El propio autor indica que no se ha establecido una ventaja general sobre el base y que no se ha probado una partida de supervivencia completa. Es relevante como ejemplo de especializacion por RL de un modelo MoE grande para agentes encarnados en entornos de videojuego, no como un modelo de proposito general.

El repo tiene un tamano de 0,0 GB, 58 descargas y 0 likes en el momento de la consulta. El modelo base Qwen/Qwen4-35B-A3B no aparece documentado en la informacion proporcionada mas alla del identificador, por lo que muchos datos de arquitectura y entrenamiento se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base MoE Qwen4-35B-A3B |
| Parametros totales | 35.000 millones en el modelo base; parametros del adaptador LoRA no disponibles |
| Parametros activos | Aproximadamente 3.000 millones en el modelo base (por nomenclatura A3B); no confirmado |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Libreria | peft |
| Dataset de entrenamiento | AfkaraLP/Qwen-RSI-Minecraft |
| Pipeline | reinforcement-learning |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA de bajo rango sobre el modelo base Qwen4-35B-A3B. El modelo base emplea una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la convencion de nombres del identificador. El adaptador se entrena mediante aprendizaje por refuerzo (reinforcement-learning) sobre el dataset AfkaraLP/Qwen-RSI-Minecraft, que contiene episodios de un agente que interactua con entornos de Minecraft Java Edition a traves de herramientas JavaScript.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el algoritmo de RL empleado (PPO, GRPO u otro), ni sobre si hubo etapas de SFT, DPO o RLHF adicionales. Tampoco se documenta la configuracion del LoRA (rango, alpha, modulos objetivo). El autor indica que el checkpoint se selecciono usando resultados del conjunto de desarrollo, lo que introduce un sesgo de seleccion que el propio informe reconoce al senalar que el resultado en el test independiente no alcanzo el umbral preseleccionado de mejora de cuatro intentos.

## Capacidades

- Uso de herramientas (tool calling) en forma de herramientas JavaScript para interactuar con el mundo de Minecraft: minar, construir, navegar y gestionar inventario.
- Razonamiento multi-paso orientado a agentes encarnados en entornos de videojuego.
- Generacion de texto en ingles como parte del bucle de decision del agente.
- Capacidad de operar bajo presupuesto de tokens, con registro de episodios que agotan el presupuesto (budget ends).
- No se documentan capacidades de vision, audio, codigo general, matematicas ni modo de razonamiento explicito (etiquetas think) en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun la etiqueta de idioma.

## Casos de uso

- Investigacion en agentes encarnados: el adaptador sirve como punto de partida para estudiar como el RL sobre un MoE grande modifica las politicas de uso de herramientas en tareas de Minecraft, con conjuntos de evaluacion y CSV de benchmarks ya publicados para reproducir la comparacion frente al base.
- Evaluacion de tecnicas de RL para tool calling: al incluir metricas de intentos aprobados, recompensa media, tokens generados y agotamiento de presupuesto por entorno, permite medir el efecto del RL sobre la eficiencia de generacion (por ejemplo, en `herd-chicken-into-open-pen` el adaptador reduce los tokens medios de 26.237 a 18.505 en el test independiente).
- Generacion de datos sinteticos de trayectorias: el agente puede ejecutarse en los entornos del dataset para producir episodios etiquetados con recompensa, utiles para entrenar o afinar otros modelos mas pequenos en tareas de mineria, construccion o navegacion.
- Prototipado de pipelines de agentes con herramientas externas: el patron de observacion del mundo mas llamadas a herramientas JavaScript es transferible a otros dominios de simulacion donde se requiera un bucle percepcion-accion con un LLM.
- Estudio de degradacion y regresion en RL: el retest fresco muestra que el adaptador empeora en algunas tareas (`probe-install-gate-in-gap` pasa de 8/8 a 6/8), lo que lo convierte en un caso util para analizar sobreajuste a tareas de desarrollo.
- Analisis de fallos en tareas dificiles: el conjunto de 36 entornos dificiles, donde el adaptador obtiene 0/144 intentos aprobados, sirve para caracterizar los limites del enfoque y disenar curriculos de entrenamiento mas exigentes.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor. Un intento se considera aprobado con recompensa del evaluador mayor o igual a 0,8. Las suites no deben agruparse.

| Suite | Base (aprobados) | Clean 6 (aprobados) | Tokens medios base | Tokens medios Clean 6 |
|---|---:|---:|---:|---:|
| Desarrollo, 4 tareas | 11/16 | 11/16 | 16.884 | 12.170 |
| Test independiente, 8 tareas | 14/32 | 16/32 | 10.844 | 9.513 |
| Retest fresco, 5 tareas | 23/40 | 22/40 | 10.897 | 11.320 |

Resultados por entorno en el test independiente (aprobados, recompensa media, tokens medios, agotamientos de presupuesto):

| Entorno | Politica | Aprobados | Recompensa | Tokens | Budget ends |
|---|---|---:|---:|---:|---:|
| `copper-exposed-mining` | Base | 4/4 | 1,000 | 899 | 0/4 |
| `copper-exposed-mining` | Clean 6 | 4/4 | 1,000 | 1.026 | 0/4 |
| `craft-eyes-harder-goal-32` | Base | 0/4 | 0,598 | 5.007 | 0/4 |
| `craft-eyes-harder-goal-32` | Clean 6 | 0/4 | 0,619 | 4.574 | 0/4 |
| `evoker-ambush-scout` | Base | 0/4 | 0,000 | 2.272 | 0/4 |
| `evoker-ambush-scout` | Clean 6 | 0/4 | 0,000 | 3.693 | 0/4 |
| `herd-chicken-into-open-pen` | Base | 3/4 | 0,800 | 26.237 | 4/4 |
| `herd-chicken-into-open-pen` | Clean 6 | 4/4 | 1,000 | 18.505 | 1/4 |
| `probe-install-gate-in-gap` | Base | 3/4 | 0,792 | 6.848 | 3/4 |
| `probe-install-gate-in-gap` | Clean 6 | 3/4 | 0,792 | 6.747 | 1/4 |
| `shaft-escape-chest` | Base | 2/4 | 0,500 | 24.620 | 3/4 |
| `shaft-escape-chest` | Clean 6 | 4/4 | 1,000 | 23.430 | 3/4 |
| `store-wheat-in-chest-harder-goal` | Base | 0/4 | 0,000 | 8.500 | 0/4 |
| `store-wheat-in-chest-harder-goal` | Clean 6 | 0/4 | 0,000 | 10.050 | 1/4 |
| `zombie-duel-harder-goal` | Base | 2/4 | 0,464 | 12.367 | 0/4 |
| `zombie-duel-harder-goal` | Clean 6 | 1/4 | 0,244 | 8.080 | 0/4 |

En el retest fresco (5 entornos), el adaptador iguala al base en `copper-exposed-mining` (8/8) y `herd-chicken-into-open-pen` (5/8), pero empeora en `probe-install-gate-in-gap` (6/8 frente a 8/8) y mejora ligeramente en `shaft-escape-chest` (3/8 frente a 2/8). En el conjunto de 36 entornos dificiles, Clean 6 obtiene 0/144 intentos aprobados, sin brazo base emparejado. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para un modelo MoE de 35.000 millones de parametros totales, la carga completa en precision bf16 requiere del orden de 70 GB de VRAM, aunque el adaptador LoRA anade solo una fraccion minima sobre el modelo base.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del modelo base, serian necesarias GPU de centro de datos como A100 80 GB, H100 80 GB o H200 para inferencia en bf16 sin cuantizar; el adaptador en si es ligero.
- Cabe en GPU de consumo: no disponible. Con cuantizacion agresiva del modelo base podria intentarse en GPU de 24 GB, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: no disponibles en la informacion proporcionada. Al ser un adaptador PEFT sobre Qwen4-35B-A3B, requeriria cargar el base con una libreria compatible con PEFT (por ejemplo, transformers con peft) y, para servido, un motor que soporte el modelo base y adaptadores LoRA.
- Latencia y throughput estimados: no disponibles. La model card reporta tokens generados por episodio (medias entre 899 y 26.237 segun tarea), pero no latencias ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Minecraft-Clean6 | 35B totales / ~3B activos (base) + LoRA | No disponible | 16/32 en test independiente; 22/40 en retest | No disponible | Hugging Face (adaptador PEFT) |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | 14/32 en test independiente; 23/40 en retest | No disponible | Hugging Face |
| Qwen4-35B-A3B-Minecraft-Hard6 | 35B totales / ~3B activos (base) + LoRA | No disponible | No disponible en la informacion proporcionada | No disponible | Hugging Face (adaptador PEFT) |

No se dispone de datos de otros modelos comparables de la misma categoria (agentes de Minecraft con tool calling) en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor afirma que no se ha establecido una ventaja general sobre el modelo base: en el test independiente la mejora es de 2 intentos (16/32 frente a 14/32) y en el retest fresco hay un retroceso de 1 intento (22/40 frente a 23/40).
- El checkpoint se selecciono con resultados del conjunto de desarrollo, lo que introduce sesgo de seleccion; el resultado independiente no alcanzo el umbral preseleccionado de cuatro intentos de mejora.
- En el conjunto de 36 entornos dificiles el adaptador obtiene 0/144 intentos aprobados, lo que indica que no generaliza a tareas mas complejas.
- No se ha probado una partida de supervivencia completa; los resultados se limitan a tareas acotadas con evaluador automatico.
- El numero de intentos por tarea es muy bajo (4 u 8 por politica), por lo que las diferencias observadas tienen una incertidumbre estadistica alta.
- Varios entornos agotan el presupuesto de tokens (budget ends), lo que sugiere ineficiencia en la planificacion del agente en tareas largas.
- Solo soporta ingles segun la etiqueta de idioma.
- La licencia no esta disponible, por lo que no se puede confirmar si el uso comercial esta permitido; ademas, el uso queda sujeto a la licencia del modelo base Qwen/Qwen4-35B-A3B, tambien no disponible en la informacion proporcionada.
- Riesgo de alucinacion en la generacion de llamadas a herramientas JavaScript no validas o acciones incoherentes con el estado del mundo; no se documentan mecanismos de validacion en la model card.
- El adaptador es especifico de Minecraft Java Edition y del esquema de herramientas JavaScript del proyecto; no se espera transferencia directa a otros dominios sin reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AfkaraLP/Qwen4-35B-A3B-Minecraft-Clean6
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/AfkaraLP/Qwen-RSI-Minecraft
- Repositorio del generador y runner: https://github.com/AfkaraLP/qwen-minceraft-rsi
- CSV de benchmarks: https://huggingface.co/AfkaraLP/Qwen4-35B-A3B-Minecraft-Clean6/blob/main/stats/benchmarks.csv
- CSV por entorno: https://huggingface.co/AfkaraLP/Qwen4-35B-A3B-Minecraft-Clean6/resolve/main/stats/by-environment.csv
- CSV de tareas dificiles: https://huggingface.co/AfkaraLP/Qwen4-35B-A3B-Minecraft-Clean6/blob/main/stats/difficult.csv
- Adaptador Hard 6: https://huggingface.co/AfkaraLP/Qwen4-35B-A3B-Minecraft-Hard6
