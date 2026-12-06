# Joeylth/Qwen4-35B-A3B-Uncensored-NVFP4-IQ4PLE

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4-IQ4PLE es un repack en formato GGUF del modelo Qwen4-35B-A3B en su variante "abliterated" (sin censura) y cuantizada en NVFP4, publicado por el usuario Joeylth. El modelo original lo desarrolla el equipo Qwen (Alibaba) y esta construido como un transformer con mezcla de expertos (MoE) de 35B parametros con aproximadamente 3B activos por token, segun indica el nombre. La variante abliterated procede de OpenUncensored y la cuantizacion NVFP4 de stien95, sobre la que este repositorio realiza una nueva cuantizacion de la tabla n-gram PLE a IQ4_NL.

El interes de esta ficha es doble: por un lado documenta un pipeline de cuantizacion poco habitual (expertos en NVFP4 con escalas E4M3 cada 16 pesos, tabla PLE remuestreada a IQ4_NL, cabezal MTP conservado para decodificacion especulativa); por otro, es un caso representativo de modelos "sin censura" que reducen el comportamiento de rechazo y que requieren evaluacion de riesgo propia antes de cualquier uso en produccion. El repositorio incluye dos variantes (Budget y Full) y un proyector de vision separado que habilita entrada de imagen.

La relevancia actual es que demuestra que un MoE con expertos en 4 bits puede ejecutarse en una GPU de consumo (RTX 5070 de 12 GB) con offload parcial a RAM del sistema, alcanzando cifras cercanas a 100 tok/s en runtimes concretos. No obstante, el modelo es muy reciente (creado en diciembre de 2026) y no cuenta con descargas ni validacion de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun tags y nombre; incluye cabezal MTP (multi-token prediction) y proyector de vision |
| Parametros totales | 35B segun nombre del modelo (el campo safetensors del repo indica 446.571.248, dato inconsistente con el nombre; no disponible un recuento fiable) |
| Parametros activos | ~3B por token (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos en NVFP4 (4 bits, escala E4M3 cada 16 pesos); tabla PLE en IQ4_NL; capas densas en Q8_0 (Budget) o BF16 (Full); tensores de escala en F32 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: BUDGET y FULL) mas proyector de vision `mmproj-Qwen4-35B-A3B-NVFP4-BF16.gguf` |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con aproximadamente 35B parametros totales y unos 3B activos por token. La variante abliterated modifica los pesos para reducir el comportamiento de rechazo; el proceso exacto de abliteracion no se detalla en la informacion disponible. Sobre esos pesos, stien95 aplico una cuantizacion mixta NVFP4 con ModelOpt: pesos de 4 bits con una escala E4M3 por cada 16 pesos, manteniendo los expertos enrutados en ese formato.

Este repositorio realiza un repack a GGUF. Los expertos enrutados (120 tensores, 16,88 GiB) no se recuantizan y conservan los codigos NVFP4 originales. La tabla n-gram PLE, almacenada en origen como FP8 (E4M3) con una escala global, se remuestrea a IQ4_NL (32 valores por bloque, 18 bytes); el RMSE relativo muestreado frente a FP8 es de aproximadamente el 8,0 % y la tabla pasa de 19,07 GiB a 10,73 GiB. Las capas densas se dejan en Q8_0 en la variante Budget y en BF16 sin tocar en la Full. El cabezal MTP se conserva dentro del fichero, lo que permite activar decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento en chino e ingles.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector de vision separado.
- Decodificacion especulativa gracias al cabezal MTP conservado en el fichero.
- Salida sin censura: comportamiento de rechazo reducido respecto al modelo base.
- No hay informacion disponible sobre soporte de tool calling, function calling, uso agentico o modo de razonamiento explicito en la documentacion proporcionada.
- Capacidades multilingues limitadas a zh y en segun los metadatos.

## Casos de uso

- Investigacion sobre alineacion y censura: el modelo permite estudiar como varia el comportamiento de rechazo tras la abliteracion y comparar respuestas con el Qwen4-35B-A3B original en el mismo prompt.
- Evaluacion de tecnicas de cuantizacion: la comparacion entre las variantes Budget (Q8_0 en capas densas) y Full (BF16) permite medir la degradacion de calidad introducida por la cuantizacion de capas densas con el resto de pesos identicos.
- Despliegue en hardware de consumo: con 12 GB de VRAM y 64 GB de RAM se puede ejecutar un MoE de 35B mediante offload parcial, util para prototipado local sin acceso a GPUs de datacenter.
- Procesamiento de documentos con imagen: el proyector de vision permite tareas de image-text-to-text, como descripcion de capturas o extraccion de informacion de figuras, en ingles y chino.
- Generacion de texto creativo sin filtros: para proyectos editoriales o de investigacion que requieran contenido no censurado, asumiendo la responsabilidad legal y etica del resultado.
- Benchmarking de runtimes GGUF: sirve como caso de prueba para validar el soporte de NVFP4 e IQ4_NL en motores de inferencia (LM Studio, PolyStrata, KVMem) y detectar errores de lectura de tipos, como el fallo documentado con Q4_0 en la tabla PLE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta cifras de velocidad en su maquina de pruebas: con una RTX 5070 (12 GB), 64 GB de DDR4-2666 y Windows, la variante Budget resulta hasta un 30 % mas rapida que la Full en LM Studio con llama.cpp CUDA 12 (runtime 2.86.0) y ajustes de offload; en PolyStrata y KVMem ambas variantes alcanzan alrededor de 100 tok/s.

## Requisitos de hardware

- VRAM estimada: el fichero Budget ocupa 31,32 GiB y el Full 34,52 GiB; no caben completos en GPUs de consumo, por lo que requieren offload parcial a RAM del sistema.
- Memoria del sistema: el autor probo con 64 GB de DDR4-2666; se recomienda al menos esa cantidad para cargar cualquiera de las dos variantes junto con el proyector de vision (0,84 GiB).
- GPU probada: RTX 5070 de 12 GB. No hay datos de rendimiento en A100, H100 u otras GPUs.
- Opciones de despliegue verificadas: LM Studio con runtime llama.cpp CUDA 12 2.86.0, PolyStrata y KVMem. Otros motores (vLLM, Ollama, TGI) no han sido probados por el autor y pueden no soportar los tipos NVFP4 e IQ4_NL empleados.
- Throughput reportado: alrededor de 100 tok/s en PolyStrata y KVMem en la configuracion descrita; en LM Studio la variante Budget es hasta un 30 % mas rapida que la Full.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NVFP4-IQ4PLE (este) | ~35B totales, ~3B activos | no disponible | GGUF (NVFP4/IQ4_NL) | Apache-2.0 | Repack sin censura, dos variantes, vision via mmproj |
| stien95/Qwen4-35B-A3B-Uncensored-NVFP4 | ~35B totales, ~3B activos | no disponible | NVFP4 (ModelOpt) | Apache-2.0 | Modelo base de este repack, sin formato GGUF |
| Qwen/Qwen4-35B-A3B | ~35B totales, ~3B activos | no disponible | safetensors | Apache-2.0 | Modelo original con alineacion y censura estandar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: el comportamiento de rechazo reducido no garantiza que las salidas sean correctas ni seguras; la evaluacion de riesgo corre a cargo del usuario.
- Idiomas limitados a chino e ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion no cuantificado; no hay evaluaciones publicadas de fidelidad.
- La tabla PLE debe leerse como IQ4_NL o Q8_0; algunos motores la interpretan mal si se cuantiza a Q4_0 y producen salida incoherente.
- El recuento de parametros del campo safetensors (446 millones) es inconsistente con el nombre del modelo (35B); conviene verificar el tamano real antes de planificar el despliegue.
- Solo se han probado tres runtimes y una configuracion de hardware concreta; el comportamiento en otras GPUs o sistemas operativos puede diferir.
- Licencia Apache-2.0 permite uso comercial, pero exige conservar el aviso de copyright original, indicar los cambios realizados y no presentar el resultado como una version oficial de Qwen.
- Repositorio sin descargas ni validacion de la comunidad en el momento de redactar la ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Joeylth/Qwen4-35B-A3B-Uncensored-NVFP4-IQ4PLE
- Modelo base (cuantizacion NVFP4): https://huggingface.co/stien95/Qwen4-35B-A3B-Uncensored-NVFP4
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache-2.0 del original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- LM Studio: https://lmstudio.ai/
- PolyStrata: https://github.com/simplexai-labs/PolyStrata
- KVMem: https://github.com/kvmem/kvmem
