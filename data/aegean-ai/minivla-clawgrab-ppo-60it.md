# aegean-ai/minivla-clawgrab-ppo-60it

## Resumen

MiniVLA-clawgrab-ppo-60it es un modelo de vision-lenguaje-accion (VLA) de escala muy reducida desarrollado por aegean-ai, resultado de afinar mediante PPO (Proximal Policy Optimization) una politica previamente entrenada por clonacion de comportamiento (behavioral cloning). El modelo parte del checkpoint `aegean-ai/minivla-clawgrab-bc@v1` y se optimiza contra una recompensa dispersa de entrega ("sparse delivery reward"), lo que lo situa en el ambito de la robotica de manipulacion y el control de agentes embodied.

Con 915.853 parametros totales (menos de un millon), se trata de un modelo pensado para experimentacion docente y prototipado rapido, no para produccion a gran escala. La variante documentada corresponde a la configuracion baseline con factor de descuento gamma 0.99, entrenada durante 60 iteraciones con 128 entornos paralelos y un horizonte de 64 pasos.

Su relevancia actual es metodologica: ilustra el ciclo completo clonacion de comportamiento seguido de refinamiento por RL en el dominio VLA, con historial de metricas publico (rollout_delivery, greedy_delivery, approx_kl) que permite reproducir y auditar el entrenamiento. La licencia Apache 2.0 facilita su reutilizacion y extension.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion); detalles internos no disponibles |
| Parametros totales | 915.853 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una politica VLA afinada con PPO sobre una politica inicial obtenida por clonacion de comportamiento. La configuracion de entrenamiento documentada incluye clip 0.2, epochs 4, learning rate 3e-05, minibatch 1024, 128 entornos paralelos, horizonte 64, lambda GAE 0.95, gamma 0.99, temperatura 0.5, warmup del critico de 5 pasos y critico desacoplado (detach_critic=True). Se impone un limite de KL aproximada de 0.01 (max_kl) para estabilizar la actualizacion de politica, y se ejecutan 60 iteraciones con registro cada 10.

La innovacion principal no reside en la arquitectura, de la que no se publican detalles internos (numero de capas, dimension oculta, tipo de encoder visual), sino en el procedimiento: refinamiento por RL con recompensa dispersa de entrega sobre una politica BC, con seguimiento explicito de la divergencia KL y de la tasa de entrega tanto en rollout como en modo greedy. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Control de un agente embodied orientado a tareas de agarre y entrega ("clawgrab") en un entorno de simulacion.
- Generacion de acciones a partir de observaciones visuales y posible instruccion en lenguaje natural, dado su caracter VLA.
- Politica entrenada con recompensa dispersa: optimiza la consecucion final de la tarea mas que recompensas densas intermedias.
- Evaluacion en dos regimenes: muestreo estocastico (rollout, temperatura 0.5) y seleccion greedy.
- No se documenta soporte de tool calling, function calling, agentes multi-paso genericos ni capacidades multilingues.
- No se documenta modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Docencia e investigacion en RL para robotica: el modelo sirve como ejemplo reproducible del paso de clonacion de comportamiento a PPO con recompensa dispersa, gracias a la configuracion y al historial de metricas publicados.
- Prototipado de politicas de manipulacion: permite validar rapidamente pipelines de entrenamiento y evaluacion en tareas de agarre y entrega antes de escalar a modelos mayores.
- Estudio de estabilidad de PPO: el registro de approx_kl por iteracion facilita analizar el efecto del limite max_kl y del warmup del critico en la convergencia.
- Comparacion de variantes de entrenamiento: al existir variantes con distintos valores de gamma (esta es la baseline con 0.99), sirve para experimentos controlados de ablacion.
- Integracion en simuladores de robotica: al ser un modelo de menos de un millon de parametros, puede ejecutarse en bucles de simulacion con muchos entornos en paralelo sin coste computacional significativo.
- Base para fine-tuning posterior: su licencia Apache 2.0 y su tamano reducido lo hacen adecuado como punto de partida para adaptar la politica a nuevas tareas de entrega.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente proporciona el historial de entrenamiento con la metrica de entrega:

| Iteracion | rollout_delivery | greedy_delivery | approx_kl |
|---|---|---|---|
| 1 | 0.633 | 0.66 | 5.53e-08 |
| 10 | 0.729 | 0.642 | 0.0093 |
| 20 | 0.675 | 0.638 | 0.00947 |
| 30 | 0.654 | 0.604 | 0.00684 |
| 40 | 0.484 | 0.524 | 0.0107 |
| 50 | 0.539 | 0.662 | 0.008 |
| 60 | 0.633 | 0.684 | 0.00569 |

Se observa una tasa de entrega en greedy de 0.684 en la iteracion final, con un maximo de 0.729 en rollout en la iteracion 10 y un minimo de 0.484 en rollout en la iteracion 40, lo que sugiere una curva de aprendizaje no monotona.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 915.853 parametros, los pesos en fp32 ocupan aproximadamente 3,7 MB y en fp16 unos 1,8 MB.
- GPU recomendadas: cualquier GPU consumer moderna es sobradamente suficiente; no se requiere A100 ni H100.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI; al ser un modelo VLA de politica, el despliegue habitual seria mediante el propio codigo de entrenamiento/evaluacion del autor.
- Latencia y throughput: no disponibles; al tratarse de un modelo de menos de un millon de parametros, la latencia vendria dominada por el entorno de simulacion y el preprocesado visual, no por el modelo.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia interna, la unica alternativa conocida es el checkpoint de partida `aegean-ai/minivla-clawgrab-bc@v1` (politica de clonacion de comportamiento), del que este modelo es un refinamiento por PPO. No hay datos publicados de otros modelos VLA de este autor ni de terceros en la informacion disponible para establecer una comparativa con parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Modelo de menos de un millon de parametros: capacidad muy limitada, orientado a una tarea concreta de agarre y entrega, no a proposito general.
- La curva de entrega es no monotona y muestra degradacion en la iteracion 40 (rollout_delivery 0.484), lo que indica inestabilidad del entrenamiento y riesgo de politicas suboptimas.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado en simulacion, probablemente no generaliza a entornos reales sin ajuste adicional.
- Riesgo de alucinacion no aplicable en el sentido de generacion de texto; el riesgo equivalente es la ejecucion de acciones incorrectas en el entorno.
- No se especifican idiomas soportados ni limitaciones de contexto.
- Licencia Apache 2.0: permite uso comercial y modificacion, con las obligaciones habituales de atribucion y aviso de licencia.
- Para produccion, la ausencia de documentacion sobre arquitectura interna, datos de entrenamiento y evaluacion fuera del entorno de entrenamiento supone un caveat importante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-60it
- Checkpoint de partida: https://huggingface.co/aegean-ai/minivla-clawgrab-bc
- Pagina del autor sobre PPO para VLA: https://aegean.ai/aiml-common/lectures/vla/ppo-vla
