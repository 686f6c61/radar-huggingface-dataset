# lucasmoreau/poolformer-retrieval-run3

## Resumen

Poolformer for Retrieval (identificador `lucasmoreau/poolformer-retrieval-run3`) es un prototipo de investigación publicado por el usuario lucasmoreau en Hugging Face, orientado a tareas de recuperación de información (*retrieval*) mediante una arquitectura Poolformer a escala *giant*. El repositorio se presenta explícitamente como un punto de partida experimental: incluye código ejecutable, configuración de arquitectura, receta de entrenamiento por defecto y un checkpoint de inicialización válido para pruebas de humo, pero no un modelo entrenado ni resultados de benchmarks.

La relevancia de esta ficha es acotada: el modelo no ha sido entrenado ni auditado, no declara métricas de rendimiento y su checkpoint no debe interpretarse como un modelo listo para producción. Su interés radica en servir como base reproducible para experimentos de recuperación con arquitecturas sin atención clásica (Poolformer), con una receta documentada (optimizador LAMB, schedule coseno) y una guía de evaluación sugerida sobre Flickr30k.

El tamaño del repositorio es de 0,0 GB y los metadatos del Hub indican 24.832 parámetros en los pesos, lo que sugiere un checkpoint mínimo de inicialización más que un modelo *giant* completo. No se declaran idiomas soportados ni pipeline de inferencia estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Poolformer (escala *giant*), atención de ventana deslizante, fusión por *tensor fusion*, activación swish, normalización RMSNorm |
| Parámetros totales | 24.832 (según metadatos del Hub; no disponible el desglose por capas) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (checkpoint de inicialización) |

## Arquitectura y entrenamiento

La arquitectura declarada es Poolformer, un diseño que sustituye la autoatención clásica por operaciones de *pooling* como mecanismo de mezcla de tokens. La model card añade atención de ventana deslizante, fusión mediante *tensor fusion*, activación swish y normalización RMSNorm, y etiqueta la configuración como escala *giant*. No se documenta el número de capas, dimensiones ocultas ni el mecanismo exacto de la atención de ventana deslizante en el repositorio.

No hay evidencia de entrenamiento completado. La receta por defecto usa el optimizador LAMB con un schedule coseno, pero el propio autor advierte que son valores iniciales del script y no prueba de una ejecución finalizada. El checkpoint `model.safetensors` se describe como inicialización válida para pruebas de humo, no como checkpoint entrenado. No se mencionan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO. La evaluación sugerida por el autor es Flickr30k con al menos tres semillas y una línea base de capacidad equivalente.

## Capacidades

- Recuperación de información (*retrieval*) como tarea objetivo declarada, con evaluación sugerida sobre Flickr30k.
- Generación de texto: no disponible; el modelo está orientado a recuperación, no a generación.
- Razonamiento, código y matemáticas: no disponibles.
- Visión: la tarea de recuperación sobre Flickr30k sugiere un escenario multimodal texto-imagen, aunque la model card no detalla la arquitectura de codificación visual.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: no disponibles; el repositorio no menciona modo *thinking*, audio ni otras modalidades.

## Casos de uso

- Pruebas de humo de la implementación: ejecutar `python predict.py --help` y el bloque `__main__` del script para verificar que la arquitectura Poolformer carga y produce salidas coherentes antes de invertir en entrenamiento.
- Investigación en arquitecturas sin autoatención: usar el prototipo como línea base para comparar Poolformer frente a transformers clásicos en tareas de recuperación con el mismo presupuesto de datos y ajuste, tal como recomienda el autor.
- Reproducción de experimentos de retrieval: partir de `training_args.json` (LAMB con schedule coseno) y entrenar sobre Flickr30k con al menos tres semillas para obtener métricas comparables.
- Estudio de mecanismos de fusión: analizar el efecto de *tensor fusion* y atención de ventana deslizante en la calidad de los embeddings de recuperación.
- Evaluación de robustez y transferencia de dominio: el autor señala que el checkpoint no ha sido auditado en robustez, equidad ni transferencia, por lo que el prototipo sirve como objeto de estudio para esas dimensiones.
- Base para adaptadores personalizados: al ser una implementación propia, requiere un adaptador explícito para APIs de carga automática; útil para equipos que quieran integrar el modelo en pipelines propios de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card declara explícitamente que no se reclama ninguna puntuación de benchmark y que el checkpoint incluido no es un modelo entrenado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 24.832 parámetros en los pesos, el checkpoint de inicialización es mínimo y cabe en cualquier GPU consumer, pero no representa el coste de un modelo *giant* entrenado.
- GPU recomendadas: no disponibles; para un hipotético modelo *giant* completo se requerirían GPUs de datacenter (A100, H100) o varias consumer de gama alta, pero no hay dato confirmado.
- Cabe en GPU consumer: sí, el checkpoint de inicialización cabe en cualquier GPU consumer; el modelo entrenado no está disponible.
- Opciones de despliegue: no hay soporte estándar en vLLM, llama.cpp, Ollama ni TGI; la model card indica que, al ser una implementación personalizada, las APIs de carga automática requieren un adaptador explícito. El punto de entrada documentado es `predict.py`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (retrieval con arquitecturas Poolformer o alternativas sin atención) en la información disponible. El propio autor sugiere incluir una línea base de capacidad equivalente en futuras evaluaciones, pero no la identifica.

## Limitaciones y advertencias

- El checkpoint `model.safetensors` es una inicialización para pruebas de humo, no un modelo entrenado; no debe usarse en producción.
- No hay resultados de benchmarks ni métricas de rendimiento publicadas.
- No ha sido auditado en robustez, equidad ni transferencia de dominio, según la model card.
- No se declaran idiomas soportados ni longitud de contexto.
- La implementación es personalizada y no es compatible con APIs de carga automática sin un adaptador explícito.
- La licencia BSD-3-Clause permite uso comercial, pero el autor advierte de revisar por separado los términos de los datos externos utilizados con el repositorio.
- El tamaño de pesos declarado (24.832 parámetros) es inconsistente con la escala *giant* anunciada; conviene verificar la configuración antes de asumir capacidades.
- El repositorio tiene 0 descargas y 0 *likes*, sin evidencia de uso o validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/lucasmoreau/poolformer-retrieval-run3
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
