# 201STS102/STS_B_V7

## Resumen

STS_B_V7 es un ajuste fino de un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el usuario 201STS102. Parte del modelo base `bayliner1980/Qwen3.5-0.8B-MoE-A0.6B`, un MoE de aproximadamente 755 millones de parametros totales y unos 600 millones de parametros activos por token, segun se deduce de la nomenclatura. El modelo se ha entrenado en local y se ha publicado automaticamente tras superar un examen fijo de 120 preguntas del propio proyecto, obteniendo un 67,67% de acierto.

La propuesta del modelo no es competir como asistente general, sino especializarse en tareas verificables y acotadas: aritmetica, conversion de unidades, seguimiento de formato, instrucciones sencillas y conocimiento basico. Su relevancia actual reside en la tendencia hacia modelos pequenos y eficientes desplegables en hardware modesto, con licencia Apache 2.0 y soporte para espanol e ingles.

La ficha se basa exclusivamente en la informacion disponible en Hugging Face y en la model card. Los datos de arquitectura detallada, composicion del dataset de entrenamiento y benchmarks estandarizados no estan publicados, por lo que se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo mezcla de expertos (MoE), segun el modelo base qwen3_5_moe_text |
| Parametros totales | 755.465.024 |
| Parametros activos | aproximadamente 0.6B (segun nomenclatura del modelo base; no confirmado en detalle) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye pesos en safetensors y GGUF) |
| Idiomas soportados | espanol, ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base `bayliner1980/Qwen3.5-0.8B-MoE-A0.6B`, un transformer con capas de mezcla de expertos y aproximadamente 755 millones de parametros totales. La nomenclatura del modelo base sugiere unos 600 millones de parametros activos por token, aunque no se detalla el numero de expertos, el mecanismo de enrutamiento ni la dimension de las capas en la informacion proporcionada.

El entrenamiento se realizo en local a partir del modelo base, con el objetivo declarado de mejorar en un examen fijo de 120 preguntas del proyecto STS_B. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF, DPO u otra fase de alineamiento, ni si se aplicaron tecnicas como decodificacion especulativa o atencion lineal. La publicacion es automatica tras superar el umbral de mejora respecto a la version anterior, STS_B_V6.

## Capacidades

- Generacion de texto conversacional en espanol e ingles.
- Aritmetica basica y operaciones verificables (68,1% en la categoria de aritmetica del examen interno).
- Conversion y manejo de unidades (75,0% en la categoria de unidades).
- Seguimiento de formato estructurado (100,0% en la categoria de formato).
- Respuesta a conocimiento basico (100,0% en la categoria de conocimiento).
- Seguimiento de instrucciones sencillas (55,6% en la categoria de instrucciones).
- Razonamiento simbolico basico (70,8% en la categoria de simbolos).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Validacion de aritmetica en formularios: el modelo puede comprobar sumas, restas y operaciones sencillas en flujos de entrada de datos, dado su rendimiento del 68,1% en aritmetica del examen interno.
- Conversion de unidades en herramientas de ingenieria: util para transformar magnitudes (longitud, masa, temperatura) en asistentes internos, con un 75,0% de acierto en esa categoria.
- Generacion de respuestas con formato fijo: al obtener un 100% en la categoria de formato, es adecuado para producir salidas JSON, listas o plantillas en pipelines automatizados.
- Clasificacion y respuesta a preguntas de conocimiento basico: con un 100% en conocimiento del examen, puede emplearse en FAQ internas o bases de conocimiento acotadas.
- Prototipado rapido en entornos con recursos limitados: sus 755 millones de parametros totales permiten desplegarlo en una sola GPU de consumo o incluso en CPU con cuantizacion GGUF.
- Experimentacion academica en espanol: sirve como base para estudiar ajuste fino de MoE pequenos en castellano, dado que la licencia Apache 2.0 permite uso comercial y modificacion.
- Filtrado y normalizacion de texto en pipelines de datos: su capacidad de seguir formato e instrucciones sencillas lo hace util para tareas de limpieza y etiquetado semiautomatico.

## Benchmarks y rendimiento

Los unicos datos disponibles son los del examen interno del proyecto (120 preguntas), no comparables con benchmarks estandarizados como MMLU o GSM8K.

| Categoria | Puntuacion |
|---|---|
| Aritmetica | 68,1% |
| Conocimiento | 100,0% |
| Formato | 100,0% |
| Instrucciones | 55,6% |
| Logica | 14,3% |
| Simbolos | 70,8% |
| Unidades | 75,0% |
| Total (120 preguntas) | 67,67% |

No se han publicado resultados de benchmarks estandarizados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,5 GB para los 755 millones de parametros, mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: en torno a 0,8-1 GB.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4): en torno a 0,5-0,7 GB.
- Cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en GPUs integradas con suficiente memoria compartida.
- Despliegue posible con transformers, llama.cpp, Ollama (a partir del GGUF) y servidores compatibles con la API de endpoints.
- No se dispone de datos de latencia ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| STS_B_V7 | 755M (MoE, ~0.6B activos) | no disponible | Apache 2.0 | Ajuste fino especializado en tareas verificables, es/en |
| Qwen2.5-0.5B | 494M | 32K | Apache 2.0 | Modelo denso generalista de Alibaba, ampliamente usado como base |
| Qwen2.5-1.5B | 1.54B | 32K | Apache 2.0 | Version densa superior en capacidad general |
| SmolLM2-1.7B | 1.7B | 8K | Apache 2.0 | Modelo pequeno de Hugging Face, orientado a eficiencia |

La comparacion con benchmarks estandarizados no esta disponible, ya que STS_B_V7 solo publica resultados de su examen interno. El modelo base Qwen3.5-0.8B-MoE-A0.6B no dispone de ficha publica verificable en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo pequeno y especializado: el propio autor indica que no es un asistente general.
- Rendimiento bajo en logica (14,3%) e instrucciones (55,6%), lo que limita su uso en tareas de razonamiento complejo o instrucciones encadenadas.
- Riesgo elevado de alucinacion en conocimiento abierto, pese al 100% en la categoria de conocimiento del examen interno, que probablemente cubre un conjunto acotado de preguntas.
- Solo soporta espanol e ingles; no se documenta cobertura multilingue adicional.
- Longitud de contexto no especificada, lo que impide garantizar conversaciones multi-turno largas.
- Sin datos publicados sobre sesgos, composicion del dataset ni proceso de alineamiento.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de evaluaciones independientes desaconseja su despliegue en produccion sin validacion previa.
- El modelo se publica de forma automatica tras superar un examen interno, sin revision humana documentada.

## Enlaces

- Hugging Face: https://huggingface.co/201STS102/STS_B_V7
- Modelo base: https://huggingface.co/bayliner1980/Qwen3.5-0.8B-MoE-A0.6B
