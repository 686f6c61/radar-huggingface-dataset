# fedegr/zl3

## Resumen

Zils d3-lite Calibrated Decision Body (5-Fold Convex Soup) es un ajuste fino publicado por el usuario fedegr sobre el modelo base Qwen/Qwen3.5-0.8B, con 852.985.920 parametros totales y un repositorio de 1,7 GB en formato safetensors. Se distribuye con licencia Apache 2.0 y la model card lo etiqueta como un "decision-model" construido mediante un "model soup" convolve de cinco pliegues (5-fold convex soup) sobre una base semanal.

El modelo resuelve, segun su propia descripcion, la calibracion de un cuerpo de decision (`d3-lite`) mediante la media convexa de cinco variantes de ajuste fino, una tecnica habitual para mejorar la estabilidad y reducir la varianza del modelo sin incrementar el coste de inferencia. Su relevancia radica en que hereda la arquitectura y el tamano de un modelo pequeno de 0,8B, lo que permite inferencia en GPU de consumo y despliegue en entornos con recursos limitados.

No se dispone de informacion sobre la longitud de contexto, los idiomas soportados ni los datos de entrenamiento empleados, por lo que esas especificaciones aparecen como "no disponible" en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-0.8B (detalle exacto no disponible) |
| Parametros totales | 852.985.920 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican variantes GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura no se detalla en la model card; el modelo es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B, de 852.985.920 parametros. La tecnica de entrenamiento declarada es un "5-fold convex soup": se combinan de forma convexa los pesos de cinco ajustes finos independientes (pliegues) para obtener un unico modelo calibrado. Este procedimiento suele aplicarse a partir de una base semanal ("weekly soup base") y busca reducir la varianza entre ejecuciones y mejorar la calibracion de las decisiones del modelo.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y tareas de decision calibrada, segun la etiqueta "decision-model" de la model card.
- Herencia de las capacidades del modelo base Qwen/Qwen3.5-0.8B, aunque no se documentan de forma explicita.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no declarados en el Hub).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Clasificacion y decisiones binarias o multiclase en pipelines de datos: el modelo puede utilizarse como clasificador ligero para etiquetar registros en lotes, aprovechando su tamano de 0,8B para procesar volumen alto en una sola GPU.
- Filtrado de contenido en tiempo real: su reducido tamano permite desplegarlo detras de una API para descartar o priorizar solicitudes antes de enviarlas a modelos mayores, reduciendo coste por peticion.
- Enrutamiento de consultas (router): como "decision body", puede decidir si una consulta debe resolverse con un modelo pequeno o escalarse a uno mayor, integrandose en un sistema de cascada.
- Evaluacion de respuestas en pipelines de anotacion: el modelo puede puntuar o clasificar la calidad de respuestas generadas por otros modelos en procesos de revision automatica.
- Prototipado rapido en entornos de desarrollo: al caber en GPU de consumo y tener licencia Apache 2.0, sirve para validar flujos de inferencia y agentes antes de migrar a modelos de mayor escala.
- Inferencia en el borde o en maquinas sin acelerador dedicado: con cuantizacion (si se genera en el futuro) o en CPU, puede ejecutar tareas de decision en entornos con recursos muy limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,7 GB de pesos, mas el overhead de KV cache y activaciones (estimacion orientativa no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; no se especifican modelos concretos en la documentacion.
- GPU de consumo: cabe en tarjetas como RTX 3060, RTX 4060 o superiores; tambien en GPU integradas con memoria compartida si se cuantiza.
- Opciones de despliegue: no se documentan; al estar en safetensors, es compatible con frameworks estandar como Transformers, vLLM o TGI, aunque no hay configuracion publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| fedegr/zl3 | 852.985.920 | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8B (aproximado) | No disponible | No disponible | Hugging Face |
| No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento del modelo ni de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero al derivar de Qwen/Qwen3.5-0.8B hereda los sesgos del modelo base, no evaluados en esta ficha.
- Riesgo de alucinacion: no evaluado; al ser un modelo de 0,8B orientado a decisiones, no se recomienda su uso en tareas generativas abiertas sin validacion.
- Limitaciones de contexto e idioma: no disponibles; no se declaran idiomas soportados ni ventana de contexto.
- Licencia Apache 2.0 permite uso comercial, pero el autor no publica terminos adicionales ni garantias.
- El modelo tiene 0 descargas y 0 likes en el Hub y fue creado y actualizado el mismo dia (2026-12-30), por lo que no existe validacion comunitaria ni evaluaciones independientes.
- No se publican variantes cuantizadas ni configuracion de despliegue, lo que anade incertidumbre a la puesta en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/fedegr/zl3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
