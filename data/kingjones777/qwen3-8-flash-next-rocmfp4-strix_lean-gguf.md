# kingjones777/Qwen3.8-Flash-Next-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

Qwen3.8-Flash-Next-ROCmFP4-STRIX_LEAN-GGUF es una cuantizacion GGUF en formato ROCmFP4 del modelo base Qwen/Qwen3.8-Flash-Next, publicada por el usuario kingjones777 y orientada especificamente a la APU AMD Ryzen AI Max+ 395 (Strix Halo, arquitectura gfx1151). El paquete no es un modelo original sino una receta de cuantizacion optimizada (denominada STRIX_LEAN) que combina tipos de tensor ROCmFP4 con un head de prediccion multi-token (MTP) y una arquitectura interna identificada en el runtime como `qwen4exp`.

Su relevancia radica en que permite ejecutar en local un modelo de gran tamano (176.943.899.520 parametros segun los metadatos del Hub) sobre hardware AMD de consumo con memoria unificada de 128 GiB, alcanzando cifras de prompt processing de 2.171 tok/s y generacion de 86,5 tok/s en Super Roc. Para ello exige un fork especifico de llama.cpp (kingjones30/ROCmFPX) con soporte simultaneo de la arquitectura `qwen4exp` y de los tipos de tensor ROCmFP4, que el llama.cpp oficial no incluye.

La ficha se centra en el artefacto cuantizado y su ecosistema de ejecucion, ya que la model card proporcionada describe principalmente el runtime, las mediciones y los parches necesarios, y no detalla la composicion del entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (transformer con head MTP de prediccion multi-token; detalles internos no disponibles) |
| Parametros totales | 176.943.899.520 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como limite oficial; se documentan pruebas con prompts de 2.048, 8.192, 14.400 y 22.200 tokens y una ejecucion de ejemplo con `-c 32768` |
| Tipos de cuantizacion | ROCmFP4 (tipos de tensor propios del fork ROCmFPX); receta STRIX_LEAN con `hcq8` y `ssmf32` segun la model card |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF, dividido en tres ficheros (shards) |
| Tamano del repositorio | 105,8 GB |
| Libreria | gguf |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen3.8-Flash-Next |
| Descargas / likes | 495 / 15 |
| Fecha de creacion / actualizacion | 2026-08-26 / 2026-12-21 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni su proceso de entrenamiento: no hay datos sobre numero de tokens, composicion del dataset, RLHF, DPO ni innovaciones de atencion. Lo unico que se indica a nivel arquitectonico es que el runtime debe reconocer la arquitectura `qwen4exp`, que el modelo incorpora un head de prediccion multi-token (MTP) utilizable para decodificacion especulativa mediante `--spec-type draft-mtp`, y que la receta de cuantizacion STRIX_LEAN emplea los parametros `hcq8` y `ssmf32` junto con el head MTP.

El elemento tecnico diferencial es la cuantizacion ROCmFP4, un conjunto de tipos de tensor implementado en el fork charlie12345/ROCmFPX y extendido en el fork kingjones30/ROCmFPX para anadir el soporte de `qwen4exp`. La model card documenta dos parches obligatorios o recomendados: `qwen4exp-qsa-checkpoint-fix.patch` (siempre) y `qwen4exp-mtp-graph-fork.patch` (necesario para usar `--spec-type draft-mtp`). El segundo corrige un combinador defectuoso del grafo MTP que aplicaba mean-pooling a los flujos de hyper-connection, lo que reducia la tasa de aceptacion a aproximadamente 0,36 y anulaba la ganancia de velocidad; con el parche, la aceptacion medida asciende a 0,94.

## Capacidades

- Generacion de texto conversacional en modo chat, con soporte de plantilla mediante `--jinja`.
- Razonamiento y generacion de codigo: la model card no aporta evaluaciones especificas, pero el pipeline declarado es text-generation y el modelo base pertenece a la familia Qwen.
- Contexto largo: se han medido prompts de hasta 22.200 tokens en Lemonade y la configuracion de ejemplo usa `-c 32768`; el limite oficial de contexto no esta disponible.
- Decodificacion especulativa con head MTP externo (`kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF`), con verificacion completa por parte del modelo principal, de modo que la salida no cambia.
- Ejecucion en GPU AMD mediante ROCm/HIP, con compilacion dirigida a `gfx1151` y builds de vista previa para RDNA 3, RDNA 3.5 y RDNA 4.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte de tool calling, agentes y capacidades multimodales: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente conversacional local en un Ryzen AI Max+ 395: el modelo cabe en los 128 GiB de memoria unificada de la APU y genera a 86,5 tok/s en Lemonade con Super Roc 0.26.6, lo que permite mantener una conversacion interactiva sin depender de la nube.
- Procesamiento de documentos largos en local: con prompt processing de 2.171 tok/s en prompts de 8.192 tokens y 1.909 tok/s en prompts de 14.400 a 22.200 tokens, resulta viable resumir o analizar contratos, informes o bases de codigo de decenas de miles de tokens en un equipo de sobremesa.
- Desarrollo y depuracion de kernels ROCm para LLM: el repositorio sirve como banco de pruebas reproducible para validar el fork ROCmFPX, los parches de `qwen4exp` y los tipos de tensor ROCmFP4 antes de desplegarlos en otros modelos de la familia Flash-Next.
- Aceleracion de inferencia con decodificacion especulativa: combinando este GGUF con el head MTP Q8_0 se obtiene una mejora medida del 27,7 % en contexto corto (31,80 frente a 24,9 tok/s con `-c 2048`), aplicable a tareas de generacion repetitiva como autocompletado o extraccion estructurada.
- Servidor de inferencia personal con `llama-server`: la configuracion documentada (`-ngl 999 -fa on -np 1 -c 32768 --jinja`) permite exponer una API compatible con endpoints en una maquina individual para integrarla en herramientas de desarrollo.
- Evaluacion comparativa de cuantizaciones en hardware AMD: al existir builds alternativos de la misma familia (por ejemplo, Uncensored FAST con imatrix), este paquete permite medir el impacto de la receta STRIX_LEAN en calidad y velocidad sobre gfx1151.
- Experimentacion con memoria insuficiente: en GPUs AMD con menos memoria que el modelo, el runtime puede mantener capas en memoria del sistema a costa de velocidad, lo que facilita pruebas funcionales en RDNA 3 y RDNA 4.

## Benchmarks y rendimiento

Las cifras siguientes proceden de la model card y corresponden a mediciones realizadas en un Ryzen AI Max+ 395 (gfx1151, 128 GiB) con el head MTP de la familia Flash-Next. La propia model card advierte de que los tres ficheros de este repositorio no se han medido con Super ROC y de que las cifras publicadas provienen del fork llama.cpp ROCmFPX o de otros ficheros de la familia.

| Metrica | Valor | Entorno |
|---|---|---|
| Prompt processing, 8.192 tokens | 2.171 tok/s | Super Roc 0.22.8, benchmark del motor, ROCm 7.13 |
| Prompt processing, 2.048 tokens | 2.063 tok/s | Super Roc 0.22.8, benchmark del motor |
| Prompt processing, 14.400-22.200 tokens | 1.909 tok/s | Lemonade, ROCm 7.13 |
| Prompt processing con ROCm 10.2 | ~8 % inferior (1.909 frente a 2.062 tok/s) | Lemonade, 2026-12-20 |
| Generacion | 86,5 tok/s | Lemonade, Super Roc 0.26.6, mediana de tres primeras peticiones sin cache de prompt |
| MTP, contexto corto (`-c 2048`) | 31,80 tok/s frente a 24,9 tok/s sin draft (+27,7 %) | Build Uncensored FAST imatrix, head Q8_0, aceptacion 0,94 |
| MTP, aceptacion previa al parche | ~0,36 | Grafo MTP sin corregir |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: el repositorio ocupa 105,8 GB repartidos en tres ficheros GGUF; el modelo completo requiere una GPU o APU con memoria unificada o VRAM suficiente para alojar los pesos, lo que en la practica apunta a 128 GiB en Strix Halo.
- GPU objetivo principal: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151), unico chip con mediciones publicadas.
- GPUs con soporte en vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), mediante AMD Preview 1 de Super Roc; no hay velocidades publicadas para estos chips.
- GPU consumer: no cabe en tarjetas consumer con 24 GB o menos; en GPUs AMD con menos memoria que el modelo, el runtime puede derivar capas a memoria del sistema con perdida de velocidad.
- Despliegue: no funciona con llama.cpp oficial. Requiere compilar el fork kingjones30/ROCmFPX con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151 -DGGML_NATIVE=ON`, aplicando antes los parches incluidos. Alternativa: Super ROC 0.22.7 o superior, que soporta `qwen4exp` y los tipos ROCmFP4.
- Herramientas asociadas: llama-server, llama-quantize y Lemonade como frontend; heads MTP en repositorio separado.
- Version de ROCm: se recomienda ROCm 7.13, ya que con ROCm 10.2 el prompt processing cae alrededor de un 8 %.
- Latencia y throughput: ver la tabla de benchmarks; la generacion medida es de 86,5 tok/s y el prompt processing de hasta 2.171 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-ROCmFP4-STRIX_LEAN-GGUF (este) | 176.943.899.520 | No disponible (pruebas hasta 22.200 tokens) | 2.171 tok/s prompt, 86,5 tok/s generacion en Strix Halo | qwen-community-1.0 | GGUF ROCmFP4, requiere fork ROCmFPX |
| Qwen/Qwen3.8-Flash-Next (modelo base) | No disponible en la informacion | No disponible | No disponible | qwen-community-1.0 | Pesos originales en el Hub |
| Qwen3.8-Flash-Next Uncensored FAST (imatrix) | No disponible | No disponible | 31,80 tok/s con MTP Q8_0 a `-c 2048` | No disponible | GGUF de la misma familia |
| Qwen3.8-Flash-Next-MTP-Heads-GGUF | Head auxiliar | No aplica | Aceptacion 0,94 con el parche MTP | No disponible | GGUF Q8_0, Q6_K y Q4 disponibles |

No se dispone de datos suficientes para comparar con modelos de otras familias o con cuantizaciones GGUF estandar (Q4_K_M, Q8_0) del mismo modelo base.

## Limitaciones y advertencias

- El fichero no carga en llama.cpp oficial: exige el fork kingjones30/ROCmFPX con soporte de `qwen4exp` y de los tipos ROCmFP4, ademas de aplicar los parches antes de compilar.
- La model card advierte de que los tres ficheros de este repositorio no se han medido con Super ROC; las cifras publicadas corresponden a otras builds o a otros ficheros de la familia.
- Con ROCm 10.2 el prompt processing es aproximadamente un 8 % inferior; se recomienda ROCm 7.13 hasta que se corrija.
- El uso de decodificacion especulativa MTP requiere `-np 1` y el head MTP externo; sin el parche `qwen4exp-mtp-graph.patch` la aceptacion cae a ~0,36 y no hay ganancia real.
- Las versiones anteriores del parche MTP estaban incompletas: si se descargo antes del 2026-09-17 conviene volver a descargarlo.
- Las builds de Super Roc anteriores a 0.22.6 podian calcular mal parte del prompt si otro programa usaba la GPU simultaneamente.
- Las builds para RDNA 3, RDNA 3.5 y RDNA 4 son de vista previa y sin mediciones publicadas de velocidad.
- No hay datos sobre sesgos, riesgo de alucinacion, idiomas soportados ni evaluaciones de calidad del modelo base en la informacion disponible.
- La licencia qwen-community-1.0 es una licencia comunitaria con condiciones especificas; antes de un uso comercial es necesario revisar sus terminos, que no se detallan en la model card.
- El despliegue esta pensado para un unico usuario o baja concurrencia (`-np 1`), por lo que no es adecuado como servidor multiusuario de alta carga sin validacion adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-ROCmFP4-STRIX_LEAN-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Heads MTP: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF
- Fork ROCmFPX con soporte `qwen4exp`: https://github.com/kingjones30/ROCmFPX
- ROCmFPX original: https://github.com/charlie12345/ROCmFPX
- Super ROC: https://github.com/kingjones30/superroc
- Ficha de modelos de Super ROC: https://github.com/kingjones30/superroc#models
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes en GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Video de velocidad: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-ROCmFP4-STRIX_LEAN-GGUF/resolve/main/media/qwen3.8-flash-next.mp4
- Parche MTP: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-ROCmFP4-STRIX_LEAN-GGUF/blob/main/qwen4exp-mtp-graph.patch
