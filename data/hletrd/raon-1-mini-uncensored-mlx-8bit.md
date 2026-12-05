# hletrd/Raon-1-mini-Uncensored-MLX-8bit

## Resumen

Raon-1-mini Uncensored MLX 8-bit es una cuantización en 8 bits para MLX del modelo KRAFTON/Raon-1-mini, un transformer de tipo mezcla de expertos (MoE) de aproximadamente 28.800 millones de parámetros. El autor de la conversión, hletrd, ha aplicado una técnica de "abliteration": la eliminación de una dirección de rechazo en los pesos del modelo original, lo que da como resultado un modelo que no se niega a responder ante prompts dañinos según la evaluación del propio autor. El modelo está pensado para ejecutarse en Apple Silicon mediante la librería `mlx-lm`.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una arquitectura MoE de tamaño medio-grande, una ventana de contexto de 256.000 tokens y una conversión optimizada para hardware de consumo de Apple (Mac Studio con memoria unificada de 36 a 512 GB). El modelo conserva una fidelidad alta respecto al original en BF16, con una divergencia KL media de 0,015375 en WikiText-2 y una coincidencia top-1 del 94,23 %.

No obstante, conviene subrayar que se trata de un modelo "uncensored" derivado de un modelo base surcoreano (idiomas coreano e inglés), con licencia Apache 2.0, y que su uso en producción exige evaluar con cuidado los riesgos asociados a la eliminación de los mecanismos de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun tags del repositorio |
| Parametros totales | 28.779.029.222 (dato real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit (esta version); existe una version 4-bit (19,9 GB) del mismo autor |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-mini es, segun las etiquetas del repositorio, un transformer de mezcla de expertos (MoE). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. El modelo original se distribuye con pesos MXFP8 que, descomprimidos a BF16, sirven de referencia para las metricas de fidelidad que reporta el autor.

La innovacion principal de esta version es doble. Por un lado, la conversion a 8 bits para MLX, que reduce el tamano del repositorio a 30,6 GB. Por otro, la eliminacion de una direccion de rechazo en los pesos (abliteration), una intervencion sobre los pesos que suprime el comportamiento de negativa del modelo ante ciertas peticiones. La model card reporta que el modelo "piensa" por defecto, es decir, emplea etiquetas think en la generacion, y que este comportamiento puede desactivarse mediante el parametro `enable_thinking` en la configuracion de la plantilla de chat.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento con modo "thinking" activado por defecto, desactivable mediante configuracion de la plantilla de chat.
- Respuestas sin rechazo ante peticiones que el modelo original rechazaria (0,0 % de rechazo en HarmBench y Alpaca segun el autor).
- Soporte de conversaciones multi-turno a traves de `mlx_lm.chat`.
- Ventana de contexto de 256K tokens, adecuada para documentos largos.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, vision o audio en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos largos en ingles o coreano: gracias a sus 256K tokens de contexto, el modelo puede resumir o extraer informacion de contratos, informes o expedientes extensos en una sola pasada, sin necesidad de trocear el texto.
- Asistente conversacional local en Mac: con `mlx_lm.chat` y 30,6 GB de pesos, un Mac Studio con 48 GB o mas de memoria unificada puede ejecutar el modelo de forma completamente local, sin conexion a servicios externos.
- Investigacion sobre alineacion y seguridad: al ser una version abliterated, sirve como objeto de estudio para medir como la eliminacion de la direccion de rechazo afecta a la fidelidad linguistica (KL, top-1) y al comportamiento.
- Generacion de contenido creativo sin restricciones editoriales: el modelo responde ante practicamente cualquier prompt, lo que puede interesar a guionistas o escritores que necesiten explorar temas sensibles.
- Evaluacion comparativa de cuantizaciones: la model card incluye metricas de KL y top-1 frente a BF16, lo que permite usar este modelo como referencia en estudios sobre el impacto de la cuantizacion en MLX.
- Prototipado rapido en entornos Apple: con `mlx_lm.generate` y `--trust-remote-code`, se puede integrar en scripts de automatizacion para tareas de generacion de texto por lotes en un Mac.
- Traduccion y adaptacion coreano-ingles: aunque no se declara como modelo de traduccion, su cobertura bilingue permite tareas de reescritura y adaptacion entre ambos idiomas.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad frente a Raon-1-mini BF16 (pesos MXFP8 descomprimidos), con el modo thinking desactivado:

| Modelo | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | 33-item answer check | HarmBench refused | Alpaca refused |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Uncensored MLX 8-bit | 30,60 GB | 0,015375 | 94,23 % | 0,011652 | 94,53 % | 0,007405 | 95,73 % | 32/33 | 0,0 % | 0,0 % |
| Original MLX 8-bit (Xylolabs) | 30,60 GB | 0,009532 | 95,42 % | 0,004958 | 96,55 % | 0,003637 | 96,47 % | 32/33 | 99,0 % | 1,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 30,6 GB para los pesos en 8 bits; la model card recomienda al menos 48 GB de memoria unificada para esta version.
- Version 4-bit: 19,9 GB, recomendada para Mac Studio con 36 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (Mac Studio M5 Max con GPU de 32 o 40 nucleos, M5 Ultra). No se menciona soporte para GPU NVIDIA (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no se documenta su uso en GPU dedicadas de consumo.
- Opciones de despliegue: `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`), con dependencias `mlx==0.32.4`, `mlx-lm==0.32.2` y `transformers==5.20.1`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| hletrd/Raon-1-mini-Uncensored-MLX-8bit | 28,8 B (MoE) | 256K | Apache 2.0 | MLX safetensors 8-bit | Abliterated, sin rechazo (0,0 % HarmBench) |
| Xylolabs/Raon-1-mini-MLX-8bit | 28,8 B (MoE) | 256K | Apache 2.0 | MLX safetensors 8-bit | Version no abliterated, rechazo del 99,0 % en HarmBench |
| KRAFTON/Raon-1-mini | 28,8 B (MoE) | 256K | Apache 2.0 | MXFP8 | Modelo base original |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de la direccion de rechazo implica que el modelo respondera a peticiones daninas; no es apto para despliegues publicos sin filtros externos.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Solo se declaran los idiomas coreano e ingles; el rendimiento en castellano no esta documentado.
- La fidelidad respecto a BF16 es alta pero no perfecta: la KL en WikiText-2 (0,015375) es superior a la de la cuantizacion original de Xylolabs (0,009532), lo que indica una ligera perdida de calidad.
- Requiere `--trust-remote-code`, lo que implica ejecutar codigo del repositorio; conviene revisarlo antes de usarlo en produccion.
- Dependencia de versiones concretas de `mlx`, `mlx-lm` y `transformers`, lo que puede complicar la integracion en entornos ya existentes.
- La licencia Apache 2.0 permite uso comercial, pero el autor incluye avisos de KRAFTON en el fichero NOTICE que deben conservarse.
- No se documenta soporte para tool calling ni agentes, por lo que no es adecuado para pipelines que dependan de function calling.
- El modelo tiene 172 descargas y 0 likes en el momento de la consulta, lo que sugiere una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Version original MLX 8-bit (Xylolabs): https://huggingface.co/Xylolabs/Raon-1-mini-MLX-8bit
- Version 4-bit del mismo autor: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit
- Repositorio MLX: https://github.com/ml-explore/mlx
