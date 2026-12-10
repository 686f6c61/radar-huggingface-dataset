# aegean-ai/minivla-clawgrab-ppo

## Resumen

MiniVLA Clawgrab PPO es un modelo de visión-lenguaje-acción (VLA) de escala muy reducida desarrollado por Aegean AI. Se trata de un ajuste fino mediante PPO (Proximal Policy Optimization) sobre una política de imitación previa (behavioral cloning), orientado a una tarea concreta de manipulación robótica con recompensa de entrega dispersa. El modelo parte de un MiniVLA base y se entrena durante 100 iteraciones de refuerzo, lo que lo sitúa en la categoría de políticas robóticas ligeras y especializadas, no en la de un modelo de lenguaje generalista.

Con 915.853 parámetros totales, el modelo es extremadamente compacto: cabe holgadamente en cualquier GPU consumer e incluso en dispositivos embebidos. Su licencia Apache 2.0 permite uso comercial sin restricciones significativas. La relevancia actual radica en el interés creciente por políticas VLA pequeñas y ajustables por refuerzo, que permiten experimentar con aprendizaje por refuerzo en robótica sin grandes presupuestos de cómputo.

La información pública disponible es muy limitada: la model card apenas documenta la metodología de entrenamiento y no incluye especificaciones de arquitectura, contexto, idiomas ni benchmarks. Esta ficha refleja fielmente esa escasez, marcando como "no disponible" todo aquello que el autor no ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo VLA basado en MiniVLA; detalles no publicados) |
| Parametros totales | 915.853 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de una política MiniVLA mediante PPO contra una recompensa de entrega dispersa ("sparse delivery reward"), partiendo de una política de behavioral cloning. El entrenamiento consistió en 100 iteraciones de refuerzo. La model card menciona un historial de 11 valores, presumiblemente la curva de recompensa o métricas de entrenamiento, pero no se detalla su contenido.

No se publican detalles sobre la arquitectura interna (backbone visual, encoder de lenguaje, cabeza de acciones), el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas adicionales como decodificación especulativa o atención lineal. Tampoco se especifica la tarea exacta de manipulación ("clawgrab") más allá del nombre y la referencia a una recompensa de entrega.

## Capacidades

- Control de un agente robótico mediante políticas de acción derivadas de observaciones visuales y, presumiblemente, instrucciones de lenguaje (naturaleza VLA).
- Ejecución de una tarea específica de agarre y entrega ("clawgrab") optimizada por refuerzo.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- No se documentan modos especiales (thinking, visión general, audio) más allá del uso como política VLA.
- Capacidad de generación de texto general: no disponible; el modelo está especializado en acción.

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: servir como punto de partida reproducible para estudiar PPO sobre políticas VLA pequeñas, dado su tamaño ínfimo y su licencia permisiva.
- Prototipado de manipulación en simulación: integrar el modelo en entornos tipo MuJoCo o Isaac Sim para evaluar políticas de agarre y entrega antes de transferir a hardware real.
- Benchmark de políticas ligeras: usar sus 915.853 parámetros como línea base de bajo coste frente a políticas VLA mayores en experimentos comparativos.
- Educación y docencia: ejemplo didáctico de ajuste fino por refuerzo sobre behavioral cloning, con un coste de cómputo mínimo.
- Despliegue en robótica embebida: su reducido tamaño permite inferencia en GPUs de gama baja o aceleradores edge para tareas de agarre simples.
- Ablación de recompensas dispersas: emplear el modelo para estudiar cómo afecta una recompensa de entrega dispersa al aprendizaje, comparando con variantes de recompensa densa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamaño del modelo (menos de 1 millón de parámetros); en la práctica, el cuello de botella será el encoder visual si forma parte del pipeline, cuyo tamaño no se documenta.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobradamente suficiente; también cabe en GPUs integradas y aceleradores edge.
- Cabe en GPU consumer: sí, con enorme margen.
- Opciones de despliegue: no documentadas por el autor; al estar en safetensors, podría cargarse con PyTorch o transformers si la arquitectura es compatible, pero no se confirma.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas concretas (parámetros, contexto, rendimiento y disponibilidad de los modelos comparables no están documentados en la información proporcionada). Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser una política entrenada por refuerzo sobre una tarea concreta, puede sobreajustarse a las condiciones del entorno de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo relevante es la ejecución de acciones erróneas fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no disponibles; no se especifica ventana de contexto ni cobertura lingüística.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales.
- Caveats para producción: la documentación es mínima (sin arquitectura, sin benchmarks, sin instrucciones de uso), el modelo tiene 0 descargas y 0 likes, y está especializado en una única tarea; no se recomienda su uso en producción sin una evaluación propia exhaustiva.
- El repositorio tiene un tamaño de 0.0 GB reportado, lo que puede indicar que los pesos no están efectivamente alojados o que el reporte es impreciso; conviene verificarlo antes de depender del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
