# hizkifw/Inkling-2-Mini-Base-MLX-3bit-GPTQ

## Resumen

Inkling-2-Mini-Base-MLX-3bit-GPTQ es una cuantizacion comunitaria del modelo base thinkingmachines/Inkling-2-Mini-Base, publicada por el usuario hizkifw. Se trata de una build para mlx-lm (Apple Silicon) que reduce el peso de los pesos de 18,18 GiB a 10,80 GiB mediante cuantizacion GPTQ de 3 bits en las capas MoE y 6 bits en las proyecciones de atencion, con el objetivo explicito de que el modelo quepa en Macs de 16 GB de memoria unificada. La torre de vision se ha eliminado, por lo que esta variante es exclusivamente de texto.

El modelo subyacente es un transformer MoE con un nucleo "looped": las capas 6 a 17 se ejecutan tres veces por token, mientras que las capas 0 a 5 y 18 a 23 se ejecutan una sola vez. Los pesos originales usan NVFP4 (4,5 bits por peso) y MXFP8; esta build los reemplaza por GPTQ afin de 3 bits con group_size 64 en el nucleo y 128 en las capas externas. El resultado son 26.070.385.152 parametros totales y un repositorio de 11,6 GB.

La relevancia de esta ficha es doble: por un lado documenta una receta de cuantizacion concreta y verificable (calibracion con 49.152 tokens, acumulacion Hessiana en tres pasadas) que degrada la perplejidad solo un 2,11 % respecto al original; por otro, ilustra el estado del ecosistema de cuantizacion para Apple Silicon aplicado a arquitecturas MoE con capas recurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con nucleo recurrente (looped core), capas 6-17 ejecutadas 3x/token |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ afin 3 bits (group_size 64 en nucleo, 128 en capas externas), 6 bits en atencion y lm_head, 4 bits en embed_tokens, fp32/bf16 en normas y routers |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) y una innovacion estructural: un nucleo de capas recurrentes. Las capas 6 a 17 se ejecutan tres veces por token, mientras que las capas 0 a 5 y 18 a 23 se ejecutan una sola vez. El modelo incluye ademas "loop message gates", convoluciones cortas y routers que permanecen sin cuantizar. Los pesos originales del modelo base emplean NVFP4 (4,5 bits por peso) en los expertos del nucleo y MXFP8 o NVFP4 en las capas externas, con atencion y lm_head en bf16.

Esta build concreta no entrena el modelo, sino que lo cuantiza. La receta GPTQ aplica redondeo con compensacion de error Hessiano y una busqueda en rejilla de escalas y sesgos en bfloat16 optimizada para MSE ponderado por Hessiana. La calibracion usa 49.152 tokens de FineWeb-Edu y WikiText-103, con acumulacion Hessiana en tres pasadas completas sobre las capas del nucleo recurrente, lo que tiene en cuenta que esas capas procesan el mismo token varias veces. La torre de vision se elimina por completo.

## Capacidades

- Generacion de texto: el modelo es una build text-only; la torre de vision ha sido eliminada, por lo que no procesa imagenes.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, no verificadas de forma independiente en esta cuantizacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card no documenta idiomas.
- Capacidad especial: arquitectura con nucleo recurrente, que reutiliza las mismas capas tres veces por token para aumentar la profundidad efectiva sin aumentar el numero de parametros.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac de 16 GB: el caso de uso principal de esta build. Con 10,80 GiB de pesos, el modelo deja margen para el contexto y el runtime en un Apple Silicon de 16 GB de memoria unificada, algo imposible con los 18,18 GiB del original.
- Prototipado y experimentacion en portatil: desarrolladores que quieran evaluar la arquitectura de nucleo recurrente de Inkling-2 sin acceso a GPUs de datacenter pueden ejecutarla con mlx-lm en hardware de consumo.
- Evaluacion de recetas de cuantizacion: la model card documenta NLL y perplejidad retenida, lo que la convierte en una referencia util para comparar estrategias GPTQ de 3 bits frente a NVFP4 en arquitecturas MoE.
- Generacion de texto offline y privacidad: al ejecutarse integramente en local, es adecuada para tareas de redaccion o resumen sobre documentos sensibles que no deben salir del dispositivo.
- Fine-tuning ligero o adaptadores sobre la base cuantizada: no recomendado directamente sobre esta build, pero util como referencia de pesos para estudiar el impacto de la cuantizacion antes de entrenar adaptadores sobre el modelo original.
- Docencia e investigacion: sirve para ilustrar en un articulo o clase como se comporta una arquitectura MoE con capas recurrentes bajo cuantizacion agresiva, con metricas concretas de degradacion.

## Benchmarks y rendimiento

La model card solo publica validacion de calidad de la cuantizacion, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Build | Pesos | NLL retenida (nats/tok) | Perplejidad | Delta vs original |
|---|---|---|---|---|
| Original (NVFP4+MXFP8) | 18,18 GiB | 1,9795 | 7,24 | referencia |
| Esta build (GPTQ 3 bits, text-only) | 10,80 GiB | 2,0004 | 7,39 | +0,0209 nats (+2,11 % ppl) |

La validacion se realizo sobre 6.144 tokens retenidos de FineWeb-Edu y WikiText-103. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 10,80 GiB de pesos; con overhead de runtime y contexto conviene reservar 12-14 GB de memoria unificada.
- Hardware objetivo: Apple Silicon con 16 GB o mas de memoria unificada (M1, M2, M3, M4 en sus variantes base y superiores).
- GPU CUDA: no aplicable; el formato es MLX y requiere el stack de Apple. No se puede cargar en vLLM, TGI ni llama.cpp.
- Opciones de despliegue: mlx-lm con soporte para la arquitectura inkling2_loop (PR #2086). El autor menciona un lanzador llamado Inky mediante la variable INKLING_MODEL_ID.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Peso | Licencia | Notas |
|---|---|---|---|---|---|
| Esta build (Inkling-2-Mini-Base MLX 3-bit GPTQ) | 26,07 B | MLX safetensors | 10,80 GiB | apache-2.0 | Text-only, Apple Silicon |
| thinkingmachines/Inkling-2-Mini-Base (original) | 26,07 B | safetensors bf16/NVFP4 | 18,18 GiB | apache-2.0 | Incluye vision, requiere mas memoria |
| Otras cuantizaciones GGUF del mismo base | no disponible | GGUF | no disponible | apache-2.0 | No documentadas en la informacion disponible |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento funcional con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo texto: la torre de vision se ha eliminado, por lo que no puede procesar imagenes a diferencia del modelo base.
- Perdida de calidad medible: +2,11 % de perplejidad y +0,0209 nats de NLL respecto al original; en tareas sensibles a la precision numerica el impacto puede ser mayor que en perplejidad.
- Dependencia de software: requiere una version de mlx-lm con soporte para inkling2_loop (PR #2086); sin ella el modelo no carga.
- Exclusivo de Apple Silicon: no es portable a CUDA ni a CPU generica mediante llama.cpp u Ollama.
- Idiomas no documentados: la model card no especifica cobertura linguistica, por lo que no se puede garantizar un buen comportamiento en castellano ni en otros idiomas.
- Sesgos y alucinacion: no evaluados en la informacion disponible; al ser una cuantizacion de un modelo base sin ajuste de instrucciones, es esperable una menor robustez conversacional y mayor tendencia a continuar texto que a seguir instrucciones.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base original y de los datos de calibracion.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, sin mantenimiento ni issues documentados; tratar como build experimental.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hizkifw/Inkling-2-Mini-Base-MLX-3bit-GPTQ
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- mlx-lm (libreria): https://github.com/ml-explore/mlx-lm
- PR #2086 de mlx-lm (soporte inkling2_loop): no disponible como URL verificada en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
