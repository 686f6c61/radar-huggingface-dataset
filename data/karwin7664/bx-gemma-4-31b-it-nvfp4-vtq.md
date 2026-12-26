# karwin7664/BX-Gemma-4-31B-it-NVFP4-VTQ

## Resumen

BX-Gemma-4-31B-it-NVFP4-VTQ es una distribucion de pesos cuantizados en GGUF del modelo google/gemma-4-31B-it, publicada por el usuario karwin7664 dentro del ecosistema BlackwellXceed-Dense. El artefacto principal es una conversion a NVFP4 (FP4 E2M1, formato nativo de las GPU Blackwell) que reduce un modelo denso de 30.697.345.751 parametros a un fichero de 16,10 GiB, acompanado de una variante hibrida Win16G de 13,98 GiB que combina NVFP4 con cuantizacion vectorial VTQ_T3P5 en las capas LocFFN para encajar en GPU consumer de 16 GB.

Junto al modelo principal se incluyen dos drafter de decodificacion especulativa: gemma4_31b_it_dflash_nvfp4.gguf (824 MiB) y gemma4_31b_it_dflash_vtq_t4.gguf (756 MiB), derivados del modelo z-lab/gemma-4-31B-it-DFlash con arquitectura de 5 capas y bloque de 16 tokens. El repositorio ocupa 34,0 GB en total y se ha verificado, segun el autor, con generacion coherente en ingles y coreano y verificacion sin perdida de la decodificacion especulativa sobre hardware fisico.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 31B en precision FP4 nativa sobre GPU Blackwell (RTX 50, RTX PRO 6000, DGX Spark) y, mediante el puente NVFP4 a FP8 QMMA, tambien sobre Ada Lovelace (RTX 40, L40S, RTX 6000 Ada), algo habitual en el despliegue de modelos grandes en entornos de inferencia locales. El modelo base google/gemma-4-31B-it es una version instruida, aunque la ficha de Hugging Face no detalla sus datos de entrenamiento ni su ventana de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (blackwellxceed-dense, derivado de google/gemma-4-31B-it); no disponible el detalle interno |
| Parametros totales | 30.697.345.751 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecucion usa --ctx 32768 |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1), hibrida NVFP4 + VTQ_T3P5 (LocFFN), VTQ_T4 |
| Idiomas soportados | No disponibles en metadatos; la verificacion del autor cita generacion coherente en ingles y coreano |
| Licencia | Gemma (licencia de Google para modelos Gemma) |
| Formato de pesos | GGUF (blackwellxceed-dense) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo propio: cuantiza y empaqueta google/gemma-4-31B-it, un transformer denso de 30.697.345.751 parametros en su version instruida. La capa de cuantizacion usa NVFP4 (FP4 E2M1) para atencion, FFN global y cabeza de salida, y en la variante Win16G recurre a VTQ_T3P5, un esquema de cuantizacion vectorial por retícula sin calibracion (VTQ 1.0, GGUF v3), para las capas LocFFN. La conversion se hace directamente desde el modelo oficial y se verifica con el fichero SHA256SUMS.txt.

La decodificacion especulativa se apoya en un drafter DFlash de 5 capas con bloque B=16, disponible en NVFP4 y en VTQ_T4, extraido de z-lab/gemma-4-31B-it-DFlash. El autor reporta factores de aceptacion esperados E[tau] de 7,50 en codigo y 13,42 en salidas estructuradas, verificados en una GPU V100. No se publican datos sobre composicion del dataset de entrenamiento, numero de tokens, uso de RLHF o DPO, ni detalles de la innovacion arquitectonica del modelo base.

## Capacidades

- Generacion de texto y comprension instruida en la version IT del modelo base.
- Razonamiento multi-turno y seguimiento de instrucciones, heredados del modelo original google/gemma-4-31B-it.
- Inferencia acelerada con decodificacion especulativa mediante el drafter DFlash incluido.
- Ejecucion nativa FP4 en Blackwell (sm_120a/121a) y ejecucion compatible en Ada Lovelace (sm_89) mediante el puente NVFP4 a FP8 QMMA.
- Compatibilidad con `endpoints_compatible` en el Hub y con los motores de inferencia de la familia Xceed (CUDAXceed, BlackwellXceed-Dense, AdaXceed-Dense, BlackwellXceed, AdaXceed).
- Capacidades de vision, audio, tool calling o modo de razonamiento (etiquetas think): no disponibles en la model card; no se confirma su soporte.

## Casos de uso

- Inferencia local de un modelo de 31B en una GPU consumer de 16 GB: con el fichero Win16G (13,98 GiB) y el drafter VTQ_T4 cabe en VRAM de una RTX 5070 Ti o RTX 5080, permitiendo generar en local sin depender de la nube.
- Servidor de inferencia de baja latencia en Blackwell: usar gemma4_31b_it_nvfp4.gguf (16,10 GiB) junto al drafter NVFP4 en una RTX 5090 de 32 GB, con contexto de 64K KV y decodificacion especulativa para reducir latencia de token a token.
- Automatizacion en Windows con GPU consumer: el despliegue vía `bxd serve` y WDDM permite explicar o generar codigo en entornos de escritorio donde no hay acceso a GPU de datacenter.
- Clonacion de flujos de agentes de codigo: el modelo acepta prompts largos de codigo y los drafter están pensados para salidas estructuradas (E[tau] 13,42 en struct), lo que encaja en tareas de relleno estructurado o plantillas JSON.
- Evaluacion y comparacion de cuantizaciones: usar las variantes NVFP4 pura y NVFP4-VTQ sobre el mismo suite (sparkDash EN + sparkDash-KO) para medir perdida de calidad frente a FP8/BF16.
- Integracion en endpoints compatibles del Hub: el tag `endpoints_compatible` permite desplegar el modelo en proveedores gestionados compatibles con GGUF/blackwellxceed-dense sin reescribir la capa de servicio.
- Investigacion en decodificacion especulativa: los drafter DFlash de 5 capas incluidos sirven para probar tecnicas de propuesta de tokens en modelos densos de 31B sobre hardware Blackwell y Ada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta factores de aceptacion del drafter (E[tau]=7,50 en codigo y 13,42 en estructuradas, verificados en V100) y no tabula throughput, MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: ~16,1 GiB con gemma4_31b_it_nvfp4.gguf (NVFP4); ~13,98 GiB con gemma4_31b_it_win16g_nvfp4_vtq.gguf; hay que anadir ~824 MiB del drafter NVFP4 o ~756 MiB del drafter VTQ_T4, asi como la KV cache (el ejemplo de ejecucion usa 32.768 tokens).
- GPU recomendadas: RTX 5090 32 GB para el fichero NVFP4 completo con drafter y 64K KV; RTX PRO 6000 y DGX Spark (sm_120a/121a) para BlackwellXceed-Dense; B200 para BlackwellXceed.
- Compatible con GPU consumer: si. RTX 5070 Ti 16 GB y RTX 5080 16 GB caben con la variante Win16G y el drafter VTQ_T4 (segun la tabla de ficheros del autor). GPU Ada (RTX 40, L40S, RTX 6000 Ada) solo via AdaXceed-Dense/AdaXceed con el puente NVFP4 a FP8 QMMA, con mas VRAM efectiva por la conversion a FP8.
- Opciones de despliegue: el motor bxd (BlackwellXceed-Dense/CUDAXceed) con `bxd serve --model ... --drafter ... --ctx 32768 --port 8080`; los artefactos son GGUF, por lo que se podria usar llama.cpp en la medida en que soporte NVFP4/VTQ, si bien no se confirma compatibilidad en la model card.
- Latencia y throughput: no disponibles de forma numerica; solo se reporta E[tau] para el drafter. El autor anuncia throughput "Full-VRAM Native FP4 + VTQ" pero sin cifra concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Gemma-4-31B-it-NVFP4-VTQ | 30,7B | No disponible | NVFP4, NVFP4-VTQ, VTQ | Gemma | Hub Hugging Face (1854 descargas) |
| google/gemma-4-31B-it | 30,7B | No disponible | BF16 (original) | Gemma | Hub Hugging Face |
| z-lab/gemma-4-31B-it-DFlash (drafter) | 5 capas, B=16 | No disponible | NVFP4, VTQ_T4 | No disponible | Hub Hugging Face |
| Google Gemma 3 27B IT (version previa) | 27B | No disponible | BF16, int8, int4 y otras | Gemma | Hub Hugging Face |

La ventaja frente al base original es la reduccion a FP4 (16,1 GiB frente a los ~60 GiB de BF16) manteniendo el formato GGUF y los drafter especulativos. Frente a cuantizaciones GGUF convencionales (Q4, Q5), esta version se dirige a rutas de ejecucion nativas en tensor cores FP4 de Blackwell, no portables a GPU sin soporte FP4.

## Limitaciones y advertencias

- No se han publicado resultados de calidad (benchmarks, perplejidad, MMLU) tras la cuantizacion NVFP4/VTQ; la unica verificacion reportada es generacion coherente EN/KO y la integridad de los pesos.
- Los drafter son especificos de hardware/arquitectura (NVFP4 para Blackwell, VTQ_T4 para WDDM 16 GB); usar el modelo principal en otra GPU requiere motores compatibles y el puente NVFP4 a FP8, con el posible impacto de velocidad asociado.
- La documentacion es escasa: no se detallan ventana de contexto, idiomas soportados, datos de entrenamiento, ni si el modelo base soporta tool calling, vision o modo de razonamiento.
- El uso comercial viene mediado por la licencia Gemma de Google, que impone terminos y politicas de uso prohibido propias del modelo base.
- Riesgo de alucinacion inherente a un modelo denso de 31B en tareas abiertas; no se ha validado en dominios especializados.
- Los ficheros se distribuyen como GGUF, por lo que su integridad debe comprobarse con SHA256SUMS.txt; la falta de datos sobre la cuantizacion de la cabeza y la FFN global en la version Win16G puede afectar a la calidad frente a la NVFP4 pura.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/BX-Gemma-4-31B-it-NVFP4-VTQ
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Drafter DFlash: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- VTQ (herramienta de cuantizacion): https://github.com/wjsghk7664/VTQ
- Cuaderno de benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Simulador de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- X del proyecto: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
