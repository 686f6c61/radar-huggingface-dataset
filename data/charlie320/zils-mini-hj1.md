# Charlie320/zils-mini-hj1

## Resumen

zils-mini-hj1 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-4B publicado por el usuario Charlie320 en Hugging Face. Se presenta como un "body" (cuerpo de pesos) destinado al pool de modelos tipo "soup" denominado `d3-mini`, asociado a la subred 127 de Bittensor, una red descentralizada de entrenamiento e inferencia de modelos. El modelo parte de la media aritmetica uniforme de dos cuerpos con licencia Apache-2.0 (vllm-sr/d3-mini y torchcast-ai/torchcast-decision-4b) y se entrena mediante una LoRA de rango 64 fusionada posteriormente en los pesos base.

El modelo tiene 4.539.265.536 parametros (aproximadamente 4,54 mil millones) y se distribuye en formato safetensors con precision BF16, con un tamano de repositorio de 9,1 GB. La model card indica que los pesos de lenguaje estan entrenados mientras que la torre de vision procede del modelo padre, lo que sugiere una arquitectura multimodal heredada de Qwen3.5-4B. Esta orientado a tareas de decision y clasificacion estructurada ("decision-model"), no a generacion de texto abierta generica.

Su relevancia es limitada y muy especifica: se trata de un modelo experimental con cero descargas y cero "likes" en el momento de la consulta, orientado al ecosistema de Bittensor y a la evaluacion mediante examenes de decision. No dispone de resultados de benchmarks publicados ni de documentacion de pipeline, por lo que debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B); sin detalles adicionales disponibles |
| Parametros totales | 4.539.265.536 (aproximadamente 4,54 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4,54 mil millones de parametros. La model card indica que el modelo se construye en el "chassis layout" con los pesos de lenguaje entrenados y la torre de vision heredada del modelo padre, lo que implica una estructura multimodal. No se detallan el numero de capas, la dimension oculta ni la longitud de contexto.

El entrenamiento parte de la media aritmetica uniforme de los pesos de vllm-sr/d3-mini y torchcast-ai/torchcast-decision-4b (ambos Apache-2.0), sin incluir ningun cuerpo de minero. Sobre ese punto de partida se aplica una LoRA de rango 64 con tasa de aprendizaje 5e-5 durante una unica epoca, que se fusiona en los pesos. Los datos de entrenamiento suman aproximadamente 109.000 filas: por un lado, items de decision en formato de examen generados por Claude Opus y por un modelo abierto local a partir de filas de datasets publicos (incluyendo tareas de BIG-bench y respuestas de un "relay teacher" publico); por otro, 63.840 decisiones tipadas del split de entrenamiento de tasksource/tasksource-jev-typed-decisions, filtradas a filas con licencia de uso comercial, texto mayoritariamente ASCII y un maximo de 200 filas por dataset de origen (413 fuentes). No se emplearon items de examenes de validadores, examenes semilla publicos ni datos de clientes. No se menciona RLHF ni DPO.

## Capacidades

- Tareas de decision y clasificacion estructurada en formato de examen ("decision-model").
- Generacion de texto y razonamiento heredados del modelo base Qwen3.5-4B (no documentado de forma especifica para este fine-tune).
- Capacidades multimodales potenciales por la torre de vision heredada, aunque no se documenta su funcionamiento en este ajuste.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades especiales (modo thinking, audio): no disponible.

## Casos de uso

- Evaluacion en examenes de decision: el modelo se entreno con items en formato de examen, por lo que puede emplearse para responder preguntas de opcion multiple o decisiones estructuradas en el contexto de la subred Bittensor 127.
- Clasificacion de decisiones tipadas: los 63.840 ejemplos de tasksource-jev-typed-decisions sugieren uso en tareas de etiquetado y decision categorica sobre texto.
- Participacion en el pool "soup" d3-mini: como cuerpo de pesos, puede combinarse con otros modelos del pool mediante promediado de pesos para generar variantes.
- Investigacion sobre fine-tuning con LoRA de rango 64: sirve como caso de estudio de fusion de adaptadores sobre medias de pesos.
- Experimentacion con modelos multimodales de ~4,5B: permite probar la torre de vision heredada en tareas de percepcion, aunque sin garantias documentadas.
- Prototipado interno en entornos controlados: dado su caracter experimental, es adecuado para pruebas de concepto antes de comprometer recursos en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9 GB solo para pesos (4,54B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, 12-16 GB en funcion de la longitud de contexto.
- Cuantizacion a 8 bits: alrededor de 4,5-5 GB de pesos; a 4 bits: alrededor de 2,3-3 GB, aunque no se documentan ficheros GGUF ni cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o L40S para inferencia en BF16 con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en BF16 con contexto corto, o en 8 GB con cuantizacion (no oficial).
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que se generen las cuantizaciones correspondientes; no se proporcionan ficheros GGUF en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-mini-hj1 | 4,54B | no disponible | Apache-2.0 | Hugging Face (0 descargas) | Fine-tune experimental orientado a decision |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | no disponible en la informacion | Hugging Face | Modelo base del que deriva |
| vllm-sr/d3-mini | no disponible | no disponible | Apache-2.0 | Hugging Face | Cuerpo de partida del pool |
| torchcast-ai/torchcast-decision-4b | no disponible | no disponible | Apache-2.0 | Hugging Face | Cuerpo de partida del pool |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental con cero descargas y cero "likes": no hay evidencia de uso en produccion ni validacion externa.
- Ausencia total de benchmarks publicados: no es posible estimar su calidad frente al modelo base.
- Sesgos conocidos: no documentados, pero los datos de entrenamiento incluyen generacion por Claude Opus y un modelo abierto local, lo que puede introducir sesgos de esos generadores.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Limitaciones de contexto e idioma: no disponibles; los idiomas soportados no estan especificados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los datos de entrenamiento conservan las licencias de sus fuentes (tasksource-jev-typed-decisions y datasets publicos), por lo que debe verificarse cada licencia antes de reutilizar.
- La torre de vision procede del modelo padre y no se documenta si fue entrenada o evaluada en este ajuste.
- No se incluyen ficheros GGUF ni cuantizaciones oficiales; el despliegue en hardware limitado requiere conversion manual.
- El modelo esta vinculado al ecosistema Bittensor (subred 127), lo que puede implicar dependencias y terminos de uso especificos de esa red.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Charlie320/zils-mini-hj1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuerpo de partida 1: https://huggingface.co/vllm-sr/d3-mini
- Cuerpo de partida 2: https://huggingface.co/torchcast-ai/torchcast-decision-4b
- Dataset de decisiones tipadas: https://huggingface.co/datasets/tasksource/tasksource-jev-typed-decisions
- BIG-bench (tareas de referencia): https://github.com/google/BIG-bench
