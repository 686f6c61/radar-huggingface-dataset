# caentzminger/LFM3-1.7B-opencode-GGUF

## Resumen

LFM3-1.7B-opencode-GGUF es una coleccion de ficheros GGUF cuantizados del modelo caentzminger/LFM3-1.7B-opencode, que a su vez parte de LiquidAI/LFM3-1.7B con el adaptador LoRA de harness-hub/LFM3-1.7B-opencode fusionado en los pesos. Lo publica el usuario caentzminger y su proposito es ofrecer versiones listas para ejecutar en llama.cpp con el formato de chat Jinja, orientadas al uso como agente de programacion dentro del ecosistema opencode.

El modelo de partida es un modelo de lenguaje de 1.728.801.600 parametros con licencia LFM Open License v1.0, especializado mediante el adaptador en trazas y flujos de trabajo de opencode. La ficha presente se centra en la distribucion GGUF, con cuantizaciones desde BF16 (3,47 GB) hasta Q4_0 (1,05 GB) y una recomendacion explicita del autor de usar Q8_0 como opcion por defecto para tareas de agente.

Su relevancia es practica: permite desplegar un modelo de 1,7 B en hardware modesto con llama-server, soporte de contexto declarado de 32768 tokens en el ejemplo de ejecucion y cuantizaciones validadas mediante divergencia KL frente al merge en FP32 sobre trazas reales de opencode.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no detallada en la model card; el modelo base es de la familia LiquidAI LFM3) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible |
| Longitud de contexto | 32768 tokens (valor usado en el ejemplo de ejecucion de la model card) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (generado con llama.cpp b13709 desde el merge en FP32) |

Tamano de los ficheros publicados:

| Fichero | Tamano | Mean KL frente a F32 (menor es mejor) |
|---|---|---|
| LFM3-1.7B-opencode-BF16.gguf | 3,47 GB | 0,0040 |
| LFM3-1.7B-opencode-Q8_0.gguf | 1,85 GB | 0,0272 |
| LFM3-1.7B-opencode-Q6_K.gguf | 1,43 GB | 0,0800 |
| LFM3-1.7B-opencode-Q5_K_M.gguf | 1,26 GB | 0,1547 |
| LFM3-1.7B-opencode-Q4_K_M.gguf | 1,10 GB | 0,3126 |
| LFM3-1.7B-opencode-Q4_0.gguf | 1,05 GB | 0,4735 |

## Arquitectura y entrenamiento

No se detalla en la informacion disponible la arquitectura interna del modelo base (numero de capas, tipo de atencion, dimensiones de embeddings ni composicion del dataset de preentrenamiento). Lo que si se documenta es el procedimiento de construccion de esta distribucion: se parte de LiquidAI/LFM3-1.7B, se fusiona el adaptador LoRA de harness-hub/LFM3-1.7B-opencode en los pesos, se obtiene un merge en FP32 y se convierte a GGUF con llama.cpp b13709.

Las cuantizaciones Q6_K y por debajo se generaron con una importance matrix calibrada sobre trazas publicas de opencode (dacorvo/transformers-coding-session-opencode-traces y dacorvo/hf-hub-session-opencode-traces) junto con texto de WikiText. Los valores de KL se midieron sobre 53.030 tokens de trazas de opencode reservados respecto a la calibracion, puntuando los marcadores de chat como texto plano. El autor advierte que esos numeros solo son comparables entre cuantizaciones de este mismo modelo, no entre los distintos modelos "harness". Q4_0 es una cuantizacion simple, no la build con quantization-aware training (QAD) de Liquid.

El autor publica tambien una receta experimental de decodificacion especulativa usando los drafters DSpark y DFlash2 de LiquidAI, cargables junto a estos GGUF, pero avisa de que en sus pruebas con CUDA alteraban las salidas greedy, en ocasiones en situaciones donde el modelo no estaba cerca de un empate; el mismo fenomeno se observo con el GGUF base de Liquid, y la causa esta aun indeterminada.

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Uso como agente de programacion en el entorno opencode, para el que fue adaptado mediante LoRA.
- Integracion con plantillas de chat Jinja (`--jinja` en llama-server), lo que habilita el formateo de turnos de conversacion y de mensajes de herramienta.
- Ejecucion en llama.cpp y servidores compatibles con su API de chat.
- Contexto de 32768 tokens en la configuracion recomendada.
- Soporte experimental de decodificacion especulativa con los drafters DSpark y DFlash2 de LiquidAI.
- Soporte de tool calling y de razonamiento en varios pasos: no se documenta en la informacion disponible.
- Capacidades multilingues: no disponibles (el Hub no declara lista de idiomas).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente de edicion de codigo en local: con Q8_0 (1,85 GB) y las plantillas Jinja activadas, el modelo cabe en una GPU de consumo y puede atender tareas de generacion y edicion de codigo dentro de opencode sin salida a servicios externos.
- Agentes de programacion en pipeline con contexto largo: los 32768 tokens de ventana permiten mantener el historial de varios ficheros y la salida de herramientas en una misma sesion, lo que reduce la necesidad de reenviar contexto resumido.
- Iteracion con bucles de herramienta: la plantilla de chat Jinja y el formato GGUF convierten al modelo en candidato para entornos que alternan mensajes del usuario, del asistente y de herramientas dentro de un mismo bucle, siempre que se valide el soporte real de tool calling del modelo base.
- Prototipado rapido en portatiles sin GPU dedicada: con Q4_K_M (1,10 GB) o Q4_0 (1,05 GB) el modelo se puede ejecutar en CPU con llama.cpp para pruebas de concepto y validacion de prompts antes de pasar a una cuantizacion mayor.
- Servidor interno de bajo coste: `llama-server` expone una API HTTP compatible con la especificacion de chat, lo que permite desplegar el modelo en una maquina interior modesta para tareas de autocompletado y explicacion de codigo de un equipo pequeno.
- Comparacion de cuantizaciones en entornos de investigacion: los valores de KL frente a F32 publicados sobre 53.030 tokens de trazas de opencode permiten elegir el punto de la curva tamano/calidad para un perfil de hardware concreto, y repetir el experimento sobre un corpus propio.
- Evaluacion de decodificacion especulativa: los drafters DSpark y DFlash2 de LiquidAI pueden probarse sobre estos GGUF para medir aceleracion, siempre con la cautela documentada sobre cambios en salidas greedy.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor tampoco reevaluo el rendimiento de la tarea tras la fusion del LoRA ni tras la cuantizacion, y remite a la ficha del adaptador para los resultados y limitaciones del mismo.

Los unicos datos numericos publicados son las metricas de fidelidad de la cuantizacion (Mean KL frente a F32), recogidas en la tabla de especificaciones tecnicas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,05 GB en Q4_0, 1,10 GB en Q4_K_M, 1,26 GB en Q5_K_M, 1,43 GB en Q6_K, 1,85 GB en Q8_0 y 3,47 GB en BF16 para los pesos; a eso hay que sumar la cache KV, cuyo tamano depende de la longitud de contexto configurada y no se detalla en la informacion disponible.
- El modelo cabe holgadamente en cualquier GPU de consumo con al menos 4 GB de VRAM (por ejemplo, series RTX 3050, RTX 3060, RTX 4060, RTX 4090) para Q8_0 y cuantizaciones menores; BF16 cabe en GPUs de 6 GB o mas.
- Tambien es ejecutable en CPU con llama.cpp gracias al tamano reducido de los ficheros Q4 y Q5.
- GPU recomendadas para un 1,7 B: no hay recomendaciones explicitas del autor; por tamano, un A100 o H100 estaria sobredimensionado y solo tendria sentido por concurrencia o para el drafter de decodificacion especulativa.
- Opciones de despliegue: llama-server (`llama-server -hf caentzminger/LFM3-1.7B-opencode-GGUF:Q8_0 --jinja -c 32768 --temp 0.1 --top-k 50 --repeat-penalty 1.1`), cualquier runtime compatible con GGUF, y los endpoints del Hub marcados como compatibles (`endpoints_compatible`). vLLM, Ollama o TGI no se mencionan en la documentacion del modelo.
- Latencia y throughput estimados: no disponibles. La model card no publica mediciones de tokens por segundo ni de latencia, y tampoco cuantifica la aceleracion de la decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| caentzminger/LFM3-1.7B-opencode-GGUF (este) | 1,73 B | 32768 (ejemplo de ejecucion) | GGUF (BF16 a Q4_0) | LFM Open License v1.0 | Merge de LoRA de opencode; cuantizaciones con importance matrix de trazas de opencode |
| caentzminger/LFM3-1.7B-opencode | 1,73 B | no disponible | pesos originales (no GGUF) | LFM Open License v1.0 | Modelo del que se derivan estos GGUF |
| LiquidAI/LFM3-1.7B | 1,73 B | no disponible | no disponible | LFM Open License v1.0 | Modelo base sin el adaptador de opencode |
| harness-hub/LFM3-1.7B-opencode | no disponible | no disponible | adaptador LoRA | no disponible | Ficha del adaptador con los resultados y limitaciones de la tarea |

No se dispone de datos de benchmarks ni de contexto de modelos alternativos de otros fabricantes en la informacion proporcionada, por lo que la comparativa queda limitada a la familia LFM3-opencode.

## Limitaciones y advertencias

- El autor indica que el rendimiento de la tarea no se reevaluo tras la fusion del LoRA ni tras la cuantizacion; los resultados del adaptador deben consultarse en su ficha y no estan garantizados para estos GGUF.
- Los valores de KL solo son comparables entre cuantizaciones de este mismo modelo; no deben compararse con las de otros modelos "harness", medidos sobre textos distintos.
- Q4_0 es una cuantizacion simple y no la build con quantization-aware training (QAD) de Liquid; presenta la divergencia KL mas alta de la coleccion (0,4735).
- La decodificacion especulativa con los drafters DSpark y DFlash2 es experimental: en pruebas con CUDA modifica las salidas greedy, incluso en casos donde el modelo no estaba cerca de un empate. Si se necesita comportamiento reproducible, hay que ejecutar sin drafter.
- La licencia es la LFM Open License v1.0 (etiquetada como "other" en el Hub). No se detallan en la informacion disponible las restricciones concretas para uso comercial; los ficheros son modificados respecto al modelo base y hay que revisar el `LICENSE` adjunto.
- No se han declarado idiomas soportados ni se han documentado sesgos, riesgo de alucinacion o limites de idioma; al tratarse de un modelo de 1,7 B adaptado a codigo, la generalizacion fuera de ese dominio no esta verificada.
- Para produccion deben validarse de forma explicita el soporte real de tool calling y la calidad de las llamadas a herramientas, ya que la model card no lo documenta y la plantilla de chat no garantiza su comportamiento.
- El repositorio ocupa 10,2 GB por el conjunto de cuantizaciones; conviene descargar solo el fichero necesario.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que la validacion por parte de la comunidad es inexistente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/caentzminger/LFM3-1.7B-opencode-GGUF
- Modelo base del merge: https://huggingface.co/caentzminger/LFM3-1.7B-opencode
- Modelo base de LiquidAI: https://huggingface.co/LiquidAI/LFM3-1.7B
- Adaptador LoRA: https://huggingface.co/harness-hub/LFM3-1.7B-opencode
- Drafter DSpark (GGUF): https://huggingface.co/LiquidAI/LFM3-1.7B-DSpark-GGUF
- Drafter DFlash2 (GGUF): https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2-GGUF
- Dataset de trazas abiertas de opencode: https://huggingface.co/datasets/dacorvo/transformers-coding-session-opencode-traces
- Dataset de trazas de opencode para el Hub: https://huggingface.co/datasets/dacorvo/hf-hub-session-opencode-traces
