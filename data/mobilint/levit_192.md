# mobilint/LeViT_192

## Resumen

LeViT_192 es una reproducción empaquetada del modelo de clasificación de imágenes LeViT-192, publicada por mobilint en Hugging Face bajo licencia Apache 2.0. No se trata de los pesos originales en safetensors, sino de una compilación al formato propietario MXQ (MXQv7) generada con qbcompiler 1.4.0 y destinada a ejecutarse con qbruntime 1.5.0 sobre el hardware y runtime de mobilint. El modelo original LeViT (Light Vision Transformer) es una arquitectura híbrida convolucional-transformer diseñada para inferencia de alta velocidad en clasificación de imágenes, y esta ficha describe la variante empaquetada por mobilint.

El repositorio contiene únicamente el artefacto compilado (16.994.397 bytes, aproximadamente 17 MB), lo que sugiere un modelo de tamaño contenido orientado a despliegue eficiente. La model card reporta una evaluación sobre ImageNet con 50.000 muestras, obteniendo un top-1 de 0,79558 y un top-5 de 0,94628 en modo de inferencia asíncrono con qbruntime 1.5.0. La retención de precisión top-1 respecto al modelo de referencia es del 99,61 %, lo que indica una pérdida mínima por la cuantización implícita en el proceso de compilación.

La relevancia de esta publicación es acotada pero específica: sirve como artefacto reproducible y verificable (con SHA-256 publicado) para quienes despliegan clasificación de imágenes en la pila de mobilint, no como sustituto de los pesos originales de LeViT para uso general en PyTorch o en otros runtimes. El modelo soporta los modos de núcleo `single`, `multi`, `global4` y `global8`, y solo se midió el modo de núcleo evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LeViT (Light Vision Transformer), variante 192; empaquetado MXQ |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible (formato compilado MXQv7; cuantizacion implicita en qbcompiler) |
| Idiomas soportados | no disponible (tarea de vision, sin salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQ (MXQv7), compilado con qbcompiler 1.4.0 |
| Variante | c0923-base |
| Tamano del artefacto | 16.994.397 bytes (~17 MB) |
| SHA-256 | 99dd5e8a6c8cce99c06fe223125486c50bd23447ef4331e854bb8257f9911024 |
| Runtime de evaluacion | qbruntime 1.5.0, modo async |
| Modos de nucleo soportados | single, multi, global4, global8 |

## Arquitectura y entrenamiento

LeViT es una arquitectura de vision transformer ligera que combina etapas convolucionales para la extraccion inicial de caracteristicas con bloques de atencion tipo transformer, con el objetivo de maximizar la velocidad de inferencia manteniendo una precision competitiva en clasificacion de imagenes. La variante 192 hace referencia a la configuracion de dimensiones del modelo dentro de la familia LeViT. Esta ficha no dispone de informacion sobre el numero exacto de parametros, la composicion del dataset de entrenamiento original ni si se aplicaron tecnicas de destilacion o ajuste fino, ya que la model card solo documenta el proceso de compilacion y evaluacion.

El artefacto publicado no incluye el entrenamiento original: se trata de una reproduccion compilada desde el directorio de arXiv del proyecto mobilint (`mblt-model-arxiv`) mediante qbcompiler 1.4.0 en la imagen `mobilint/qbcompiler:1.4-cuda12.8.1-ubuntu22.04`, con el esquema de inferencia `all`. La innovacion tecnica destacable es el propio pipeline de compilacion y cuantizacion a MXQv7, que permite ejecutar el modelo con qbruntime en modos de nucleo `single`, `multi`, `global4` y `global8`, y que conserva el 99,61 % de la precision top-1 del modelo de referencia.

## Capacidades

- Clasificacion de imagenes: prediccion de clase unica sobre imagenes de entrada, evaluada en ImageNet con 50.000 muestras.
- Inferencia en modo asincrono (`async`) mediante qbruntime 1.5.0.
- Soporte de multiples modos de nucleo: `single`, `multi`, `global4` y `global8`, seleccionables segun el despliegue.
- Verificacion de integridad del artefacto mediante SHA-256 publicado.
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes, vision generativa, audio ni capacidades multilingues de texto: es un clasificador de imagenes puro.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificacion de imagenes en produccion sobre la pila de mobilint: el artefacto MXQ se carga directamente con qbruntime 1.5.0 y ejecuta inferencia asincrona, lo que permite integrarlo en servicios de vision ya desplegados en ese runtime sin conversion adicional.
- Moderacion de contenido visual: clasificar imagenes entrantes en categorias predefinidas de ImageNet como paso previo a filtros o revision manual, aprovechando el top-5 de 0,94628 para recuperar candidatos.
- Etiquetado automatico de catalogos de producto: usar la prediccion top-1 (0,79558) para asignar categorias gruesas a imagenes de inventario y reducir el trabajo manual de clasificacion.
- Preprocesado en pipelines de vision por computador: emplear LeViT_192 como extractor o clasificador inicial de bajo coste (artefacto de ~17 MB) antes de modelos mas pesados, seleccionando los modos `global4` o `global8` para ajustar el compromiso precision/latencia.
- Verificacion de integridad en despliegues regulados: comprobar el SHA-256 del archivo `.mxq` contra el valor publicado y contra `aries-rb/metadata.json` antes de cargar el modelo en entornos con requisitos de trazabilidad.
- Reproducibilidad de evaluacion: replicar la medicion sobre ImageNet con las identidades de anotaciones y lista de muestras publicadas (`annotation_sha256` y `sample_list_sha256`) para auditar la retencion de precision del 99,61 %.
- Investigacion sobre cuantizacion: comparar el comportamiento de los distintos modos de nucleo (`single`, `multi`, `global4`, `global8`) sobre el mismo artefacto para estudiar el impacto en precision y latencia.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ImageNet (50.000 muestras) | Top-1 accuracy | 0,79558 |
| ImageNet (50.000 muestras) | Top-5 accuracy | 0,94628 |
| ImageNet (50.000 muestras) | Retencion top-1 vs. referencia | 99,61435404302205 % |

Evaluacion realizada con qbruntime 1.5.0 en modo `async`, imagen `1.4-cpu-ubuntu22.04`, con auditoria de identidad verificada (`identity_audit: verified`). Solo se midio el modo de nucleo evaluado. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto ocupa ~17 MB, pero la model card no especifica requisitos de memoria del runtime.
- GPU recomendadas: no disponible. La compilacion se realizo en una imagen con CUDA 12.8.1, lo que sugiere soporte de GPU NVIDIA, pero no se detallan modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: qbruntime 1.5.0 (unico runtime documentado). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se documenta el modo de inferencia `async`.
- Nota de compatibilidad: `mblt-model-zoo` version 2.12 o inferior debe fijar una revision anterior, ya que el directorio legacy `aries/` fue eliminado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LeViT_192 (mobilint, MXQ) | no disponible | no aplica | 0,79558 | Apache 2.0 | Hugging Face (artefacto MXQ) |
| LeViT original (Facebook Research) | no disponible en esta ficha | no aplica | no disponible | no disponible en esta ficha | no disponible en esta ficha |
| Otros clasificadores de imagen | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa rigurosa con alternativas de la misma categoria. Se recomienda consultar la publicacion original de LeViT para comparaciones con otros clasificadores.

## Limitaciones y advertencias

- El repositorio contiene exclusivamente el artefacto compilado MXQv7; no incluye pesos en safetensors ni el modelo original, por lo que no es utilizable fuera de qbruntime 1.5.0.
- Solo se evaluo un modo de nucleo; el rendimiento en `single`, `multi`, `global4` y `global8` de forma individual no esta documentado.
- El modelo es un clasificador de imagenes: no genera texto, no soporta tool calling, agentes ni capacidades multilingues.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea (top-1 de 0,79558 implica aproximadamente un 20 % de error en ImageNet).
- Sesgos conocidos: no documentados en la model card; al entrenarse sobre ImageNet, es previsible que herede los sesgos de ese dataset, pero no se aportan datos al respecto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el artefacto depende de qbcompiler y qbruntime de mobilint, cuyas condiciones de uso no se detallan en la model card.
- Compatibilidad: `mblt-model-zoo` version 2.12 o inferior requiere fijar una revision anterior; el directorio legacy `aries/` fue eliminado.
- `aries-rb/best_result.json` contiene valores de build legacy y se conserva solo para los valores por defecto de compilacion de `mblt-vision-python`; no debe usarse como referencia de rendimiento actual.
- No se especifican requisitos de hardware, latencia ni throughput, lo que dificulta planificar un despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/LeViT_192
- Directorio arXiv del proyecto (modelo): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/LeViT_192
- Repositorio del proyecto: https://github.com/mobilint/mblt-model-arxiv
