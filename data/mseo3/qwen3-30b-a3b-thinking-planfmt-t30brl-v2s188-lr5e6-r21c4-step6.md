# mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step6

## Resumen

`mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step6` es un checkpoint experimental del modelo Qwen3-30B-A3B en su variante con modo de razonamiento (thinking), publicado por el usuario `mseo3` el 24 de diciembre de 2026. Se trata de la copia en bf16 (cast exacto `.to(bf16)`) de un guardado en fp32 generado con el framework verl, correspondiente al paso global 6 de un entrenamiento de refuerzo con metodologia "teacher plan-swap" sobre el dominio de DAPO-Math.

El modelo parte de un save de DPO ("DPO save v2 s188") que actua como referencia de KL y ancla de proximidad, y continua un run previo de lr 5e-6 iniciado en el step 21 (repositorio `qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21`). El objetivo del entrenamiento es mejorar la generacion de planes estructurados (formato "planfmt": METHOD / GOAL / NARROWER / WIDER) y el cumplimiento de los pasos planificados en problemas matematicos, forzando planes propios, SKIP o alternativos y puntuando seguimiento del plan, etiquetas de fin de paso y exactitud de la respuesta final.

Es relevante ahora porque documenta una receta concreta y reproducible de RL con ancla KL (0,001), recompensas compuestas por paso y penalizacion por repeticion sobre un MoE de 30B con 3B activos, de interes para investigadores que trabajan en razonamiento planificado y en la evaluacion de adherencia a planes en modelos de matematicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen3_moe`), derivada de Qwen3-30B-A3B |
| Parametros totales | 30.532.122.624 (30,53 B) |
| Parametros activos | 3 B (A3B en el nombre del modelo; valor no desglosado en la informacion) |
| Longitud de contexto | no disponible (presupuesto de respuesta usado en el entrenamiento: 30.463 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors; repo de 61,1 GB con manifiesto `MANIFEST.md5` |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3-30B-A3B, un transformer de mezcla de expertos con 30,53 B de parametros totales y 3 B activos por token (el tag `qwen3_moe` y el sufijo `a3b` lo confirman). Los pesos publicados son un cast a bf16 de un save fp32 de verl. No hay informacion sobre el numero de capas, dimension de expertos, vocabulario ni datos de preentrenamiento en el material proporcionado.

El entrenamiento expuesto en la model card combina DPO previo y RL por pasos. Punto de partida: un save de DPO ("DPO save v2 s188"), que actua como referencia de KL y ancla, y el step 21 del run de lr 5e-6 derivado de el; este repositorio corresponde al step global 6 de esa continuacion, con 4 de 8 muestras continuadas en lugar de 2 y un optimizador nuevo. Las filas de datos son rollouts del conjunto de entrenamiento de DAPO-Math generados por el propio teacher, con planes forzados: propio, SKIP o ALT (otro plan valido del mismo problema: METHOD / GOAL / NARROWER / WIDER). No se usan filas FOREIGN. Cada punto utiliza 8 muestras, con 4/8 continuadas hasta el final dentro de un presupuesto de respuesta de 30.463 tokens. La recompensa de cada paso combina el seguimiento del plan por la etiqueta de fin de paso del cuerpo forzado (juez G1 con la enmienda OVER-line de la v12: DONE 1, UNDER 0,5, OVER 0,5 y OFF 0, en la notacion de la card) y el resultado en los tokens de continuacion (terminar con respuesta en caja de DAPO comprobada), mas penalizacion por repeticion. Hiperparametros: KL 0,001 frente al save inicial, lr 5e-6 y 32 puntos por paso.

## Capacidades

- Generacion de texto con modo de razonamiento (etiquetas think), heredado de la variante thinking de Qwen3-30B-A3B.
- Razonamiento matematico y resolucion de problemas a nivel de competicion (entrenamiento en DAPO-Math).
- Planificacion explicita en formato `planfmt`: pasos etiquetados como METHOD, GOAL, NARROWER o WIDER y etiquetas de cierre de paso.
- Adherencia a instrucciones de plan forzado (ejecutar el plan dado, omitirlo o sustituirlo por uno alternativo) con evaluacion paso a paso.
- Generacion de respuestas largas: el pipeline de entrenamiento soporta continuaciones de hasta 30.463 tokens por respuesta.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, uso como agente y capacidades multimodales: no disponibles en la informacion proporcionada (no hay evidencia de que se hayan entrenado ni evaluado en este checkpoint).

## Casos de uso

- Investigacion en RL para razonamiento planificado: el checkpoint sirve como punto intermedio de una receta ya documentada (lr 5e-6, KL 0,001, 32 puntos por paso) para reproducir o comparar curvas de adherencia al plan en matemáticas.
- Evaluacion de adherencia a planes estructurados: permite medir con el juez G1 descrito en la card cuantos pasos del plan se cierran como DONE, UNDER, OVER u OFF frente al ancla DPO.
- Ablaciones sobre plan-swap: al incluir filas propias, SKIP y ALT sin FOREIGN, el checkpoint facilita estudiar el efecto de forzar planes alternativos (METHOD / GOAL / NARROWER / WIDER) en la exactitud final de la respuesta.
- Generacion de soluciones matematicas con traza de plan: util en pipelines de datos sinteticos donde se quiere que cada respuesta incluya un plan etiquetado y una respuesta en caja comprobable con DAPO.
- Baseline para tecnicas de control de repeticion: la penalizacion por repeticion forma parte de la recompensa, por lo que el modelo es un candidato natural para medir tasas de bucles en continuaciones largas.
- Estudio de estabilidad con ancla KL: al mantener la referencia KL en el save v2 s188 en lugar del step 21, es adecuado para analizar cuanto diverge el modelo respecto al ancla DPO a lo largo de los pasos.
- Analisis de coste de continuacion: con 4/8 muestras continuadas y un presupuesto de 30.463 tokens, se puede usar para estudiar la relacion entre longitud de la continuacion y precision final en un MoE de 3 B activos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica senal de rendimiento documentada es la recompensa interna del propio entrenamiento: por paso, DONE 1, UNDER 0,5, OVER 0,5 y OFF 0, multiplicada por la etiqueta de fin de paso del cuerpo forzado, y comprobacion de resultado con respuesta en caja de DAPO sobre los tokens de continuacion. No se ofrecen valores numericos agregados de esa recompensa.

## Requisitos de hardware

- VRAM para inferencia en bf16: el repo sumasy 61,1 GB (pesos en bf16 mas ficheros auxiliares), lo que implica del orden de 61 GB solo para pesos, mas cache KV y activaciones; no disponible el desglose exacto de tamaño por fichero.
- GPU recomendadas: para pesos en bf16 sin cuantizar, configuraciones multi-GPU de clase H100 o A100 (agrupaciones de 80 GB). No es viable en una GPU consumer en bf16.
- Cabe en consumer GPU: no en bf16 con los datos disponibles; con cuantizacion GGUF de 4 bits seria necesario confirmar la implementacion (los tags no indican conversion), y no hay ficheros GGUF en el repo.
- Opciones de despliegue: arquitectura `qwen3_moe`, compatible en principio con vLLM u otros motores que soporten Qwen3-MoE; llama.cpp u Ollama requeririan cuantizacion previa no incluida. No hay informacion de configuracion de despliegue en el repo.
- Latencia y throughput: no disponibles. Como referencia estructural, solo 3 B de 30,53 B parametros estan activos por token, lo que favorece el throughput frente a un denso de 30 B, pero no se han publicado mediciones.
- El repo incluye `MANIFEST.md5` con la lista de los demas ficheros, util para verificar la descarga de 61,1 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step6 | 30,53 B totales, 3 B activos | no disponible | sin benchmarks publicados | no disponible | Hugging Face (0 descargas, 0 likes) |
| mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21 (run previo) | 30,53 B totales, 3 B activos | no disponible | sin benchmarks en la informacion | no disponible | Hugging Face |
| DPO save v2 s188 (ancla KL citada) | 30,53 B totales, 3 B activos | no disponible | sin benchmarks en la informacion | no disponible | Hugging Face |
| Qwen3-30B-A3B (base de la familia) | 30,53 B totales, 3 B activos | no disponible | sin datos en la informacion | no disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento ni de licencias de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Repo recien creado (24 de diciembre de 2026, 0 descargas y 0 likes): es un checkpoint intermedio de investigacion, sin validacion externa.
- Licencia no declarada en los metadatos: antes de cualquier uso comercial es necesario confirmar la licencia del autor y la heredada de Qwen3-30B-A3B.
- Riesgo de alucinacion presente como en cualquier modelo de lenguaje; en matematicas se mitiga parcialmente con la comprobacion de la respuesta en caja, pero no hay evaluacion publicada de tasa de error.
- El entrenamiento esta restringido al dominio de DAPO-Math: el comportamiento fuera de matematicas y en idiomas distintos no esta documentado (idiomas: no disponibles).
- El checkpoint corresponde al step global 6 de una continuacion: no es un modelo final y su rendimiento puede ser inferior al del step 21 del run anterior o al del ancla DPO.
- Requiere del orden de 61 GB de disco por los pesos bf16 y configuraciones multi-GPU para inferencia sin cuantizar.
- El repositorio usa fp32 en el guardado original (verl) casteado a bf16: pequeñas diferencias numericas respecto al entrenamiento son esperables.
- Depende de convenciones del autor (formato `planfmt`, juez G1 con enmienda OVER-line, etiqueta de fin de paso, penalizacion por repeticion) cuyas definiciones solo aparecen resumidas en la model card.
- No hay informacion sobre tool calling, vision, audio ni capacidades de agente; no deben asumirse.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-r21c4-step6
- Repositorio previo del run: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step21
- Manifiesto de ficheros: `MANIFEST.md5` dentro del repositorio
- Otros enlaces (paper, blog, demo, dataset DAPO-Math): no disponibles en la informacion proporcionada
