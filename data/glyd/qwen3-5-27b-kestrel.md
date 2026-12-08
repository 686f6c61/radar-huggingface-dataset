# glyd/Qwen3.5-27B-kestrel

## Resumen

Qwen3.5-27B-kestrel es una cuantizacion de un solo paso de los pesos originales en bf16 de Qwen/Qwen3.5-27B, publicada por el usuario glyd bajo el identificador glyd/Qwen3.5-27B-kestrel. No es un modelo nuevo ni un fine-tune: es un checkpoint comprimido a aproximadamente 6,5 bits por peso que reduce el tamano de descarga de 53,8 GB a 22,0 GB, un 59% menos, manteniendo una divergencia KL de 0,00789 respecto al modelo en bf16 medida sobre WikiText-2. El objetivo es claro: hacer que un modelo de clase 27B quepa y funcione con velocidad razonable en GPUs de consumo como la RTX 4090, donde alcanza 40 tokens por segundo.

La relevancia practica de esta ficha esta en su caracter de artefacto de despliegue: el checkpoint solo funciona con el motor propietario de Glyd (comando `glyd run`), version 0.33.0 o superior, sobre Linux con GPU NVIDIA y driver 580 o posterior. No es compatible con vLLM ni con transformers por el momento, lo que limita seriamente su adopcion en pipelines convencionales. Ademas, la parte de vision del modelo base no esta incluida: es un checkpoint exclusivamente de texto.

El modelo base Qwen3.5-27B pertenece a la familia Qwen y se distribuye con licencia Apache-2.0, que se hereda en este checkpoint. Los pesos empaquetados contienen 26.895.998.464 parametros segun la model card del autor, aunque el recuento real de tensores safetensors del repositorio es de 21.884.158.770, diferencia atribuible al empaquetado de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-27B; detalles de atencion y capas no disponibles) |
| Parametros totales | 26.895.998.464 segun model card; 21.884.158.770 segun safetensors del repo |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32k tokens (soportado en L40S y RTX A6000; no en RTX 4090) |
| Tipos de cuantizacion | Unica: kestrel, ~6,5 bits por peso, cuantizacion con perdida (lossy) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (requiere motor Glyd; no compatible con vLLM ni transformers) |

## Arquitectura y entrenamiento

Este checkpoint no introduce entrenamiento nuevo: es una cuantizacion post-entrenamiento de los pesos bf16 de Qwen/Qwen3.5-27B (commit fc05daec), realizada una sola vez desde los pesos originales. La tecnica se denomina "kestrel" en la nomenclatura de Glyd y produce aproximadamente 6,5 bits por peso, lo que situa el checkpoint entre una cuantizacion de 8 bits y una de 4-6 bits en terminos de fidelidad. La divergencia KL frente a bf16 es de 0,00789 sobre WikiText-2, un valor que el autor presenta como referencia de proximidad al modelo original.

La arquitectura interna (tipo de atencion, numero de capas, dimensiones ocultas, uso de MoE o de mecanismos hibridos) corresponde al modelo base Qwen3.5-27B y no se detalla en la informacion disponible. Tampoco se documentan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es exclusivamente la compresion: el autor publica una comparativa con su propia variante "swift" (18,6 GB, 65% mas pequena, KL 0,0173, 46 tok/s en RTX 4090), lo que permite elegir entre mayor fidelidad o mayor velocidad y menor huella de memoria.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredada del modelo base Qwen3.5-27B.
- Razonamiento y matematicas: capacidades propias del modelo base, no verificadas de forma independiente en este checkpoint.
- Generacion de codigo: presumiblemente soportada por el modelo base, sin benchmarks publicados para esta cuantizacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el autor no declara idiomas.
- Vision: no incluida. El checkpoint es exclusivamente de texto.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en estacion de trabajo con RTX 4090: con 24,1 GB de memoria en uso a contexto de 4k y 40 tok/s, permite ejecutar un modelo de clase 27B en una GPU de consumo para prototipado y uso interactivo local, siempre que el contexto se mantenga por debajo de 32k.
- Asistente de codigo en local: el checkpoint cabe en una sola GPU profesional o de consumo alta y puede integrarse en editores o terminales mediante el motor Glyd, evitando enviar codigo propietario a APIs externas.
- Generacion de documentacion tecnica y resumenes: el contexto de 32k en L40S o RTX A6000 permite procesar documentos largos completos en una pasada, con 31-30 tok/s segun la GPU.
- Experimentacion con cuantizacion: util para investigadores que quieran medir el impacto de una compresion a ~6,5 bits frente a bf16 (KL 0,00789) en tareas concretas antes de decidir una estrategia de despliegue.
- Servicio de inferencia de baja concurrencia: en L40S con 32k de contexto y 31 tok/s, adecuado para entornos internos con pocas peticiones simultaneas donde no se justifica un cluster.
- Evaluacion comparativa de variantes: junto con la variante swift del mismo autor, permite comparar en la misma maquina el equilibrio entre fidelidad (kestrel) y velocidad (swift) para un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo publica metricas de fidelidad y de rendimiento de inferencia:

| Metrica | Valor |
|---|---|
| Divergencia KL vs bf16 (WikiText-2) | 0,00789 |
| Tamano de descarga | 22,0 GB (59% menor que bf16, 53,8 GB) |
| Bits por peso | ~6,5 |
| Throughput en RTX 4090 | 40 tok/s, primer token 484 ms, 24,1 GB a 4k |
| Throughput en L40S | 31 tok/s, primer token 438 ms, 24,2 GB a 4k |
| Throughput en RTX A6000 | 30 tok/s, primer token 712 ms, 24,0 GB a 4k |

Medido el 2026-10-09 con glyd 0.29.4, una GPU por prueba y contexto de 4k tokens.

## Requisitos de hardware

- VRAM estimada: 24,0-24,2 GB en uso a contexto de 4k, segun la GPU medida.
- GPU recomendadas: RTX 4090 (40 tok/s, sin soporte de 32k), L40S (31 tok/s, soporta 32k), RTX A6000 (30 tok/s, soporta 32k).
- Cabe en GPU de consumo: si, en RTX 4090, pero limitado a contextos por debajo de 32k.
- Opciones de despliegue: exclusivamente el motor Glyd (`glyd run`), version 0.33.0 o superior, sobre Linux con driver NVIDIA 580 o posterior. No compatible con vLLM, llama.cpp, Ollama, TGI ni transformers por el momento.
- Latencia: primer token entre 438 ms (L40S) y 712 ms (RTX A6000) a contexto de 4k.
- Throughput: 30-40 tok/s en las GPUs medidas.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-27B bf16 (original) | 53,8 GB | no disponible | referencia (KL 0) | Apache-2.0 | transformers, vLLM y ecosistema estandar |
| Qwen FP8 | 29,5 GB | no disponible | no disponible | Apache-2.0 | ecosistema estandar |
| kestrel (este repo) | 22,0 GB | 32k (L40S, A6000) | KL 0,00789; 40 tok/s en RTX 4090 | Apache-2.0 | solo motor Glyd |
| swift (glyd) | 18,6 GB | no disponible | KL 0,0173; 46 tok/s en RTX 4090 | Apache-2.0 | solo motor Glyd |

La comparativa se limita a las variantes del mismo modelo base documentadas por el autor. No se dispone de datos de otros modelos de tamano similar para una comparacion cruzada.

## Limitaciones y advertencias

- Cuantizacion con perdida: la divergencia KL de 0,00789 implica una desviacion medible respecto a bf16; tareas sensibles a la fidelidad de la distribucion de probabilidad pueden degradarse.
- Compatibilidad restringida: no funciona con vLLM ni transformers, solo con el motor Glyd, lo que excluye su uso en la mayoria de stacks de produccion actuales.
- Requiere Linux con GPU NVIDIA y driver 580 o posterior; sin soporte documentado para otras plataformas.
- Sin vision: la parte multimodal del modelo base no esta incluida.
- Contexto de 32k no disponible en RTX 4090; en esa GPU el contexto queda limitado por debajo de 32k.
- Idiomas no declarados por el autor: no se puede garantizar el comportamiento multilingue sin evaluacion propia.
- Sin benchmarks de tareas publicados: no hay evidencia independiente de rendimiento en MMLU, HumanEval, GSM8K u otras pruebas.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero aplicables al modelo base y no mitigados por la cuantizacion.
- Licencia Apache-2.0 en los pesos, heredada del modelo base; el motor Glyd tambien es Apache-2.0, pero su uso en produccion depende del mantenimiento de un proyecto pequeno (42 descargas, 1 like en el momento de la consulta).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/glyd/Qwen3.5-27B-kestrel
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Commit del modelo base: https://huggingface.co/Qwen/Qwen3.5-27B/tree/fc05daec18b0a78c049392ed2e771dde82bdf654
- Variante swift del mismo autor: https://huggingface.co/glyd/Qwen3.5-27B-swift
- Repositorio del motor Glyd: https://github.com/surya-koritala/Glyd
- Instalador del motor Glyd: https://getglyd.com/install.sh
