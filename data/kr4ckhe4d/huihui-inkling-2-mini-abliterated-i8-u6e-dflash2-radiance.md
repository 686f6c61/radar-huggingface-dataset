# kr4ckhe4d/huihui-inkling-2-mini-abliterated-i8-u6e-dflash2-radiance

## Resumen

Este repositorio contiene un contenedor de inferencia en formato `.rad` para el motor Radiance, construido a partir de `huihui-ai/Huihui-Inkling-2-Mini-abliterated` (una version de Inkling 2 Mini de Thinking Machines con los rechazos ablacionados) y del drafter `incoai/Inkling-2-Mini-DFlash2`, con la torre de vision incluida. Lo publica el usuario kr4ckhe4d y esta orientado a GPUs AMD mediante ROCm, con decodificacion especulativa DFlash2 y cuantizacion mixta: atencion y cabeza de salida en int8 rotado, expertos enrutados en 6 bits IQR y drafter en 4 bits IQR.

El modelo es multimodal (entrada de texto e imagen) y de arquitectura Mixture-of-Experts, aunque no se detallan en la informacion disponible el numero de parametros ni la longitud de contexto nativa del modelo base. La relevancia practica reside en el empaquetado: un unico archivo de 20,55 GiB con receta reproducible, decodificacion especulativa integrada y un rendimiento medido de 238,6 tok/s en dos GPUs Radeon (R9700 de 32 GB y RX 9070 XT de 16 GB), frente a 52,0 tok/s del GGUF Q8_0 del mismo modelo en llama.cpp.

La licencia declarada es Apache-2.0, heredada del modelo y del drafter. El modelo base ha sido sometido a abliteration, por lo que sus filtros de seguridad estan reducidos de forma significativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (Inkling 2 Mini) con torre de vision; drafter DFlash2 para decodificacion especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 200.000 tokens en la conversion (`--max-ctx 200000`); 131.072 tokens en la configuracion de servicio de ejemplo |
| Tipos de cuantizacion | Atencion y cabeza de salida: int8 rotado (Hadamard sobre cada 128 de K, escala bf16 por 128 columnas, round-to-nearest con busqueda de escala); expertos enrutados: 6 bits IQR (trellis codes `u6 tcq=16`, Hadamard-rotado, forma GPTQ sin datos de calibracion); drafter: 4 bits IQR con proyecciones down del MLP en int8; torre de vision: bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor `.rad` (Radiance 2.9.0); el modelo base se distribuye tambien en GGUF (referencia a Q8_0 y BF16 en las mediciones) |

## Arquitectura y entrenamiento

El modelo subyacente es Inkling 2 Mini de Thinking Machines, un transformer de tipo Mixture-of-Experts segun la nomenclatura de "expertos enrutados" que emplea la model card. Sobre el se aplica una abliteration realizada por huihui-ai que reduce los mecanismos de rechazo del modelo original. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica principal del contenedor es la combinacion de cuantizacion agresiva con decodificacion especulativa: el drafter DFlash2 de incoai, entrenado sobre el Inkling original, se incluye en 4 bits IQR y permite generar varios tokens por paso de verificacion (`num-speculative-tokens: 7`, `draft-window: adaptive`). La atencion usa rotacion de Hadamard para reducir el error de cuantizacion int8, y los expertos emplean codigos trellis de 6 bits con forma GPTQ y Hessiana identidad (sin calibracion). El conversor reporta el mismo error de cuantizacion que en el modelo stock: 2,24e-2 en expertos y 6,3e-3 en atencion. La torre de vision se anade en bf16 mediante `rad-convert --add-vision`.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`reasoning_effort` 0, low, medium, high, con presupuestos de 2048, 8192 y 12288 tokens).
- Entrada multimodal de texto e imagen (`pipeline_tag: image-text-to-text`), con torre de vision incluida en el contenedor.
- Decodificacion especulativa integrada mediante el drafter DFlash2.
- Servicio de API compatible con OpenAI en el puerto 8060, con soporte de texto e imagenes.
- Cache de prefijos configurable (`prefix-cache-mib`) y procesamiento por lotes (`max-num-seqs: 4`).
- Capacidades multilingues: no disponible.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en hardware AMD: el contenedor esta disenado para ROCm y el motor Radiance, lo que permite desplegar un MoE multimodal cuantizado en GPUs Radeon sin depender de CUDA. Con dos tarjetas (R9700 de 32 GB y RX 9070 XT de 16 GB) se obtienen 238,6 tok/s en decodificacion, un rendimiento muy superior al GGUF Q8_0 en llama.cpp sobre el mismo hardware.
- Asistente multimodal de sobremesa: la torre de vision en bf16 permite enviar imagenes junto con texto a traves de la API compatible con OpenAI, util para transcripcion de capturas, analisis de documentos escaneados o descripcion de imagenes en un flujo local.
- Procesamiento de contextos largos: la configuracion admite hasta 131.072 tokens en servicio (200.000 en la conversion), adecuada para analisis de repositorios, resumen de documentacion extensa o conversaciones multi-turno largas con KV cache en bf16.
- Generacion de codigo y tareas tecnicas: el modelo base Inkling 2 Mini esta orientado a razonamiento y generacion; el contenedor expone niveles de esfuerzo de razonamiento que permiten ajustar el presupuesto de tokens segun la complejidad de la tarea.
- Investigacion sobre abliteration y seguridad: al tratarse de una version con filtros reducidos, es util como objeto de estudio para medir el impacto de la abliteration en calidad (la model card reporta KLD de 0,00266 frente al BF16 de huihui) y en comportamiento.
- Evaluacion de cuantizacion y decodificacion especulativa: la receta reproducible (`inkling2-mini-i8-u6e-dflash2.recipe`) y las mediciones de KLD y velocidad permiten reproducir experimentos de compresion mixta int8/6-bit/4-bit sobre un MoE multimodal.
- Despliegue en entornos con VRAM limitada: con `tp: 1` cabe en una sola tarjeta de 32 GB (unos 31,5 GB de VRAM) y con `tp: 2` reparte 14,7 + 15,3 GB entre dos GPUs, bloqueando unos 4,7 GiB de RAM del host.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si incluye metricas de fidelidad de cuantizacion y velocidad:

| Metrica | Este archivo | GGUF Q8_0 de huihui (llama.cpp) |
|---|---|---|
| KLD media frente a BF16 de huihui | 0,00266 ± 0,00009 | 0,00189 ± 0,00007 |
| Mismo token top-1 | 98,23% | 98,63% |
| Velocidad de decodificacion (R9700 + RX 9070 XT, 128K, bf16 KV) | 238,6 tok/s | 52,0 tok/s |

La misma receta aplicada al Inkling stock obtiene 0,00272 de KLD frente al BF16 stock. El build del modelo stock midio 229,5-230,9 tok/s en la misma configuracion de dos tarjetas y 163,7 tok/s solo con la R9700; el prefill fue de aproximadamente 8,6K tok/s a 8K de contexto en dos tarjetas. Las mediciones de KLD se hicieron con 32 prompts de chat respondidos de forma greedy y top-20 logprobs.

## Requisitos de hardware

- VRAM: 14,7 + 15,3 GB en dos tarjetas con `tp: 2`; aproximadamente 31,5 GB en una sola tarjeta con `tp: 1`. El contenedor ocupa 20,55 GiB en disco y bloquea unos 4,7 GiB de RAM del host.
- GPUs recomendadas: Radeon AI PRO R9700 (32 GB) y RX 9070 XT (16 GB), ambas con ROCm. No se mencionan GPUs NVIDIA en la informacion disponible.
- Cabe en GPU de consumo: si, en una Radeon de 32 GB con `tp: 1`; en una de 16 GB no cabe el modelo completo con la configuracion indicada.
- Opciones de despliegue: Radiance 2.9.0 en Docker sobre ROCm (`stilldeadcode/radiance:2.9.0`), con API compatible con OpenAI en el puerto 8060. El modelo base tambien esta disponible en GGUF para llama.cpp, aunque con rendimiento mucho menor en este hardware.
- Latencia y throughput: 238,6 tok/s de decodificacion con DFlash2 en dos tarjetas a 128K de contexto y bf16 KV; prefill de aproximadamente 8,6K tok/s a 8K en dos tarjetas. No se proporcionan cifras de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este contenedor (huihui Inkling 2 Mini abliterated, i8/u6e, DFlash2) | no disponible (MoE) | 131.072 en servicio; 200.000 en conversion | 238,6 tok/s en R9700 + RX 9070 XT; KLD 0,00266 frente a BF16 | Apache-2.0 | Hugging Face, formato `.rad` |
| huihui-ai/Huihui-Inkling-2-Mini-abliterated (BF16) | no disponible | no disponible | Referencia de calidad (KLD 0) | Apache-2.0 | Hugging Face |
| GGUF Q8_0 de huihui (llama.cpp) | no disponible | no disponible | 52,0 tok/s en el mismo hardware; KLD 0,00189 | Apache-2.0 | Hugging Face |
| Build stock de Inkling 2 Mini (i8/u6e, DFlash2) | no disponible | no disponible | 229,5-230,9 tok/s en dos tarjetas; 163,7 tok/s en R9700; KLD 0,00272 frente a BF16 stock | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Filtros de seguridad reducidos: la abliteration disminuye de forma significativa el rechazo del modelo; la propia model card advierte de riesgo de salidas sensibles o controvertidas y de que el modelo no es adecuado para audiencias generales, menores o aplicaciones con filtrado estricto.
- Uso recomendado solo para investigacion y experimentacion, no para produccion ni para uso comercial de cara al publico, segun las advertencias de huihui-ai.
- Responsabilidad legal y etica del usuario: debe verificar que su uso cumple la legislacion local y los estandares eticos aplicables.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; como cualquier modelo generativo, puede producir contenido incorrecto.
- Idiomas soportados no documentados en la informacion disponible.
- Dependencia de hardware AMD/ROCm: el contenedor `.rad` esta construido para Radiance 2.9.0 y kernels `libr4d`; no se documenta soporte para CUDA.
- Dependencia de una carpeta `tiktoken/` ausente en el repositorio de huihui, que se tomo del release stock; esto debe tenerse en cuenta al reproducir la conversion.
- El drafter DFlash2 esta entrenado sobre el Inkling stock, no sobre la version abliterada; la model card no reporta impacto de esta diferencia en la calidad de la decodificacion especulativa.
- La cuantizacion de expertos usa forma GPTQ sin datos de calibracion (Hessiana identidad), lo que puede degradar la calidad en dominios alejados de la distribucion de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kr4ckhe4d/huihui-inkling-2-mini-abliterated-i8-u6e-dflash2-radiance
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Inkling-2-Mini-abliterated
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Build del modelo stock con la misma receta: https://huggingface.co/kr4ckhe4d/inkling-2-mini-i8-u6e-dflash2-radiance
- Imagen Docker de Radiance 2.9.0: `stilldeadcode/radiance:2.9.0`
