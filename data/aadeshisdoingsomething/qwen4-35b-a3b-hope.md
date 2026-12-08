# Aadeshisdoingsomething/Qwen4-35B-A3B-HOPE

## Resumen

Qwen4-35B-A3B-HOPE es una variante podada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Aadeshisdoingsomething. Aplica la tecnica Higher-Order Pruning of Experts (HOPE), que reduce el numero de expertos enrutados por capa evaluando interacciones por pares entre expertos para decidir que conjuntos eliminar. El resultado son tres checkpoints BF16 con distintos ratios de poda (37,5%, 50% y 62,5%) y nueve backbones GGUF calibrados a tres presupuestos de bits por peso (3,0, 3,5 y 4,0 BPW). La calibracion se centro deliberadamente en codigo en ingles, trayectorias de agentes y razonamiento tecnico.

El modelo base es un transformer con mezcla de expertos (MoE) del que se conservan las capas de atencion, las conexiones hiper, los expertos compartidos y los pesos BF16 de vision, n-gram y MTP (multi-token prediction). La poda afecta unicamente a los bancos de expertos enrutados y a las filas correspondientes del router, manteniendo ocho expertos activos por token en todas las variantes. Los pesos reales en safetensors suman 22.950.147.200 parametros, muy por debajo de los 35B que sugiere el nombre, lo que indica que la poda ya esta aplicada en el checkpoint publicado.

La relevancia practica es que permite ejecutar un modelo tipo Qwen4 en GPU de consumo: el backbone mas pequeno (P62.5 a 3,0 BPW) ocupa 5,21 GiB y alcanza 54,8 tokens/s en una RTX 3060 Laptop de 6 GB con la cache de expertos nativa. Es un ejemplo de compresion agresiva orientada a despliegue local de codigo y agentes, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), poda de expertos HOPE, capas recurrentes, hiper-conexiones y MTP |
| Parametros totales | 22.950.147.200 (safetensors publicados) |
| Parametros activos | 8 expertos enrutados por token (numero de parametros activos no disponible) |
| Longitud de contexto | no disponible (las secuencias de calibracion llegan a 32.598 tokens) |
| Tipos de cuantizacion | BF16, GGUF a 3,0 / 3,5 / 4,0 BPW; tabla PLE Q8_0 compartida |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con expertos compartidos, conexiones hiper, capas de atencion y capas recurrentes, ademas de pesos de vision, n-gram y un MTP de 256 expertos. HOPE no reentrena el modelo: puntua conjuntos de expertos enrutados mediante interacciones por pares, calcula las estadisticas sobre el modelo sin podar y resuelve cada ratio de eliminacion de forma independiente. En cada una de las 40 capas del backbone de texto se recortan los bancos de expertos enrutados y las filas del router en el mismo orden, de modo que cada variante sigue activando ocho expertos por token. La variante P37.5 conserva 160 expertos por capa, P50 conserva 128 y P62.5 conserva 96.

La calibracion de HOPE uso 2.395.815 tokens en 994 secuencias (longitudes de 45 a 32.598 tokens), con cuotas por dominio y contexto y eliminacion de duplicados normalizados. La composicion fue 44,9% ingenieria de software agentica (NVIDIA Open-SWE-Traces v2.0), 30,1% codigo y razonamiento sobre codigo (OpenCodeReasoning y Evol-CodeAlpaca-v1), 18,0% razonamiento matematico y tecnico (OpenMathReasoning y subconjuntos de Mixture-of-Thoughts) y 7,0% seguimiento de instrucciones en ingles (Tulu 3 SFT Personas). La cuantizacion uso una imatrix disjunta del conjunto de evaluacion con mezcla 40/30/20/10 (agentes/codigo/razonamiento/ingles) y entre 22.528 y 106.496 tokens enrutados segun variante; las filas del router y tres tensores BF16 especificados conservan su precision original.

## Capacidades

- Generacion de texto y razonamiento tecnico en ingles, con enfasis en codigo y matematicas.
- Generacion y razonamiento sobre codigo, incluyendo tareas de ingenieria de software y trayectorias de agentes.
- Razonamiento matematico y cientifico, calibrado con OpenMathReasoning y Mixture-of-Thoughts.
- Soporte de tool calling y function calling heredado del modelo base (no documentado de forma explicita en la model card).
- Capacidades de agente y razonamiento multi-paso, orientadas a trayectorias de ingenieria de software.
- Capacidades de vision mediante el proyector opcional (0,57 GiB adicionales), preservado en los checkpoints BF16.
- Prediccion multi-token (MTP) opcional con 256 expertos (1,01 GiB adicionales).
- Cache de expertos nativa en llama.cpp para acelerar la decodificacion.
- Multilingue: limitado, la model card declara solo ingles y el rendimiento multilingue fue objetivo secundario.

## Casos de uso

- Asistente de codigo en local: el backbone P50 a 4,0 BPW (8,82 GiB) es el punto de partida recomendado para autocompletado y generacion de codigo en estaciones de trabajo con GPU de 8-12 GB, usando llama.cpp con la tabla PLE Q8 compartida.
- Agentes de ingenieria de software: el modelo fue calibrado con un 44,9% de tokens de trayectorias agenticas (Open-SWE-Traces), por lo que es adecuado para pipelines que resuelven issues, aplican parches y ejecutan pasos multi-turno sobre repositorios.
- Razonamiento matematico asistido: con el 18% de calibracion en OpenMathReasoning, sirve para resolver problemas paso a paso y verificar derivaciones en entornos educativos o de investigacion.
- Despliegue en hardware muy limitado: la variante P62.5 a 3,0 BPW (5,21 GiB) cabe en una GPU de 6 GB como la RTX 3060 Laptop y ofrece 54,8 tokens/s, util para prototipos y demos interactivas.
- Entornos air-gapped: al distribuirse en GGUF y safetensors con licencia Apache 2.0, puede desplegarse sin conexion en infraestructura propia para tareas de codigo y razonamiento.
- Evaluacion de tecnicas de poda: los tres checkpoints BF16 y nueve GGUF permiten reproducir el analisis de fidelidad (PPL, NLL, KL) frente al modelo original, util para investigadores que estudian compresion de MoE.
- Generacion de documentacion tecnica y explicaciones de codigo: el modelo mantiene contexto largo (secuencias de calibracion de hasta 32.598 tokens) y puede procesar archivos y conversaciones extensas.

## Benchmarks y rendimiento

La model card publica una evaluacion de fidelidad sobre un subconjunto fijo de 24 secuencias y 22.971 objetivos del asistente, con contexto completo de conversacion. KL es la divergencia forward KL ponderada por token respecto a la referencia indicada.

| Referencia BF16 | PPL asistente | NLL (nats) | Cambio de PPL vs original | KL vs original | Top-1 vs original |
|---|---:|---:|---:|---:|---:|
| Original | 2,128 | 0,755 | — | — | — |
| P37.5 con PLE Q8 | 2,232 | 0,803 | +4,9% | 0,1 (dato truncado en la model card) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo aporta la medicion de fidelidad anterior y el dato de throughput: 54,8 tokens/s de decodificacion en una RTX 3060 Laptop de 6 GB con la variante mas rapida y cache de expertos nativa.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone GGUF va de 5,21 GiB (P62.5 3,0 BPW) a 10,70 GiB (P37.5 4,0 BPW). Hay que sumar la tabla PLE Q8 compartida (el tamano de descarga combinado va de 25,48 a 30,96 GiB, segun la tabla de inventario) y, opcionalmente, 1,01 GiB de MTP y 0,57 GiB de proyector de vision.
- GPU recomendadas: RTX 3060 Laptop de 6 GB para la variante P62.5 3,0 BPW; GPUs de 8-12 GB (RTX 3060/4060/4070) para P50 a 3,5-4,0 BPW; GPUs de 16-24 GB (RTX 4080/4090, A5000) para P37.5 a 4,0 BPW.
- Cabe en GPU de consumo: si, al menos las variantes P50 y P62.5 en cuantizaciones de 3,0-4,0 BPW.
- Opciones de despliegue: llama.cpp (runtime de referencia usado en la evaluacion, con cache de expertos nativa); el tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face. Otros runtimes (vLLM, TGI, Ollama) no estan documentados en la informacion disponible.
- Latencia y throughput: 54,8 tokens/s de decodificacion en RTX 3060 Laptop de 6 GB con la variante mas rapida y cache de expertos nativa. No hay datos de latencia de prefill ni de throughput en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HOPE (este) | 22,95B en safetensors publicados | no disponible | Apache 2.0 | GGUF y safetensors | Podado con HOPE, optimizado para codigo y agentes en ingles |
| Qwen4-35B-A3B (base) | 35B nominales (A3B) | no disponible | Apache 2.0 | Hugging Face | Referencia sin podar; mayor fidelidad pero mas pesado |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No hay datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La poda introduce perdida de fidelidad: la variante P37.5 con PLE Q8 incrementa la perplejidad un 4,9% respecto al original en el conjunto retenido; las variantes mas agresivas (P50, P62.5) no tienen cifras completas publicadas en la model card.
- El rendimiento en prosa general y en idiomas distintos del ingles fue objetivo secundario; la model card declara solo ingles y advierte de que el multilingue no esta optimizado.
- La calibracion esta sesgada hacia codigo, agentes y razonamiento tecnico; el comportamiento en dominios ajenos (legal, medico, creativo) puede degradarse mas que la media.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de veracidad ni de sesgos.
- La tabla de evaluacion de la model card esta truncada en la informacion disponible (el valor KL de P37.5 aparece incompleto), por lo que no se puede verificar la fidelidad de las variantes P50 y P62.5.
- El repo ocupa 98,7 GB e incluye pesos BF16 y GGUF; conviene descargar solo el backbone y la tabla PLE necesarios.
- Licencia Apache 2.0: permite uso comercial, pero al derivar del modelo base Qwen4 conviene revisar los terminos del modelo original.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; es una publicacion reciente y sin validacion comunitaria.
- El identificador del autor (Aadeshisdoingsomething) no corresponde a una organizacion establecida; la procedencia del checkpoint debe verificarse antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aadeshisdoingsomething/Qwen4-35B-A3B-HOPE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper HOPE: https://arxiv.org/abs/2609.18916
- Implementacion de referencia (AWS Labs): https://github.com/awslabs/HOPE/tree/f335c52d6dd2e97a3d2611c08b950386d43fb529
- Dataset Open-SWE-Traces: https://huggingface.co/datasets/nvidia/Open-SWE-Traces
- Dataset OpenCodeReasoning: https://huggingface.co/datasets/nvidia/OpenCodeReasoning
- Dataset Evol-CodeAlpaca-v1: https://huggingface.co/datasets/theblackcat102/evol-codealpaca-v1
- Dataset OpenMathReasoning: https://huggingface.co/datasets/nvidia/OpenMathReasoning
- Dataset Mixture-of-Thoughts: https://huggingface.co/datasets/open-r1/Mixture-of-Thoughts
- Dataset Tulu 3 SFT Personas: https://huggingface.co/datasets/allenai/tulu-3-sft-personas-instruction-following
