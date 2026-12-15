# aegean-ai/picovla-d-clawgrab-ppo-60it

## Resumen

PicoVLA-D ClawGrab PPO 60it es un modelo de política visomotora (VLA, Vision-Language-Action) publicado por aegean-ai en Hugging Face. Se trata de un ajuste fino mediante PPO (Proximal Policy Optimization) del modelo base PicoVLA-D, partiendo de una política entrenada por imitación (behavioral cloning) y optimizando contra una recompensa dispersa de entrega ("sparse delivery reward"), con un factor de descuento gamma de 0,99 y 60 iteraciones de entrenamiento.

El modelo ocupa un nicho muy concreto: control robótico o de agente encarnado para la tarea denominada "clawgrab", probablemente agarre con pinza. Su relevancia es limitada fuera de ese contexto: el repositorio tiene 39 descargas, 0 likes y un tamaño de 0,0 GB, lo que sugiere un checkpoint pequeño o un repo con pesos no materializados en el Hub.

No se dispone de información sobre arquitectura interna, número de capas, dimensión de embeddings, datos de entrenamiento ni idiomas soportados. Los metadatos del Hub indican 915.853 parámetros de pesos completos, una cifra muy reducida que encaja con un modelo tipo "pico" orientado a inferencia en dispositivos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (VLA, política visomotora; detalles internos no publicados) |
| Parametros totales | 915.853 (según metadatos del Hub) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card es mínima. Indica que el modelo es un fine-tune de PicoVLA-D mediante PPO contra una recompensa dispersa de entrega, con gamma 0,99, y que parte de la política de behavioral cloning. El nombre "60it" sugiere 60 iteraciones de optimización. No se especifica la arquitectura del backbone (transformer, CNN+transformer, política difusora, etc.), ni el número de tokens o episodios de entrenamiento, ni la composición del dataset, ni si hubo RLHF o DPO adicionales.

La única tabla de la model card contiene una métrica llamada "history" cuyo valor es "list of 7 values". No se incluyen los valores concretos de esa lista, por lo que no es posible reconstruir la curva de recompensa ni el rendimiento por iteración. Tampoco se documenta el entorno de simulación o el robot objetivo, ni la definición exacta de la recompensa de entrega.

## Capacidades

- Política visomotora para la tarea "clawgrab": se infiere que mapea observaciones (probablemente imagen) a acciones de agarre o manipulación.
- Ajuste por refuerzo (PPO) sobre una política de imitación previa, orientado a maximizar una recompensa dispersa de entrega.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión general.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del bucle de control implícito en la política.
- Capacidades multilingües: no disponibles (no es un modelo de lenguaje en el sentido habitual).
- Capacidades especiales: no se documentan modo de pensamiento, audio ni visión general; la visión, si existe, está restringida a la observación del entorno de la tarea.

## Casos de uso

- Control de pinza robótica en simulación: el modelo puede usarse como política de agarre ("clawgrab") en entornos simulados de manipulación, dado que fue ajustado con PPO sobre una recompensa de entrega. Es adecuado por su tamaño reducido (menos de 1 M de parámetros), que permite ejecutar muchos episodios en paralelo.
- Investigación en aprendizaje por refuerzo con recompensas dispersas: sirve como punto de partida o baseline para comparar PPO frente a behavioral cloning en tareas de agarre, ya que la model card explicita el esquema de entrenamiento (gamma 0,99, 60 iteraciones).
- Evaluación de políticas de imitación mejoradas: permite medir cuánto gana una política BC al aplicar PPO con recompensa dispersa, siempre que se reproduzca el entorno original (no documentado).
- Prototipado en robótica de bajo coste: al tener menos de un millón de parámetros, puede desplegarse en microcontroladores o SBC (Raspberry Pi, Jetson Nano) para pruebas de concepto de control visomotor.
- Benchmark interno de pipelines de RL: útil como caso de prueba para validar infraestructura de entrenamiento PPO (rollouts, ventajas, clipping) en un modelo pequeño y rápido de iterar.
- Docencia y formación: ejemplo compacto de fine-tuning con PPO sobre una política de imitación, aunque la ausencia de documentación del entorno limita su reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una métrica "history" con valor "list of 7 values" sin desglose numérico, por lo que no es posible presentar una tabla comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en fp32 para 915.853 parámetros (aproximadamente 3,7 MB de pesos), más el coste de las observaciones de entrada, no documentado.
- GPU recomendadas: cualquier GPU moderna es sobrada; no se requiere A100, H100 ni RTX 4090. Una GPU integrada o una Jetson Nano es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer, e incluso en CPU.
- Opciones de despliegue: no se documentan. Por el formato safetensors, es compatible con PyTorch y con librerías que carguen safetensors; no hay indicios de soporte en vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles. Con menos de 1 M de parámetros, la latencia vendrá dominada por el preprocesado de observaciones y el entorno, no por el modelo.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar con alternativas concretas. Los modelos VLA habituales (por ejemplo, familias como OpenVLA o RT-2) tienen órdenes de magnitud más de parámetros y no son directamente comparables con un checkpoint de 915.853 parámetros. Se indica "no disponible" para una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PicoVLA-D ClawGrab PPO 60it | 915.853 | no disponible | Apache 2.0 | Hugging Face (39 descargas) |
| Alternativas VLA de gran escala | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Documentación mínima: la model card no describe arquitectura, entorno, observaciones ni acciones, lo que impide reproducir el entrenamiento o la evaluación.
- Sesgos conocidos: no disponibles; al ser una política entrenada en un entorno concreto, heredará los sesgos de la distribución de entrenamiento (no documentada).
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de generalización pobre fuera de la tarea "clawgrab".
- Limitaciones de contexto o idioma: no disponibles; no es un modelo lingüístico.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar si el modelo base PicoVLA-D tiene condiciones adicionales, no indicadas aquí.
- Caveat para producción: el checkpoint parece orientado a investigación; no hay métricas de éxito de la tarea, ni versión cuantizada, ni pipeline declarado en el Hub. No se recomienda su uso en producción sin validación en el entorno objetivo.
- El repositorio muestra tamaño 0,0 GB, lo que puede indicar pesos no subidos o muy pequeños; verificar la integridad de los archivos antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/picovla-d-clawgrab-ppo-60it
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información proporcionada.
