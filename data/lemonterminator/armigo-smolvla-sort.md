# LemonTerminator/armigo-smolvla-sort

## Resumen

Armigo SmolVLA sort es una política de visión-lenguaje-acción (VLA) para robótica, desarrollada por LemonTerminator, que parte de `lerobot/smolvla_base` y se afina para una tarea concreta de manipulación: transportar un ladrillo ya sujeto en la pinza hasta el cuenco indicado por una instrucción en lenguaje natural, sobre un brazo SO-101 simulado. El modelo combina una política SmolVLA afinada (P1) con una pequeña red de selección de ruido entrenada mediante DSRL (reinforcement learning en el espacio de acciones), que elige el ruido inicial de la generación de acciones.

El checkpoint tiene 450.557.216 parámetros y un tamaño de repositorio de 0,9 GB, con pesos en `safetensors` y configuración compatible con la librería LeRobot. La relevancia actual reside en que demuestra un flujo completo de ajuste fino más RL sobre un modelo base abierto de robótica, con métricas de éxito publicadas en simulación MuJoCo y una mejora medible de +10,6 puntos porcentuales al añadir la capa DSRL. No obstante, es un modelo de nicho, orientado exclusivamente a simulación y a una tarea muy acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-acción (VLA) basada en SmolVLA, con experto de acción y flujo de generación de acciones (10 pasos de flow matching); parte visión-lenguaje congelada durante el ajuste fino |
| Parametros totales | 450.557.216 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (instrucciones en inglés en los ejemplos de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `normalizer.safetensors`) y NPZ para la red DSRL (`dsrl/actor_run2_final.npz`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA de LeRobot: un componente de visión-lenguaje que procesa las observaciones (RGB superior, profundidad superior codificada, RGB de muñeca y un vector de estado de 38 valores) junto con la instrucción textual, y un experto de acción que genera las acciones mediante un flujo de 10 pasos. En el ajuste fino P1 se actualizaron el experto de acción, las capas de estado y acción y la cabeza final, mientras que la parte de visión-lenguaje permaneció congelada. Los datos de entrenamiento son demostraciones simuladas, sin que la model card especifique el número de episodios ni de tokens.

Sobre esa política P1 se entrena una pequeña red con DSRL que selecciona el ruido inicial de la generación de acciones, usada en modo determinista durante la inferencia. El paquete incluye además archivos de normalización de estado y acción, una configuración de inferencia con reglas de replanificación, suavizado y parada, y un protocolo de pruebas (`protocol_v3.json`) con la regla de entrega y liberación. La evaluación se realizó en MuJoCo con 400 layouts retenidos y 3 semillas de ruido por layout (1.200 pruebas).

## Capacidades

- Generación de acciones robóticas de manipulación a partir de observaciones visuales, profundidad y estado proprioceptivo.
- Seguimiento de instrucciones en lenguaje natural para seleccionar el objetivo (cuenco verde o rosa) y ejecutar la colocación.
- Política de colocación con replanificación, suavizado y regla de parada configurables mediante `inference_policy.json`.
- Selección determinista del ruido inicial de generación de acciones mediante la red DSRL.
- Integración con el ecosistema LeRobot y con el wrapper Armigo (`digital_twin_armigo.vla.models.load_vla_checkpoint`).
- No dispone de capacidades de generación de texto general, código, matemáticas, tool calling ni agentes multi-paso: es exclusivamente una política de control robótico.

## Casos de uso

- Clasificación de piezas en célula simulada: el modelo transporta un objeto ya sujeto hasta el contenedor indicado por instrucción, lo que permite validar políticas de colocación antes de trasladarlas a hardware real.
- Evaluación de estrategias de ajuste fino y RL en robótica: sirve como referencia reproducible para comparar una política SmolVLA base (P1) frente a la misma con selección de ruido DSRL, con métricas publicadas en 1.200 pruebas.
- Bucle completo de sorting con respaldo scriptado: combinado con una rutina de agarre scriptada y un script de respaldo, alcanzó 784 de 800 episodios con éxito estricto (98,0 %), útil como componente de colocación dentro de un pipeline mayor.
- Investigación en simulación a realidad: al estar entrenado solo con datos renderizados, es adecuado como punto de partida para estudios de transferencia sim-to-real sobre el brazo SO-101.
- Generación de datos sintéticos de manipulación: las trayectorias producidas por la política pueden usarse para aumentar datasets de demostraciones en entornos simulados.
- Benchmarking de inferencia robótica: el checkpoint y sus archivos de normalización e inferencia permiten medir latencia y tasa de éxito de políticas VLA de ~450 M de parámetros en MuJoCo.

## Benchmarks y rendimiento

| Modelo | Instrucciones correctas (1.200 pruebas) |
|---|---:|
| P1 (SmolVLA afinado) | 82,2 % (986/1.200) |
| P1 + DSRL | 92,75 % (1.113/1.200), +10,6 puntos, IC 95 % 8,25 a 13,1 |

En el bucle completo con agarre scriptado y respaldo scriptado, el éxito estricto fue de 784 de 800 episodios (98,0 %), igual que el script solo; el script tomó el control en 63 de los 791 episodios que llegaron a la fase de colocación. Con colores de cuenco no vistos, el modelo tendió a ir al cuenco izquierdo: 31 de 37 aciertos cuando el objetivo estaba a la izquierda y 1 de 36 cuando estaba a la derecha. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450,6 M de parámetros en safetensors (fp32), el peso ronda 1,8 GB, y en fp16/bf16 unos 0,9 GB, a lo que se suma el coste de los encoders de visión y del bucle de 10 pasos de flow matching.
- GPU recomendadas: no disponibles en la documentación; por tamaño, el modelo es compatible con GPU de consumo modernas (por ejemplo, RTX 3090 o RTX 4090) y con GPU de datacenter (A100, H100) para evaluación por lotes.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM, aunque no hay cifras oficiales publicadas.
- Opciones de despliegue: carga mediante el wrapper Armigo (`digital_twin_armigo.vla.models.load_vla_checkpoint`) o evaluación con `--latent-actor dsrl/actor_run2_final.npz --latent-mode det` desde el repositorio de código; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Armigo SmolVLA sort (P1 + DSRL) | 450,6 M | no disponible | 92,75 % en tarea de colocación simulada (1.200 pruebas) | Apache-2.0 | Hugging Face, requiere wrapper Armigo |
| lerobot/smolvla_base | no disponible en la información | no disponible | no disponible | no disponible en la información | Hugging Face, loader estándar LeRobot |
| Otros modelos VLA de robótica | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa publicada es frente a la propia política P1 sin DSRL (82,2 % frente a 92,75 %). No se dispone de datos de otros modelos VLA comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: todos los datos de entrenamiento y prueba son renderizados y el bucle completo de sorting no se ha ejecutado en un robot real.
- Generalización limitada de colores: sigue la instrucción solo para los colores entrenados (verde y rosa); con colores no vistos tiende al cuenco izquierdo (1 de 36 aciertos con objetivo a la derecha).
- Tarea muy acotada: asume que el ladrillo ya está sujeto en la pinza; no cubre agarre, percepción de objetos nuevos ni otras tareas de manipulación.
- Dependencia de un wrapper no estándar: el checkpoint no carga con el loader estándar de LeRobot, sino con el wrapper Armigo, lo que añade una dependencia de código externo.
- Los registros por episodio de las pruebas en lazo cerrado no están publicados, lo que dificulta la auditoría detallada de fallos.
- Sesgos y riesgo de alucinación en el sentido habitual de modelos de lenguaje no aplican, pero sí existe riesgo de ejecutar acciones incorrectas ante instrucciones fuera de distribución.
- Licencia Apache-2.0: permite uso comercial, pero el código y los datos de entrenamiento asociados deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LemonTerminator/armigo-smolvla-sort
- Demo y artículo: https://lemonterminator.github.io/Armigo/
- Código (Apache-2.0): https://github.com/Lemonterminator/Armigo/tree/0e48e364e836308510df40f7b3a0f412b4d4a0e3
- Modelo base: https://huggingface.co/lerobot/smolvla_base
