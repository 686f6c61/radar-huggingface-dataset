# 201STS102/STS_B_V14

## Resumen

STS_B_V14 es un modelo de lenguaje de pequeno tamano (755 millones de parametros totales) publicado por el usuario 201STS102 en Hugging Face. Se trata de un ajuste fino del modelo `bayliner1980/Qwen3.5-0.8B-MoE-A0.6B`, una variante de arquitectura Mixture of Experts (MoE) de la familia Qwen 3.5 con aproximadamente 0.8 mil millones de parametros totales y 0.6 mil millones activos por token. El modelo se distribuye bajo licencia Apache 2.0 y soporta castellano e ingles.

La relevancia del modelo es acotada y muy especifica: no es un asistente general, sino un modelo entrenado en local para superar un examen fijo de tareas verificables (aritmetica, conversion de unidades, formato, instrucciones y conocimiento basico). El autor reporta una puntuacion global del 75.67% en su examen fijo y un 77.5% en una prueba de parafrasis, con resultados especialmente altos en conocimiento (100%) y formato (100%) y muy bajos en logica (9.5%).

El modelo se publica como una iteracion mas de la familia STS_B (version anterior: STS_B_V11) y esta pensado para evaluaciones controladas y reproducibles, no para despliegues de proposito general. Su tamano reducido y su licencia permisiva lo hacen facil de ejecutar en hardware modesto, pero sus capacidades estan deliberadamente limitadas al dominio de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Qwen 3.5 |
| Parametros totales | 755.465.024 (~0.76 B) |
| Parametros activos | ~0.6 B (segun el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (pesos completos) y GGUF (disponible en el repo) |
| Idiomas soportados | es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base `bayliner1980/Qwen3.5-0.8B-MoE-A0.6B`, un transformer con capas de mezcla de expertos (MoE) en el que solo una fraccion de los parametros (~0.6 B de 0.76 B) se activa por token. Esta configuracion busca reducir el coste computacional de inferencia manteniendo una capacidad de representacion mayor que la de un modelo denso del mismo tamano activo. El identificador de arquitectura en los tags del Hub es `qwen3_5_moe_text`, lo que confirma que se trata de un modelo exclusivamente de texto.

El autor indica que el ajuste se realizo "en local" a partir del modelo base y que la publicacion se automatiza tras superar el examen fijo del proyecto. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o ajuste supervisado. Tampoco se especifican innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). La informacion sobre el proceso de entrenamiento es, por tanto, muy limitada.

## Capacidades

- Generacion de texto conversacional en castellano e ingles.
- Aritmetica basica y operaciones verificables (73.9% en el examen del autor).
- Conversion de unidades (95.0% en el examen del autor).
- Seguimiento de formato e instrucciones estructuradas (100% en formato, 74.1% en instrucciones).
- Conocimiento basico factual (100% en la categoria de conocimiento del examen).
- Manejo de simbolos (70.8% en el examen del autor).
- Razonamiento logico muy limitado (9.5% en el examen del autor).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es solo texto.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion controlada de modelos pequenos: el modelo sirve como referencia reproducible en un examen fijo con categorias definidas (aritmetica, formato, unidades), util para comparar iteraciones de la familia STS_B.
- Conversion de unidades en pipelines de preprocesado: con un 95% de acierto en su examen, puede emplearse para normalizar magnitudes en tareas de extraccion de datos estructurados, siempre con validacion posterior.
- Generacion de respuestas con formato estricto: su 100% en la categoria de formato lo hace adecuado para producir salidas JSON o plantillas fijas en entornos donde la estructura importa mas que el contenido.
- Tareas de conocimiento basico acotado: responde a preguntas factuales sencillas dentro del dominio de entrenamiento, util para prototipos de FAQ o asistentes de dominio cerrado.
- Ajuste fino posterior como base: al ser un MoE pequeno con licencia Apache 2.0, puede servir como punto de partida para fine-tuning en tareas especificas de castellano o ingles con recursos limitados.
- Despliegue en hardware de consumo: su tamano (0.76 B totales, 0.6 B activos) permite ejecutarlo en GPU de gama media o incluso en CPU con cuantizacion GGUF, adecuado para demos locales y pruebas offline.
- Experimentacion con arquitecturas MoE: util en entornos academicos para estudiar el comportamiento de mezclas de expertos a pequena escala sin grandes requisitos de computo.

## Benchmarks y rendimiento

Los unicos datos disponibles son los del examen interno del autor, no comparables con benchmarks estandar (MMLU, HumanEval, GSM8K):

| Categoria | Puntuacion |
|---|---|
| Examen fijo global | 75.67% |
| Examen de parafrasis | 77.5% |
| Aritmetica | 73.9% |
| Conocimiento | 100.0% |
| Formato | 100.0% |
| Instrucciones | 74.1% |
| Logica | 9.5% |
| Simbolos | 70.8% |
| Unidades | 95.0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1.5 GB para los 0.76 B de parametros, mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: ~0.8 GB; en 4 bits (GGUF Q4): ~0.4-0.5 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, GTX 1660) es suficiente; tambien funciona en CPU.
- Cabe holgadamente en GPU de consumo y en placas integradas con suficiente RAM.
- Opciones de despliegue: transformers (referencia del autor), llama.cpp y Ollama mediante los pesos GGUF incluidos en el repo; vLLM y TGI son compatibles con arquitecturas Qwen MoE, aunque no se confirma soporte explicito para esta variante.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| STS_B_V14 | 0.76 B totales / 0.6 B activos | no disponible | Apache 2.0 | Ajuste fino especializado en examen fijo; logica muy debil |
| Qwen3.5-0.8B-MoE-A0.6B (base) | 0.76 B totales / 0.6 B activos | no disponible | no disponible | Modelo base del que deriva STS_B_V14 |
| Qwen2.5-0.5B | 0.5 B densos | 32 K (tipico en la familia) | Apache 2.0 | Alternativa densa de tamano similar, uso general |
| SmolLM2-360M | 0.36 B densos | 8 K (tipico) | Apache 2.0 | Alternativa mas pequena, orientada a uso general |

La comparacion con benchmarks estandar no es posible porque STS_B_V14 no publica resultados en MMLU, HumanEval ni GSM8K. La principal diferencia frente a alternativas de uso general es su especializacion en tareas verificables y su debilidad en logica.

## Limitaciones y advertencias

- El propio autor advierte que no es un asistente general: esta entrenado para tareas verificables y su rendimiento fuera de ese dominio es incierto.
- Razonamiento logico muy limitado (9.5% en el examen del autor), lo que desaconseja su uso en tareas que requieran inferencia deductiva.
- Riesgo elevado de alucinacion en conocimiento fuera del dominio de entrenamiento, pese al 100% en la categoria de conocimiento del examen interno.
- Contexto maximo no documentado; no se recomienda su uso en conversaciones de contexto largo.
- Soporte multilingue limitado a castellano e ingles; no se garantiza calidad en otros idiomas.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias y de documentacion sobre el proceso de entrenamiento exige validacion exhaustiva antes de cualquier despliegue en produccion.
- El modelo base es a su vez un ajuste de un tercero (`bayliner1980`), por lo que la trazabilidad completa del entrenamiento no esta disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/201STS102/STS_B_V14
- Modelo base: https://huggingface.co/bayliner1980/Qwen3.5-0.8B-MoE-A0.6B
- Version anterior de la familia (mencionada en la model card): `STS_B_V11` (no se proporciona URL directa en la informacion disponible)
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
