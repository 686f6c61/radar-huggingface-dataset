# glyd/Qwen3.5-0.8B-swift

## Resumen

Qwen3.5-0.8B-swift es una cuantizacion del modelo Qwen/Qwen3.5-0.8B publicada por el usuario glyd bajo el nivel de compresion que el autor denomina "linnet". Se trata de un checkpoint de aproximadamente 5,5 bits por peso, obtenido cuantizando una sola vez los pesos originales en bf16, que reduce el tamano de descarga de 1,5 GB a 0,52 GB (un 65 % menos). No es una cuantizacion sin perdida: la divergencia KL respecto al modelo bf16 es de 0,0278 medida sobre WikiText-2.

El modelo hereda la arquitectura y el entrenamiento del Qwen3.5-0.8B original, un transformer de tipo qwen3_5 con 752.393.024 parametros segun la model card (518.344.115 segun los metadatos de safetensors). La propuesta de valor es el despliegue en GPUs de consumo con contextos largos: la model card reporta que cabe con 32k de contexto en una RTX 4090, una L40 y una RTX A6000, con un consumo de memoria de 1,2-1,4 GB a 4k de contexto.

Es relevante ahora porque ofrece una via de ejecucion de un modelo de la familia Qwen3.5 en hardware modesto, con un motor propio (Glyd) que alcanza 724 tok/s en RTX 4090. La contrapartida es que solo funciona con el motor Glyd, no con vLLM ni transformers, y que la parte de vision del modelo base no esta incluida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (qwen3_5), cuantizado a ~5,5 bits por peso |
| Parametros totales | 752.393.024 (model card) / 518.344.115 (safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32k (segun model card) |
| Tipos de cuantizacion | Cuantizacion propia "linnet" a ~5,5 bits por peso; el Hub la etiqueta como 8-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria glyd) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del Qwen/Qwen3.5-0.8B original (commit 2fc06364), no un modelo entrenado desde cero. La model card indica que se cuantizo una sola vez desde los pesos bf16 y que el resultado ocupa unos 5,5 bits por peso, con un tamano de descarga de 0,52 GB frente a los 1,5 GB del bf16. La divergencia KL respecto al bf16 es de 0,0278 sobre WikiText-2, lo que lo situa como una cuantizacion con perdida (lossy) pero cercana al original.

La arquitectura subyacente es la del Qwen3.5-0.8B, un transformer de la familia qwen3_5. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que la model card no los detalla. La innovacion tecnica destacable es el propio esquema de cuantizacion de Glyd y su motor de inferencia, que incluye soporte de contexto de 32k con un consumo de memoria muy reducido.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline text-generation y la etiqueta conversational.
- Razonamiento y generacion de codigo: capacidades heredadas del Qwen3.5-0.8B original, aunque no se detallan en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no esta relleno.
- Vision: el modelo base incluye una parte de vision, pero esta cuantizacion es solo de texto y no la incluye.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de consumo: con 1,3 GB de memoria a 4k de contexto en una RTX 4090, el modelo se puede ejecutar junto a otras cargas en la misma GPU, lo que lo hace adecuado para prototipos y demos locales.
- Asistentes conversacionales de baja latencia: los 35 ms hasta el primer token y los 724 tok/s en RTX 4090 permiten respuestas casi instantaneas en chat multi-turno.
- Procesamiento de documentos largos: el soporte de 32k de contexto en RTX 4090, L40 y RTX A6000 permite resumir o extraer informacion de textos extensos sin dividirlos en fragmentos.
- Generacion de texto en pipelines por lotes: el throughput de 497-724 tok/s segun GPU hace viable el procesamiento masivo de prompts en entornos con una sola tarjeta.
- Experimentacion e investigacion: al ser una cuantizacion Apache-2.0 de un modelo pequeno, sirve para estudiar el impacto de la cuantizacion (KL de 0,0278) frente al bf16 en tareas concretas.
- Inferencia en servidores con L40 o RTX A6000: la model card reporta 604 y 497 tok/s respectivamente, con soporte de 32k de contexto, lo que encaja en despliegues de laboratorio o edge con NVIDIA.
- Evaluacion comparativa de niveles de cuantizacion: junto con la variante kestrel del mismo autor (0,62 GB, KL 0,00725), permite medir el compromiso entre tamano y fidelidad.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.). Los unicos datos de rendimiento son de velocidad, memoria y fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Tamano de descarga | 0,52 GB (65 % menor que bf16) |
| KL vs bf16 (WikiText-2) | 0,0278 |
| Tokens/s en RTX 4090 | 724 |
| Tokens/s en L40 | 604 |
| Tokens/s en RTX A6000 | 497 |
| Primer token en RTX 4090 | 35 ms |
| Primer token en L40 | 34 ms |
| Primer token en RTX A6000 | 53 ms |
| Memoria a 4k de contexto | 1,2-1,4 GB segun GPU |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1,3 GB en RTX 4090, 1,4 GB en L40 y 1,2 GB en RTX A6000, medidos a 4k de contexto.
- Contexto de 32k: confirmado en RTX 4090, L40 y RTX A6000.
- GPUs recomendadas: RTX 4090, L40, RTX A6000 (las unicas con datos publicados).
- Cabe en GPU de consumo: si, al menos en RTX 4090 con 32k de contexto.
- Opciones de despliegue: exclusivamente el motor Glyd (`glyd run`), version 0.35.1 o superior; requiere Linux, GPU NVIDIA y driver 580 o superior. No es compatible con vLLM ni transformers por ahora.
- Latencia y throughput: 35 ms hasta el primer token y 724 tok/s en RTX 4090; 34 ms y 604 tok/s en L40; 53 ms y 497 tok/s en RTX A6000.

## Comparativa con modelos similares

| Modelo | Tamano | Menor que bf16 | KL vs bf16 | RTX 4090 | Licencia |
|---|---|---|---|---|---|
| bf16 (original Qwen3.5-0.8B) | 1,5 GB | – | 0 | – | Apache-2.0 |
| glyd/Qwen3.5-0.8B-kestrel | 0,62 GB | 59 % | 0,00725 | 673 tok/s | Apache-2.0 |
| glyd/Qwen3.5-0.8B-swift (linnet) | 0,52 GB | 65 % | 0,0278 | 724 tok/s | Apache-2.0 |

La comparativa se limita a las variantes del mismo autor y al modelo base, que son los unicos datos disponibles. No se dispone de comparaciones con cuantizaciones de otros formatos (GGUF, AWQ, GPTQ) en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion con perdida: la divergencia KL de 0,0278 respecto al bf16 implica degradacion en las probabilidades de siguiente token; no es adecuada si se requiere maxima fidelidad.
- Compatibilidad restringida: solo funciona con el motor Glyd en Linux con GPU NVIDIA y driver 580 o superior; no es compatible con vLLM ni transformers.
- Solo texto: la parte de vision del modelo base no esta incluida.
- Idiomas: no se especifican los idiomas soportados.
- Riesgo de alucinacion: no cuantificado en la model card; al ser un modelo de 0,8B, es esperable un riesgo mayor que en modelos de mayor tamano.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia: Apache-2.0 para los pesos y para el motor Glyd, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-0.8B.
- Etiquetas del Hub: la etiqueta "8-bit" y el "Model size" cuentan bytes empaquetados; el checkpoint real es de unos 5,5 bits por peso.
- Parametros: existe discrepancia entre los 752.393.024 de la model card y los 518.344.115 de safetensors; conviene tenerlo en cuenta al estimar recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glyd/Qwen3.5-0.8B-swift
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Commit del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Variante kestrel: https://huggingface.co/glyd/Qwen3.5-0.8B-kestrel
- Repositorio del motor Glyd: https://github.com/surya-koritala/Glyd
- Instalador de Glyd: https://getglyd.com/install.sh
