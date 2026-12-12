# hizkifw/Inkling-2-Mini-Base-MLX-2bit-GPTQ

## Resumen

Inkling-2-Mini-Base-MLX-2bit-GPTQ es una cuantizacion comunitaria del modelo base thinkingmachines/Inkling-2-Mini-Base, publicada por el usuario hizkifw. Se trata de una build para mlx-lm pensada para ejecutarse sin swap en Macs con Apple Silicon de 16 GB, reduciendo los pesos de 18,18 GiB del original a 8,31 GiB (8,92 GB) mediante cuantizacion GPTQ de 2 bits en las capas de expertos y eliminando la torre de vision para dejar una variante solo de texto.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 26.070.385.152 parametros totales, organizado en 24 capas. La receta de cuantizacion aplica 2 bits GPTQ con group_size=64 (2,50 bpw) a los expertos MoE de las 24 capas (24,46B parametros), 6 bits a las proyecciones de atencion y al lm_head, y 4 bits a embed_tokens, manteniendo normas, routers, compuertas de mensajes del bucle y convoluciones cortas en fp32/bf16.

Su relevancia es practica: permite probar localmente un MoE de 26B en hardware de consumo Apple con una penalizacion medida de +0,1213 nats (+12,90% de perplejidad) frente al original en NVFP4/MXFP8. La licencia es Apache 2.0 y el repo ocupa 9,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con nucleo con bucle (inkling2_loop), 24 capas |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits GPTQ affine group_size=64 en expertos MoE; 6 bits affine group_size=64 en atencion y lm_head; 4 bits affine group_size=64 en embed_tokens; fp32/bf16 en normas, routers, compuertas y convoluciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repo de 9,0 GB; pesos efectivos 8,31 GiB / 8,92 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 24 capas y un diseno de nucleo con bucle (etiqueta inkling2_loop), en el que las capas 6 a 17 se reutilizan de forma iterativa; de ahi que la cuantizacion GPTQ se haya calibrado con acumulacion de Hessiana en tres pasadas sobre esas capas. Los expertos MoE concentran 24,46B de los 26,07B parametros totales. El original distribuia los expertos en NVFP4/MXFP8 y el resto de componentes en bf16, e incluia una torre de vision que esta build elimina.

La cuantizacion la realizo el autor de esta build, no Thinking Machines. Los expertos se cuantizaron con GPTQ (redondeo con compensacion de error de Hessiana) mas una busqueda de recorte en bfloat16 optima en MSE ponderada por Hessiana, calibrada sobre 49.152 tokens de FineWeb-Edu y WikiText-103. No hay informacion sobre el dataset de preentrenamiento del modelo base, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto: es una build solo de texto; la torre de vision ha sido eliminada, por lo que no procesa imagenes.
- Razonamiento y conocimiento general: hereda las capacidades del modelo base, aunque no se documentan en la informacion disponible.
- Codigo y matematicas: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el autor no declara idiomas.
- Modo thinking: no disponible.
- Vision y audio: no soportados en esta build (vision eliminada; audio no disponible).

## Casos de uso

- Pruebas locales en Mac de 16 GB: la build cabe en 8,31 GiB de pesos y permite ejecutar un MoE de 26B sin swap en Apple Silicon, util para evaluar el modelo antes de comprometer hardware mayor.
- Prototipado de pipelines de generacion de texto en portatiles: con mlx-lm se puede levantar un servidor local de inferencia para validar prompts, plantillas y flujos antes de pasar a produccion con el modelo completo.
- Investigacion sobre cuantizacion extrema: sirve como referencia reproducible de GPTQ a 2 bits en un MoE con capas en bucle, con NLL y perplejidad medidos frente al original.
- Evaluacion comparativa de calidad bajo cuantizacion: el delta de +0,1213 nats permite estudiar el impacto de 2 bits en tareas concretas frente a la version NVFP4/MXFP8.
- Generacion de texto offline y privada: al ejecutarse en local con MLX, es adecuado para entornos sin conectividad o con requisitos de privacidad de datos.
- Docencia y demos de MoE en Apple Silicon: permite mostrar el comportamiento de un modelo de 26B con expertos en hardware de consumo en talleres y clases.

## Benchmarks y rendimiento

| Build | Pesos | NLL held-out (nats/tok) | Perplejidad | Delta frente al original |
|---|---|---|---|---|
| Original (NVFP4+MXFP8) | 18,18 GiB | 1,9795 | 7,24 | referencia |
| Esta build (2 bits GPTQ, solo texto) | 8,31 GiB | 2,1008 | 8,17 | +0,1213 nats (+12,90% ppl) |

Validacion sobre 6.144 tokens held-out de FineWeb-Edu y WikiText-103. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/unificada estimada: 8,31 GiB de pesos; con overhead de mlx-lm, disenado para Macs de 16 GB de memoria unificada sin swap.
- GPU recomendadas: Apple Silicon (serie M) con al menos 16 GB de memoria unificada; el autor no especifica chips concretos.
- GPU NVIDIA: no aplicable de forma nativa, ya que el formato es MLX; requeriria conversion a otro runtime.
- Cabe en GPU de consumo: si, en Macs de 16 GB; no se documenta compatibilidad con RTX 4090 u otras GPU NVIDIA.
- Opciones de despliegue: mlx-lm con soporte de inkling2_loop (PR #2086); el autor proporciona un script start.sh con la variable INKLING_MODEL_ID. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pesos | Calidad (NLL held-out) | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-Base-MLX-2bit-GPTQ (esta build) | 26,07B | no disponible | 8,31 GiB | 2,1008 | Apache 2.0 | mlx-lm |
| thinkingmachines/Inkling-2-Mini-Base (original) | 26,07B | no disponible | 18,18 GiB | 1,9795 | Apache 2.0 | no disponible |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Perdida de calidad medible: +0,1213 nats de NLL y +12,90% de perplejidad frente al original, consecuencia de cuantizar los expertos a 2 bits.
- Solo texto: la torre de vision fue eliminada, por lo que no puede realizar tareas multimodales.
- Requiere mlx-lm con soporte de inkling2_loop (PR #2086); sin esa version el modelo no carga.
- Exclusivo de Apple Silicon: el formato MLX no se ejecuta de forma nativa en GPU NVIDIA ni en CPU convencional sin conversion.
- Idiomas no declarados: no hay informacion sobre cobertura linguistica, lo que impide garantizar calidad en castellano u otros idiomas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo base, no se documenta alineacion ni ajuste por instrucciones.
- Sesgos: no documentados por el autor.
- Contexto maximo: no disponible, lo que limita la planificacion de cargas con ventanas largas.
- Soporte comunitario: 0 descargas y 0 likes en el momento de la consulta; sin garantias de mantenimiento.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo cuantizado en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/hizkifw/Inkling-2-Mini-Base-MLX-2bit-GPTQ
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- PR de mlx-lm con soporte inkling2_loop: PR #2086 (referenciado en la model card; sin URL directa en la informacion disponible)
