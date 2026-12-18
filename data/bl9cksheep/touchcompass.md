# bl9cksheep/TouchCompass

## Resumen

TouchCompass es un modelo multimodal orientado a robótica y aprendizaje por refuerzo con señales táctiles, publicado por el usuario bl9cksheep en Hugging Face bajo el pipeline `robotics`. Combina información táctil con otras modalidades (presumiblemente visión y propriocepción, dado el tag `multimodal`) y se presenta como un `world-model` para `robot-learning`, es decir, un modelo del mundo destinado a predecir la evolución del entorno a partir de observaciones y acciones del robot.

El modelo está asociado al preprint arXiv:2612.13532 y su acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. En el momento de redactar esta ficha no consta ninguna descarga ni like, lo que indica que es un lanzamiento muy reciente o de baja difusión. La información pública disponible es escasa: no se especifican arquitectura, tamaño, contexto ni licencia.

Su relevancia radica en la escasez de world-models táctiles de código abierto para manipulación robótica, un área donde la mayoría de los modelos disponibles son puramente visuales. No obstante, la falta de documentación técnica y de pesos abiertos sin condiciones limita seriamente su evaluación práctica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles (modelo no lingüístico; modalidades táctil y robótica) |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo en la información disponible. Los tags `world-model` y `robot-learning` sugieren un modelo predictivo del entorno condicionado por acciones, posiblemente con un codificador táctil dedicado y un módulo de fusión multimodal, pero no se especifica si se trata de un transformer, un modelo híbrido o una arquitectura basada en estado (SSM).

Tampoco hay datos sobre el volumen de entrenamiento, la composición del dataset (¿simulación, teleoperación real, datasets táctiles como GelSight o DIGIT?), ni sobre si se emplearon técnicas de ajuste fino supervisado o aprendizaje por refuerzo. El único dato técnico explícito es la referencia al preprint arXiv:2612.13532, que presumiblemente contiene los detalles metodológicos, pero cuyo contenido no está incluido en la información proporcionada.

## Capacidades

- Modelado del mundo para robótica: predicción de la evolución del entorno a partir de observaciones y acciones.
- Modalidad táctil: procesamiento de señales de sensores táctiles (el tag `tactile` es explícito).
- Multimodalidad: fusión de información táctil con otras modalidades (tags `multimodal`), aunque no se detalla cuáles.
- Aprendizaje de políticas robóticas: orientado a `robot-learning`, presumiblemente como componente de planificación o entrenamiento de políticas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplicable / no disponible.

## Casos de uso

- Manipulación robótica con retroalimentación táctil: el modelo puede usarse como world-model para predecir el resultado de una acción de agarre a partir de la lectura táctil, permitiendo planificar agarres más estables en objetos deformables o frágiles.
- Simulación y entrenamiento de políticas en simulación: al actuar como modelo del mundo, puede generar rollouts sintéticos para entrenar políticas de manipulación sin necesidad de hardware real, reduciendo costes de recolección de datos.
- Control de robots en entornos de contacto: en tareas como inserción de piezas o ensamblaje, donde la señal visual es insuficiente y la información táctil es crítica.
- Investigación en world-models multimodales: como línea base para comparar arquitecturas de fusión táctil-visual en tareas de predicción de dinámicas.
- Detección de fallos de agarre: prediciendo la probabilidad de deslizamiento a partir de la secuencia táctil y la acción planificada.
- Benchmarking de datasets táctiles: evaluando la capacidad de generalización del modelo a distintos sensores y superficies.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (se desconoce el tamaño del modelo).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; al tratarse de un modelo de robótica con pipeline `robotics`, es probable que requiera integración con frameworks de robótica (ROS, MuJoCo, Isaac Sim) en lugar de servidores de inferencia de texto como vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa fiable. Existen world-models robóticos abiertos como UniSim, iVideoGPT o los modelos de la familia Genie, pero no se han proporcionado datos de TouchCompass (parámetros, contexto, benchmarks, licencia) que permitan una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TouchCompass | no disponible | no disponible | no disponible | gated |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Acceso restringido (gated): los pesos requieren aceptar condiciones en Hugging Face, lo que impide su uso inmediato y puede limitar la reproducibilidad.
- Licencia no especificada: sin licencia explícita no se puede determinar si el uso comercial está permitido; en producción esto es un bloqueo legal.
- Documentación técnica ausente: no se conocen arquitectura, tamaño, contexto ni requisitos de cómputo, lo que impide estimar costes de despliegue.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Riesgo de sobreajuste a los sensores táctiles del dataset de entrenamiento: los modelos táctiles suelen degradarse al cambiar de sensor (GelSight vs. DIGIT vs. sensores capacitivos), aunque esto no está confirmado en la información disponible.
- Riesgo de alucinación en predicciones del mundo: como todo world-model, puede generar rollouts plausibles pero físicamente incorrectos, especialmente fuera de la distribución de entrenamiento.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación independiente.
- Idiomas: al no ser un modelo lingüístico, la ausencia de datos de idioma no es un problema, pero tampoco se documentan las modalidades exactas soportadas.

## Enlaces

- Hugging Face: https://huggingface.co/bl9cksheep/TouchCompass
- Preprint arXiv: https://arxiv.org/abs/2612.13532 (referencia citada en los tags; no verificada en la información proporcionada)
