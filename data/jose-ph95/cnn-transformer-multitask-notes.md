# jose-ph95/cnn-transformer-multitask-notes

## Resumen

`jose-ph95/cnn-transformer-multitask-notes` es un prototipo de investigación que combina capas convolucionales (CNN) con bloques de atención transformer bajo un esquema multitarea. Lo publica el usuario jose-ph95 en Hugging Face y se distribuye con licencia BSD-3-Clause. No se trata de un modelo entrenado ni evaluado, sino de un esqueleto reproducible: el repositorio incluye el código de definición del modelo, una configuración de arquitectura, una receta de entrenamiento por defecto y un checkpoint de inicialización válido únicamente para pruebas de humo.

El modelo se presenta en escala "nano", con atención de tipo grouped query, fusión mediante co-atención, activación ReLU y normalización por batchnorm. El checkpoint en safetensors contiene 24.832 parámetros totales, lo que lo sitúa en el rango de un juguete experimental más que de un modelo utilizable en producción. La model card es explícita al señalar que no se reclama ninguna puntuación de benchmark y que el checkpoint no ha sido entrenado ni auditado.

Su relevancia es, por tanto, metodológica: sirve como punto de partida para reproducir experimentos multitarea con una arquitectura híbrida CNN-transformer, fijar una receta de entrenamiento común y comparar contra baselines de capacidad equivalente. No debe confundirse con un modelo listo para inferencia real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN Transformer (hibrida CNN + atencion transformer) |
| Parametros totales | 24.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (checkpoint de inicializacion) |

## Arquitectura y entrenamiento

La arquitectura combina un extractor convolucional con bloques de atención transformer. Según la model card, emplea atención de tipo grouped query, fusión por co-atención entre ramas, activación ReLU y normalización batchnorm. La escala declarada es "nano". No se especifican el número de capas, dimensiones ocultas, número de cabezas ni la composición exacta del bloque convolucional; esos datos estarían en el `config.json` del repositorio, no reproducido en la información disponible.

No hay evidencia de un entrenamiento completado. La receta por defecto usa optimizador SGD con scheduler OneCycle, pero la propia model card aclara que son valores de arranque del script y no el resultado de una ejecución. No se documentan tokens de entrenamiento, composición del dataset, ni fases de RLHF o DPO. El checkpoint `model.safetensors` es una inicialización válida para pruebas de humo, no un modelo entrenado.

## Capacidades

- Definición de un modelo multitarea con fusión CNN-transformer lista para ejecutar mediante `run.py`.
- Punto de entrada de entrenamiento configurable a través de `training_args.json`.
- Checkpoint de inicialización válido para verificar que el grafo se construye y ejecuta (smoke test).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.
- No se declara soporte de modo thinking, audio ni ninguna capacidad especial.

## Casos de uso

- Reproducción de experimentos académicos: usar el repositorio como plantilla para lanzar entrenamientos multitarea con una receta fija (SGD + OneCycle) y comparar contra baselines de igual capacidad.
- Pruebas de integración de pipelines: el checkpoint de inicialización permite validar que el código de carga, el `config.json` y el script de entrenamiento funcionan antes de invertir cómputo real.
- Estudio de arquitecturas híbridas: sirve para analizar cómo interactúan las capas convolucionales con la co-atención en tareas con múltiples cabezas de salida.
- Docencia y formación: ejemplo mínimo y legible de modelo multitarea con CNN y transformer para explicar conceptos de fusión y atención agrupada.
- Base para ablaciones: al ser un esqueleto pequeño (24.832 parámetros), permite iterar rápidamente sobre variantes de normalización, activación o esquema de fusión sin coste de hardware.
- Punto de partida para un modelo propio: el autor puede extender la configuración y entrenar sobre datos reales, documentando después los resultados de forma separada a los valores por defecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reclama ninguna puntuación y que cualquier evaluación futura debería usar un conjunto de validación específico de la tarea, al menos tres semillas y un baseline de capacidad equivalente.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 24.832 parámetros el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU dedicada; cualquier tarjeta moderna (RTX 3060 o superior) es más que suficiente, y también funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier modelo actual, incluidos portátiles de gama baja.
- Opciones de despliegue: al ser una implementación personalizada, las APIs genéricas de carga automática requieren un adaptador explícito; el punto de entrada previsto es `python run.py`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (prototipos multitarea CNN-transformer de escala nano) con parámetros, contexto, rendimiento y licencia verificables.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado: no produce salidas útiles más allá de pruebas de humo.
- No ha sido auditado en robustez, equidad ni transferencia de dominio, según la propia model card.
- No se declaran idiomas soportados ni longitud de contexto, por lo que no puede evaluarse su comportamiento lingüístico.
- Ausencia total de benchmarks: cualquier afirmación de rendimiento sería especulativa.
- La licencia BSD-3-Clause permite uso comercial, pero deben revisarse por separado los términos de los datos externos que se usen con el repositorio.
- Al ser una implementación personalizada, no es compatible con cargadores automáticos estándar sin un adaptador explícito.
- El tamaño del repositorio (0.0 GB) y las cero descargas y likes sugieren un artefacto recién publicado y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/jose-ph95/cnn-transformer-multitask-notes
