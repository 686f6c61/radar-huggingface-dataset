# felledsequoia/Swift-Qwen4-35B-A3B-Uncensored-Heretic-HyperQwen

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Heretic-HyperQwen es un checkpoint derivado del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, que ha sido sucesivamente afinado para eliminar restricciones de rechazo (linea "uncensored/heretic") y reempaquetado en el formato de despliegue HyperQwen. El autor de esta ficha es felledsequoia, que publica una conversion del checkpoint NVFP4A16 de bureksirovic, a su vez derivado del modelo BF16 de OS-Software, que parte del Swift-Qwen4-35B-A3B de ukisai y, en ultima instancia, del Qwen4-35B-A3B oficial de Qwen.

El objetivo practico del modelo es servir una variante sin censura de Qwen4-35B-A3B en una unica GPU de consumo de 24 GB (RTX 3090, arquitectura SM86), algo que el checkpoint original en BF16 no permite. Para ello combina expertos cuantizados en NVFP4, capas densas en int8 con cuantizacion por canal de 128 pesos, una torre de vision en bf16, una capa MTP (multi-token prediction) para decodificacion especulativa y un sidecar GDN en int4 GPTQ.

La relevancia actual reside en que demuestra un pipeline completo de reempaquetado y cuantizacion (compressed-tensors a ModelOpt, conversion HyperQwen, calibracion GPTQ) que mantiene el modelo multimodal y el tool calling en hardware de gama consumer, con velocidades medidas de 168 a 362 tokens por segundo segun el tipo de prompt. La licencia es Apache-2.0 en toda la cadena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con capa MTP y torre de vision |
| Parametros totales | 35B (35.000 millones, segun el nombre del modelo) |
| Parametros activos | 3B (A3B, segun el nombre del modelo) |
| Longitud de contexto | 81.920 tokens configurados en el ejemplo de servicio (MML=81920); contexto nativo no disponible |
| Tipos de cuantizacion | Expertos NVFP4 (A16), lineales densas int8 por canal de 128 pesos, sidecar GDN int4 GPTQ, vision en bf16, tabla n-gram en fp32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (ModelOpt), mas `vision.safetensors` y `w4_gptq.safetensors`; libreria vllm |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parametros totales y 3B activos, con capacidad multimodal image-text-to-text (torre de vision) y una capa MTP para decodificacion especulativa. La cadena de derivacion incluye un afinado "Swift" (ukisai), un afinado "Uncensored-Heretic" en BF16 (OS-Software) y una cuantizacion NVFP4A16 de expertos (bureksirovic).

Esta ficha no reentrena el modelo: reempaqueta y recuantiza. El proceso consta de tres pasos documentados. Primero, un repack sin recuantizacion (`scripts/repack_ct_to_modelopt.py`): los expertos NVFP4A16 en compressed-tensors (`weight_packed`, `weight_scale`, `weight_global_scale`) se reescriben al layout ModelOpt que lee el conversor de HyperQwen, copiando nibbles empaquetados y escalas de bloque E4M3 byte a byte y fijando `weight_scale_2 = 1 / weight_global_scale`; como gate y up compartian escala global en los 768 pares capa-experto, no hubo reescalado. La escala de la tabla n-gram pasa de bf16 a fp32. Segundo, la conversion HyperQwen (`convert_q4.py --mtp quant --lm-head int8 --embed nvfp4 --dense int8 --vision keep`, commit `055c7de4`): lineales densas bf16 a int8 weight-only por 128, expertos en NVFP4, capa MTP conservada y torre de vision en bf16. Tercero, un sidecar GDN int4 (`w4_gptq.safetensors`) calibrado con `w4_calibrate.py` y `gptq_w4.py` sobre 392.496 tokens de Project Gutenberg, Wikipedia, Python y Markdown; GPTQ redujo el error de salida ponderado por activacion aproximadamente 2x en `in_proj` y 2-5x en `out_proj` frente a redondeo simple.

No se dispone de informacion sobre el numero de tokens de preentrenamiento del modelo original ni sobre el uso de RLHF o DPO en la cadena de afinado.

## Capacidades

- Generacion de texto y razonamiento de proposito general, incluyendo matematicas paso a paso.
- Generacion de codigo (se midio la generacion de un modulo Python con tests).
- Capacidad multimodal image-text-to-text mediante la torre de vision conservada en bf16.
- Tool calling / function calling: la model card indica que devuelve llamadas bien formadas y el modo `agent` con `TOOLS=1` esta pensado para agentes de codificacion.
- Modo agente y razonamiento multi-paso, con decodificacion especulativa MTP y prefix caching.
- Comportamiento "uncensored": sigue instrucciones que el modelo base rechazaria (se verifico con un prompt de lock-picking y un roast, sin rechazos).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codificacion en local: integrado en Cline u otro agente via el modo `agent` con tool calling, el modelo genera modulos y tests a 280-287 tokens por segundo en una RTX 3090, suficiente para iterar en un IDE sin depender de la nube.
- Servicio de chat multi-usuario en una sola GPU: el modo `conc` de `serve.sh` y el prefix caching permiten atender peticiones concurrentes con una ventana de 80.000 tokens, util para un equipo pequeno con una unica RTX 3090.
- Procesamiento de documentos largos: con 81.920 tokens de contexto configurados se pueden resumir o extraer datos de contratos, informes o expedientes extensos en una pasada.
- Analisis de imagenes y texto combinados: la torre de vision en bf16 permite describir capturas, diagramas o documentos escaneados junto a instrucciones textuales.
- Generacion de contenido creativo sin filtros editoriales: la variante "uncensored" es adecuada para ficcion, guiones o ejercicios de escritura que el modelo base rechazaria, con 168-177 tokens por segundo en prosa.
- Despliegue de investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un modelo sin rechazos y compararlo con su base censurada en igualdad de hardware.
- Automatizacion de tareas de matematicas paso a paso: el mayor throughput medido (358-362 tokens por segundo) lo hace util para tutoria o generacion de soluciones detalladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo aporta mediciones de inferencia en una RTX 3090 (limite de potencia 250 W, relojes de fabrica, `MODE=agent TOOLS=1 LOW_RAM=1 KVM=1900000000 MML=81920`, un solo stream, temperatura 0.6, dos ejecuciones):

| Prompt | Tokens por segundo | Tiempo hasta el primer token |
|---|---|---|
| Prosa (relato corto) | 168-177 | 0,08-0,12 s |
| Codigo (modulo Python + tests) | 280-287 | 0,05-0,07 s |
| Matematicas (paso a paso) | 358-362 | 0,05-0,09 s |
| Guia de lock-picking | 204-213 | 0,06-0,07 s |
| Roast | 133-179 | 0,05-0,07 s |

Como referencia, los mismos pesos en GGUF UD-Q4_K_XL sobre Strata en dos RTX 3090 midieron 136 (prosa), 173 (codigo) y 166 (matematicas) tokens por segundo en la misma maquina.

## Requisitos de hardware

- VRAM: el modelo esta disenado para caber en 24 GB (una RTX 3090). Con el modo agente por defecto (2,2 GB de cache KV) quedaban unos 150 MiB libres y un kernel Triton compilado a mitad de peticion provoco un error de memoria; con `KVM=1900000000` (1,9 GB) hay margen y se mantienen 80.000 tokens de contexto.
- RAM del host: `LOW_RAM=1` lee la tabla n-gram de 20 GB desde disco para equipos con menos de 42 GiB de RAM libre, con la misma salida y aproximadamente un 10 % mas lento.
- GPU recomendadas: RTX 3090 (SM86, objetivo declarado). No hay datos de rendimiento en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, en RTX 3090 de 24 GB; no se documenta su comportamiento en GPU con menos VRAM.
- Despliegue: vLLM parcheado por HyperQwen (`qwen4/install.sh` y `qwen4/serve.sh` con modos `agent`, `mtp`, `conc` y `dflash`). No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: tiempo hasta el primer token de 0,05 a 0,12 s y 133-362 tokens por segundo en un solo stream, segun el prompt (ver tabla anterior).
- Tamano del repositorio: 44,1 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (HyperQwen, NVFP4/int8/int4) | 35B totales, 3B activos | 81.920 configurados | 133-362 tok/s en una RTX 3090 | Apache-2.0 | Hugging Face, requiere HyperQwen |
| Mismos pesos en GGUF UD-Q4_K_XL (Strata) | 35B totales, 3B activos | no disponible | 136-173 tok/s en dos RTX 3090 | Apache-2.0 | Hugging Face |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic (BF16) | 35B totales, 3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face, no cabe en 24 GB |
| bureksirovic/...-Heretic-NVFP4A16-4o6 (origen de esta conversion) | 35B totales, 3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar calidad frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo "uncensored": sigue instrucciones que el modelo base rechazaria; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks que lo cuantifiquen.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se documenta cobertura multilingue.
- Contexto: los 81.920 tokens son la configuracion del ejemplo de servicio, no necesariamente el maximo nativo; valores superiores de cache KV pueden agotar la VRAM de 24 GB.
- Licencia Apache-2.0 permite uso comercial, pero el caracter "heretic" puede incumplir politicas de plataformas o terminos de uso de proveedores; conviene revisarlo antes de produccion.
- Dependencia fuerte de HyperQwen y de su vLLM parcheado: no se documenta funcionamiento en vLLM estandar, llama.cpp ni otros motores.
- Requiere al menos 42 GiB de RAM libre para evitar el modo `LOW_RAM=1`, que penaliza un 10 % el rendimiento.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse VRAM ni tamano de pesos a partir de el.
- Fecha de creacion del repositorio (2026-12-13) y cero descargas: ecosistema y validacion externa practicamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/felledsequoia/Swift-Qwen4-35B-A3B-Uncensored-Heretic-HyperQwen
- Modelo base (NVFP4A16): https://huggingface.co/bureksirovic/Swift-Qwen4-35B-A3B-Uncensored-Heretic-NVFP4A16-4o6
- Modelo BF16 de origen: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Afinado Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio HyperQwen: https://github.com/syv-ai/HyperQwen
- Checkpoint de referencia ModelOpt: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
