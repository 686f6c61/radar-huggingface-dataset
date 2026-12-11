# 201STS102/STS_B_V11

## Resumen

STS_B_V11 es un modelo de lenguaje de tipo texto generativo publicado por el usuario 201STS102, derivado por ajuste fino del modelo base `bayliner1980/Qwen3.5-0.8B-MoE-A0.6B`, una arquitectura Mixture of Experts (MoE) de la familia Qwen 3.5 con aproximadamente 755 millones de parametros totales. El modelo se distribuye bajo licencia Apache 2.0 y esta orientado a tareas verificables de aritmetica, conversion de unidades, seguimiento de instrucciones, formato y conocimiento basico, no a conversacion general abierta. Los idiomas declarados son espanol e ingles.

La relevancia de esta publicacion es acotada: se trata de una iteracion (V11) de un proyecto personal entrenado en local y publicado automaticamente tras superar un examen fijo de 120 preguntas con una puntuacion del 73,67%, superando a la version anterior STS_B_V10. No cuenta con descargas ni interacciones en el momento de la consulta, y su model card es muy escueta. Por tanto, debe evaluarse como un checkpoint experimental de bajo coste computacional, no como un modelo de produccion validado por la comunidad.

El interes tecnico principal reside en su naturaleza MoE de muy baja activacion (etiquetado como A0.6B, es decir, aproximadamente 0,6 mil millones de parametros activos por token), lo que lo hace atractivo para despliegues en hardware modesto. No obstante, la informacion publica sobre composicion del dataset, proceso de entrenamiento y evaluaciones externas es practicamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Qwen 3.5 (`qwen3_5_moe_text`) |
| Parametros totales | 755.465.024 (aprox. 0,76 mil millones) |
| Parametros activos | aprox. 0,6 mil millones (segun nomenclatura A0.6B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (precision original no especificada) y GGUF (cuantizaciones concretas no detalladas) |
| Idiomas soportados | espanol (es), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `bayliner1980/Qwen3.5-0.8B-MoE-A0.6B`, un transformer con capas de mezcla de expertos (MoE) en las que solo se activa una fraccion reducida de parametros por token (del orden de 0,6 mil millones sobre 0,76 totales). Esta configuracion busca reducir el coste de inferencia manteniendo una capacidad de representacion superior a la de un modelo denso del mismo tamano activo. El tag `qwen3_5_moe_text` confirma que se trata de la variante exclusivamente de texto de la familia Qwen 3.5.

El ajuste fino que produce STS_B_V11 se realizo en local sobre el modelo base y se publico de forma automatica tras superar un examen fijo de 120 preguntas. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT supervisado. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. Toda la informacion sobre el proceso de entrenamiento mas alla del resultado del examen es no disponible.

## Capacidades

- Generacion de texto en espanol e ingles, con enfasis en respuestas de formato estructurado.
- Aritmetica basica y operaciones verificables (puntuacion del 69,7% en la categoria aritmetica del examen interno).
- Conversion de unidades (90,0% en la categoria unidades).
- Seguimiento de instrucciones de formato (100,0% en formato, 74,1% en instrucciones).
- Conocimiento basico (100,0% en la categoria conocimiento del examen interno).
- Razonamiento simbolico elemental (79,2% en simbolos).
- Soporte de tool calling / function calling: no disponible en la informacion publicada.
- Capacidades de agente y razonamiento multi-paso: no disponible; el modelo se declara explicitamente no apto como asistente general.
- Capacidades de vision o audio: no disponibles (modelo exclusivamente de texto).
- Modo thinking o etiquetas think: no documentado.

## Casos de uso

- Validacion de pipelines de extraccion de datos: el modelo puede emplearse para comprobar que las salidas de un sistema cumplen un formato fijo (JSON, tablas, campos), dado su 100% en la categoria de formato del examen interno.
- Conversion de unidades en herramientas internas: integrado como funcion de post-proceso para transformar magnitudes (longitudes, masas, temperaturas) en flujos de datos, gracias a su 90% en esa categoria.
- Clasificacion y normalizacion de respuestas cortas: util en tareas de etiquetado donde se requiere una salida concisa y estructurada en espanol o ingles.
- Prototipado de bajo coste en hardware consumer: al ser un MoE de 0,76 mil millones de parametros, sirve para experimentar con arquitecturas MoE en una sola GPU de gama media antes de escalar a modelos mayores.
- Generacion de respuestas de conocimiento basico en dominios acotados: puede usarse como capa de respuesta en asistentes de FAQ cerradas donde el conocimiento este cubierto por el entrenamiento.
- Evaluacion comparativa de checkpoints: util como referencia en experimentos de ajuste fino, ya que el autor publica iteraciones (V10, V11) con puntuaciones de examen comparables.
- Tareas de aritmetica simple en entornos educativos o de calculo auxiliar, siempre con verificacion posterior dado el 69,7% de acierto en esa categoria.

## Benchmarks y rendimiento

Los unicos datos disponibles son los del examen interno fijo del proyecto (120 preguntas), no comparables con benchmarks estandar de la comunidad. Se presentan a continuacion:

| Categoria | Puntuacion |
|---|---|
| Aritmetica | 69,7% |
| Conocimiento | 100,0% |
| Formato | 100,0% |
| Instrucciones | 74,1% |
| Logica | 4,8% |
| Simbolos | 79,2% |
| Unidades | 90,0% |
| Total (120 preguntas) | 73,67% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 755 millones de parametros totales, en precision fp16 el modelo ocupa aproximadamente 1,5 GB de pesos; en cuantizacion de 8 bits, en torno a 0,8 GB; en 4 bits, alrededor de 0,4 GB. La VRAM real debe sumar el overhead de activaciones y cache KV, que depende del contexto (no disponible).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente en cuantizaciones bajas; una RTX 3060, RTX 4060 o superior permite ejecutarlo comodamente en fp16. Para despliegue con mayor concurrencia, una A100 o H100 no es necesaria por tamano, pero puede usarse para servir multiples instancias.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4-8 GB de VRAM.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp u Ollama mediante los pesos GGUF incluidos, y potencialmente vLLM o TGI si la arquitectura MoE del base es compatible (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STS_B_V11 | 755 M | aprox. 0,6 B | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3.5-0.8B-MoE-A0.6B (base) | 755 M | aprox. 0,6 B | no disponible | no disponible en esta ficha | Hugging Face |
| Modelos densos de 0,5-1 B (p. ej. Qwen2.5-0.5B, SmolLM2-1.7B) | 0,5-1,7 B | densos | variable | variable | amplia |

La comparativa con alternativas densas de tamano similar es limitada porque no se dispone de resultados de benchmarks estandar para STS_B_V11 ni para su base. El modelo no tiene descargas ni likes, por lo que no existe validacion externa de su rendimiento frente a alternativas establecidas.

## Limitaciones y advertencias

- Rendimiento muy bajo en logica (4,8%), lo que lo inutiliza para tareas de razonamiento deductivo o multi-paso.
- El propio autor declara que no es un asistente general; usarlo como chatbot abierto producira respuestas de baja calidad.
- Riesgo elevado de alucinacion en dominios no cubiertos por el entrenamiento, dado el tamano reducido y la ausencia de documentacion sobre el dataset.
- Contexto maximo no documentado: no se puede garantizar el comportamiento en conversaciones largas ni en documentos extensos.
- Solo soporta espanol e ingles; no hay evidencia de capacidades multilingues adicionales.
- Sesgos conocidos: no documentados, pero al ser un ajuste fino local sin evaluacion de sesgos, se deben asumir los del modelo base y los del dataset de ajuste.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion externa y de garantias hace desaconsejable su uso en produccion sin validacion propia.
- Sin descargas ni interacciones: no hay evidencia de que el modelo haya sido probado por terceros.
- El examen interno (120 preguntas) es un criterio del propio autor, no un benchmark estandar, y no permite comparacion fiable con otros modelos.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/201STS102/STS_B_V11
- Modelo base: https://huggingface.co/bayliner1980/Qwen3.5-0.8B-MoE-A0.6B
- Version anterior mencionada (STS_B_V10): no disponible como enlace directo en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
