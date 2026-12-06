# dfed24/Qwen2.5-1.5B-Instruct-gptq-3bit-mlx

## Resumen

Qwen2.5-1.5B-Instruct-gptq-3bit-mlx es una cuantizacion a 3 bits del modelo Qwen/Qwen2.5-1.5B-Instruct, desarrollada por Domenic Federico (usuario dfed24) para su uso con la libreria MLX de Apple en hardware Apple Silicon. El objetivo es reducir el peso del modelo de 3,1 GB en fp16 a 794 MB manteniendo la perplexity lo mas cerca posible del original, mediante una pipeline propia de cuantizacion GPTQ con error-feedback rounding, ajuste de rejilla alternado por grupo, refinamiento por descenso de coordenadas y un refit por minimos cuadrados de la rejilla de cada grupo.

El modelo base Qwen2.5-1.5B-Instruct es un transformer decoder-only de 1.543.714.304 parametros desarrollado por Alibaba Qwen, afinado para instrucciones y conversacion, con licencia Apache 2.0. Esta version cuantizada conserva la licencia del modelo base y esta pensada para inferencia local en Macs con chip M-series, donde MLX ofrece mejor rendimiento que otras alternativas.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de cuantizacion agresiva (3,5 bits por peso efectivos) que logra una perplexity de 10,38 en WikiText-2 frente a 10,67 de una cuantizacion 4-bit estandar de mlx_lm, con un 20% menos de memoria; por otro, advierte de una perdida severa en generacion de codigo (HumanEval pass@1 en torno al 14% frente al 37,2% en fp16), lo que la hace inadecuada para tareas de programacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizado con GPTQ a 3 bits para MLX |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta contexto largo, pero la model card no lo especifica) |
| Tipos de cuantizacion | 3 bits por peso (3,5 bits/peso efectivos), group size 64, embedding tied a 8 bits, resto en float16 |
| Idiomas soportados | no disponible (la model card no los enumera; hereda los del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx), repositorio de 0,8 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del Qwen2.5-1.5B-Instruct original, que es un transformer decoder-only con atencion causal estandar. No se ha reentrenado ni afinado: la model card describe exclusivamente el proceso de cuantizacion. La pipeline parte de GPTQ con error-feedback rounding y anade tres mejoras sobre el algoritmo clasico: un ajuste de rejilla alternado por grupo, un refinamiento de los codigos por descenso de coordenadas sobre el objetivo de la capa y un refit por minimos cuadrados de la rejilla de cada grupo en el mismo objetivo. El resultado son 3 bits por peso con group size 64, embedding tied a 8 bits y el resto de tensores en float16, con un total de 794 MB.

La calibracion se realizo sobre el split de entrenamiento de WikiText-2 y la evaluacion sobre el split de test del mismo corpus (in-domain), lo que el autor advierte explicitamente como caveat: los numeros en otros textos diferiran. No hay informacion sobre el dataset de instrucciones, RLHF o DPO del modelo base en la model card; esos detalles corresponden a la model card de Qwen/Qwen2.5-1.5B-Instruct, no a esta cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Instruct.
- Razonamiento y respuesta a instrucciones en formato chat.
- Generacion de codigo muy degradada: la propia model card desaconseja su uso para codigo (HumanEval pass@1 en torno al 14%).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta cuantizacion; el modelo base lo soporta, pero la cuantizacion a 3 bits puede degradarlo.
- Capacidades de agente y razonamiento multi-paso: no confirmadas para esta cuantizacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (thinking mode, vision, audio): no disponibles; el modelo base es solo texto.

## Casos de uso

- Prototipado local en Mac con Apple Silicon: el modelo ocupa 794 MB y se ejecuta con `mlx-lm` en un MacBook Pro M4 Pro a unos 81 tok/s bajo carga, lo que permite iterar en cuadernos y scripts sin GPU dedicada.
- Chat de asistencia en aplicaciones de escritorio macOS: al caber holgadamente en memoria unificada, se puede embeber en una app nativa que responda conversaciones cortas sin conexion.
- Clasificacion y etiquetado de texto en lote: para tareas de extraccion de entidades o clasificacion de documentos donde la perplexity importa mas que la generacion creativa, el modelo ofrece un buen equilibrio memoria/calidad.
- Resumen de documentos cortos y respuestas extractivas: adecuado para pipelines donde el texto de entrada es moderado y no se requiere codigo.
- Filtrado y moderacion de contenido en local: su tamano permite ejecutarlo en paralelo con otras tareas en el mismo Mac sin agotar la memoria.
- Educacion e investigacion sobre cuantizacion: sirve como caso de estudio reproducible de GPTQ a 3 bits con scripts publicos, util para comparar tecnicas de cuantizacion en MLX.
- No recomendado para generacion de codigo en produccion ni para tareas que requieran alta fidelidad en lenguajes de programacion.

## Benchmarks y rendimiento

Perplexity en WikiText-2 (test, 20 ventanas de 2048 tokens, MacBook Pro M4 Pro, MLX 0.32):

| Modelo | bits/peso | Perplexity | Tamano |
|---|---|---|---|
| Original fp16 | 16 | 9,38 | 3,1 GB |
| 4-bit round to nearest (mlx_lm convert -q) | 4,5 | 10,67 | ~1,0 GB |
| mlx_lm.awq 3-bit, embedding 8-bit | 3,5 | 12,43 | no disponible |
| GPTQ 3-bit con range-search grid (pipeline anterior) | 3,5 | 10,90 | 794 MB |
| Este modelo | 3,5 | 10,38 | 794 MB |

HumanEval pass@1 (164 problemas, greedy, evaluado en NVIDIA A10G con vLLM 0.29, 2026-10-04):

| Modelo | pass@1 |
|---|---|
| fp16 | 37,2% |
| Modelos 4-bit del autor | 32-35% |
| AWQ 4-bit oficial de Qwen | 34,1% |
| GPTQ-Int4 oficial de Qwen | 27,4% |
| Este modelo 3-bit | ~14% |

Otros datos: misma receta aplicada a SmolLM2-1.7B-Instruct pasa de 11,49 a 10,20 de perplexity (fp16 8,94); la dispersion entre tres semillas de la pipeline es de 0,02. Velocidad de decodificacion: unos 81 tok/s frente a 90 tok/s del modelo 4-bit de la comunidad, con un 20% menos de memoria.

## Requisitos de hardware

- VRAM/memoria: 794 MB de pesos en disco; en memoria unificada de Apple Silicon se recomienda al menos 2-3 GB libres para el modelo y el contexto.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con MLX. En GPU NVIDIA se puede ejecutar via vLLM, como hizo el autor en una A10G para la evaluacion de HumanEval.
- Cabe en GPU consumer: si, en cualquier Mac con chip M-series y en GPUs NVIDIA con al menos 4 GB de VRAM si se convierte a otro formato.
- Opciones de despliegue: `mlx-lm` (recomendado, `python -m mlx_lm generate`), vLLM 0.29 o superior para evaluacion en NVIDIA; no se mencionan Ollama, llama.cpp ni TGI en la informacion disponible.
- Latencia y throughput: unos 81 tok/s en MacBook Pro M4 Pro bajo carga, aproximadamente un 10% por debajo del modelo 4-bit de la comunidad (90 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexity WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (3-bit MLX) | 1,54 B | no disponible | 10,38 | Apache 2.0 | Hugging Face, MLX |
| Qwen2.5-1.5B-Instruct 4-bit (mlx_lm) | 1,54 B | no disponible | 10,67 | Apache 2.0 | Hugging Face, MLX |
| Qwen2.5-1.5B-Instruct AWQ 3-bit (mlx_lm.awq) | 1,54 B | no disponible | 12,43 | Apache 2.0 | Hugging Face, MLX |
| Qwen2.5-1.5B-Instruct fp16 | 1,54 B | no disponible | 9,38 | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque la model card no ofrece datos frente a otros modelos de tamano similar. En codigo, el modelo queda muy por debajo de las variantes 4-bit (14% frente a 32-35% en HumanEval), por lo que la eleccion entre esta version y una 4-bit depende de si la prioridad es memoria o fidelidad en programacion.

## Limitaciones y advertencias

- Perdida severa en generacion de codigo: HumanEval pass@1 en torno al 14% frente al 37,2% en fp16; el autor recomienda usar un modelo 4-bit para codigo.
- Calibracion in-domain: calibrado en WikiText-2 train y evaluado en WikiText-2 test, por lo que los numeros de perplexity pueden no trasladarse a otros dominios.
- Sesgos: no documentados en la model card; hereda los del modelo base Qwen2.5-1.5B-Instruct, no evaluados aqui.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; previsible en un modelo de 1,5 B parametros cuantizado a 3 bits.
- Limitaciones de contexto e idioma: no especificadas en la model card; consultar la del modelo base para el contexto real.
- Restricciones de licencia: Apache 2.0, permite uso comercial, pero se heredan los terminos del modelo base.
- Dependencia de MLX: el formato esta pensado para Apple Silicon; para otros entornos hay que reconvertir o usar el modelo base.
- Repositorio con muy poca traccion (86 descargas, 0 likes) y creado en 2026, por lo que la validacion externa es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dfed24/Qwen2.5-1.5B-Instruct-gptq-3bit-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de la pipeline de cuantizacion: https://github.com/dfed25/mlx-gptq
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
