# 201STS102/STS_B_V5

## Resumen

STS_B_V5 es un modelo de lenguaje de tipo texto generativo publicado por el usuario 201STS102, derivado por ajuste fino del modelo base `bayliner1980/Qwen3.5-0.8B-MoE-A0.6B`, una variante de arquitectura Mixture of Experts (MoE) de la familia Qwen3.5 con 755.465.024 parametros totales. El modelo se distribuye en formatos safetensors y GGUF bajo licencia Apache 2.0, con soporte declarado para castellano e ingles, y esta orientado a tareas verificables de aritmetica, conversion de unidades, formato e instrucciones, no a conversacion general abierta.

La relevancia de esta publicacion es acotada: se trata de un ajuste fino de caracter experimental, entrenado en local por un autor individual y publicado automaticamente tras superar un examen fijo de 120 preguntas con una puntuacion del 62,33%. No cuenta con descargas ni interacciones en el momento de la consulta, y su model card es minima: no documenta el dataset de entrenamiento, el proceso de alineacion ni resultados de benchmarks estandar. Su interes practico reside en ser un ejemplo de modelo MoE pequeno (menos de 800 millones de parametros totales) ejecutable en hardware de consumo y especializado en tareas de verificacion determinista.

Al estar construido sobre una arquitectura MoE con aproximadamente 0,6B de parametros activos por token, el modelo apunta a un compromiso entre capacidad y coste de inferencia. Sin embargo, la ausencia de documentacion tecnica detallada sobre el entrenamiento y la evaluacion limita seriamente su adopcion en produccion sin una validacion independiente previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE), familia Qwen3.5 (etiqueta `qwen3_5_moe_text`) |
| Parametros totales | 755.465.024 |
| Parametros activos | aproximadamente 0,6B (segun el nombre del modelo base: A0.6B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye pesos en safetensors y GGUF) |
| Idiomas soportados | espanol (es), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `bayliner1980/Qwen3.5-0.8B-MoE-A0.6B`: un transformer con capas de mezcla de expertos, con 755 millones de parametros totales y aproximadamente 600 millones activos por token. La etiqueta de pipeline `qwen3_5_moe_text` confirma que se trata de un modelo exclusivamente de texto, sin componentes multimodales. El repositorio ocupa 2,1 GB, coherente con pesos en precision completa o media mas las exportaciones GGUF.

El entrenamiento consistio en un ajuste fino local sobre el modelo base, segun indica la model card, con publicacion automatica condicionada a la mejora en un examen fijo del proyecto de 120 preguntas. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF o DPO, ni hiperparametros. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La informacion sobre el proceso de entrenamiento es, por tanto, insuficiente para reproducirlo.

## Capacidades

- Generacion de texto conversacional basica en espanol e ingles.
- Aritmetica simple: la evaluacion interna reporta un 63,0% de acierto en la categoria de aritmetica.
- Conversion y manejo de unidades: 72,5% en la categoria de unidades.
- Cumplimiento de formato estructurado: 100% en la categoria de formato del examen interno.
- Conocimiento basico: 92,9% en la categoria de conocimiento del examen interno.
- Seguimiento de instrucciones: 50,0% en la categoria de instrucciones, lo que indica una fiabilidad limitada en este aspecto.
- Razonamiento logico y manipulacion de simbolos: rendimiento bajo (19,0% en logica y 45,8% en simbolos).
- Soporte de tool calling o function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponible; el rendimiento en logica sugiere que no es adecuado para ello.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Normalizacion de formatos en pipelines de datos: el 100% de acierto en la categoria de formato del examen interno lo hace util para tareas de reescritura de campos, plantillas y estructuras repetitivas, siempre con validacion posterior.
- Conversion de unidades en herramientas de calculo: con un 72,5% en la categoria de unidades, puede emplearse como primer paso en asistentes de ingenieria o cocina, acompanado de una capa de verificacion determinista.
- Respuestas de conocimiento acotado en un dominio cerrado: el 92,9% en la categoria de conocimiento sugiere utilidad en FAQ o bases de conocimiento restringidas donde las respuestas esten cubiertas por el entrenamiento.
- Prototipado rapido en local: al ser un MoE de menos de 800M de parametros con exportacion GGUF, permite experimentar en portatiles o equipos sin GPU dedicada mediante llama.cpp u Ollama.
- Generacion de texto auxiliar en aplicaciones en espanol: su soporte declarado de espanol lo hace apto para tareas de redaccion corta y plantillas, no para conversacion abierta de larga duracion.
- Filtrado y clasificacion de texto simple: puede usarse como clasificador generativo de bajo coste en entornos con recursos limitados, dado su reducido numero de parametros activos.
- No se recomienda su uso en atencion al cliente automatizada, generacion de codigo en produccion ni razonamiento multi-paso, dado el bajo rendimiento documentado en logica (19,0%) e instrucciones (50,0%).

## Benchmarks y rendimiento

Los unicos datos disponibles provienen del examen interno del proyecto del autor (120 preguntas), no de benchmarks estandar como MMLU, HumanEval o GSM8K.

| Categoria | Puntuacion |
|---|---|
| Aritmetica | 63,0% |
| Conocimiento | 92,9% |
| Formato | 100,0% |
| Instrucciones | 50,0% |
| Logica | 19,0% |
| Simbolos | 45,8% |
| Unidades | 72,5% |
| Total (120 preguntas) | 62,33% |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 755M de parametros totales, en FP16 requiere aproximadamente 1,5 GB de VRAM; en cuantizacion de 8 bits, alrededor de 0,8 GB; en 4 bits, en torno a 0,4-0,5 GB. Estas cifras son estimaciones a partir del numero de parametros, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU mediante llama.cpp.
- Cabe en GPU de consumo: si, en practicamente todas las GPU con al menos 2 GB de VRAM en FP16, y en CPU con cuantizacion GGUF.
- Opciones de despliegue: transformers (formato nativo del repo), llama.cpp y Ollama mediante los ficheros GGUF incluidos; vLLM y TGI son compatibles en teoria con la arquitectura, pero no estan documentados por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| STS_B_V5 | 755M totales / ~0,6B activos | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Ajuste fino experimental con examen interno del 62,33% |
| Qwen3.5-0.8B-MoE-A0.6B (base) | ~0,8B totales / ~0,6B activos | no disponible | no disponible | Hugging Face | Modelo base del que deriva STS_B_V5 |
| Qwen2.5-0.5B | 0,5B | 32K (segun documentacion de Qwen) | Apache 2.0 | Amplia adopcion | Alternativa densa pequena de referencia, con benchmarks publicados |
| SmolLM2-360M | 0,36B | 8K (segun documentacion) | Apache 2.0 | Amplia adopcion | Alternativa aun mas ligera para entornos muy restringidos |

La comparacion con alternativas establecidas es desfavorable en terminos de documentacion y validacion: STS_B_V5 no publica resultados en benchmarks estandar, mientras que los modelos de Qwen y Hugging Face cuentan con evaluaciones reproducibles.

## Limitaciones y advertencias

- Modelo pequeno y especializado: el propio autor indica que no es un asistente general.
- Rendimiento bajo en logica (19,0%) e instrucciones (50,0%), lo que limita su uso en tareas de razonamiento o seguimiento de ordenes complejas.
- Riesgo elevado de alucinacion en conocimiento abierto, ya que no se documenta el dataset de entrenamiento ni el proceso de alineacion.
- Longitud de contexto no documentada: no es posible planificar aplicaciones con ventanas largas sin verificacion previa.
- Sesgos desconocidos: no se ha publicado ninguna evaluacion de sesgos ni de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias y de documentacion tecnica traslada al integrador toda la responsabilidad de validacion.
- Sin descargas ni comunidad: no hay evidencia de uso en produccion ni informes independientes de calidad.
- El examen interno de 120 preguntas es una evaluacion propia del autor, no un benchmark estandar, y no es comparable con resultados de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/201STS102/STS_B_V5
- Modelo base: https://huggingface.co/bayliner1980/Qwen3.5-0.8B-MoE-A0.6B
- Version anterior mencionada: `STS_B_V2` (no se proporciona enlace directo en la informacion disponible)
