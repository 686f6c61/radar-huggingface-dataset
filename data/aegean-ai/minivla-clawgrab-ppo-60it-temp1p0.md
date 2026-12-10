# aegean-ai/minivla-clawgrab-ppo-60it-temp1p0

## Resumen

MiniVLA-clawgrab-ppo-60it-temp1p0 es un checkpoint de un modelo de visión-lenguaje-acción (VLA) de escala muy reducida, publicado por el usuario aegean-ai en Hugging Face bajo licencia Apache 2.0. Se trata de un ajuste fino mediante PPO (Proximal Policy Optimization) sobre una política previamente entrenada por imitación (behavioral cloning) para una tarea concreta de manipulación denominada "clawgrab", con una recompensa de tipo sparse delivery. La variante corresponde a un muestreo con temperatura 1.0 y 60 iteraciones de entrenamiento por refuerzo.

El dato más llamativo es su tamaño: 915.853 parámetros totales según los pesos en safetensors, lo que lo sitúa tres órdenes de magnitud por debajo de los VLM convencionales. No es, por tanto, un modelo de propósito general sino un artefacto de investigación orientado a demostrar que es posible aplicar RL sobre políticas VLA minúsculas en entornos simulados. El repositorio ocupa 0.0 GB y no registra descargas ni interacciones en el momento de redactar esta ficha.

La relevancia de este checkpoint es acotada y experimental: sirve como referencia reproducible de un pipeline BC + PPO para robótica de bajo coste computacional, no como base para aplicaciones en producción. La model card es extremadamente escueta y no documenta arquitectura, datos de entrenamiento ni resultados numéricos más allá de una tabla con una entrada "history" que contiene una lista de 7 valores sin contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente VLA basada en transformer, sin confirmar) |
| Parametros totales | 915.853 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna. Por el nombre ("MiniVLA") y por el tamaño de 915.853 parámetros, se deduce una red neuronal de muy pocos millones de operaciones, probablemente un encoder visual ligero acoplado a una cabeza de política que emite acciones continuas o discretas para un efector tipo pinza ("clawgrab"). No hay confirmación de si emplea un transformer, una CNN o una MLP, ni de la resolución de entrada visual.

El proceso de entrenamiento sí está parcialmente descrito: se parte de una política entrenada por behavioral cloning y se aplica un ajuste fino con PPO contra una recompensa sparse de entrega ("sparse delivery reward"), durante 60 iteraciones y con temperatura de muestreo 1.0. No se especifican el número de pasos de entorno, el simulador utilizado, la composición del dataset de imitación ni si hubo fases adicionales de RLHF o DPO. La model card incluye una tabla con una única fila "history" cuyo valor es una lista de 7 elementos, presumiblemente la curva de recompensa a lo largo del entrenamiento, pero sin ejes ni unidades que permitan interpretarla.

## Capacidades

- Control de política visomotora para una tarea concreta de agarre y entrega ("clawgrab") en un entorno de simulación no especificado.
- Aprendizaje por refuerzo sobre una política de imitación: el checkpoint refleja el resultado de PPO, no un modelo generativo de texto.
- No se documenta soporte de tool calling ni function calling.
- No se documenta capacidad de agentes multi-paso fuera del bucle de control robótico.
- Capacidades multilingües: no disponibles; el modelo no procesa lenguaje natural de forma documentada.
- No se documenta modo de razonamiento extendido, visión general, audio ni otras capacidades especiales.

## Casos de uso

- Reproducción de experimentos de RL sobre políticas VLA minúsculas: el checkpoint permite partir de un estado PPO concreto (temperatura 1.0, 60 iteraciones) para comparar curvas de recompensa frente a otras variantes del mismo autor.
- Docencia en aprendizaje por refuerzo aplicado a robótica: al tener menos de un millón de parámetros, puede ejecutarse en cualquier portátil y sirve para ilustrar el paso de behavioral cloning a PPO sin infraestructura pesada.
- Investigación en recompensas sparse: útil como caso base para estudiar estabilidad y varianza del entrenamiento con señales de recompensa escasas en tareas de manipulación.
- Pruebas de pipelines de evaluación en simulación: integrable en harnesses que midan tasa de éxito de agarre y entrega con políticas de bajo coste.
- Referencia para destilación o inicialización: puede servir como punto de partida para políticas mayores o para comparar contra variantes con temperatura distinta.
- Análisis de sensibilidad a la temperatura de muestreo: al existir una variante etiquetada temp1p0, permite contrastar el efecto de este hiperparámetro en el rendimiento final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una tabla con una fila "history" y una lista de 7 valores sin unidades, ejes ni métricas asociadas, por lo que no es posible presentar cifras verificables de tasa de éxito, recompensa media ni comparaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (915.853 parámetros equivalen a unos 3,7 MB de pesos); en la práctica el cuello de botella será el encoder visual y el simulador, no el modelo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobradamente suficiente; también es viable en CPU para inferencia.
- Cabe en cualquier GPU consumer e incluso en dispositivos embebidos tipo Jetson o Raspberry Pi con acelerador, siempre que el entorno de simulación lo permita.
- Opciones de despliegue: al no publicarse variantes GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI, el despliegue requeriría cargar los safetensors con PyTorch y el código de la política original, que no está incluido en el repositorio.
- Latencia y throughput: no disponibles; dependerán casi por completo del encoder visual y del bucle de simulación.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma familia ni checkpoints alternativos del mismo autor con especificaciones publicadas que permitan una comparación rigurosa de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Model card prácticamente vacía: sin arquitectura, sin datos de entrenamiento, sin métricas y sin instrucciones de uso, lo que impide una evaluación seria.
- Sesgos conocidos: no documentados; al entrenarse en un simulador concreto, la política heredará los sesgos de ese entorno y probablemente no generalizará a robots reales.
- Riesgo de sobreajuste a la tarea "clawgrab": el modelo está especializado en una única habilidad y no se comportará como un VLA de propósito general.
- Sin información sobre el idioma ni sobre procesamiento de lenguaje natural; no debe asumirse ninguna capacidad textual.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de código, configuración y datos de entrenamiento limita la reproducibilidad y traslada al usuario toda la responsabilidad sobre el uso.
- Cero descargas y cero likes en el momento de la ficha: no hay evidencia de validación por parte de la comunidad.
- El campo "pipeline" no está definido, por lo que las herramientas automáticas de Hugging Face no podrán inferir la tarea del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-60it-temp1p0
- Perfil del autor: https://huggingface.co/aegean-ai
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
