# karwin7664/BX-Gemma-4-12B-it-NVFP4

## Resumen

BX-Gemma-4-12B-it-NVFP4 es una cuantizacion nativa en formato NVFP4 de Gemma 4 12B IT, el modelo instructivo de 12B parametros de Google. La publica el usuario karwin7664 dentro del ecosistema BlackwellXceed-Dense (`bxd`), un runtime CUDA orientado a GPUs Blackwell (RTX 50, RTX PRO 6000 y DGX Spark), y se distribuye en archivos GGUF listos para inferencia con ese motor.

El problema que resuelve es la ejecucion de Gemma 4 12B IT con precision FP4 nativa (esquema FP4 E2M1 con microescalas FP8 E4M3) y decodificacion especulativa mediante un drafter DFlash incluido en el repositorio, de modo que el modelo completo mas el drafter caben en GPUs de consumo de 12-16 GB (RTX 5060 Ti 16GB, 5070 12GB, 5080, 5090). Es relevante porque reduce el peso de un modelo de 11.907.350.649 parametros a 6,25 GiB de pesos principales, con un repo total de 7,1 GB.

La arquitectura subyacente es el transformer denso de Gemma 4 12B IT; la model card usa la ventana de 32.768 tokens en el ejemplo de arranque del servidor. El repositorio esta etiquetado como compatible con endpoints, pero el pipeline no esta disponible en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: google/gemma-4-12B-it; runtime blackwellxceed-dense) |
| Parametros totales | 11.907.350.649 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de la model card; no se indica este como limite maximo oficial) |
| Tipos de cuantizacion | NVFP4 nativo: FP4 E2M1 con microescalas FP8 E4M3; drafter tambien en NVFP4 |
| Idiomas soportados | No disponibles (la model card menciona verificacion de generacion coherente en ingles y coreano) |
| Licencia | Gemma (licencia de Google) |
| Formato de pesos | GGUF (gemma4_12b_it_nvfp4.gguf de 6,25 GiB y gemma4_12b_it_dflash_nvfp4.gguf de 390 MiB) |

## Arquitectura y entrenamiento

El modelo es una conversion directa de google/gemma-4-12B-it, un transformer denso de 11.907.350.649 parametros. Los pesos se recuantizan al esquema NVFP4 (FP4 E2M1 con microescalas en FP8 E4M3), que es el formato de precision reducida nativo de la generacion Blackwell (sm_120a/121a). La model card no documenta detalles de entrenamiento adicionales del modelo base: no hay datos sobre numero de tokens, composicion del dataset ni uso de RLHF o DPO.

La innovacion destacada del repositorio es el paquete de decodificacion especulativa: incluye un drafter DFlash de 5 capas con bloque de 16 (5L Block-16) cuantizado tambien en NVFP4, que se ejecuta junto al modelo objetivo. La model card afirma integridad verificada extremo a extremo en GPU fisica, con generacion coherente en ingles y coreano y verificacion especulativa sin perdida, respaldada por un archivo SHA256SUMS.txt. Los motores compatibles se enumeran por arquitectura: BlackwellXceed-Dense y CUDAXceed como builds nativos principales; AdaXceed-Dense y BlackwellXceed como compatibles.

## Capacidades

- Generacion de texto e instrucciones en modo IT (instruction-tuned) heredadas de Gemma 4 12B IT.
- Decodificacion especulativa con drafter DFlash incluido, con factor de aceptacion reportado E[tau] de 8,50 en codigo y 10,20 en estructuradas (verificado en GPU V100 segun la model card).
- Ejecucion con contexto de 32.768 tokens en el ejemplo oficial de servidor (`bxd serve --ctx 32768`).
- Generacion coherente verificada en ingles y coreano.
- Compatibilidad declarada con endpoints (tag endpoints_compatible del Hub).
- RAZONAMIENTO Y TOOL CALLING: no disponibles en la informacion proporcionada (no se documentan explicitamente en esta model card).

## Casos de uso

- Servicio de chat en local con GPU de consumo: arrancando el servidor `bxd serve` con el modelo y el drafter, caben 6,25 GiB de pesos mas 390 MiB de drafter en una RTX 5070 de 12GB, lo que permite atender conversaciones multi-turno de hasta 32.768 tokens sin depender de la nube.
- Aceleracion de inferencia en codigo: el drafter DFlash reporta E[tau] de 8,50 en prompts de codigo, por lo que resulta adecuado para asistencia de programacion en local donde importa el throughput por token aceptado por paso especulativo.
- Generacion de salidas estructuradas (JSON, campos normalizados): el E[tau] de 10,20 en suites estructuradas sugiere buen aprovechamiento de la decodificacion especulativa en tareas de extraccion y formateo.
- Despliegue en equipos Blackwell de escritorio o estacion de trabajo: el runtime `bxd` ataca explicitamente sm_120a/121a, por lo que encaja en entornos con RTX 50, RTX PRO 6000 o DGX Spark.
- Prototipado de pipelines que exigen integridad reproducible: el repo incluye SHA256SUMS.txt y la model card documenta verificacion E2E en GPU fisica, lo que facilita la fijacion de versiones en entornos de I+D.
- Evaluacion comparativa de cuantizacion FP4: sirve como punto de referencia para medir la calidad de NVFP4 frente a pesos en FP8 o BF16 del mismo modelo base en tareas en ingles y coreano.

## Benchmarks y rendimiento

La model card no publica cifras de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Solo incluye una tabla de rendimiento verificado en silicio con el parametro de aceptacion del drafter:

| Configuracion | Suite | Temp | Throughput (tok/s) | Notas |
|---|---|---|---|---|
| Blackwell sm_120a (NVFP4 nativo + DFlash) | Full-VRAM 6,25 GiB + 391 MiB DFlash | 0,0 / 0,7 | No se reporta cifra numerica | E[tau] objetivo 8,50 (codigo) y 10,20 (estructurado), verificado en V100 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 6,25 GiB para el modelo en NVFP4 y 390 MiB adicionales del drafter DFlash; con contexto de 32.768 tokens hay que sumar la KV cache (no cuantificada en la informacion).
- GPU objetivo nativas: Blackwell sm_120a/121a, es decir RTX 5060 Ti 16GB, RTX 5070 12GB, RTX 5080, RTX 5090, RTX PRO 6000 y DGX Spark.
- Compatibilidad extendida: Ada Lovelace (sm_89, RTX 40, L40S, RTX 6000 Ada) mediante el puente NVFP4 a FP8 QMMA de AdaXceed-Dense.
- Cabe en GPU de consumo: si, en RTX 5060 Ti 16GB y RTX 5070 12GB segun la model card, con el modelo en VRAM completa y el drafter incluido.
- Opciones de despliegue: servidor `bxd` (BlackwellXceed-Dense) y, mediante los forks declarados, CUDAXceed, AdaXceed-Dense, BlackwellXceed y AdaXceed. No se documenta soporte en llama.cpp, Ollama, vLLM ni TGI, a pesar de la etiqueta GGUF.
- Latencia y throughput: la model card no publica tok/s numericos; solo ratios de aceptacion del drafter y la recomendacion de usar las GPUs indicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Gemma-4-12B-it-NVFP4 | 11.907.350.649 | 32.768 (ejemplo de la card) | GGUF NVFP4 + drafter DFlash | Gemma | Hub, requieren runtime bxd / forks Xceed |
| google/gemma-4-12B-it (original) | No disponible en esta ficha | No disponible | Pesos originales de Google | Gemma | Hub oficial de Google |
| z-lab/gemma4-12B-it-DFlash (drafter) | No disponible (5 capas, bloque de 16) | No aplica | NVFP4, 390 MiB | No disponible | Hub (z-lab) |

No hay datos de rendimiento comparativo entre estas variantes en la informacion disponible.

## Limitaciones y advertencias

- El uso esta sujeto a la licencia Gemma, que incluye condiciones y obligaciones especificas para uso comercial; no es una licencia permisiva tipo Apache o MIT.
- La cuantizacion NVFP4 introduce perdida de precision frente a los pesos originales de Google; la model card no publica evaluaciones de degradacion de calidad mas alla de comprobaciones de coherencia en ingles y coreano.
- El repositorio depende de un ecosistema de runtimes especifico (BlackwellXceed-Dense y sus forks); no se documenta que funcione en llama.cpp, Ollama o vLLM, por lo que la portabilidad es limitada.
- Aunque la etiqueta es GGUF, el formato NVFP4 con microescalas FP8 no es un GGUF estandar; herramientas genericas no podran cargarlo sin el soporte especifico del runtime.
- La tabla de benchmarks de la model card presenta una fila incompleta: la columna de throughput contiene texto de recomendacion de GPU en lugar de tok/s, y la verificacion de E[tau] se hizo en V100, no en Blackwell, por lo que la cifra de rendimiento en hardware objetivo no esta respaldada numericamente.
- Riesgo de alucinacion inherente a un modelo de 12B en tareas generativas; no hay datos publicados que cuantifiquen este riesgo.
- La lista de idiomas no esta oficialmente declarada en los metadatos; la evidencia de idiomas se limita a verificaciones en ingles y coreano.
- El modelo base tiene solo 32.768 tokens de contexto en el ejemplo de arranque, lo cual es reducido frente a modelos con ventanas de 128k o mayores.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/BX-Gemma-4-12B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Drafter DFlash: https://huggingface.co/z-lab/gemma4-12B-it-DFlash
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- BlackwellXceed-Dense (fork nativo): https://github.com/wjsghk7664/BlackwellXceed-Dense
- Configurador interactivo de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta de X del proyecto: https://x.com/CudaXceed
- Patrocinio del proyecto: https://github.com/sponsors/wjsghk7664
