# IndrasMirror/DeepSeek-V4.1-Flash-1017-XQ-EXL3-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1017-XQ-EXL3-Uncensored es una cuantizacion mixta del modelo DeepSeek-V4.1-Flash-1017 (edicion "uncensored" 1017) publicada por el usuario IndrasMirror. Se trata de una arquitectura MoE (mixture of experts) en la que 13.347 de los 15.360 expertos enrutados han sido recodificados en formato EXL3 trellis (propio de exllamav3), mientras que el resto de expertos y la parte densa permanecen en precision nativa o Q8_0. El objetivo es reducir el peso del modelo de 163 GB a 136 GiB manteniendo una calidad practicamente identica a la version XQ v4 de referencia.

El modelo no es un GGUF convencional: requiere el motor Xolotl (antes Strata-DSV4.1), construido especificamente para servir este modelo en configuraciones de GPU de consumo. Segun la model card, alcanza unos 30 tok/s de decodificacion en una RTX 4090 combinada con una RTX 3060 y 90 GB de DDR4, lo que lo posiciona como una opcion para ejecutar un MoE de gran tamano en hardware de escritorio mediante offload a RAM y NVMe.

La relevancia actual radica en la combinacion de cuantizacion de precision mixta por experto, un motor de inferencia especializado y un contexto declarado de 524.288 tokens, orientado a desarrolladores que quieren desplegar un modelo grande sin infraestructura de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer, con expertos enrutados y parte densa |
| Parametros totales | no disponible (15.360 expertos enrutados; total de parametros no declarado) |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens (segun flags de ejemplo de la model card) |
| Tipos de cuantizacion | Mixta: ternario, 2-bit, 3-bit, FP4 nativo en expertos; Q8_0 en denso; EXL3 trellis con profundidad de codebook K 1.5-3 y codebook `mul1` en 13.347 expertos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (4 partes, 37,4 GiB) mas blob lateral `.exl3/experts.exl3` (10 partes, 99 GiB); tipo 254 para expertos EXL3 |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1017, un MoE de DeepSeek. Esta publicacion no entrena el modelo: es una recodificacion de pesos. La parte densa y los expertos no convertidos conservan el formato del build XQ v4 (expertos ternarios/2-bit/3-bit/FP4 nativo y denso en Q8_0), mientras que 13.347 expertos enrutados se reencodifican como tensores EXL3 trellis (tipo 254) con profundidad de codebook variable por experto (K 1.5-3) y un codebook `mul1`. Los expertos EXL3 se almacenan en un directorio lateral que el motor localiza como `<stem>.exl3`.

La model card no detalla el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no se reproducen aqui. La innovacion tecnica destacable es la cuantizacion mixta por experto con formato trellis de exllamav3, los kernels MoE fusionados de exllamav3 integrados en Xolotl (`STRATA_EXL3_COOP`), la transferencia de fallos de cache por PCIe en su propia stream (`STRATA_D3_DMA_STREAM`) y la ruta S4c para misses de arena en el tier multi-token. El motor tambien soporta KV en FP4, prompt batching de 32.768 tokens y decodificacion especulativa con drafter (correccion de eviction del 14 de diciembre de 2026).

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredadas del modelo base DeepSeek-V4.1-Flash-1017.
- Generacion y edicion de codigo: la model card reporta 37-43 tok/s en cargas de codigo y 52-56 tok/s en tareas de edicion.
- Razonamiento matematico: 41-55 tok/s en cargas de matematicas segun la model card.
- Vision: el flag `--vision` en el ejemplo de ejecucion indica soporte de entrada visual a traves del motor.
- Contexto largo: hasta 524.288 tokens declarados en los flags de ejemplo.
- Servido como API: el flag `--serve` habilita modo servidor.
- Reparto multi-GPU: `--remote-device 1` coloca los expertos que desbordan en una segunda tarjeta.
- Variante "uncensored": la edicion 1017 elimina filtros de rechazo del modelo base, segun la denominacion del autor.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE grande en estacion de trabajo: con una RTX 4090 (24 GB) mas una RTX 3060 y 90 GB de DDR4, el modelo decodifica a unos 30 tok/s, lo que permite usar un modelo de escala grande sin servidor dedicado.
- Procesamiento de documentos largos: el contexto de 524.288 tokens y el prefill de hasta 1.158 tok/s a 131K permiten analizar libros, expedientes o bases de codigo completas en una sola pasada.
- Asistente de codigo en editor: los 37-43 tok/s en cargas de codigo y los 52-56 tok/s en ediciones lo hacen viable para autocompletado y refactorizacion interactiva.
- Servicio de API interno: el modo `--serve` con prompt batching de 32.768 tokens permite atender varias peticiones concurrentes en una maquina con dos GPU.
- Razonamiento matematico asistido: los 41-55 tok/s en matematicas permiten cadenas de razonamiento largas con latencia aceptable para uso interactivo.
- Investigacion sobre cuantizacion: el par GGUF mas blob EXL3 y las metricas NLL/top-1 publicadas sirven para estudiar el impacto de la cuantizacion trellis por experto frente a la version v4.
- Tareas con vision: el flag `--vision` habilita el procesamiento de imagenes junto con texto para descripcion o extraccion de informacion.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto "1017 API set" (238 casos, 20.376 posiciones, una tarjeta), comparando XQ-EXL3 con el build XQ v4:

| Metrica | XQ-EXL3 | v4 |
|---|---:|---:|
| NLL | 0,7123 | 0,7182 |
| top-1 | 81,93 % | 82,17 % |
| dNLL emparejado (media +- ee) | -0,0059 +- 0,0042 | no aplica |
| KL respecto a v4 | 0,085 | no aplica |
| Acuerdo top-1 con v4 | 91,8 % | no aplica |

Perplejidad con `--ppl` sobre 9.001 tokens: NLL 2,1875 frente a 2,1904 y top-1 0,541 frente a 0,543.

Rendimiento de decodificacion (RTX 4090 + RTX 3060, 90 GB DDR4, Ryzen 7 5700X, prompts cortos, greedy):

| Configuracion | tok/s | ms por pasada |
|---|---:|---:|
| Antes de las optimizaciones | 13-16 | 100-150 |
| S4c (misses EXL3 por PCIe) | 26,0-26,3 | 56-58 |
| + `STRATA_D3_DMA_STREAM` | 27,7-28,3 | 51-53 |
| + `STRATA_EXL3_COOP` | 29,7 | 48,6 |

Cargas reales con los valores por defecto: matematicas 41-55 tok/s, codigo 37-43, ediciones 52-56, prosa 22-29.

Prefill (configuracion de servido, tok/s) a 9K / 36K / 70K (y 131K donde se indica):

| Etapa | 9K | 36K | 70K | 131K |
|---|---:|---:|---:|---:|
| Base | 372 | 517 | ~573 | no disponible |
| Wide prompts | 435 | 788 | 836 | 866 |
| + `STRATA_KV_GATHER=1` | 463 | 807 | 931 | no disponible |
| + `GGML_CUDA_FA512_NCOLS2=32` | 498 | 907 | 1.014 | no disponible |
| + indexer en tensor cores y fix del drafter | 605 | 953 | 1.134 | 1.158 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el modelo completo ocupa 136 GiB entre GGUF y blob EXL3; no cabe integro en VRAM de consumo. La configuracion de referencia usa una RTX 4090 (24 GB) mas una RTX 3060 con offload de expertos a RAM y NVMe.
- RAM del sistema: 90 GB de DDR4 en la configuracion medida; el resto de expertos se sirve desde el tier de fichero en NVMe a unos 5 GB/s.
- GPU recomendadas: RTX 4090 como tarjeta principal y una segunda GPU (RTX 3060 en la medicion) para los expertos que desbordan mediante `--remote-device 1`. Para despliegue sin offload harian falta GPUs de centro de datos (A100/H100) en cantidad suficiente para los 136 GiB, dato no confirmado en la model card.
- Cabe en GPU de consumo: si, solo con offload parcial a RAM y NVMe; no cabe en una unica GPU de consumo.
- Opciones de despliegue: exclusivamente el motor Xolotl (sobre Strata). No es compatible con llama.cpp, Ollama ni LM Studio segun la model card.
- Almacenamiento: descarga de 83,1 GB en el repositorio (con partes pendientes en el momento de la publicacion); se requiere espacio para el GGUF de 37,4 GiB y el blob `.exl3` de 99 GiB, mas margen para el reensamblado.
- Latencia y throughput: decodificacion de 29,7 tok/s y 48,6 ms por pasada en la configuracion de referencia; prefill de hasta 1.158 tok/s a 131K. El cuello de botella declarado es la copia por PCIe de aproximadamente 1,3 misses de cache de VRAM por llamada de capa en decodificacion, y el barrido de expertos desde NVMe en prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-XQ-EXL3 (este) | MoE, 15.360 expertos enrutados (total no disponible) | 524.288 | GGUF + blob EXL3 | MIT | Xolotl |
| DeepSeek-V4.1-Flash-1017 XQ v4 | MoE, mismos expertos | no disponible | GGUF con expertos ternarios/2/3-bit/FP4 | MIT (modelo base) | Xolotl |
| DeepSeek-V4.1-Flash-1017 (base) | MoE, mismos expertos | no disponible | safetensors (no confirmado) | MIT | Frameworks estandar |

La comparacion cuantitativa disponible es la del propio autor: XQ-EXL3 ocupa 136 GiB frente a 163 GB de v4, con NLL de 0,7123 frente a 0,7182 y top-1 de 81,93 % frente a 82,17 %. No se dispone de comparaciones con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es compatible con llama.cpp, Ollama ni LM Studio: requiere Xolotl desde el 14 de diciembre de 2026 o posterior y el directorio `.exl3/` junto al GGUF con el nombre `<stem>.exl3`.
- La publicacion estaba en curso en el momento de la model card (14 de diciembre de 2026): faltaban partes de `experts.exl3`, `SHA256SUMS` y `reassemble.sh`. No debe descargarse hasta disponer de los checksums.
- El repositorio registra 0 descargas y 0 likes, y el autor (IndrasMirror) no es el desarrollador del modelo base; se trata de una cuantizacion de terceros sin validacion externa publicada.
- Riesgo de alucinacion: inherente al modelo base; no se han publicado evaluaciones de fidelidad especificas para esta cuantizacion.
- La variante "uncensored" elimina filtros de rechazo, lo que incrementa el riesgo de generar contenido inapropiado o danino en produccion.
- La calidad se ha medido con NLL y top-1 sobre un conjunto propio de 238 casos, no con benchmarks estandar; el acuerdo top-1 con v4 es del 91,8 %, por lo que hay divergencias en aproximadamente 1 de cada 12 predicciones.
- Idiomas soportados no declarados; no hay garantia de rendimiento multilingue.
- Licencia MIT declarada, lo que permite uso comercial, pero la licencia del modelo base debe verificarse por separado.
- El rendimiento depende fuertemente del hardware: las cifras de 29,7 tok/s corresponden a una configuracion concreta con 90 GB de DDR4 y NVMe a unos 5 GB/s; con menos RAM o almacenamiento mas lento el rendimiento caera.
- El contexto de 524.288 tokens es una capacidad declarada en los flags de ejemplo; no se han publicado mediciones de calidad a esa longitud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IndrasMirror/DeepSeek-V4.1-Flash-1017-XQ-EXL3-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Motor Xolotl: https://github.com/Indras-Mirror/Xolotl
- Documentacion del motor para DeepSeek V4.1: https://github.com/Indras-Mirror/Xolotl/blob/main/docs/DEEPSEEK_V41.md
- Strata: https://github.com/Niko1221/Strata
- exllamav3 (formato EXL3 y kernels): https://github.com/turboderp-org/exllamav3
