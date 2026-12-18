# 201STS102/STS_B_V2

## Resumen

STS_B_V2 es un modelo de lenguaje de 755 millones de parametros (755.465.024 segun los metadatos del Hub) desarrollado por el usuario 201STS102. Se trata de un ajuste fino de `bayliner1980/Qwen3.5-0.8B-MoE-A0.6B`, un modelo base de arquitectura MoE (Mixture of Experts) de la familia Qwen3.5, entrenado en local y publicado automaticamente tras superar un examen fijo del proyecto.

El modelo esta orientado a tareas verificables (aritmetica, unidades, instrucciones, formato y conocimiento basico) y no a ser un asistente general. Su relevancia radica en que ejemplifica el ajuste fino de modelos MoE pequenos para dominios concretos con evaluacion reproducible, lo que permite desplegarlo en hardware muy modesto.

La ficha se basa exclusivamente en la informacion disponible en el Hub y en la model card del autor; muchos datos tecnicos (tokens de entrenamiento, contexto, etc.) no estan publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) basada en Qwen3.5 (`qwen3_5_moe_text`) |
| Parametros totales | 755.465.024 (755,5 M) |
| Parametros activos | no disponible (el nombre del modelo base sugiere ~0,6B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors y GGUF (segun tags del Hub) |
| Idiomas soportados | es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base `bayliner1980/Qwen3.5-0.8B-MoE-A0.6B`, que pertenece a la familia Qwen3.5 en su variante MoE de texto (`qwen3_5_moe_text`). Se trata, por tanto, de un transformer con capas de mezcla de expertos, con 755,5 millones de parametros totales y un tamano de repo de 2,1 GB.

El autor indica que STS_B_V2 se entreno en local y se publico automaticamente tras mejorar en el examen fijo del proyecto respecto a la version anterior STS_B_V1. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en espanol e ingles.
- Aritmetica basica (60,5% en el examen fijo del proyecto).
- Conocimiento basico (92,9%).
- Cumplimiento de formato (100,0%).
- Manejo de unidades (65,0%).
- Seguimiento de instrucciones (38,9%, limitado).
- Razonamiento logico (23,8%, limitado).
- Manipulacion de simbolos (20,8%, limitada).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Validacion de formato en pipelines de datos: el modelo obtiene un 100% en la categoria de formato del examen fijo, por lo que puede usarse para comprobar que salidas generadas cumplen una plantilla o esquema antes de pasar a etapas posteriores.
- Extraccion y normalizacion de unidades: con un 65% en unidades, es util como primer filtro en tareas de conversion o deteccion de magnitudes en textos tecnicos en espanol e ingles.
- Prototipado de asistentes conversacionales en espanol: al estar ajustado para es/en y caber en hardware modesto, sirve para pruebas rapidas de dialogo multi-turno en entornos de desarrollo.
- Clasificacion y respuesta a preguntas de conocimiento basico: el 92,9% en conocimiento lo hace adecuado para tareas de recuperacion simple donde no se requiera razonamiento complejo.
- Evaluacion comparativa de ajustes finos: al publicarse con puntuaciones de examen fijo y de parafrasis (56,67% y 59,17%), puede servir como referencia en experimentos de ajuste de modelos MoE pequenos.
- Despliegue en entornos con recursos limitados: gracias a los formatos GGUF y safetensors y a sus 755 M de parametros, es viable en CPU o GPU de gama baja para tareas de formato y aritmetica.
- Generacion de variaciones de parafrasis: el examen de parafrasis (59,17%) indica cierta capacidad en reescritura, util para aumento de datos en espanol.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (examen propio del proyecto, no benchmarks estandar):

| Evaluacion | Resultado |
|---|---|
| Examen fijo | 56,67% |
| Examen de parafrasis | 59,17% |
| Aritmetica | 60,5% |
| Conocimiento | 92,9% |
| Formato | 100,0% |
| Instrucciones | 38,9% |
| Logica | 23,8% |
| Simbolos | 20,8% |
| Unidades | 65,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 755 M de parametros, en fp16 rondaria ~1,5 GB de pesos y en cuantizacion 4-bit ~0,4-0,5 GB, mas overhead de contexto.
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en GPU consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM en cuantizacion.
- Opciones de despliegue: transformers (segun la model card), llama.cpp/Ollama a traves del formato GGUF incluido en los tags; vLLM y TGI no estan confirmados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| STS_B_V2 | 755,5 M | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Modelo base Qwen3.5-0.8B-MoE-A0.6B | ~0,8 B (MoE) | no disponible | no disponible | Hugging Face |
| STS_B_V1 (version anterior) | no disponible | no disponible | no disponible | referenciado en la model card |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El propio autor advierte de que no es un asistente general: esta entrenado para tareas verificables concretas.
- Rendimiento bajo en logica (23,8%), simbolos (20,8%) e instrucciones (38,9%), lo que limita su uso en tareas de razonamiento o agentes.
- Riesgo de alucinacion no evaluado en la informacion disponible; en conocimiento basico el examen propio da 92,9%, pero no hay validacion externa.
- Contexto maximo no documentado, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Solo espanol e ingles; no se documenta soporte multilingue adicional.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base tiene licencia no disponible en la informacion proporcionada, por lo que conviene verificar la compatibilidad antes de produccion.
- Modelo con 0 descargas y 0 likes en el Hub: sin validacion de la comunidad ni mantenimiento garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/201STS102/STS_B_V2
- Modelo base: https://huggingface.co/bayliner1980/Qwen3.5-0.8B-MoE-A0.6B
