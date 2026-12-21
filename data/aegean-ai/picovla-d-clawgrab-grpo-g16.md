# aegean-ai/picovla-d-clawgrab-grpo-g16

## Resumen

PicoVLA-D fine-tuned by GRPO against the sparse delivery reward es un modelo de vision-lenguaje-accion (VLA) desarrollado por aegean-ai, entrenado mediante aprendizaje por refuerzo con Group Relative Policy Optimization (GRPO) sobre una politica base de clonacion de comportamiento (behavioral cloning) denominada `aegean-ai/picovla-d-clawgrab-bc@v3`. El objetivo es resolver una tarea de manipulacion robotica concreta ("clawgrab") con recompensa dispersa de entrega, entrenando al agente para maximizar la tasa de exito en la tarea a partir de interacciones con el entorno.

El modelo parte de la familia PicoVLA-D, una arquitectura VLA de muy pequeno tamano (los metadatos del Hub indican 915.853 parametros en los pesos, aunque el repo ocupa 0,0 GB, lo que sugiere pesos muy ligeros o no convencionales). El entrenamiento se realizo durante 400.000 pasos de entorno con 128 entornos paralelos, un tamano de grupo G = 16, minibatch de 1024 y una tasa de aprendizaje de 1e-5, con recorte de politica (clip) de 0,2 y una restriccion de divergencia KL maxima de 0,01.

Es relevante ahora porque demuestra la aplicacion de GRPO, una tecnica originalmente popularizada en el entrenamiento de modelos de razonamiento, a un dominio de control robotico con recompensas dispersas, mostrando como el ajuste fino por RL puede mejorar una politica de BC sin necesidad de recompensas densas y con un presupuesto de computo modesto (540 segundos de entrenamiento registrados en el historial).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion); detalles internos no disponibles |
| Parametros totales | 915.853 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a la familia PicoVLA-D, una arquitectura de vision-lenguaje-accion disenada para tareas de manipulacion robotica. No se dispone de informacion detallada sobre el backbone (posiblemente un transformer ligero con encoder visual y cabeza de accion), el numero de capas, la dimension de las representaciones ni el mecanismo de fusion multimodal. Los metadatos indican 915.853 parametros en los pesos, lo que situa al modelo en la categoria de VLA extremadamente compacto, apto para inferencia en hardware de borde.

El entrenamiento se realizo con GRPO (Group Relative Policy Optimization) sobre la politica `aegean-ai/picovla-d-clawgrab-bc@v3`, partiendo de una politica de clonacion de comportamiento. La configuracion registrada incluye: algoritmo GRPO, clip 0,2, 4 epoch por actualizacion, evaluacion cada 8 pasos, grupo G = 16, minibatch 1024, 128 entornos paralelos, semilla 7, temperatura 0,5, tasa de aprendizaje 1e-5 y restriccion de KL maxima de 0,01. El entrenamiento duro 400.000 pasos de entorno (404.951 pasos registrados en el historial, 540 segundos). La recompensa es dispersa y se define por la entrega exitosa en la tarea "clawgrab".

El historial de metricas muestra una mejora de la tasa de entrega greedy desde 0,692 en el paso 0 hasta valores en torno a 0,70-0,75 durante la mayor parte del entrenamiento, con un pico de 0,752 en el paso 163.607, y un descenso posterior hasta 0,576 en el paso 404.951. La tasa de entrega en rollout oscila entre 0,50 y 0,867. La proporcion de episodios con todos los objetos entregados (`all_delivered_share`) se mantiene entre 0,03 y 0,19, y la de episodios totalmente fallidos (`all_failed_share`) entre 0,03 y 0,22, con un repunte de fallos al final del entrenamiento (0,219 en el paso 404.951).

## Capacidades

- Control robotico de manipulacion: el modelo genera acciones para una tarea especifica de agarre y entrega ("clawgrab") a partir de observaciones visuales y, presumiblemente, instrucciones en lenguaje natural.
- Aprendizaje por refuerzo con recompensa dispersa: entrenado con GRPO, lo que le permite optimizar directamente la metrica de exito sin recompensas densas.
- Politica estocastica y greedy: el historial reporta tanto `rollout_delivery` (con temperatura 0,5) como `greedy_delivery` (decodificacion determinista), lo que indica que el modelo puede operar en ambos modos.
- Evaluacion multi-entorno: entrenado con 128 entornos paralelos, lo que sugiere robustez ante variaciones del entorno.
- No se dispone de informacion sobre soporte de tool calling, agentes multi-paso, capacidades multilingues, vision general, audio ni modos de razonamiento explicito. Al ser un VLA, la entrada visual es parte esencial del modelo, pero no se documenta su alcance fuera de la tarea de manipulacion.

## Casos de uso

- Manipulacion robotica en brazos de bajo coste: el modelo, con menos de un millon de parametros, puede desplegarse en controladores embebidos o GPUs de borde para ejecutar la tarea de agarre y entrega en tiempo real, reduciendo la dependencia de servidores externos.
- Investigacion en RL para robotica: sirve como referencia reproducible de aplicacion de GRPO a tareas de manipulacion con recompensa dispersa, util para comparar hiperparametros (clip, KL, tamano de grupo) en entornos simulados.
- Politica base para ajuste fino: al partir de una politica de BC y estar bajo licencia Apache 2.0, puede usarse como inicializacion para nuevas tareas de manipulacion en el mismo entorno o en entornos similares.
- Evaluacion de tecnicas de RL: el historial de metricas permite analizar la estabilidad del entrenamiento y el efecto de la recompensa dispersa en la tasa de exito, util como caso de estudio en cursos o articulos tecnicos.
- Simulacion y gemelo digital: el modelo puede integrarse en pipelines de simulacion para validar politicas antes de transferirlas a hardware real, aprovechando su bajo coste computacional.
- Benchmark de VLA compactos: al ser un modelo de menos de 1M de parametros, es adecuado como linea base para comparar eficiencia y rendimiento frente a VLA mas grandes en tareas de manipulacion.
- Educacion y divulgacion: el modelo y su historial de entrenamiento documentado (con enlace a una pagina de libro/curso) sirven como ejemplo practico de GRPO aplicado a robotica.

## Benchmarks y rendimiento

Los unicos datos de rendimiento disponibles son las metricas de entrenamiento de la tarea "clawgrab" (tasa de entrega en rollout y greedy, y proporciones de episodios completamente entregados o fallidos). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Paso 0 | Mejor valor registrado | Valor final (paso 404.951) |
|---|---|---|---|
| `greedy_delivery` | 0,692 | 0,752 (paso 163.607) | 0,576 |
| `rollout_delivery` | n/a | 0,867 (paso 54.878) | 0,500 |
| `all_delivered_share` | n/a | 0,188 (paso 270.306) | 0,0312 |
| `all_failed_share` | n/a | 0,0312 (pasos 217.434 y 270.306) | 0,219 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 915.853 parametros, el modelo en precision completa (fp32) ocuparia aproximadamente 3,7 MB, y en fp16 unos 1,8 MB, por lo que cabe en cualquier GPU consumer y en hardware de borde.
- GPU recomendadas: cualquier GPU con al menos unos pocos MB de VRAM libre; no se especifican modelos concretos. Para entrenamiento con 128 entornos paralelos se requiere un entorno de simulacion y computo adicional no documentado.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer (incluso integradas) y en placas embebidas tipo Jetson o Raspberry Pi con acelerador.
- Opciones de despliegue: no se documentan opciones especificas (vLLM, llama.cpp, Ollama, TGI). Al ser un VLA con pesos safetensors, el despliegue dependeria del codigo de inferencia de la familia PicoVLA-D, no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles. El historial registra 540 segundos para 404.951 pasos de entorno con 128 entornos paralelos, lo que da una referencia de velocidad de entrenamiento, pero no de inferencia.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La familia PicoVLA-D y el modelo base `aegean-ai/picovla-d-clawgrab-bc@v3` son los unicos relacionados mencionados. No se han identificado alternativas de la misma categoria (VLA compactos para manipulacion con RL) con datos verificables en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aegean-ai/picovla-d-clawgrab-grpo-g16 | 915.853 | no disponible | greedy_delivery max 0,752 | Apache 2.0 | Hugging Face |
| aegean-ai/picovla-d-clawgrab-bc@v3 | no disponible | no disponible | no disponible | no disponible | referenciado como punto de partida |
| Alternativas VLA compactas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tarea muy especifica: el modelo esta entrenado exclusivamente para la tarea "clawgrab" con recompensa de entrega; no se documenta su generalizacion a otras tareas de manipulacion.
- Degradacion al final del entrenamiento: la tasa de entrega greedy cae de 0,752 (paso 163.607) a 0,576 (paso 404.951), y la proporcion de episodios totalmente fallidos sube a 0,219, lo que sugiere inestabilidad o sobreajuste en las ultimas fases; conviene evaluar checkpoints intermedios.
- Recompensa dispersa: al depender de una senal de exito binaria, el modelo puede presentar alta varianza entre rollouts (rollout_delivery oscila entre 0,50 y 0,867).
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica de forma directa al ser un modelo de accion, pero no se documenta el comportamiento ante observaciones fuera de distribucion.
- Limitaciones de contexto o idioma: no disponibles; no se especifican idiomas ni longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales.
- Caveats para produccion: el repo ocupa 0,0 GB y no se incluye codigo de inferencia ni pipeline en el Hub; es necesario disponer del entorno de simulacion y del codigo de la familia PicoVLA-D para ejecutarlo. No se documenta el formato de observaciones ni de acciones.
- Documentacion escasa: la model card no describe la arquitectura interna, los datos de entrenamiento (composicion, numero de tokens o episodios) ni el entorno de simulacion utilizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aegean-ai/picovla-d-clawgrab-grpo-g16
- Pagina del libro/curso sobre GRPO para VLA: https://aegean.ai/aiml-common/lectures/vla/grpo-vla
- Politica base de clonacion de comportamiento: https://huggingface.co/aegean-ai/picovla-d-clawgrab-bc (referenciada como `aegean-ai/picovla-d-clawgrab-bc@v3`; URL inferida del identificador, no confirmada en la informacion proporcionada)
