# mathieumartin/classification

## Resumen

`mathieumartin/classification` es un repositorio de investigación publicado en Hugging Face que contiene un prototipo de modelo DINO orientado a tareas de clasificación. Lo desarrolla el usuario `mathieumartin` y se distribuye bajo licencia MIT. No se trata de un modelo entrenado ni evaluado, sino de un esqueleto reproducible: la model card lo describe explícitamente como una "inicialización válida para pruebas de humo" y aclara que no se reclama ninguna puntuación de benchmark.

La relevancia de esta ficha es por tanto metodológica más que de rendimiento. El repositorio incluye el código de definición del modelo (`main.py`), la configuración de arquitectura (`config.json`), la receta de entrenamiento por defecto (`training_args.json`) y un checkpoint de inicialización en safetensors con 24.832 parámetros totales, un tamaño propio de una configuración "nano" de laboratorio.

Conviene subrayar que el pipeline no está declarado en Hugging Face y que el autor advierte de que la implementación es personalizada: las APIs genéricas de carga automática requieren un adaptador explícito. Cualquier uso en producción exigiría entrenamiento previo y evaluación con datos etiquetados específicos de la tarea.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DINO (prototipo de investigación, escala nano) |
| Parámetros totales | 24.832 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint de inicialización) |

## Arquitectura y entrenamiento

La arquitectura declarada es DINO, con atención de tipo grouped query, fusión mediante cross attention, activación approx gelu y normalización scalenorm. Se trata de una configuración de escala "nano", coherente con los 24.832 parámetros del checkpoint. La model card no detalla el número de capas, dimensión oculta ni cabezas de atención, por lo que esos datos no están disponibles.

No hay evidencia de un entrenamiento completado. El checkpoint `model.safetensors` se presenta como inicialización para pruebas de humo, no como pesos entrenados. La receta por defecto usa el optimizador Lion con un schedule de warmup constante, pero el propio autor aclara que son valores de partida del script y no el resultado de una ejecución. Tampoco se documentan volumen de tokens, composición del dataset, RLHF ni DPO. La guía de evaluación recomienda usar una partición etiquetada específica de la tarea, reportar la métrica sobre al menos tres semillas e incluir una línea base de capacidad equivalente.

## Capacidades

- Definición de un modelo de clasificación basado en DINO, sin capacidades generativas documentadas.
- No se declara soporte de tool calling ni de function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documentan modos especiales (thinking, visión, audio).
- El artefacto principal es el código ejecutable (`main.py`) con un bloque `__main__` de prueba de humo.

## Casos de uso

- Pruebas de humo de pipelines de clasificación: sirve para validar la carga de safetensors, la inicialización del modelo y el flujo de entrenamiento antes de invertir cómputo en un run real.
- Reproducción de experimentos académicos: el repositorio fija configuración de arquitectura y receta de entrenamiento, lo que facilita comparar variantes bajo las mismas condiciones.
- Línea base de capacidad reducida: con 24.832 parámetros puede usarse como referencia mínima frente a modelos mayores en un mismo dataset etiquetado.
- Desarrollo de adaptadores de carga: al requerir un adaptador explícito para APIs genéricas, es útil para probar integraciones con frameworks propios.
- Docencia y formación: el tamaño nano y la inclusión de `config.json` y `training_args.json` lo hacen manejable para explicar el ciclo completo de definición, inicialización y evaluación.
- Validación de recetas de optimización: permite experimentar con Lion y schedules de warmup constante en un entorno de bajo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reclama ninguna puntuación y que el checkpoint no ha sido entrenado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con cualquier cuantización razonable, dado el tamaño de 24.832 parámetros; el dato exacto no está disponible.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es sobradamente suficiente; también cabe en CPU.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser una implementación personalizada, requiere el código del repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado ni auditado en robustez, equidad o transferencia de dominio.
- No hay métricas de rendimiento publicadas; cualquier cifra atribuida al modelo sería inventada.
- La implementación es personalizada y no es compatible con APIs de carga automática sin un adaptador explícito.
- El pipeline no está declarado en Hugging Face, lo que complica su uso desde la interfaz estándar.
- La licencia MIT permite uso comercial del código y los pesos, pero deben revisarse por separado los términos de los datos externos que se usen para entrenar.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque el modelo no es generativo y no ha sido evaluado.
- Para producción sería necesario entrenar y validar el modelo con datos etiquetados propios antes de considerarlo utilizable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mathieumartin/classification
