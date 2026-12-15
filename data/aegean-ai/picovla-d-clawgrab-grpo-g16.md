# aegean-ai/picovla-d-clawgrab-grpo-g16

## Resumen

PicoVLA-D-clawgrab-grpo-g16 es un checkpoint de un modelo de vision-lenguaje-accion (VLA) de tamano muy reducido, publicado por el usuario aegean-ai en Hugging Face bajo licencia Apache 2.0. Segun la model card, se trata de un ajuste fino mediante GRPO (Group Relative Policy Optimization) con un grupo de G = 16 sobre una recompensa dispersa de tipo "delivery", entrenado durante 400.000 pasos de entorno y partiendo de una politica previa obtenida por clonacion de comportamiento (behavioral cloning). El identificador del repositorio sugiere una tarea de agarre o manipulacion ("clawgrab"), aunque la model card no detalla el entorno ni el simulador empleados.

El modelo tiene 915.853 parametros de pesos completos segun los metadatos del Hub, lo que lo situa en la categoria de modelos ultraligeros, aptos para inferencia en CPU o en GPUs de gama baja. La informacion publicada es muy escasa: no se documentan arquitectura, longitud de contexto, idiomas, formato de cuantizacion ni resultados de benchmarks, y el tamano del repositorio figura como 0.0 GB. Por tanto, esta ficha recoge los datos disponibles y marca explicitamente como "no disponible" todo aquello que la model card no especifica.

Su relevancia actual es limitada pero ilustrativa: muestra un caso de aplicacion de GRPO a politicas VLA pequenas con recompensas dispersas, una tecnica cada vez mas habitual para entrenar agentes roboticos sin necesidad de recompensas densas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo VLA; arquitectura concreta no documentada) |
| Parametros totales | 915.853 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Por el nombre del repositorio y por la naturaleza del entrenamiento, se trata de una politica de vision-lenguaje-accion (VLA), es decir, un modelo que recibe observaciones visuales y posiblemente instrucciones en lenguaje y produce acciones. No se especifica si el backbone es un transformer, un modelo hibrido o una red convolucional, ni el numero de capas, dimensiones ocultas o cabezas de atencion.

El entrenamiento consta de dos fases segun la model card: primero una politica de clonacion de comportamiento (behavioral cloning) y despues un ajuste fino con GRPO con G = 16 durante 400.000 pasos de entorno, optimizando una recompensa dispersa de "delivery". El unico dato adicional es una metrica llamada "history" con una lista de 9 valores, cuyos valores concretos no se publican. No se indica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas adicionales como DPO, RLHF clasico o decodificacion especulativa.

## Capacidades

- Generacion de acciones para tareas de manipulacion o agarre, segun se deduce del identificador "clawgrab" y del entrenamiento con recompensa de "delivery".
- Procesamiento de observaciones visuales y posiblemente instrucciones en lenguaje, propia de un modelo VLA.
- Aprendizaje por refuerzo con recompensas dispersas mediante GRPO (G = 16).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes multi-paso fuera del bucle de entorno de entrenamiento.
- Capacidades multilingues: no disponibles.
- No se documentan capacidades especiales como modo de razonamiento, vision general, audio o generacion de codigo.

## Casos de uso

- Investigacion en aprendizaje por refuerzo para robotica: el checkpoint sirve como punto de partida o referencia para reproducir experimentos de GRPO con recompensas dispersas en entornos de manipulacion, gracias a sus menos de un millon de parametros y a su licencia Apache 2.0.
- Prototipado de politicas VLA en simulacion: al ser un modelo ultraligero, puede cargarse en un portatil o en una CPU para validar rapidamente pipelines de observacion-accion antes de escalar a modelos mayores.
- Evaluacion de tecnicas de clonacion de comportamiento seguidas de RL: permite comparar el efecto de 400.000 pasos de GRPO frente a la politica inicial de behavioral cloning en la misma tarea.
- Educacion y docencia: un modelo de 915.853 parametros es adecuado para explicar en clase el ciclo completo de un agente VLA, desde la recogida de datos hasta el ajuste con refuerzo.
- Base para ajuste fino en tareas de agarre especificas: con licencia Apache 2.0 y pesos en safetensors, se puede reentrenar sobre un entorno propio de "clawgrab" sin restricciones comerciales.
- Integracion en entornos de investigacion con recursos limitados: su tamano permite ejecutar barridos de hiperparametros o multiples semillas en una sola GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una metrica denominada "history" con una lista de 9 valores, sin nombres de metricas, sin unidades y sin comparacion con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 para los 915.853 parametros, mas el coste de las activaciones y del codificador visual si lo hubiera (no documentado).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien es viable en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y probablemente en CPU.
- Opciones de despliegue: al estar en safetensors, puede cargarse con la libreria transformers o con PyTorch directamente; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos VLA comparables (por ejemplo, OpenVLA, RT-2 o Octo), ya que la model card no publica arquitectura, contexto, benchmarks ni detalles del entorno de evaluacion. La unica comparacion posible es por tamano: con 915.853 parametros, este checkpoint es varios ordenes de magnitud menor que los VLA publicados habituales, que suelen estar en el rango de miles de millones de parametros.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PicoVLA-D-clawgrab-grpo-g16 | 915.853 | no disponible | Apache 2.0 | Hugging Face |
| OpenVLA | no disponible en esta ficha | no disponible | no disponible | no disponible |
| RT-2 | no disponible en esta ficha | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Informacion muy escasa: no se documentan arquitectura, contexto, idiomas ni entorno de entrenamiento, lo que dificulta evaluar su idoneidad en produccion.
- Sesgos conocidos: no disponibles; al ser un modelo entrenado con una recompensa concreta de "delivery", es probable que este sobreajustado a esa tarea y no generalice a otras.
- Riesgo de alucinacion: no aplica en el sentido habitual de generacion de texto, pero si existe riesgo de acciones erroneas fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: el modelo tiene 35 descargas y 0 likes, sin pipeline declarado, lo que sugiere que es un experimento de investigacion y no un artefacto listo para produccion. La metrica "history" no se acompana de valores, por lo que no hay evidencia publicada de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aegean-ai/picovla-d-clawgrab-grpo-g16
- No se encontraron otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
