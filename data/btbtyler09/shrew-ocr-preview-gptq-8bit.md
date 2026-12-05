# btbtyler09/shrew-ocr-preview-GPTQ-8bit

## Resumen

shrew-ocr-preview-GPTQ-8bit es la cuantizacion INT8 del modelo shrew-ocr-preview, un modelo vision-lenguaje especializado en inteligencia documental desarrollado por el usuario btbtyler09. El modelo recibe como entrada la imagen de una pagina y devuelve como salida JSON estructurado, lo que lo orienta a tareas de OCR, extraccion de campos y construccion de pipelines RAG sobre documentos. Esta variante concreta aplica GPTQ de 8 bits unicamente a las capas lineales del modelo de lenguaje, manteniendo la torre de vision y los proyectores en bf16.

El modelo base emplea la arquitectura granite4_vision, con aproximadamente 3.997 millones de parametros totales (unos 4.000 millones) y una ventana de contexto de 32.768 tokens segun la configuracion de servicio indicada en la model card. La version cuantizada reduce el peso del modelo de lenguaje a unos 5,1 GB en dos ficheros safetensors, lo que permite desplegarlo en una GPU de consumo de 12 GB como una RTX 3060, con un consumo medido de 7,9 GB de VRAM en reposo con los flags recomendados.

La relevancia de esta ficha radica en que la cuantizacion INT8 busca abaratar el coste de servicio sin degradar de forma apreciable la calidad: la model card reporta unas 1,8 veces mas throughput y una paridad cercana al bf16 en las pruebas de la version v0.3 (92,6 % de paginas limpias en INT8 frente a 93,5 % en bf16). No obstante, la version v0.5 de estos pesos no ha sido arrancada en ninguna imagen de vLLM segun la propia model card, por lo que debe tratarse como un artefacto en previsualizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granite4_vision (transformer vision-lenguaje, torre de vision mas modelo de lenguaje) |
| Parametros totales | 3.997.206.464 (aproximadamente 4.000 millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens (segun `--max-model-len` en el ejemplo de servicio) |
| Tipos de cuantizacion | GPTQ INT8, simetrica, group size 32, `desc_act=False`, compensacion de error FOEM, ajuste MSE (mse 2.0); torre de vision en bf16 |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos ficheros `model-00001-of-00002.safetensors` y `model-00002-of-00002.safetensors`, 5,1 GB en total), mas `quantize_config.json` y ficheros de definicion del modelo |
| Modelo base | btbtyler09/shrew-ocr-preview |
| Herramienta de cuantizacion | GPTQModel 6.0.3 |
| Calibracion | 176 secuencias de hasta 8.192 tokens cada una |
| Pipeline | image-text-to-text |
| Requiere codigo remoto | si (`--trust-remote-code`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura granite4_vision, un diseno vision-lenguaje en el que una torre de vision procesa la imagen de la pagina y un modelo de lenguaje genera la salida estructurada en JSON. En esta variante cuantizada, solo las capas lineales del modelo de lenguaje se han convertido a INT8 mediante GPTQ con tamano de grupo 32 y esquema simetrico; la torre de vision y los proyectores multimodales permanecen en bf16. La cuantizacion se realizo con GPTQModel 6.0.3 sobre 176 secuencias de calibracion de hasta 8.192 tokens, con compensacion de error FOEM y ajuste por error cuadratico medio. La receta se ha mantenido sin cambios desde la version v0.3 hasta la v0.5.

El modelo base se entreno con una mezcla que incluye renders sinteticos de documentos, segun la seccion de atribucion de la model card. La version v0.5 de los pesos incorpora dos etapas adicionales de SFT y una edicion orientada a corregir bucles de generacion. La model card no detalla el numero total de tokens de entrenamiento ni la composicion completa del dataset, y remite a la ficha principal del modelo base para los detalles de esquema, decodificacion y contrato de entrada. La decodificacion recomendada es con temperatura 0,4 y penalizacion de presencia 0,3, nunca greedy.

## Capacidades

- Conversion de imagen de pagina a JSON estructurado, con esquema definido en la ficha del modelo base.
- OCR sobre documentos impresos, con extraccion de texto y tipos de seccion (`section_type`).
- Localizacion de elementos mediante cajas generadas por el modelo (figuras, tablas, bloques de texto).
- Extraccion de tablas, aunque en v0.5 se dividen en tiras apiladas con mas frecuencia que en v0.4.x.
- Procesamiento de documentos para pipelines RAG, con modos de pipeline como `structured`.
- Soporte de conversacion multi-turno a traves del pipeline image-text-to-text.
- Capacidad multilingue limitada: el modelo declara solo ingles, con precision en chino denso inferior a la impresion latina; cirilico y arabe no evaluados y tratados como no soportados.
- No se documenta soporte de tool calling ni de razonamiento agente multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion de facturas y albaranes: el modelo recibe la imagen de cada pagina y devuelve JSON con los campos extraidos, lo que permite alimentar directamente un ERP o un sistema de contabilidad sin post-procesado manual de texto libre.
- Construccion de bases de conocimiento para RAG: el pipeline `structured` convierte PDFs en fragmentos con metadatos de seccion y cajas de localizacion, de modo que el recuperador puede citar la region exacta de la pagina de origen.
- Extraccion de tablas financieras: para informes y estados contables en ingles, el modelo devuelve las tablas en JSON estructurado, aunque conviene validar la division en tiras que introduce la version v0.5.
- Procesamiento por lotes en GPU de consumo: con 7,9 GB de VRAM en reposo sobre una RTX 3060 de 12 GB y un throughput aproximadamente 1,8 veces superior al bf16, es viable montar un servicio de digitalizacion de bajo coste en una sola tarjeta.
- Enriquecimiento de archivos documentales: la localizacion de figuras y tablas permite generar indices visuales y miniaturas recortadas, teniendo en cuenta que las cajas deben expandirse hacia fuera porque no son exactas al pixel.
- Automatizacion de intake documental en atencion al cliente: el modelo clasifica y extrae datos de reclamaciones, contratos o formularios escaneados en ingles, con deteccion de fallos mediante el guard de bucles de la version v0.5.
- Servicio de OCR como API interna: el ejemplo de la model card expone un endpoint `/v1/convert` con `pipeline_mode=structured`, adecuado para integrarse en flujos de CI/CD o en microservicios de ingestion.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar como MMLU, HumanEval o GSM8K. Los datos disponibles son mediciones de paridad INT8 frente a bf16 y de rendimiento de servicio:

| Medicion | Resultado | Condiciones |
|---|---|---|
| v0.4.1, paginas OmniDocBench congeladas | 134/134 limpias en primera pasada, 0 reintentos, 0 fallos | Servidor de referencia por defecto, una GPU, `--dtype half` |
| v0.4, 24 paginas de 4 documentos | 24/24 limpias, 119 s | Servidor de referencia por defecto |
| v0.3, INT8 frente a bf16 | 92,6 % frente a 93,5 % de paginas limpias | 215 paginas emparejadas, RTX 3060, `--gpu-memory-utilization 0.85 --max-num-seqs 4` |
| v0.3, paginas vacias | 6,5 % INT8 frente a 5,6 % bf16 | Mismas condiciones |
| v0.3, coerccion de salida | 0,9 % frente a 0,9 % | Mismas condiciones |
| v0.3, abortos por repeticion | 4,7 % frente a 4,2 % | Mismas condiciones |
| v0.3, similitud de texto | mediana 1.000; 93,5 % de pares con similitud mayor o igual a 0,90; acuerdo de `section_type` 0,986 | 199 paginas en las que ambos parsearon |
| Throughput | aproximadamente 1,8 veces superior al bf16 | Medicion en una version anterior |
| VRAM en reposo | 7,9 GB | Flags recomendados, tarjeta de 12 GB |

La propia model card advierte de que dos ejecuciones de los mismos pesos INT8 difieren en los mismos margenes (2 de 40 paginas dificiles cambian de resultado), por lo que la diferencia se atribuye a no determinismo del servicio y no a la cuantizacion. Para v0.5 no se ha realizado ninguna medicion de paridad ni de recuperacion a nivel de corpus.

## Requisitos de hardware

- VRAM estimada: 7,9 GB en reposo con `--gpu-memory-utilization 0.85 --max-num-seqs 4` en una tarjeta de 12 GB; los pesos del modelo de lenguaje ocupan 5,1 GB y la torre de vision se mantiene en bf16.
- GPU de consumo: cabe en una RTX 3060 de 12 GB, configuracion validada en la version v0.3; tambien deberia caber en RTX 4070, RTX 4080 y RTX 4090.
- GPU de datacenter: A100 y H100 son compatibles con vLLM, aunque la model card no aporta mediciones especificas para estas tarjetas.
- Despliegue: vLLM 0.27.2 o superior, necesario para checkpoints multimodales parcialmente cuantizados; requiere `--trust-remote-code`, `--dtype half` (no bfloat16, porque el kernel rapido de GPTQ es solo fp16), `--max-model-len 32768`, `--limit-mm-per-prompt '{"image":1}'` y `--no-enable-prefix-caching`.
- Servidor complementario: shrew-server version 0.5.0 o superior para el endpoint `/v1/convert`.
- Imagen validada: `btbtyler09/vllm-rocm-gfx908:v0.27.2rc1.dev` para v0.4.1; la imagen `btbtyler09/vllm-rocm-gfx908:v0.28.0rc10.dev-q38fn` falla al arrancar el motor con `qzeros shape mismatch`.
- Estado de v0.5: los pesos v0.5 no se han arrancado en ninguna imagen segun la model card, aunque comparten nombres, formas y tipos de tensor con v0.4.1 (0 diferencias en 1.924 tensores).
- Latencia y throughput: aproximadamente 1,8 veces el throughput del bf16 en una version anterior; 24 paginas procesadas en 119 s en la prueba de v0.4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| shrew-ocr-preview-GPTQ-8bit | aproximadamente 4.000 millones | 32.768 tokens | Apache 2.0 | safetensors INT8 | Salida JSON estructurada; vision en bf16 |
| shrew-ocr-preview (bf16) | aproximadamente 4.000 millones | 32.768 tokens | Apache 2.0 | safetensors bf16 | Referencia de calidad; benchmarks OmniDocBench publicados en su ficha |
| Alternativas OCR de proposito general | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con otros modelos de OCR o de inteligencia documental en la informacion proporcionada, por lo que la comparativa se limita a las dos variantes del mismo modelo.

## Limitaciones y advertencias

- Los pliegos densos de gran formato, los escaneos densos de baja resolucion y las paginas que la torre de vision no resuelve pueden entrar en bucles o detenerse antes de tiempo; el guard de la version v0.5 hace detectables estos fallos, pero no los elimina.
- La version v0.5 divide tablas grandes (y ocasionalmente figuras) en tiras apiladas con mas frecuencia que v0.4.x, presenta mas falsos positivos lejanos en figuras y tablas y tiene menor recall de figuras; el efecto de la edicion de bucles no es estadisticamente significativo en paginas reservadas.
- La paridad INT8, la recuperacion a nivel de corpus y el orden de lectura en pliegos grandes no se han vuelto a medir para v0.5.
- La precision de caracteres en chino denso es inferior a la de impresion latina; cirilico y arabe no se evaluaron y deben tratarse como no soportados; la escritura manual tiene evaluacion limitada (300 paginas) y sin puntuacion publicada.
- Las cajas de localizacion proceden de etiquetas generadas por el modelo: deben expandirse hacia fuera al recortar, ya que los bordes no son exactos al pixel.
- Se procesa una pagina por peticion, sin estado entre paginas, por lo que los documentos multipagina deben ensamblarse en etapas posteriores.
- Los pesos v0.5 no se han arrancado en ninguna imagen de vLLM; la imagen v0.28.0rc10 falla con `qzeros shape mismatch`, y la model card recomienda usar la imagen v0.27.2.
- El modelo se actualiza en el mismo nombre de repositorio: conviene fijar la etiqueta `v0.5` o un commit concreto mediante `revision=` para reproducir resultados.
- Riesgo de alucinacion en campos no presentes en la pagina: la salida es JSON generado y debe validarse contra el esquema antes de usarse en produccion.
- La licencia Apache 2.0 permite uso comercial, pero la model card no ofrece garantias de calidad para la version cuantizada en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/btbtyler09/shrew-ocr-preview-GPTQ-8bit
- Modelo base (ficha principal, benchmarks, esquema y changelog): https://huggingface.co/btbtyler09/shrew-ocr-preview
- Servidor shrew-server: https://github.com/btbtyler09/shrew-server
- Imagen de vLLM validada: `btbtyler09/vllm-rocm-gfx908:v0.27.2rc1.dev`
