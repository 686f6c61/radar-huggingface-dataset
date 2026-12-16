# aegean-ai/minivla-clawgrab-dagger

## Resumen

`aegean-ai/minivla-clawgrab-dagger` es un checkpoint de un modelo de vision-lenguaje-accion (VLA) de tipo MiniVLA, desarrollado por el usuario `aegean-ai` y publicado bajo licencia Apache 2.0. El modelo corresponde a la fase denominada "PicoVLA-D" tras tres rondas de entrenamiento con DAgger (Dataset Aggregation), partiendo del checkpoint `minivla-clawgrab-bc v1`, que a su vez es un modelo entrenado por comportamiento clonado (behavior cloning). Este tipo de modelos se emplea en robótica y control visual: reciben observaciones visuales y producen acciones de control para una tarea concreta de manipulación, en este caso aparentemente asociada a una tarea "clawgrab" (agarre con pinza).

El repositorio tiene un tamaño de 0.0 GB y los metadatos del Hub indican 915.853 parámetros totales, lo que lo sitúa en la categoría de modelos muy pequeños, orientados a inferencia en entornos con recursos limitados (robots embebidos, edge computing). El interés actual de este modelo es su metodología de entrenamiento iterativo con DAgger, que combina datos de política experta y datos de política del propio modelo para corregir el sesgo de distribución típico del behavior cloning puro.

La información pública disponible es muy escasa: la model card solo incluye una tabla de métricas por ronda de entrenamiento y no detalla arquitectura, datos de entrenamiento, idiomas ni formato de pesos más allá de la etiqueta `safetensors`. Cualquier dato no presente en la información proporcionada se indica explícitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo VLA tipo MiniVLA; detalles internos no publicados) |
| Parametros totales | 915.853 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card indica únicamente que se trata de "PicoVLA-D after 3 DAgger rounds started from minivla-clawgrab-bc v1". Esto implica que el modelo parte de un checkpoint base entrenado mediante behavior cloning (`minivla-clawgrab-bc v1`) y se refina durante tres rondas de DAgger, una técnica de aprendizaje por imitación que agrega datos de la política del propio modelo corregidos por un experto para mitigar el error acumulado fuera de la distribución de entrenamiento. La model card incluye una tabla `history` con tres entradas: `[95779, 0.72, 0.464]`, `[122111, 0.692, 0.49]` y `[148374, 0.572, 0.498]`. El primer valor parece corresponder al número de pasos o muestras de entrenamiento por ronda, y los dos siguientes a métricas de evaluación cuyo nombre y significado no se especifican en la información disponible. Se observa que la primera métrica desciende entre rondas (0.72 → 0.692 → 0.572) y la segunda aumenta ligeramente (0.464 → 0.49 → 0.498), pero sin la definición de las métricas no es posible interpretarlas con rigor.

No se dispone de información sobre el número total de tokens o episodios de entrenamiento, la composición del dataset, el uso de RLHF/DPO (poco habitual en modelos VLA), ni innovaciones técnicas concretas como decodificación especulativa o atención lineal. Tampoco se detalla la arquitectura interna (transformer, híbrida, etc.) más allá de la etiqueta genérica "MiniVLA". El nombre "PicoVLA" sugiere un modelo de dimensiones reducidas orientado a control robótico, pero no hay documentación que lo confirme.

## Capacidades

- Control visual para robótica: el modelo está diseñado como VLA (visión-lenguaje-acción), por lo que se espera que procese observaciones visuales y genere acciones de control para una tarea de manipulación (aparentemente "clawgrab", agarre con pinza).
- Aprendizaje por imitación refinado con DAgger: el checkpoint incorpora tres rondas de agregación de datos, lo que en principio mejora la robustez frente a estados fuera de distribución respecto al checkpoint de behavior cloning original.
- Generación de texto o razonamiento general: no disponible; no hay evidencia de que el modelo tenga capacidades de lenguaje general más allá de la tarea VLA.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad de lenguaje general; en el contexto VLA, la política actúa paso a paso sobre el entorno.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): visión probablemente sí (por ser VLA), pero no está documentado explícitamente; audio y modo thinking no disponibles.

## Casos de uso

- Manipulación robótica con pinza en entornos controlados: el modelo puede utilizarse como política de control en un brazo robótico equipado con cámara y pinza para ejecutar una tarea concreta de agarre ("clawgrab"), aprovechando su tamaño reducido (menos de un millón de parámetros) para inferencia en el propio robot o en un dispositivo edge.
- Refinamiento iterativo de políticas de imitación: sirve como ejemplo o punto de partida para pipelines de DAgger en los que se recogen datos de la política actual, se corrigen con un experto y se reentrenan rondas sucesivas para reducir el error acumulado.
- Investigación en behavior cloning y DAgger: el checkpoint es útil para reproducir o comparar experimentos sobre cómo evolucionan las métricas de evaluación a lo largo de rondas de DAgger (la model card aporta la tabla `history` con tres rondas).
- Despliegue en hardware con recursos muy limitados: con 915.853 parámetros y pesos en safetensors, el modelo es candidato para inferencia en GPUs de gama baja, CPUs o aceleradores embebidos, siempre que se valide su rendimiento real (no publicado).
- Prototipado de tareas de agarre en simulación: puede integrarse en entornos simulados de robótica para evaluar políticas VLA pequeñas antes de trasladarlas a hardware físico.
- Base para fine-tuning específico de tarea: al estar bajo Apache 2.0, puede reentrenarse o adaptarse a variantes de la tarea "clawgrab" (distintos objetos, posiciones o pinzas) sin restricciones de licencia comercial.

## Benchmarks y rendimiento

La model card solo incluye la tabla `history` con tres entradas por ronda de DAgger:

| Ronda (pasos/muestras) | Metrica 1 | Metrica 2 |
|---|---|---|
| 95.779 | 0,72 | 0,464 |
| 122.111 | 0,692 | 0,49 |
| 148.374 | 0,572 | 0,498 |

No se especifica el nombre ni la definición de las métricas, ni se comparan con modelos similares. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 915.853 parámetros en safetensors, el peso en memoria es del orden de unos pocos megabytes en fp32 (aproximadamente 3,7 MB solo de pesos), por lo que la VRAM vendrá dominada por el codificador visual y el resto de componentes del pipeline VLA, no detallados.
- GPU recomendadas: no disponible; por el tamaño, cualquier GPU consumer (incluso integradas) debería ser suficiente para los pesos, pero el coste real depende del codificador visual y de la frecuencia de control requerida.
- Cabe en GPU consumer: previsiblemente sí, dado el reducido número de parámetros, aunque no hay confirmación en la documentación.
- Opciones de despliegue: no disponible; no se mencionan vLLM, llama.cpp, Ollama ni TGI. Al ser un modelo VLA, lo habitual sería integrarlo en un stack de robótica (por ejemplo, un bucle de control en Python con PyTorch), pero no está documentado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar este checkpoint con alternativas concretas de la misma categoría (VLA pequeños para manipulación robótica). La model card no cita modelos comparables ni benchmarks frente a otros. Se indica "no disponible".

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aegean-ai/minivla-clawgrab-dagger | 915.853 | no disponible | solo tabla `history` sin métricas definidas | apache-2.0 | Hugging Face |
| Alternativas VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Documentación muy escasa: la model card no describe arquitectura, datos de entrenamiento, métricas ni procedimiento de evaluación, lo que dificulta validar el modelo antes de usarlo en producción.
- Métricas sin definir: la tabla `history` incluye dos valores numéricos por ronda cuyo significado no se explica; no deben interpretarse como precisión, éxito de tarea ni ninguna métrica estándar sin confirmación del autor.
- Sesgo de distribución: aunque DAgger mitiga el sesgo del behavior cloning, no lo elimina; el modelo puede fallar ante objetos, iluminación o posiciones no vistas durante el entrenamiento.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero en un VLA el equivalente es generar acciones incorrectas o inseguras fuera de la distribución de entrenamiento; se recomienda supervisión y límites de seguridad en el robot.
- Limitaciones de contexto o idioma: no disponible; no hay información sobre ventana de contexto ni idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: el número de descargas (48) y likes (0) es muy bajo, lo que sugiere un modelo experimental o de investigación; no hay evidencia de validación en entornos reales ni de soporte del autor.
- Tamaño del repo reportado como 0.0 GB: puede indicar que los pesos no están subidos o que el tamaño es inferior a la precisión de redondeo del Hub; conviene verificar la integridad de los archivos antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-dagger
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
