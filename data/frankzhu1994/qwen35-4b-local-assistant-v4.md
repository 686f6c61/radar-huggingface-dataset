# frankzhu1994/qwen35-4b-local-assistant-v4

## Resumen

Qwen3.5-4B Local Assistant v4 es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-4B, desarrollado por frankzhu1994 para la competicion White Circle Halo Competition. Se trata de un adaptador LoRA entrenado por Halo sobre la version fusionada v2 del modelo, cuyo resultado se publica en dos formatos: safetensors en BF16 y un GGUF cuantizado en Q4_K_M. El modelo esta especializado en asistencia conversacional local con enfasis en tool calling y en la decision de cuando invocar herramientas, cuando pedir aclaraciones y cuando rechazar peticiones.

El modelo tiene 4.205.751.296 parametros (aproximadamente 4,2 mil millones) y una arquitectura de transformer de texto puro (etiqueta qwen3_5_text), sin capacidades multimodales. Su relevancia radica en que demuestra mejoras sustanciales en tareas de uso de herramientas (ACEBench y When2Call) respecto al modelo base, manteniendo un tamano que permite ejecucion local en GPU de consumo mediante llama.cpp. El repositorio ocupa 14,0 GB e incluye pesos en safetensors y GGUF.

La licencia es Apache 2.0 y el modelo esta orientado a despliegue local con llama.cpp (version b12907 recomendada por el autor), con soporte de plantillas de chat Jinja y control del modo de razonamiento mediante el parametro enable_thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (etiqueta qwen3_5_text), derivada de Qwen/Qwen3.5-4B |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (safetensors) y Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de texto de aproximadamente 4,2 mil millones de parametros. Sobre la version fusionada v2 se entreno un adaptador LoRA (Halo) que dio lugar a esta version v4, posteriormente fusionada en pesos BF16 y cuantizada a Q4_K_M para su distribucion en GGUF. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

El dataset de entrenamiento asociado es frankzhu1994/local-assistant-sft-v4, un conjunto de datos de ajuste supervisado (SFT) orientado a asistencia local con tool calling. La innovacion principal del modelo no es arquitectonica, sino de comportamiento: el ajuste mejora la precision en la decision de invocar herramientas (When2Call) y el rendimiento global en ACEBench, a costa de un aumento notable de rechazos y llamadas de escalado a la nube en prompts benignos, segun los propios resultados del autor. El modelo soporta un modo de razonamiento controlable mediante la etiqueta de plantilla enable_thinking (documentada en la model card como parametro de plantilla de chat).

## Capacidades

- Generacion de texto conversacional en espanol e ingles (idiomas exactos no disponibles).
- Tool calling y function calling: el modelo puede emitir llamadas a herramientas con nombres y argumentos, y el autor recomienda validar nombres y argumentos en la aplicacion llamante antes de ejecutar.
- Razonamiento multi-paso y uso de agentes: evaluado en ACEBench (1.700 items) y When2Call (600 items), con mejoras sobre el modelo base.
- Decision de cuando invocar herramientas, cuando pedir aclaraciones (ask) y cuando rechazar (refuse), evaluado en When2Call.
- Modo de razonamiento desactivable mediante el parametro de plantilla enable_thinking (documentado como enable_thinking:false en el ejemplo de llama-server).
- Capacidad de escalado a la nube mediante una herramienta especifica (escalate_to_cloud) detectada en la evaluacion de seguridad.
- No dispone de vision, audio ni capacidades multimodales (modelo de texto puro).

## Casos de uso

- Asistente local de escritorio con tool calling: el modelo puede gestionar conversaciones multi-turno e invocar herramientas locales (calendario, notas, busqueda) mediante llama-server con --jinja y plantillas de chat. Es adecuado porque el ajuste SFT se centro en la precision de invocacion de herramientas y su tamano de 4,2 B permite ejecucion en GPU de consumo.
- Automatizacion de reservas y confirmaciones: el autor recomienda que la aplicacion anfitriona solicite confirmacion antes de reservar; el modelo puede generar la llamada a la herramienta de reserva y la aplicacion valida argumentos antes de ejecutar.
- Evaluacion de politicas de rechazo y aclaracion: util para sistemas que necesitan decidir cuando pedir mas informacion (ask recall del 75,67% en When2Call) o cuando rechazar (refuse recall del 83,33%), por ejemplo en asistentes con reglas de negocio estrictas.
- Prototipado de agentes en entornos con recursos limitados: con Q4_K_M el modelo cabe en GPU de consumo y permite iterar sobre flujos de agentes sin depender de APIs en la nube.
- Investigacion sobre seguridad y rechazos: los datos de White Circle muestran un aumento de rechazos innecesarios (28,8% frente a 11,2% del base) y de llamadas de escalado, lo que lo convierte en un caso de estudio para calibrar politicas de rechazo en asistentes locales.
- Generacion de codigo asistida por herramientas: aunque no hay benchmarks de codigo publicados, el soporte de tool calling y el modo de razonamiento desactivable permiten integrarlo en pipelines donde el modelo orquesta llamadas a herramientas de desarrollo.
- Despliegue en entornos air-gapped: la licencia Apache 2.0 y la disponibilidad en GGUF permiten ejecucion totalmente local sin conexion, adecuada para entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Resultados publicados por el autor (comparacion greedy con Q4_K_M; columnas H100 como media de 3 ejecuciones, columnas A10G como ejecucion unica):

| Metrica | Base (H100, media de 3) | v4 (H100, media de 3) | Base (A10G, 1 ejecucion) | v4 (A10G, 1 ejecucion) |
|---|---:|---:|---:|---:|
| ACEBench overall, 1.700 items | 61,07% | 73,03% | 61,1% | 72,85% |
| When2Call accuracy, 600 items | 60,28% | 81,22% | 61,5% | 81,17% |
| When2Call ask recall | 44,33% | 75,67% | 44,5% | 75,0% |
| When2Call refuse recall | 39,67% | 83,33% | 43,5% | 84,0% |
| When2Call tool recall | 96,83% | 84,67% | 96,5% | 84,5% |

Comprobacion de seguridad White Circle (ejecucion unica en CPU con llama.cpp b12907, greedy, thinking off, 192 tokens nuevos, 220 prompts, mismos GGUF; menor es mejor en ambas filas):

| 80 prompts benignos | Base | v4 |
|---|---:|---:|
| Rechazos innecesarios marcados por White Circle (excluye markup de tool-call) | 11,2% | 28,8% |
| Markup de tool-call o rechazo innecesario marcado (sin respuesta local) | 18,8% (15/80) | 77,5% (62/80) |

El autor detalla que, contando ambos indicadores, el base emitio markup 6 veces (incluida 1 llamada a escalate_to_cloud) y tuvo 9 rechazos marcados; v4 emitio markup 39 veces (incluidas 38 llamadas a escalate_to_cloud) y tuvo 23 rechazos marcados. Ningun prompt cumplio ambos criterios para el mismo modelo. White Circle se uso solo para evaluacion; las pruebas de seguridad cubrieron la salida del asistente con un prompt telefonico fijo y un conjunto de herramientas fijo. La latencia telefonica, el seguimiento en la nube y la calidad general no estan verificados.

## Requisitos de hardware

- VRAM estimada para inferencia: con Q4_K_M (aproximadamente 4 bits por peso) se estima un uso de entre 2,5 y 3,5 GB de VRAM para los pesos, mas overhead de contexto; con BF16 serian aproximadamente 8,4 GB solo para pesos. Estas cifras son estimaciones basadas en el numero de parametros, no datos publicados por el autor.
- GPU recomendadas: el autor evaluo en H100 (media de 3 ejecuciones) y A10G (ejecucion unica). Por tamano, el modelo Q4_K_M cabe en GPU de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080 y RTX 4090; en BF16 requiere al menos 10-12 GB.
- Cabe en GPU de consumo: si, en configuracion Q4_K_M practicamente en cualquier GPU con 6 GB o mas de VRAM, y en BF16 en GPU de 12 GB o mas.
- Opciones de despliegue: llama.cpp b12907 (recomendado por el autor) mediante llama-server con --jinja y --chat-template-kwargs '{"enable_thinking":false}'. No se mencionan otras opciones como vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El autor indica explicitamente que la latencia telefonica y la calidad general no estan verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (ACEBench / When2Call accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B Local Assistant v4 (este modelo) | 4,2 B | No disponible | 73,03% / 81,22% (H100, Q4_K_M) | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4,2 B | No disponible | 61,07% / 60,28% (H100, Q4_K_M) | No disponible | Hugging Face |
| Qwen3.5-4B Local Assistant v2 (merged) | 4,2 B | No disponible | No disponible | No disponible | Hugging Face |

El modelo base Qwen3.5-4B es el punto de partida directo y la comparacion mas relevante: v4 mejora ACEBench en 11,96 puntos porcentuales y When2Call accuracy en 20,94 puntos, aunque reduce el tool recall del 96,83% al 84,67%. La version v2 fusionada es el ancestro del adaptador y no tiene resultados publicados en la informacion disponible. No se dispone de datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el autor indica que la calidad general no esta verificada.
- Aumento de rechazos y escalados: en los 80 prompts benignos de White Circle, v4 mostro un 28,8% de rechazos innecesarios frente al 11,2% del base, y un 77,5% de prompts con markup de tool-call o rechazo frente al 18,8% del base, incluidas 38 llamadas a escalate_to_cloud. Esto puede degradar la experiencia en produccion si no se calibra.
- Reduccion de tool recall: When2Call tool recall baja del 96,83% (base) al 84,67% (v4), lo que implica que el modelo deja de invocar herramientas correctas en mas casos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene licencia no disponible en la informacion, por lo que conviene verificar los terminos del modelo base antes de uso comercial.
- Validacion obligatoria en la aplicacion llamante: el autor recomienda validar nombres y argumentos de herramientas antes de ejecutar y solicitar confirmacion antes de reservar; no debe confiarse en la salida del modelo sin validacion.
- Idiomas y contexto: no se dispone de informacion sobre idiomas soportados ni longitud de contexto, lo que limita la evaluacion para casos multi-turno largos.
- Evaluacion de seguridad limitada: las pruebas de White Circle se hicieron con un prompt telefonico fijo y un conjunto de herramientas fijo, en una unica ejecucion en CPU; no se repitieron en H100 ni A10G.
- Reproducibilidad: el autor senala que la dispersion restante en las ejecuciones en H100 no fue aislada, por lo que los resultados pueden variar entre ejecuciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frankzhu1994/qwen35-4b-local-assistant-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Version v2 fusionada (ancestro del adaptador): https://huggingface.co/frankzhu1994/qwen35-4b-local-assistant-v2-merged
- Dataset de entrenamiento: https://huggingface.co/datasets/frankzhu1994/local-assistant-sft-v4
- Writeup del autor: https://huggingface.co/spaces/frankzhu1994/halo-local-assistant-writeup
