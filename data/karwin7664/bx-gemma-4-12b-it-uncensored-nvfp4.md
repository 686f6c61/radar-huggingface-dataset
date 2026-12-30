# karwin7664/BX-Gemma-4-12B-it-Uncensored-NVFP4

## Resumen

BX-Gemma-4-12B-it-Uncensored-NVFP4 es una cuantizacion nativa en NVFP4 del modelo huihui-ai/Huihui-gemma-4-12B-it-abliterated, una variante "abliterated" (sin las capas de rechazo habituales) de Gemma 4 12B instruct. Lo publica el usuario karwin7664 dentro del ecosistema BlackwellXceed-Dense (bxd), un motor de inferencia orientado a GPUs NVIDIA Blackwell con soporte nativo de NVFP4 (FP4 E2M1 con micro-escalas FP8 E4M3) y decodificacion especulativa con un drafter DFlash de 5 capas y bloque 16.

El modelo pesa 11.907.350.649 parametros (unos 11,9 mil millones) con arquitectura densa tipo transformer, sin mezcla de expertos. El repositorio ocupa 7,1 GB y contiene dos ficheros GGUF: el modelo principal en NVFP4 (6,25 GiB) y el drafter especulativo (390 MiB). Su relevancia estriba en que permite ejecutar un modelo de 12B en una unica GPU consumer Blackwell de 12-16 GB (RTX 5060 Ti 16 GB, RTX 5070 12 GB, RTX 5080, RTX 5090) con toda la memoria en VRAM, algo que una version BF16 no permitiria en esas tarjetas.

El objetivo es un desplegable local de generacion e instrucciones con menos restricciones de contenido, cuantizado para acelerar la inferencia mediante decodificacion especulativa. La model card declara una ventana de contexto de 32.768 tokens en el ejemplo de arranque, aunque no se documenta de forma exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4) |
| Parametros totales | 11.907.350.649 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (segun el comando de arranque de la model card) |
| Tipos de cuantizacion | NVFP4 nativo (FP4 E2M1 con micro-escalas FP8 E4M3); tag GGUF, sin otras variantes publicadas en el repo |
| Idiomas soportados | Ingles y coreano verificados explicitamente; el resto, no disponible |
| Licencia | gemma |
| Formato de pesos | GGUF (NVFP4, nativo Blackwell) |

## Arquitectura y entrenamiento

Se trata de un transformer denso de aproximadamente 11,9 mil millones de parametros derivado, por sucesivas transformaciones, de Gemma 4 12B instruct: primero se aplico la tecnica de abliteration (eliminacion de direcciones de rechazo en los pesos) en el modelo huihui-ai/Huihui-gemma-4-12B-it-abliterated, y despues se cuantizo a NVFP4 para el runtime BlackwellXceed-Dense. El paquete incluye un drafter de decodificacion especulativa z-lab/gemma4-12B-it-DFlash, con arquitectura DFlash de 5 capas, bloque B=16 y precision NVFP4 nativa, que comparte el vocabulario del modelo objetivo.

Los detalles de preentrenamiento y ajuste (numero de tokens, composicion del dataset, uso de RLHF/DPO o destilacion) no se documentan en la informacion disponible; provienen del modelo base Gemma 4 y de la receta de abliteration del autor huihui-ai, no del autor de esta cuantizacion. La innovacion tecnica destacable es precisamente el empaquetado NVFP4 nativo y la pareja de decodificacion especulativa: la model card cita factor de aceptacion E[tau]=7,73 en codigo y 10,20 en prompts estructurados, medidos en una V100 con el runtime. Los artefactos se verifican end-to-end en hardware fisico (generacion coherente en ingles y coreano y verificacion sin perdida de la decodificacion especulativa) con checksums en SHA256SUMS.txt.

## Capacidades

- Generacion de texto y seguimiento de instrucciones (variante IT, ajustada para conversacion).
- Modo menos censurado: la abliteration reduce la tasa de rechazo en temas sensibles, aunque no garantiza ausencia total de bloqueos.
- Codigo y prompts estructurados: los tests de rendimiento del autor cubren generacion de codigo y salidas estructuradas.
- Decodificacion especulativa con drafter incluido (DFlash, bloque 16, 5 capas), orientada a reducir la latencia en generacion autoregresiva.
- Multilingue: la model card menciona verificacion en ingles y coreano; no hay lista completa de idiomas soportados.
- Capacidad conversacionalmulti-turno: se infiere del contexto de 32.768 tokens, no hay detalle de rendimiento en ventanas largas.
- Tool calling / function calling: no disponible (no se documenta en la informacion proporcionada).
- Vision y audio: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Asistente conversacional local en estacion de trabajo: el modelo cabe completo en una RTX 5070 12 GB en NVFP4 y gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto, con latencia baja gracias a la decodificacion especulativa incluida.
- Generacion de codigo en local para desarrolladores con hardware consumer: la ventana de 32K permite pegar modulos o ficheros de codigo medianos y generar fragmentos coherentes sin enviar codigo a la nube, con un throughput potenciado por el drafter DFlash (E[tau] de 7,73 en pruebas de codigo del autor).
- Generacion de salidas estructuradas (JSON, SQL, tablas): los tests "Struct" con E[tau]=10,20 indican que el modelo produce formatos repetitivos y predecibles, escenario ideal para decodificacion especulativa y para pipelines de extraccion de datos.
- Prototipado de investigacion sobre alineacion y abliteration: al partir de un modelo abliterated, sirve para estudiar como se comporta el modelo tras eliminar direcciones de rechazo y como afecta la cuantizacion NVFP4 a esos comportamientos.
- Despliegue con motor CUDAXceed/BlackwellXceed-Dense en GPUs Blackwell (B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark): la model card lista forks compatibles para Ada Lovelace y Hopper, de modo que el mismo repositorio se puede servir en RTX 40 o H100/H200 con precision puente (NVFP4->FP8 o W4A8-FP8).
- Evaluacion comparativa de cuantizacion: util para medir degradacion de calidad de NVFP4 frente a BF16/FP8 en un modelo de 12B, y para validar el rendimiento de decodificacion especulativa con drafter DFlash frente a generacion sin drafter.
- Inferencia offline en servidores sin conexion: el empaquetado GGUF de 6,25 GiB cabe en discos y en memoria de tarjetas de 8-12 GB, util para entornos con requisitos de aislamiento de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Solo hay datos del autor sobre decodificacion especulativa.

| Configuracion | Suite de prompts | Temperatura | Rendimiento |
|---|---|---|---|
| Blackwell sm_120a (NVFP4 nativo + DFlash) | Full-VRAM 6,25 GiB + 391 MiB DFlash | 0,0 / 0,7 | Cabe en VRAM completa (RTX 5060 Ti 16G / 5070 12G / 5080 / 5090); E[tau]=7,73 (codigo) / 10,20 (struct) verificado en V100 |

El dato de throughput en tokens por segundo no aparece numerico en la model card (la tabla deja la columna de throughput como "Full-VRAM"), por lo que no es posible compararlo con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,25 GiB para los pesos NVFP4 mas 390 MiB del drafter; con cache KV para 32.768 tokens de contexto, el total real sera superior y no esta cuantificado en la informacion disponible.
- GPU recomendadas (Blackwell nativo, sm_100a/103a/120a/121a): B200, B300 Ultra, RTX PRO 6000, DGX Spark y GPUs RTX 50 (RTX 5060 Ti 16 GB, RTX 5070 12 GB, RTX 5080, RTX 5090).
- GPUs compatibles via forks: Ada Lovelace (RTX 40, L40S, RTX 6000 Ada) con puente NVFP4->FP8 QMMA; Hopper (H100 SXM5/PCIe/NVL, H200, GH200) con W4A8-FP8 WGMMA nativo.
- Cabe en GPU consumer: si, en RTX 5060 Ti 16 GB, RTX 5070 12 GB, RTX 5080 y RTX 5090 por ejecucion nativa; en generaciones anteriores depende del fork y del puente de precision.
- Opciones de despliegue: runtime bxd (BlackwellXceed-Dense) con comando `bxd serve --model ... --drafter ... --ctx 32768 --port 8080`; hub unificado CUDAXceed para todas las GPUs NVIDIA (sm_61..sm_121a); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no hay cifras de tokens por segundo absolutas; los unicos datos son los factores de aceptacion del drafter (E[tau]=7,73 en codigo, 10,20 en estructurado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad | Notas |
|---|---|---:|---|---|---|---|
| BX-Gemma-4-12B-it-Uncensored-NVFP4 | 11,9 B densos | 32.768 | GGUF NVFP4 | Gemma | Hugging Face (1901 descargas) | Cuantizacion NVFP4 + drafter DFlash; requiere runtime CUDAXceed/bxd |
| huihui-ai/Huihui-gemma-4-12B-it-abliterated | 11,9 B (aprox., misma base) | no disponible | safetensors/BF16 (inferido) | Gemma | Hugging Face | Modelo base sin cuantizar; mayor huella de memoria, sin drafter especulativo |
| Gemma 4 12B IT (modelo original de Google) | 12 B (aprox.) | no disponible | safetensors/GGUF | Gemma | Hugging Face | Variante con alineacion de rechazo estandar; sirve como referencia de calidad |

No se dispone de modelos comparables concretos con datos detallados en la informacion proporcionada. La cuantizacion NVFP4 de un abliterated de 12B es un nicho especifico dentro del ecosistema CUDAXceed.

## Limitaciones y advertencias

- La abliteration reduce controles de seguridad: el modelo puede producir contenido sensible o inapropiado, y no se han documentado evaluaciones de seguridad tras la cuantizacion.
- La cuantizacion a FP4 (E2M1) con micro-escalas FP8 puede degradar la calidad frente a BF16/FP8, especialmente en razonamiento complejo, matematicas y codigo largo; no hay benchmarks propios que cuantifiquen esa perdida.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad; los modelos de 12B tienden a alucinar en contextos largos y tareas abiertas.
- Cobertura de idiomas: la model card solo verifica ingles y coreano; el comportamiento en castellano o en otros idiomas no esta documentado, y Gemma 4 esta mayoritariamente entrenado en ingles.
- Ventana de contexto: el ejemplo de arranque usa 32.768 tokens, pero no hay medicion de rendimiento a esa longitud ni confirmacion de que sea el maximo del modelo base.
- Licencia: la licencia gemma impone condiciones de uso (prohibiciones, requisitos de atribucion y terminos de uso aceptable); el uso comercial debe revisarse contra los terminos de licencia de Gemma vigentes.
- Dependencia de runtime: los pesos NVFP4 requieren CUDAXceed/BlackwellXceed-Dense; no son directamente cargables en motores estandar de llama.cpp, aunque el tag gguf sugiera lo contrario en una lectura superficial.
- Documentacion incompleta: no hay pipeline declarado, ni detalles de entrenamiento, ni lista de idiomas; el calculo de parametros se basa en metadatos del Hub.
- El repositorio tiene 0 likes y 1901 descargas: el autor no reporta evaluaciones independientes, por lo que los resultados del drafter proceden de pruebas propias del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/BX-Gemma-4-12B-it-Uncensored-NVFP4
- Modelo base: https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-abliterated
- Drafter especulativo: https://huggingface.co/z-lab/gemma4-12B-it-DFlash
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Fork AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Configuracion y simulador de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta en X del autor: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
