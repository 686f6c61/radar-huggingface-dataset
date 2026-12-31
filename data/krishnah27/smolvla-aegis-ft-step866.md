# krishnah27/smolvla-aegis-ft-step866

## Resumen

SmolVLA Aegis (step 866) es un checkpoint intermedio de un modelo de vision-language-action (VLA) del autor krishnah27, obtenido al afinar (fine-tuning) el modelo SmolVLA sobre el conjunto de datos robóticos LIBERO con tramas de fallo añadidas. Se publica a través de la librería LeRobot y la tubería (pipeline) `robotics` de Hugging Face, con un total de 450.046.176 parámetros almacenados en formato safetensors y un tamaño de repositorio de 0,9 GB.

El modelo resuelve la tarea de mapear observaciones visuales y lingüísticas a acciones motoras en un robot, un problema propio del aprendizaje por imitación y la manipulación robótica. Su relevancia ahora es esencialmente metodológica: no es una política lista para producción, sino una instantánea de entrenamiento publicada para estudiar la evolución de la política a lo largo del tiempo. El autor recomienda explícitamente no usar este checkpoint para ejecutar una política y señalar en su lugar a `krishnah27/smolvla-aegis-ft-step10607-full`.

No se ha publicado tasa de éxito, no hay validación en un robot real y solo se ha usado una semilla. Los datos de arquitectura interna más allá de la familia SmolVLA no están documentados en la tarjeta del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-language-action (VLA) de la familia SmolVLA, basada en LeRobot |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se declara si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (pesos completos) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SmolVLA, un diseño de tipo vision-language-action que combina un codificador visual, un componente de lenguaje y una cabeza de política que produce acciones motoras. La información disponible no detalla la arquitectura exacta (número de capas, dimensión oculta, mecanismo de atención ni presupuesto de contexto), por lo que esos datos deben considerarse no disponibles.

El entrenamiento se realizó sobre el dataset `lerobot/libero`, con tramas de fallo añadidas, hasta el paso 866. Los hiperparámetros documentados son lote efectivo de 64, pico de memoria de GPU de 3714 MB y 7383 segundos de entrenamiento acumulados en ese punto. Las últimas pérdidas registradas son 0,366; 0,238; 0,191; 0,212 y 0,636. No se documenta el número de tokens, la composición del dataset, ni si se aplicó RLHF o DPO. El autor advierte que una pérdida baja no demuestra que la política funcione en un robot.

## Capacidades

- Política robótica de visión-lenguaje-acción: consume observaciones (imágenes y posiblemente instrucciones en lenguaje) y emite acciones para el controlador del robot.
- Entrenado sobre LIBERO, un conjunto de tareas de manipulación robótica de referencia.
- Integración con LeRobot, lo que permite cargar el checkpoint dentro del ecosistema de Hugging Face para robótica.
- Compatibilidad de ajuste: el autor indica que la versión completa (`smolvla-aegis-ft-step10607-full`) no necesita adaptador, lo que implica que el modelo se ha afinado con técnicas de adaptación de parámetros (tipo LoRA o similar), aunque el método exacto no se detalla.
- No se documenta soporte de tool calling, razonamiento multi-paso, capacidades multilingües, ni modos de pensamiento (etiquetas think).

## Casos de uso

- Investigación de dinámica de entrenamiento: el checkpoint sirve para comparar la evolución de la política entre pasos y analizar cómo cambian las pérdidas y el comportamiento antes de converger.
- Reproducción de experimentos de ablación: permite fijar un punto intermedio de entrenamiento y medir el efecto de tramas de fallo en el aprendizaje sobre LIBERO.
- Depuración de pipeline de LeRobot: útil para verificar que la carga de pesos y la interfaz de inferencia funcionan antes de entrenar o evaluar la versión completa.
- Generación de curvas de pérdida por paso: las pérdidas registradas permiten validar la instrumentación de logging en un experimento propio comparable.
- Estudio de requisitos de memoria en entrenamiento: los 3714 MB de pico con lote efectivo 64 sirven de referencia para dimensionar GPU en experimentos similares.
- Base para experimentos de reinicio o ajuste parcial: al ser pesos completos, puede reanudarse un entrenamiento desde el paso 866 con un dataset distinto.
- No se recomienda para despliegue en robot real ni para demos públicas, dado que el autor no ha publicado tasa de éxito ni pruebas fuera de simulador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor confirma explícitamente que no hay tasa de éxito publicada para este checkpoint.

## Requisitos de hardware

- VRAM en memoria de entrenamiento: 3714 MB de pico documentados en el paso 866 con lote efectivo 64.
- VRAM estimada para inferencia en precisión de 32 bits: aproximadamente 1,8 GB solo de pesos (450 M de parámetros), más las activaciones y el codificador visual; con overrides de carga en 16 bits el peso se reduce a unos 0,9 GB.
- Cabe en GPU de consumo: sí, con margen amplio, incluidas RTX 3060, RTX 4060, RTX 4070 y RTX 4090, así como en GPUs integradas o en CPU para pruebas de humo.
- GPU recomendadas para entrenamiento o ajuste: RTX 3090, RTX 4090, A100 o H100; el requisito real depende del tamaño de las observaciones visuales y del lote.
- Opciones de despliegue: LeRobot como vía principal; los pesos safetensors permiten carga directa con PyTorch. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI para este tipo de política.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| krishnah27/smolvla-aegis-ft-step866 (este) | 450 M | no disponible | VLA para LIBERO | no disponible | Hub de HF (8 descargas) |
| krishnah27/smolvla-aegis-ft-step10607-full | no disponible | no disponible | VLA para LIBERO | no disponible | Hub de HF, recomendado por el autor |
| SmolVLA (modelo base de la familia) | no disponible | no disponible | VLA | no disponible | Hub de HF / LeRobot |
| Políticas de imitación sobre LIBERO (p. ej. ACT) | no disponible | no disponible | manipulación robótica | diversa | repos de robótica abiertos |

## Limitaciones y advertencias

- Checkpoint intermedio en el paso 866: no es una política final y el autor pide explícitamente no usarlo para ejecutar, sino `smolvla-aegis-ft-step10607-full`.
- No hay tasa de éxito publicada; la pérdida baja no garantiza el funcionamiento en robot.
- Única semilla de entrenamiento y sin validación en robot real: el resultado no es estadísticamente robusto.
- Licencia no disponible: no se pueden asumir derechos de uso comercial ni de redistribución.
- Idioma y alcance limitados: no se documentan idiomas soportados; el entrenamiento se circunscribe al dataset LIBERO.
- Riesgo de sobreajuste al dominio de LIBERO: las tramas de fallo añadidas pueden sesgar la política hacia escenarios de error del simulador y no transferir a manipulación real.
- Posible dependencia de adaptadores: el autor indica que la versión completa no necesita adaptador, lo que sugiere que este checkpoint puede requerir uno para cargarse como política.
- Sin documentación de cuantización ni de longitud de contexto, lo que impide garantizar su despliegue en hardware con restricciones.

## Enlaces

- Hugging Face: https://huggingface.co/krishnah27/smolvla-aegis-ft-step866
- Checkpoint completo recomendado: https://huggingface.co/krishnah27/smolvla-aegis-ft-step10607-full
- Dataset LIBERO: https://huggingface.co/datasets/lerobot/libero
- Librería LeRobot: https://github.com/huggingface/lerobot
