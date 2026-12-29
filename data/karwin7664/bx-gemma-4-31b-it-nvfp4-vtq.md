# karwin7664/BX-Gemma-4-31B-it-NVFP4-VTQ

## Resumen

BX-Gemma-4-31B-it-NVFP4-VTQ es una conversion cuantizada en formato GGUF del modelo google/gemma-4-31B-it, publicada por el usuario karwin7664 dentro del ecosistema BlackwellXceed-Dense (bxd). El modelo base es un transformer denso de 30.697.345.751 parametros (unos 31B) afinado para instrucciones; esta version redistribuye los pesos en precision FP4 nativa NVFP4 (E2M1) y en una variante hibrida que combina NVFP4 con cuantizacion vectorial VTQ_T3P5, pensada para ejecutarse a maxima velocidad en Tensor Cores Blackwell.

El problema que resuelve es el de servir un modelo de 31B en GPUs de consumo: el archivo principal ocupa 16,10 GiB y la variante Win16G solo 13,98 GiB, lo que permite cargarlo completo en VRAM en tarjetas de 16 GB (RTX 5070 Ti, RTX 5080) mediante el fork BlackwellXceed-Dense, o en arquitecturas Ada y Hopper a traves de puentes NVFP4 -> FP8 / W4A8-FP8. Ademas, el repo incluye dos drafter de decodificacion especulativa de 5 capas (DFlash, bloque 16) de 824 MiB y 756 MiB, lo que reduce la latencia por token con verificacion sin perdida.

Su relevancia actual es acotada: no es un modelo nuevo ni un afinado propio, sino un empaquetado de inferencia de terceros con toolchain y motores propios (CUDAXceed, VTQ), con 3.168 descargas y cero likes en el Hub. Sirve para evaluar despliegues de Gemma 4 31B IT en FP4 sobre hardware Blackwell, no como fuente autoritativa de especificaciones del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: google/gemma-4-31B-it); ficha del modelo base no disponible |
| Parametros totales | 30.697.345.751 (~31B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en el ejemplo de lanzamiento (`--ctx 32768`); el archivo principal se recomienda con 64K KV; limite nativo del modelo base no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1) nativa; hibrida NVFP4 + VTQ_T3P5 (LocFFN); VTQ_T4 para el drafter; puentes FP8 QMMA (Ada) y W4A8-FP8 WGMMA (Hopper) |
| Idiomas soportados | No disponibles en los metadatos; la model card cita verificacion de generacion coherente en ingles y coreano |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (v3, nodos NVFP4/VTQ), biblioteca blackwellxceed-dense |

## Arquitectura y entrenamiento

Los pesos derivan directamente de google/gemma-4-31B-it, por lo que la arquitectura de entrenamiento, los datos usados, el numero de tokens y si hubo RLHF, DPO o un modo de razonamiento con etiquetas think no estan documentados en la informacion disponible. Lo que si documenta el repo es la arquitectura de cuantizacion: el archivo principal usa NVFP4 nativo (FP4 E2M1) para todos los tensores de atencion, FFN global y cabeza de salida; la variante Win16G mantiene NVFP4 en atencion, FFN global y cabeza, pero cuantiza el FFN local con VTQ_T3P5, un cuantizador vectorial/lattice sin calibracion (VTQ 1.0).

Como innovacion tecnica, el paquete incorpora decodificacion especulativa con drafters DFlash de 5 capas y bloque 16 (uno en NVFP4 nativo de 824 MiB y otro en VTQ_T4 de 756 MiB), con verificacion sin perdida y checksums en `SHA256SUMS.txt`. El autor declara verificacion end-to-end en GPU fisica sobre Blackwell (sm_120a) y una tasa de aceptacion esperada E[tau] de 7,50 en codigo y 13,42 en estructurados, medida en V100. No se proporcionan datos de entrenamiento ni de post-entrenamiento adicionales.

## Capacidades

- Generacion de texto en el modelo base (afinado para instrucciones, sufijo IT).
- Decodificacion especulativa con drafter dedicado incluido, con verificacion sin perdida.
- Ejecucion en NVIDIA: Blackwell nativo (sm_100a/103a/120a/121a) y soporte compatible en Ada (sm_89) y Hopper (sm_90a) via puentes FP8/W4A8.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidades declaradas por el autor: generacion coherente en ingles y coreano.
- Razonamiento, codigo, matematicas, tool calling, uso de agentes, vision o modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada (no se documentan en esta conversion).

## Casos de uso

- Servicio local de un LLM de 31B en una RTX 5090 de 32 GB: la variante NVFP4 (16,10 GiB) cabe completa en VRAM junto con el drafter y una cache KV de 64K, permitiendo servir una API compatible con endpoints sin particionar capas.
- Despliegue en equipos Windows con RTX 5070 Ti o RTX 5080 de 16 GB: la variante Win16G (13,98 GiB) deja margen para el drafter VTQ_T4 y la KV, evitando el offload a RAM en contexto de 32K.
- Generacion de codigo en pipelines internos: combinando el modelo y el drafter DFlash, la decodificacion especulativa reduce el coste por token en tareas de autocompletado, segun las cifras E[tau]=7,50 declaradas para codigo.
- Extraccion de datos estructurados (JSON, formularios, registros): las E[tau]=13,42 declaradas para tareas de salida estructurada indican un escenario de mayor ganancia con este pair de drafters.
- Evaluacion comparativa de cuantizacion NVFP4 frente a VTQ hibrido: el repo expone ambos archivos con el mismo modelo base y checksums, util para medir la perdida de calidad y la ganancia de memoria en hardware real.
- Inferencia sobre H100/H200 mediante el fork HopperXceed-Dense: la ruta W4A8-FP8 WGMMA permite usar los mismos pesos en centros de datos Hopper sin reconvertir.
- Prototipado en centros de investigacion con Blackwell B200 o RTX PRO 6000: el fork nativo ofrece ejecucion densa a velocidad de Tensor Core para pruebas de agentes multi-paso o evaluaciones de contexto largo.

## Benchmarks y rendimiento

El autor publica una unica fila de benchmark, verificada en GPU fisica (sm_120a), sin cifras absolutas de tok/s:

| Configuracion | Suite | Temp | Resultado |
|---|---|---|---|
| Blackwell sm_120a (NVFP4 + Win16G NVFP4-VTQ + DFlash) | sparkDash EN + sparkDash-KO | 0,0 / 0,7 | Ejecucion Full-VRAM nativa FP4 + VTQ; E[tau]=7,50 (codigo) / 13,42 (estructurado), medido en V100 |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K ni comparativas numericas con modelos de referencia).

## Requisitos de hardware

- VRAM para inferencia: ~16,10 GiB con `gemma4_31b_it_nvfp4.gguf`, ~13,98 GiB con `gemma4_31b_it_win16g_nvfp4_vtq.gguf`; hay que anadir la cache KV (el autor muestra 64K n preset para 32 GB y 32K en el ejemplo de arranque) y ~0,75-0,81 GiB para el drafter.
- GPU recomendadas: Blackwell nativo (B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark); Hopper (H100 SXM5/PCIe/NVL, H200, GH200) via HopperXceed-Dense; Ada Lovelace (RTX 40, L40S, RTX 6000 Ada) via AdaXceed-Dense.
- GPU de consumo: cabe en RTX 5090 (32 GB) con el archivo principal, drafter y KV de 64K; cabe en RTX 5070 Ti / RTX 5080 (16 GB) con la variante Win16G y drafter. En tarjetas Ada de 16-24 GB funciona por el puente NVFP4 -> FP8 QMMA, con mayor uso de memoria.
- Opciones de despliegue: motor propio `bxd` (BlackwellXceed-Dense) y el hub unificado CUDAXceed; ejemplo publicado: `bxd serve --model gemma4_31b_it_win16g_nvfp4_vtq.gguf --drafter gemma4_31b_it_dflash_nvfp4.gguf --ctx 32768 --port 8080`. Soporte en vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no se publican tok/s absolutos; solo E[tau] de 7,50 (codigo) y 13,42 (estructurado) para el drafter, y la afirmacion de ejecucion Full-VRAM a velocidad nativa de Tensor Core.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BX-Gemma-4-31B-it-NVFP4-VTQ | 30,7B denso | 32K en ejemplo, 64K KV recomendado | GGUF NVFP4 / VTQ hibrido | E[tau]=7,50 y 13,42; sin tok/s | gemma | Hub, 3.168 descargas, 0 likes |
| google/gemma-4-31B-it (original) | ~31B | no disponible | safetensors BF16 (segun original) | no disponible | gemma | Hub, fuente de esta conversion |
| z-lab/gemma-4-31B-it-DFlash (drafter) | 5 capas, B=16 | no aplica | NVFP4 / VTQ_T4 | no disponible en esta info | no disponible | Hub, empaquetado aqui |
| Alternativas de 31B en FP4/GGUF | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una conversion de terceros, no oficial: el tarjetas del Hub no indican afinado propio ni evaluacion de calidad frente al BF16 original; no hay medicion de degradacion por cuantizacion NVFP4 o VTQ.
- La licencia `gemma` impone los Terminos de Uso de Gemma; conviene revisar las restricciones de uso comercial y la clausula de redistribucion derivada antes de produccion.
- Los 3168 descargas con 0 likes y el README predominantemente promocional del ecosistema Xceed obligan a verificar de forma independiente la reproducibilidad de las cifras E[tau] y la integridad de los checksums.
- Ejecucion restringida al ecosistema propio: los GGUF con nodos NVFP4/VTQ no son compatibles con runtimes GGUF genericos como llama.cpp; el soporte Hopper y Ada depende de forks y puentes de precision (FP8, W4A8).
- El repositorio ocupa 34,0 GB, muy por encima de lo que ocupan los archivos cuantizados listados, lo que implica descargas mayores y posible contenido adicional no documentado.
- No hay datos de contexto maximo nativo, idiomas soportados en metadatos, sesgos ni tasas de alucinacion; la validacion del autor solo cubre generacion coherente en ingles y coreano.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; no se debe asumir calidad de un Gemma 4 31B IT sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/BX-Gemma-4-31B-it-NVFP4-VTQ
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Drafter DFlash: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Fork AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Configurador GPU interactivo: https://wjsghk7664.github.io/CUDAXceed/
- X (@CudaXceed): https://x.com/CudaXceed
- Patrocinios: https://github.com/sponsors/wjsghk7664
