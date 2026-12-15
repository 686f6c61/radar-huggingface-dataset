# Gary6392/mae-experiment

## Resumen

`Gary6392/mae-experiment` es un repositorio de investigación publicado en Hugging Face que contiene un prototipo de modelo denominado "Mae" orientado a tareas de *retrieval* (recuperación de información multimodal). Lo desarrolla el usuario Gary6392 y se distribuye bajo licencia Apache 2.0. El repositorio incluye código Python ejecutable, configuración de arquitectura, receta de entrenamiento por defecto y un checkpoint de inicialización en formato safetensors.

El propio autor advierte explícitamente de que el checkpoint incluido **no ha sido entrenado** ni evaluado con benchmarks: se trata de una inicialización válida para pruebas de humo (*smoke tests*), no de un modelo listo para producción. La escala declarada es "giant", con atención dispersa (*sparse*), fusión mediante concatenación y MLP, activación Mish y normalización ScaleNorm. Los metadatos del Hub indican 33.088 parámetros en pesos, lo que sugiere que el checkpoint publicado es de tamaño reducido pese a la etiqueta "giant".

Su relevancia es puramente experimental: sirve como punto de partida reproducible para investigar arquitecturas de retrieval, pero no debe confundirse con un modelo entrenado ni con resultados verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mae (atención dispersa, fusión concat + MLP, activación Mish, normalización ScaleNorm) |
| Parametros totales | 33.088 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint de inicialización) |

## Arquitectura y entrenamiento

La arquitectura Mae combina atención dispersa con una fusión por concatenación y perceptrón multicapa, activación Mish y normalización ScaleNorm. La escala declarada es "giant", aunque el número de parámetros reportado en los metadatos del Hub (33.088) no es coherente con esa etiqueta, lo que apunta a que el checkpoint publicado es una inicialización mínima o de prueba.

No se ha completado ningún entrenamiento: el repositorio incluye una receta de experimento por defecto con optimizador Adam y un esquema de *linear warmup*, pero el autor aclara que son valores de partida del script, no evidencia de un run finalizado. No hay datos sobre número de tokens de entrenamiento, composición del dataset ni técnicas de alineación (RLHF, DPO). El propio README recomienda evaluar con Flickr30k, reportar la métrica de la tarea sobre al menos tres semillas e incluir una línea base de capacidad equivalente.

## Capacidades

- Recuperación multimodal (*retrieval*), según la etiqueta del repositorio; sin evidencia empírica publicada.
- Generación de texto: no disponible; el modelo no está entrenado.
- Razonamiento, código, matemáticas: no disponibles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Capacidades especiales (modo *thinking*, visión, audio): no disponibles.

## Casos de uso

- Pruebas de humo de pipelines de retrieval: el checkpoint permite verificar que el código `model.py` carga, ejecuta y produce salidas con la forma esperada antes de lanzar entrenamientos reales.
- Reproducción de experimentos de investigación: el repositorio incluye `config.json` y `training_args.json`, lo que facilita replicar la receta base (Adam con *linear warmup*) en un entorno controlado.
- Línea base de comparación arquitectónica: sirve para contrastar variantes de atención dispersa, activación Mish o ScaleNorm frente a alternativas estándar en tareas de recuperación.
- Desarrollo de adaptadores de carga: al ser una implementación personalizada, exige un adaptador explícito para APIs genéricas; el repositorio es útil para construir y validar ese adaptador.
- Evaluación metodológica con Flickr30k: el autor sugiere usarlo como punto de partida para diseñar evaluaciones con múltiples semillas y líneas base de capacidad equivalente.
- Formación y docencia: ejemplo didáctico de estructura de repositorio de investigación (código, configuración, receta y checkpoint separados).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no reclama ninguna puntuación de benchmark en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 33.088 parámetros en pesos, el checkpoint de inicialización cabe en cualquier GPU consumer y en CPU, pero no representa el modelo "giant" declarado.
- GPU recomendadas: no disponibles para el modelo a escala completa.
- GPU consumer: el checkpoint publicado sí cabe en cualquier GPU consumer (incluso integradas) por su tamaño mínimo.
- Opciones de despliegue: no se soportan APIs genéricas de carga automática; el autor indica que se requiere un adaptador explícito. Uso previsto mediante `python model.py --help` y el bloque `__main__` del script.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no incluye líneas base ni comparaciones con modelos de retrieval publicados, y no se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El checkpoint incluido **no está entrenado**: es una inicialización para pruebas de humo, no un modelo funcional para retrieval real.
- No hay evaluación de robustez, equidad ni transferencia de dominio; el autor lo advierte explícitamente.
- Ausencia total de benchmarks: cualquier afirmación de rendimiento sería infundada.
- Implementación personalizada: las APIs automáticas de carga (transformers, vLLM, etc.) no funcionan sin adaptador explícito.
- Incoherencia entre la escala declarada ("giant") y el número de parámetros en metadatos (33.088): conviene verificar `config.json` antes de asumir capacidades.
- Idiomas y contexto no especificados.
- Licencia Apache 2.0 permite uso comercial del código y pesos, pero el autor recomienda revisar por separado los términos de los datasets externos que se usen.
- Riesgo de alucinación y sesgos: no evaluados; no aplica todavía al no estar entrenado.

## Enlaces

- Hugging Face: https://huggingface.co/Gary6392/mae-experiment
