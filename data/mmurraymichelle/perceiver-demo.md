# mmurraymichelle/perceiver-demo

## Resumen

`perceiver-demo` es un repositorio experimental publicado por mmurraymichelle en Hugging Face que contiene una implementación funcional de la arquitectura Perceiver orientada a tareas multitarea. No se trata de un modelo entrenado ni ajustado, sino de un punto de partida reproducible: el checkpoint `model.safetensors` es una inicialización válida para pruebas de humo (smoke tests), no un modelo con pesos aprendidos. El autor lo declara explícitamente y omite cualquier afirmación de rendimiento.

El interés del proyecto es didáctico y de ingeniería: ofrece código transparente, un `config.json` con los ajustes de arquitectura generados y un `training_args.json` con la receta de experimento por defecto (optimizador RMSprop con schedule coseno). La arquitectura Perceiver permite procesar entradas de distinta modalidad mediante un cuello de botella de latents y atención cruzada, lo que encaja con el enfoque multitarea declarado.

La relevancia práctica es limitada: el recuento de parámetros en safetensors es de 16.576, un tamaño de juguete que no corresponde a un modelo base real de Perceiver. Cualquier uso en producción requeriría entrenamiento desde cero y una evaluación propia. La licencia MIT facilita la reutilización del código como base experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceiver (atención dilatada, fusión bilineal, activación gelu tanh, normalización scalenorm) |
| Parametros totales | 16.576 (según safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (con config.json y training_args.json) |

## Arquitectura y entrenamiento

La arquitectura es un Perceiver con atención dilatada, fusión bilineal de características, activación gelu tanh y normalización scalenorm, según la tabla incluida en la model card. El Perceiver original utiliza un conjunto de latents de tamaño fijo que se actualizan mediante atención cruzada contra la entrada, lo que permite manejar secuencias largas y multimodales con un coste computacional que no crece cuadráticamente con la longitud de entrada. El autor etiqueta la escala como "base", aunque el recuento real de parámetros del checkpoint (16.576) es muy inferior al de un Perceiver base convencional.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO. El propio README indica que el checkpoint es una inicialización para pruebas de humo y que no se ha entrenado ni auditado. La receta por defecto usa RMSprop con schedule coseno, presentada como punto de partida y no como evidencia de una ejecución completada. No se documentan innovaciones técnicas adicionales más allá de la propia arquitectura Perceiver.

## Capacidades

- No dispone de capacidades demostradas: el checkpoint no ha sido entrenado, por lo que no genera texto, código ni razonamiento de forma fiable.
- La arquitectura subyacente está diseñada para multitarea y para entradas multimodales, pero el repositorio no incluye cabeceras de tarea ni pesos ajustados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en el estado actual.

## Casos de uso

- Estudio de la arquitectura Perceiver: el código de `train.py` sirve para inspeccionar cómo se implementan la atención dilatada, la fusión bilineal y la normalización scalenorm en PyTorch, sin depender de librerías de terceros.
- Pruebas de humo de pipelines de entrenamiento: el checkpoint de inicialización permite verificar que un pipeline carga pesos, ejecuta un forward y guarda estados antes de invertir cómputo en un entrenamiento real.
- Base para experimentos multitarea: el `training_args.json` con RMSprop y schedule coseno puede reutilizarse como receta inicial y compararse contra baselines con el mismo presupuesto de datos y semillas.
- Docencia y formación: el repositorio es adecuado para explicar el cuello de botella de latents y la atención cruzada en un contexto controlado y con licencia permisiva.
- Prototipado de investigación: sirve como esqueleto para añadir cabeceras de tarea específicas y evaluar la viabilidad de Perceiver en un dominio concreto antes de escalar.
- Integración en CI/CD de investigación: al ser un repo pequeño (0,0 GB) y con licencia MIT, puede incorporarse a tests automáticos de regresión de código de modelos sin coste de almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explícitamente que no reclama ninguna puntuación y que el checkpoint no está entrenado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con 16.576 parámetros; cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquiera; no requiere A100, H100 ni RTX 4090 para el checkpoint actual.
- Cabe en GPU consumer: sí, en todas las gamas, incluidas integradas.
- Opciones de despliegue: al ser una implementación personalizada, las APIs genéricas de carga automática requieren un adaptador explícito; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; con este tamaño serían irrelevantes como referencia de rendimiento real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| perceiver-demo (este repo) | 16.576 | no disponible | MIT | Checkpoint de inicialización, sin entrenar |
| Perceiver IO (referencia DeepMind) | cientos de millones (según variante) | no disponible | Apache 2.0 (referencia) | Modelo entrenado y publicado |
| Perceiver original (referencia) | no disponible | no disponible | no disponible | Publicación de investigación |

No se dispone de datos de rendimiento comparables porque este repositorio no publica benchmarks. La comparación con Perceiver IO se ofrece solo como referencia arquitectónica, no como equivalencia funcional.

## Limitaciones y advertencias

- El checkpoint no está entrenado: no produce salidas útiles y no debe evaluarse como modelo.
- No ha sido auditado para robustez, equidad ni transferencia de dominio, según el propio README.
- No hay información sobre sesgos, idiomas ni datos de entrenamiento.
- El recuento de parámetros (16.576) no concuerda con la etiqueta "base" de la model card; conviene verificar la configuración antes de reutilizarla.
- Las APIs de carga automática de Hugging Face no funcionan sin un adaptador explícito.
- La licencia MIT es permisiva para uso comercial del código, pero el autor advierte de revisar por separado los términos de los datos externos que se usen con el repositorio.
- No apto para producción en su estado actual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mmurraymichelle/perceiver-demo
- Perceiver original (paper de referencia): https://arxiv.org/abs/2103.03206
- Perceiver IO (paper de referencia): https://arxiv.org/abs/2107.14795
