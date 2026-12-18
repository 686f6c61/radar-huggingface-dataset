# k2master/zils-mini-w51-numeric-v1

## Resumen

`k2master/zils-mini-w51-numeric-v1` es un fine-tune de tipo LoRA sobre atención publicado por el usuario k2master en Hugging Face. Según la model card, parte de un "z3-mini week-51 soup" oficial y se ha entrenado con decisiones generadas y ejemplos del dataset BANKING77 de PolyAI (CC BY 4.0), orientado a tareas de decisión numérica en el dominio bancario.

El repositorio contiene pesos en formato safetensors con 4.539.265.536 parámetros totales según los metadatos del Hub y un tamaño aproximado de 9,1 GB. La licencia declarada es Apache 2.0. No se especifican idiomas soportados, pipeline ni detalles de arquitectura más allá de la mención a "Attention LoRA".

La relevancia de esta ficha es limitada: se trata de un modelo con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentación técnica detallada. Se documenta tal como aparece en la información disponible, marcando explícitamente los datos ausentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptación Attention LoRA (base: z3-mini week-51 soup); detalles no disponibles |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card indica únicamente que se trata de un fine-tune con "Attention LoRA" derivado de un "z3-mini week-51 soup" oficial. No se detalla la arquitectura interna del modelo base (número de capas, dimensiones, mecanismo de atención, uso de MoE o SSM), ni el número de tokens de entrenamiento, ni la composición completa del dataset.

Los datos de entrenamiento mencionados son decisiones generadas (de origen no especificado) y ejemplos del dataset BANKING77 de PolyAI, publicado bajo CC BY 4.0. No se indica si hubo fases de RLHF, DPO o ajuste supervisado adicional, ni hiperparámetros del LoRA (rango, alpha, módulos objetivo).

## Capacidades

- Fine-tune orientado a tareas de decisión numérica, presumiblemente clasificación o selección de intenciones en el dominio bancario (BANKING77).
- No se documentan capacidades de generación de texto general, razonamiento, código o matemáticas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles.

## Casos de uso

- Clasificación de intenciones bancarias: el modelo se ha entrenado con BANKING77, un dataset de 77 intenciones de atención al cliente bancaria, por lo que su uso más directo es etiquetar consultas de usuarios en una de esas categorías.
- Enrutamiento de tickets de soporte: en un sistema de atención al cliente, el modelo podría asignar cada consulta entrante a la cola o departamento correspondiente según la intención detectada.
- Filtrado previo en pipelines de chatbot: como etapa de clasificación antes de invocar un modelo generativo mayor, reduciendo coste computacional al decidir la ruta de respuesta.
- Análisis de encuestas o feedback: categorizar comentarios de clientes bancarios en las 77 intenciones de BANKING77 para agregar métricas por tipo de incidencia.
- Evaluación de modelos de decisión: servir como baseline fine-tuneado para comparar contra clasificadores genéricos en tareas de intención numérica.
- Experimentación académica: reproducir o extender el fine-tune con Attention LoRA sobre el modelo base z3-mini week-51, dado que la licencia Apache 2.0 permite uso y modificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.539 millones de parámetros, en fp16 se requieren aproximadamente 9 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits, alrededor de 4,5 GB; en 4 bits, unos 2,3 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: no disponibles en la documentación. Por tamaño, cabría en GPUs consumer de gama alta (RTX 3090/4090 con 24 GB) en fp16, y en GPUs de 8-12 GB con cuantización.
- Cabe en GPU consumer: sí, previsiblemente, con cuantización; en fp16 requiere al menos 12-16 GB de VRAM.
- Opciones de despliegue: no documentadas. Al estar en safetensors, sería compatible con frameworks estándar (transformers, vLLM, TGI) siempre que la arquitectura base sea soportada, lo cual no se especifica.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica el modelo base con suficiente detalle ("z3-mini week-51 soup") ni ofrece benchmarks que permitan comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con BANKING77, heredará los sesgos del dataset y del modelo base.
- Riesgo de alucinación: no evaluado; en tareas de clasificación el riesgo se traduce en etiquetas incorrectas, especialmente en intenciones poco representadas.
- Limitaciones de contexto o idioma: no se declara longitud de contexto ni idiomas soportados; BANKING77 está en inglés, por lo que el rendimiento en castellano es incierto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el dataset BANKING77 es CC BY 4.0 y requiere atribución; conviene verificar obligaciones de atribución en despliegues comerciales.
- Caveats para producción: el modelo tiene cero descargas y cero likes, sin documentación de evaluación ni pipeline declarado; no se recomienda su uso en producción sin validación propia. La model card es mínima y no especifica hiperparámetros, arquitectura base exacta ni proceso de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/k2master/zils-mini-w51-numeric-v1
- Dataset BANKING77 (PolyAI): https://huggingface.co/datasets/PolyAI/banking77
