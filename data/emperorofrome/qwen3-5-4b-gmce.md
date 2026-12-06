# emperorofrome/Qwen3.5-4B-GMCE

## Resumen

Qwen3.5-4B-GMCE (GMCoder Efficiency) es un ajuste fino del modelo Qwen3.5-4B de Alibaba Qwen, publicado por el usuario emperorofrome en Hugging Face. El objetivo del ajuste es reducir drásticamente la verbosidad del modo de razonamiento del modelo base: en lugar de generar miles de tokens de pensamiento antes de responder, el modelo aprende a contestar de forma directa y concisa manteniendo el modo thinking activado. El resultado, segun las mediciones del autor, es una reduccion de aproximadamente el 49% en tokens de salida en tareas de codigo, con cero respuestas que agoten el limite de tokens.

El modelo parte de una arquitectura transformer de 4.659.865.088 parametros totales (segun los pesos safetensors del repositorio), con licencia Apache 2.0 y disponibilidad tanto en safetensors como en GGUF (el autor publica una cuantizacion Q8_0). Es relevante para desarrolladores que necesitan un modelo pequeno, barato de ejecutar y con latencia baja en tareas de codigo y razonamiento, donde el coste por token y el agotamiento del contexto son cuellos de botella habituales.

La propuesta no es un modelo de proposito general de altas prestaciones: el propio autor advierte que en terminos absolutos ronda el 51% en sus examenes internos, frente al 76% de GMCoder 9B. Su valor esta en la eficiencia operativa, no en el techo de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5`) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF publicado); safetensors en precision original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-4B base, un transformer de aproximadamente 4,66 mil millones de parametros. El ajuste fino se centra en el comportamiento de generacion durante el modo thinking: la receta "GMCoder Efficiency" ensena al modelo a emitir cadenas de razonamiento mucho mas cortas antes de la respuesta final, manteniendo las etiquetas think activas. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal es de comportamiento, no de arquitectura: el autor reporta que la misma receta aplicada a modelos Qwen3.5 mas pequenos (0.8B y 2B) y a Nanbeige aporto poco, lo que sugiere que la eficacia del ajuste depende del modelo base concreto. El autor insiste en que el modo thinking debe permanecer activado; desactivarlo degrada la calidad de forma notable (aproximadamente 51 frente a 43 en su examen Form B Historical) y provoca invencion de detalles.

## Capacidades

- Generacion de texto y razonamiento en modo thinking con cadenas de pensamiento abreviadas.
- Generacion de codigo en Python con verificacion contra tests ocultos (el autor reporta 45% de tareas superadas en su prueba rapida).
- Razonamiento de multiples pasos con menor consumo de tokens que el modelo base.
- Conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en pipelines de CI/CD: el modelo completa tareas de Python con tests ocultos y, segun el autor, no agota el limite de tokens en ninguna respuesta de su prueba rapida (0% frente al 19% del base), lo que lo hace adecuado para integraciones automatizadas donde un timeout arruina el pipeline.
- Asistentes de codigo en IDE con presupuesto de latencia ajustado: al reducir los tokens medios por respuesta de 2.915 a 1.479, baja el coste por consulta y el tiempo hasta la primera respuesta completa en entornos interactivos.
- Razonamiento por lotes de bajo coste: para clasificacion, extraccion o resumen de codigo en grandes volumenes donde el coste por token domina el presupuesto y no se requiere el techo de calidad de un modelo mayor.
- Despliegue en hardware de gama consumer: con 4,66B de parametros y una cuantizacion Q8_0 publicada, puede ejecutarse en GPU consumer con memoria suficiente mediante llama.cpp u Ollama.
- Prototipado rapido de agentes de codigo: su modo thinking abreviado reduce el numero de iteraciones que agotan contexto en bucles de agente multi-paso.
- Evaluacion comparativa de tecnicas de eficiencia: sirve como referencia para estudiar el efecto de recetas de destilacion de razonamiento sobre modelos de 4B.

## Benchmarks y rendimiento

Datos aportados por el autor (una sola ejecucion por modelo, un unico evaluador ciego a la identidad del modelo; diferencias de pocos puntos son ruido). Modo thinking por defecto, limite de 40k a 60k tokens.

| Prueba | Qwen3.5-4B base | Qwen3.5-4B-GMCE |
|---|---|---|
| Examenes Form B (3 examenes, 275 puntos) - tokens | 109k+ | 21,6k |
| Examenes Form B - resultado | Sin respuesta en 2 de 3 examenes (agoto el limite pensando) | Completo los tres, ~141/275 |
| Prueba rapida de codigo - tokens medios por respuesta | 2.915 | 1.479 (-49%) |
| Prueba rapida de codigo - respuestas que agotan el limite | 19% | 0% |
| Prueba rapida de codigo - tareas superadas | 45% | 45% |
| Form B Historical - puntuacion con thinking on | no disponible | ~51 |
| Form B Historical - puntuacion con thinking off | no disponible | ~43 |

Referencia del autor: GMCoder 9B alcanza aproximadamente el 76% en Form B. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q8_0: aproximadamente 5 GB para los pesos, mas overhead de contexto; en la practica, entre 6 y 8 GB segun longitud de contexto.
- En safetensors a precision original (BF16/FP16): aproximadamente 9,3 GB solo de pesos, mas cache KV; se recomienda al menos 12-16 GB de VRAM.
- GPU recomendadas: RTX 4090, RTX 3090, A100, H100 para despliegues de produccion; RTX 4070/4080 o superiores para uso individual en Q8_0.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas de VRAM usando la cuantizacion Q8_0.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para safetensors; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo reporta reduccion de tokens de salida, no mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-GMCE | 4,66B | no disponible | ~141/275 en Form B; 45% en prueba de codigo | Apache 2.0 | safetensors + GGUF |
| Qwen3.5-4B (base) | 4B (aprox.) | no disponible | No completa 2 de 3 examenes Form B por agotar tokens | Apache 2.0 (segun modelo base) | Hugging Face |
| GMCoder 9B | 9B (aprox.) | no disponible | ~76% en Form B | no disponible | no disponible |

La comparativa se limita a los datos que aporta el autor; no hay resultados de benchmarks publicos independientes para ninguno de los tres modelos en la informacion disponible.

## Limitaciones y advertencias

- El propio autor califica el modelo como "no un coder fuerte en terminos absolutos": ~51% en Form B frente al 76% de GMCoder 9B.
- Los benchmarks son internos, de una sola ejecucion y con un unico evaluador; no deben interpretarse como resultados de leaderboard.
- Desactivar el modo thinking degrada gravemente la calidad (~43 frente a ~51) y provoca invencion de detalles; el modelo debe usarse con thinking activado.
- La receta de eficiencia funciono mal en modelos Qwen3.5 mas pequenos (0.8B, 2B) y en Nanbeige, lo que limita su generalizacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero el autor advierte de invencion de detalles con thinking desactivado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingue.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B.
- El repositorio ocupa 32,1 GB, lo que refleja la presencia de multiples formatos de pesos; conviene descargar solo el archivo GGUF necesario.
- No hay informacion sobre tool calling, contexto maximo ni requisitos de sistema mas alla de lo indicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emperorofrome/Qwen3.5-4B-GMCE
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Grafico de eficiencia citado en la model card: `gmce_chart.png` (incluido en el repositorio del modelo)
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
