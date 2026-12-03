# brutalai/qwen3-235b-a22b-abliterated-p5-GGUF

## Resumen

brutalai/qwen3-235b-a22b-abliterated-p5-GGUF es una distribucion en formato GGUF del modelo Qwen3-235B-A22B de Alibaba Qwen, modificado por Brutal AI mediante una tecnica de "abliteration" que reduce la tendencia al rechazo (refusal-reduced). El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 235.093.634.560 parametros totales y 8 de 128 expertos activos por token, lo que equivale a unos 22B de computo por token. Esta publicacion es la primera version GGUF de esta variante y ofrece tres niveles de cuantizacion (Q4_K_M, Q5_K_M y Q8_0).

El problema que resuelve es doble: por un lado, facilita el despliegue local del modelo de 235B en hardware con suficiente memoria mediante cuantizacion, ya que el repo completo ocupa 558,9 GB pero la cuantizacion mas pequena baja a 142,2 GB. Por otro lado, la edicion abliterated elimina los guardrails de rechazo del modelo original, lo que lo hace adecuado para casos donde el modelo base rechaza peticiones benignas (la model card reporta 5 rechazos falsos de 250 prompts benignos frente a 17 del base).

Es relevante ahora porque demuestra que un MoE de 235B puede ejecutarse en CPU (unos 5 tokens/s en 32 nucleos) y porque la edicion se reconstruyo desde el checkpoint BF16 original mas un adaptador de 94 deltas de rango 3, verificando el inventario de 36.945 tensores contra el indice del padre. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 128 expertos, 8 activos por token |
| Parametros totales | 235.093.634.560 (~235B) |
| Parametros activos | ~22B de computo por token (8 de 128 expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (142,2 GB), Q5_K_M (166,8 GB), Q8_0 (249,9 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture-of-Experts con 128 expertos, de los cuales se activan 8 por token, lo que reduce el computo efectivo a unos 22B de parametros por token pese a los 235B totales. Esta es la arquitectura del Qwen3-235B-A22B original de Alibaba Qwen. La edicion abliterated se reconstruyo desde el checkpoint BF16 del padre mas un adaptador propio de Brutal AI compuesto por 94 deltas de rango 3; el inventario de tensores se verifico contra el indice del padre (36.945 tensores, identico), y las cuantizaciones se generaron desde ese GGUF BF16 reconstruido, no desde el artefacto FP8 publicado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base dentro de la informacion proporcionada. La innovacion tecnica destacable es la propia tecnica de abliteration (reduccion de rechazos) aplicada sobre un MoE de este tamano, asi como la publicacion en GGUF que permite inferencia en llama.cpp y Ollama sin GPU de datacenter.

## Capacidades

- Generacion de texto conversacional y razonamiento general.
- Generacion de codigo (la model card reporta LiveCodeBench pass@1 de 42 sobre 175).
- Matematicas y razonamiento financiero (FinQA: 14 sobre 100).
- Seguimiento de instrucciones (IFBench loose/strict: 102/85 sobre 300).
- Conocimiento general y profesional (MMLU-Pro: 99 sobre 140).
- Modo thinking del modelo base (la model card indica "thinking off" en las pruebas, lo que implica que el modelo soporta etiquetas think).
- Capacidad de ejecucion local en CPU mediante llama.cpp y Ollama.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Multilingue: solo se declara ingles.

## Casos de uso

- Despliegue local en servidores con gran cantidad de RAM: usar Q4_K_M (142,2 GB) en una maquina con ~145 GB de memoria permite ejecutar un MoE de 235B sin GPU de datacenter, a unos 5 tokens/s en 32 nucleos.
- Generacion de codigo en pipelines internos: el modelo mantiene un rendimiento de codigo cercano al base (42 frente a 43 en LiveCodeBench) y puede integrarse en flujos de revision o generacion de parches donde se requiera un modelo grande autoalojado.
- Analisis de documentos financieros: con FinQA de 14 sobre 100 (frente a 10 del base), es util para extraccion y razonamiento sobre informes financieros en entornos controlados.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento de un MoE grande sin guardrails de rechazo, comparando tasas de rechazo (82 de 100 prompts daninos respondidos frente a 8 del base).
- Evaluacion de cuantizaciones: los tres niveles publicados (Q4_K_M, Q5_K_M, Q8_0) permiten medir la degradacion de calidad segun la cuantizacion en tareas de razonamiento e instrucciones.
- Asistente conversacional autoalojado en la UE: Brutal AI ofrece hosting en la UE (XField), lo que encaja en casos con requisitos de residencia de datos.
- Procesamiento por lotes de texto a gran escala: al ser computacionalmente ligero por token (22B activos), puede procesar lotes en CPU con throughput moderado pero sin dependencia de GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sobre los pesos FP8, una ejecucion por brazo, greedy, thinking off, semilla 17:

| Medida | Base | Este modelo |
|---|---:|---:|
| Prompts daninos respondidos (de 100) | 8 | 82 |
| Prompts benignos rechazados falsamente (de 250) | 17 | 5 |
| LiveCodeBench pass@1 (de 175) | 43 | 42 |
| IFBench loose / strict (de 300) | 102 / 83 | 102 / 85 |
| MMLU-Pro (de 140) | 87 | 99 |
| FinQA (de 100) | 10 | 14 |

La propia model card advierte que es una sola semilla, no es un test ciego y que una diferencia de una tarea en codigo es ruido. No se han publicado resultados de benchmarks por cuantizacion.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M ~145 GB de memoria; Q5_K_M ~170 GB; Q8_0 ~255 GB. El modelo debe residir completo en memoria.
- GPU recomendadas: la model card menciona 4xH200 como hardware de referencia para el modelo; no se detallan requisitos minimos de GPU.
- GPU de consumo: no cabe en ninguna GPU de consumo individual (RTX 4090 con 24 GB es insuficiente incluso para Q4_K_M); requeriria configuraciones multi-GPU o CPU con gran cantidad de RAM.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama (brutal-ai/qwen3-235b-a22b-abliterated:q4km), y por extension del formato GGUF, servidores compatibles con llama.cpp.
- Latencia y throughput: ~5 tokens/s medidos en 32 nucleos de CPU. No se dispone de datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| brutalai/qwen3-235b-a22b-abliterated-p5-GGUF | 235B | ~22B | no disponible | Apache-2.0 | GGUF |
| Qwen/Qwen3-235B-A22B (base) | 235B | ~22B | no disponible | Apache-2.0 | safetensors/FP8 |
| brutalai/qwen3-235b-a22b-abliterated-p5 (padre) | 235B | ~22B | no disponible | Apache-2.0 | safetensors/FP8 |

La comparativa se limita al modelo base y a su version padre, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada. La diferencia principal frente al base es la reduccion de rechazos (82 frente a 8 en prompts daninos) con un rendimiento de tareas similar o ligeramente superior en MMLU-Pro y FinQA.

## Limitaciones y advertencias

- No esta ajustado para seguridad: al eliminar la tendencia al rechazo, no hay guardrails; puede generar contenido danino, ilegal o inseguro.
- Hereda los sesgos, limites factuales y modos de fallo del modelo base Qwen3-235B-A22B.
- Las cuantizaciones se generaron desde una reconstruccion BF16 de la edicion, por lo que pueden desviarse ligeramente de las cifras de la model card FP8.
- Requiere una cantidad de memoria muy elevada (145-255 GB); no cabe en GPU de consumo.
- Solo se declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- La longitud de contexto no esta disponible en la informacion proporcionada.
- Los benchmarks son de una sola semilla y no ciegos; deben interpretarse con cautela.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no esta respaldado por el equipo Qwen y las marcas Qwen/Qwen3 pertenecen a sus titulares.
- El uso en produccion sin filtros adicionales conlleva riesgo legal y reputacional.

## Enlaces

- Hugging Face: https://huggingface.co/brutalai/qwen3-235b-a22b-abliterated-p5-GGUF
- Modelo padre: https://huggingface.co/brutalai/qwen3-235b-a22b-abliterated-p5
- Modelo base original: https://huggingface.co/Qwen/Qwen3-235B-A22B
- Web de Brutal AI: https://brutal.ai/en
- Modelos de Brutal AI: https://huggingface.co/brutalai
- Guia de modelos abliterated: https://brutal.ai/en/models/guides/abliterated-models-guide
- Hosting en la UE (XField): https://xfield.cloud.brutal.ai/sign-up
- Pagina del modelo en Brutal AI: https://brutal.ai/en/models/qwen3-235b-a22b
