# alexhegit/so101-simstudio-lab01-pnp-groot-n17-agent193-abs10k

## Resumen

SO-101 Lab01 Pick-and-Place es un fine-tune del modelo fundacional de robotica NVIDIA GR00T N1.7-3B, publicado por el usuario alexhegit. El modelo esta especializado en una tarea concreta de manipulacion robotica: recoger y colocar un cubo con un brazo SO-101 en un entorno de simulacion. El entrenamiento se ha realizado sobre un dataset de 193 episodios y el checkpoint publicado corresponde al paso 10.000.

La relevancia de esta ficha no reside en el rendimiento del modelo, que es bajo (14 exitos de 60 intentos en la evaluacion principal), sino en su valor como artefacto de investigacion. Documenta un experimento controlado sobre representaciones de acciones absolutas frente a relativas en el fine-tuning de GR00T N1.7, con el backbone de vision y el LLM congelados. Es un ejemplo de resultado negativo parcialmente util que sirve para entender como se comporta el modelo base al adaptarse a un nuevo embodiment.

El modelo se distribuye en formato safetensors con la libreria LeRobot, ocupa 12,6 GB en el repositorio y hereda la NVIDIA Open Model License del modelo base. No esta pensado para uso en produccion ni para tareas generales de robotica: es un checkpoint de laboratorio con un alcance muy acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (GR00T N1.7-3B): vision + LLM + cabeza de acciones |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no de lenguaje conversacional) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T N1.7-3B, un modelo fundacional de robotica que combina un codificador visual, un LLM y una cabeza de prediccion de acciones. En este fine-tune concreto se han congelado tanto el LLM como el modulo de vision, de modo que solo se adaptan las capas relacionadas con la generacion de acciones. Se utiliza la etiqueta de embodiment `new_embodiment` y `use_relative_actions=false`, es decir, las acciones se representan en coordenadas absolutas de las articulaciones.

Los objetivos de entrenamiento son los 6 valores de posicion articular (`.pos`) del dataset, que GR00T rellena hasta su ranura de 132 dimensiones. El dataset de partida es `alexhegit/so101-simstudio-lab01-pnp-agent-yaw-v4-actonly-follow2`, con 193 episodios. El checkpoint publicado corresponde al paso 10.000 y usa fragmentacion (chunk) de 16. La evaluacion se realiza con inferencia sincrona (`inference.type=sync`). No se documenta el numero total de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO, por lo que esos datos no estan disponibles.

## Capacidades

- Prediccion de acciones de manipulacion robotica en coordenadas articulares absolutas para un brazo SO-101.
- Ejecucion de una politica de pick-and-place (recoger y colocar) en el entorno de simulacion Lab01.
- Control de aproximacion, cierre de pinza y elevacion como subhabilidades parciales, con distinto grado de exito.
- Integracion con la libreria LeRobot mediante `GrootPolicy.from_pretrained`.
- No soporta tool calling, function calling ni razonamiento multi-paso de tipo agente.
- No tiene capacidades multilingues ni de generacion de texto general.
- No dispone de modo de razonamiento explicito ni de vision de proposito general fuera del pipeline de politica.

## Casos de uso

- Investigacion sobre representaciones de acciones: el checkpoint sirve para comparar acciones absolutas frente a relativas en el fine-tuning de GR00T N1.7, ya que el autor documenta que las variantes relativas obtuvieron 0/60 y 1/60 en la misma tarea.
- Reproduccion de experimentos de laboratorio: permite replicar el pipeline de entrenamiento con backbone congelado y comprobar la evaluacion 14/60 sobre el conjunto Lab01-PnP-Home20.
- Analisis de fallos en pinza: los cierres fallidos se producen mayoritariamente al lado del cubo con fuerza de mordaza casi nula, lo que lo convierte en un caso de estudio util para depurar control de agarre.
- Punto de partida para fine-tuning posterior: aunque el autor advierte de que no conviene reanudar el coseno (termino con lr 0), las capas de accion pueden servir como inicializacion en nuevos experimentos.
- Docencia en robotica de simulacion: ejemplo realista de como un modelo fundacional grande rinde deficientemente en una tarea estrecha cuando se congela el backbone.
- Evaluacion de infraestructura LeRobot: permite probar la carga de politicas GR00T, la inferencia sincrona y el manejo de checkpoints de 12,6 GB en pipelines de simulacion.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Lab01-PnP-Home20 (exitos por semilla) | 7/20, 2/20, 5/20 = 14/60 |
| Alcanzar (reach) | 60/60 |
| Dentro de 4 cm | 51/60 |
| Cerrar pinza | 45/60 |
| Elevar (lift) | 17/60 |
| Variante con unfreeze completo (no publicada) | 15/60 |
| Variante relativa 10K | 0/60 (checkpoint eliminado) |
| Variante relativa 30K | 1/60 (reach 11/60) |
| Continuacion 5K sobre estos pesos, lr 1e-5, semilla 1000 | 4/20 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3.144 millones de parametros en precision completa se situa en torno a 12-13 GB, y el repositorio ocupa 12,6 GB en safetensors.
- GPU recomendadas: no especificadas por el autor. Por tamano, una GPU con 24 GB o mas (RTX 4090, A100, H100) permite cargar los pesos sin cuantizar.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) y modelos con 24 GB o mas; no confirmado para tarjetas de 16 GB sin cuantizacion.
- Opciones de despliegue: LeRobot con `GrootPolicy.from_pretrained`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Exito en Lab01-PnP-Home20 | Licencia |
|---|---|---|---|---|
| Este modelo (absoluto, 10K, backbone congelado) | 3.144 M | Pick-and-place SO-101 | 14/60 | NVIDIA Open Model License |
| Variante unfreeze completo (no publicada) | 3.144 M | Pick-and-place SO-101 | 15/60 | NVIDIA Open Model License |
| Variante relativa 30K | 3.144 M | Pick-and-place SO-101 | 1/60 | NVIDIA Open Model License |
| alexhegit/so101-simstudio-lab01-pnp-groot-n17 | 3.144 M | Pick-and-place SO-101 (relativo, 50 episodios) | no disponible (resultado negativo) | NVIDIA Open Model License |

No se dispone de comparacion con modelos de robotica de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo: solo 14 exitos de 60 intentos en la evaluacion principal, con elevacion correcta en 17/60.
- La mayoria de los fallos de cierre de pinza ocurren al lado del cubo con fuerza de mordaza casi nula, lo que indica un problema de control de agarre no resuelto.
- El autor advierte explicitamente de que no se debe reanudar el coseno de entrenamiento, porque termino con learning rate 0.
- El backbone de vision y el LLM estan congelados, lo que limita la adaptacion a variaciones de la tarea.
- Alcance muy restringido: una unica tarea de pick-and-place en simulacion con un embodiment SO-101.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes.
- Licencia NVIDIA Open Model License: conviene revisar sus terminos antes de cualquier uso comercial, ya que no es una licencia permisiva estandar.
- Sin datos publicados sobre sesgos, alucinacion o comportamiento fuera de la tarea evaluada.
- El checkpoint corresponde al paso 10.000 y no se ha validado su robustez ante cambios de semilla o de entorno mas alla de las tres semillas reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexhegit/so101-simstudio-lab01-pnp-groot-n17-agent193-abs10k
- Modelo base NVIDIA GR00T N1.7-3B: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/alexhegit/so101-simstudio-lab01-pnp-agent-yaw-v4-actonly-follow2
- Comparativa home20: https://github.com/rocPAI-Forge/so101-simstudio/blob/main/labs/lab01_pnp_agent/home20.md
- Artefacto relacionado (50 episodios, accion relativa): https://huggingface.co/alexhegit/so101-simstudio-lab01-pnp-groot-n17
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
