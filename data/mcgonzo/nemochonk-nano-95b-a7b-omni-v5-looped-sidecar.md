# mcgonzo/NemoChonk-Nano-95B-A7B-Omni-v5-Looped-Sidecar

## Resumen

NemoChonk-Nano-95B-A7B-Omni-v5-Looped-Sidecar es un artefacto auxiliar (sidecar) de profundidad recurrente para el modelo base mcgonzo/NemoChonk-Nano-95B-A7B-Spellbreak-Soup-v2, publicado por el usuario mcgonzo. No es un modelo completo, sino un conjunto de pesos de 13.307.904 parametros (aproximadamente 13,3 M) que implementa el protocolo `looped-nemochonk-3stream-v1` y que se carga junto al modelo base para habilitar pasadas recurrentes adicionales sobre un subconjunto de capas. El nombre del modelo base sugiere una arquitectura Mistral de tipo mixture-of-experts con 95B de parametros totales y 7B activos, aunque esta ficha no puede confirmar esos datos a partir de la informacion disponible.

El sidecar actua sobre las capas 14 a 30 del modelo base, con bloques mezcladores en las capas 14, 19, 24 y 29 y tres flujos internos ("streams"). Su utilidad es permitir que un runtime compatible ejecute el modelo base en modo recurrente (T=1, T=2, T=3 pasadas) y aplique una politica adaptativa que decide dinamicamente cuantas pasadas realizar segun una formula de sindrome adaptativo. En la validacion del autor, la pasada T=2 reduce la NLL de 0,44391 a 0,42755 (ganancia de 0,01636) y la politica adaptativa promedia 2,033 pasadas con una ganancia de 0,01653 frente a T=1.

Es relevante ahora porque representa un patron de publicacion poco habitual: en lugar de redistribuir un modelo grande con un cambio arquitectonico, el autor separa el componente recurrente en un fichero pequeno de ~0,1 GB que puede acoplarse al modelo base o ignorarse sin romper la carga. Esto facilita experimentar con profundidad recurrente sin duplicar pesos y permite comparar de forma controlada el coste y la ganancia de pasadas adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sidecar de profundidad recurrente sobre transformer Mistral (protocolo `looped-nemochonk-3stream-v1`, 3 streams, bloques mezcladores en capas 14, 19, 24 y 29) |
| Parametros totales | 13.307.904 parametros en el sidecar (el modelo base se denomina 95B en el nombre, no confirmado en la model card) |
| Parametros activos | No disponible (el nombre del modelo base sugiere A7B, no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | other (hereda la del modelo base) |
| Formato de pesos | safetensors (`loop_sidecar.safetensors`) |

Otros datos de configuracion del sidecar: rango de entrada 128, rango de mezclador 128, rango LoRA 0. Curriculo de entrenamiento escalonado: `L1_loop_awareness` -> `L2_loop_use` -> `L3_optimize`.

## Arquitectura y entrenamiento

El sidecar implementa un mecanismo de profundidad recurrente ("looped transformer" / recurrent-depth) que se inserta en las capas 14 a 30 de un transformer Mistral. En concreto, define bloques mezcladores en las capas 14, 19, 24 y 29 y opera con tres flujos paralelos. Los rangos de las proyecciones de entrada y de los mezcladores son de 128, sin adaptadores LoRA (rango 0). El sidecar se entrena con un curriculo en tres etapas (`L1_loop_awareness`, `L2_loop_use`, `L3_optimize`) que presumiblemente ensena al modelo primero a reconocer la recurrencia, luego a usarla y finalmente a optimizar el numero de pasadas.

La innovacion principal es el sindrome adaptativo: una formula `3 - ||sum_a u_a||^2 / 3` con umbrales `tau_p1` = 1,660388 y `tau_p2` = 1,763348 que decide en tiempo de inferencia si ejecutar una, dos o tres pasadas. La politica automatica esta habilitada (`auto_policy: adaptive`), con una NLL media de 0,42738, una ganancia media de 0,01653 frente a T=1 y un coste por pasada de 0,002 NLL. Si las pasadas extra no superan ese coste, el sistema recurre a T=1. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Ejecucion de inferencia con profundidad recurrente variable (T=1, T=2 y T=3 pasadas) sobre el modelo base.
- Politica adaptativa de seleccion de pasadas basada en un sindrome calculado a partir de los estados internos.
- Basilea de cero deriva en T=1: la pasada unica reproduce exactamente el comportamiento del modelo base.
- Compatibilidad con el modelo base NemoChonk-Nano-95B-A7B-Spellbreak-Soup-v2 y con la variante "baked" Spellbreak-Omni-v5 y el adaptador LoRA Omni-v5-LoRA.
- Capacidades heredadas del modelo base (generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, multilingue) no estan documentadas de forma especifica en la model card del sidecar.
- No se documentan capacidades de vision, audio ni modo de pensamiento ("thinking mode").

## Casos de uso

- Investigacion en profundidad recurrente: el sidecar permite a un equipo evaluar el efecto de pasadas adicionales sobre un modelo Mistral sin reentrenar ni redistribuir los pesos completos, cargando solo los ~13,3 M de parametros del sidecar en un runtime compatible.
- Ajuste fino de coste/latencia en produccion: la politica adaptativa decide entre T=1, T=2 y T=3 segun una formula de sindrome y un coste de 0,002 NLL por pasada, lo que permite configurar el equilibrio entre calidad y latencia por peticion.
- Benchmarks controlados de razonamiento: el autor reporta ARC-Challenge de 93,0% en T=1 frente a 95,0% en T=2/T=3, lo que permite usar el sidecar para comparar ganancias reales de razonamiento en tareas de opcion multiple sin cambiar el modelo base.
- Reproduccion de experimentos academicos: al ser un artefacto pequeno (0,1 GB) y publico en Hugging Face, investigadores pueden replicar la curva NLL frente al numero de pasadas (T=1: 0,44391; T=2: 0,42755; T=3: 0,42998) con el mismo runtime.
- Punto de partida para adaptaciones propias: el curriculo escalonado en tres etapas y los rangos 128 documentados sirven de plantilla para entrenar sidecars similares sobre otros modelos Mistral o sobre versiones distintas del modelo base.
- Despliegue mixto con el modelo "baked": un runtime puede cargar el sidecar de forma opcional y degradar a T=1 si no esta disponible, manteniendo compatibilidad con despliegues ya existentes del modelo base.

## Benchmarks y rendimiento

Datos de validacion publicados en la model card del sidecar:

| Metrica | T=1 | T=2 | T=3 |
|---|---|---|---|
| Validation NLL | 0,44391 | 0,42755 | 0,42998 |
| Gain vs T1 | 0,00000 | 0,01636 | 0,01393 |
| arc_challenge_100 | 93,0% | 95,0% | 95,0% |
| gpqa_diamond_198 | 45,45% | 45,45% | 45,45% |
| mmlu_pro_100 | 61,0% | 61,0% | 61,0% |

Politica automatica: activada, modo `adaptive`, promedio de 2,033 pasadas, ganancia frente a T1 de 0,01653 en NLL, coste por pasada de 0,002 NLL.

No se han publicado resultados de HumanEval ni de GSM8K en la informacion disponible (la seccion "Frontier and open-weight comparison" de la model card aparece sin filas). Los multiplicadores de latencia de T=2 y T=3 se remiten al fichero `LOOP_IMPACT_BENCH.json`, cuyo contenido no esta disponible.

## Requisitos de hardware

- VRAM estimada para el sidecar: el fichero pesa aproximadamente 0,1 GB en el repositorio, por lo que en safetensors se puede cargar en cualquier GPU consumer; el consumo real vendra dominado por el modelo base NemoChonk-Nano-95B-A7B, cuyas especificaciones no se detallan en la informacion disponible.
- GPU recomendadas: no disponibles para el modelo base. El sidecar en si cabe en cualquier GPU con al menos ~1 GB de VRAM libre.
- Cabe en GPU consumer: si, el sidecar cabe en cualquier GPU consumer; no se puede confirmar para el modelo base.
- Opciones de despliegue: requiere un runtime que implemente el protocolo `looped-nemochonk-3stream-v1`. Los runtimes estandar (transformers, vLLM, llama.cpp, Ollama, TGI) que no implementen el protocolo cargan el sidecar como no operativo y el modelo base funciona a T=1.
- Latencia y throughput estimados: no disponibles; los multiplicadores de latencia de T=2 y T=3 se remiten a `LOOP_IMPACT_BENCH.json`, no incluido en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Protocolo / tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Omni-v5-Looped-Sidecar (sidecar) | 13,3 M (sidecar) | `looped-nemochonk-3stream-v1`, 3 streams, capas 14-30 | other | HF, repo de 0,1 GB |
| NemoChonk-Nano-95B-A7B-Spellbreak-Omni-v5 ("baked") | no disponible | modelo completo con sidecar integrado | other | enlazado en la model card |
| NemoChonk-Nano-95B-A7B-Omni-v5-LoRA | no disponible | adaptador LoRA | other | enlazado en la model card |
| mcgonzo/NemoChonk-Nano-95B-A7B-Spellbreak-Soup-v2 (modelo base) | no disponible (nombre sugiere 95B/A7B) | modelo base Mistral | other | HF |

No se han facilitado modelos comparables de otros autores ni filas de la tabla "Frontier and open-weight comparison" de la model card. Por tanto, la comparativa con alternativas externas de profundidad recurrente (p. ej. modelos con recurrent-depth de otros laboratorios) queda como no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El sidecar requiere un runtime que implemente `looped-nemochonk-3stream-v1`. Los runtimes estandar que no cargan el sidecar usan el modelo base a T=1, con lo que se pierde la ganancia de las pasadas adicionales.
- Las metricas de validacion (ARC-Challenge, GPQA-Diamond, MMLU-Pro) proceden de conjuntos pequenos (100, 198 y 100 muestras respectivamente) y el propio autor advierte de que las rebanadas pequenas son ruidosas.
- La ganancia de NLL es modesta (0,01653 en el mejor caso) y el coste por pasada es de 0,002 NLL; en muchos casos la politica adaptativa decide quedarse en T=1.
- La licencia `other` y la nota de que el sidecar "hereda la licencia y el comportamiento del modelo base" hacen que las condiciones de uso comercial dependan de la licencia del modelo base, no especificada en la informacion disponible.
- No hay informacion sobre sesgos conocidos, idiomas soportados ni longitud de contexto, por lo que no se pueden evaluar riesgos en esos ejes.
- Riesgo de alucinacion: no documentado de forma especifica; debe asumirse el riesgo del modelo base, tambien no documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 1 de enero de 2027, con actualizacion el mismo dia; se trata de un artefacto muy reciente y sin validacion comunitaria.
- No se incluyen `LOOP_IMPACT_BENCH.json`, los graficos SVG de Pareto ni la tabla comparativa completa en la informacion proporcionada, lo que limita la verificacion independiente de las cifras.
- La ventana de contexto, los tipos de cuantizacion y los idiomas soportados no estan disponibles, lo que impide planificar despliegues productivos solo con esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/mcgonzo/NemoChonk-Nano-95B-A7B-Omni-v5-Looped-Sidecar
- Modelo base (Spellbreak-Soup-v2): https://huggingface.co/mcgonzo/NemoChonk-Nano-95B-A7B-Spellbreak-Soup-v2
- Modelo "baked" (Spellbreak-Omni-v5): https://huggingface.co/mcgonzo/NemoChonk-Nano-95B-A7B-Spellbreak-Omni-v5
- Adaptador LoRA (Omni-v5-LoRA): https://huggingface.co/mcgonzo/NemoChonk-Nano-95B-A7B-Omni-v5-LoRA
- Fichero de pesos del sidecar: `loop_sidecar.safetensors` (en el repositorio anterior)
- Benchmark de impacto de bucles: `LOOP_IMPACT_BENCH.json` (en el repositorio anterior)
- Graficos de Pareto: `./assets/pareto_frontier.svg` y `./assets/frontier_agentic_pareto.svg` (en el repositorio anterior)
