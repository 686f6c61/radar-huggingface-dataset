# jucee/Amazon-Ergo-GGUF

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon (bajo el identificador Amazon-FMR) y publicado con pesos abiertos bajo la Amazon Ergo Open-Weights License. Con 1,105 billones de parametros totales y aproximadamente 55.000 millones de parametros activos por token, se situa en la categoria de modelos frontera de gran escala, comparable en orden de magnitud a otros MoE masivos de la industria. El repositorio analizado, `jucee/Amazon-Ergo-GGUF`, es una distribucion cuantizada y empaquetada por el autor independiente jucee, orientada especificamente a la ejecucion en Apple Silicon mediante la aplicacion Jucee, que soporta un solo Mac o un cluster RDMA sobre Thunderbolt 5.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo de 1,1 billones de parametros en hardware de consumo profesional (Mac Studio y MacBook Pro con chips M5), mediante cuantizacion agresiva (IQ2_XXS/Q2_K y MXFP4), reparto asimetrico de tensor parallelism y decodificacion especulativa con un modelo drafter dedicado (Ergo-DSpark). El repositorio ocupa 994,1 GB e incluye dos tiers de pesos: uno "Squeezed" de 342,83 GiB en disco y otro "Pure" de 583,00 GiB repartido en 15 shards MXFP4.

La model card no detalla la composicion del dataset de entrenamiento ni los idiomas soportados; la informacion disponible se centra en el empaquetado, los requisitos de hardware y las metricas de rendimiento medidas por el autor del quant.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE); detalles de capas y atencion no disponibles |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | Aproximadamente 55.000 millones por token (segun titulo de la model card) |
| Longitud de contexto | Hasta 128K evaluado en los benchmarks del quant; maximo nativo no disponible |
| Tipos de cuantizacion | IQ2_XXS/Q2_K (tier Squeezed), MXFP4 (tier Pure), Q8_0 para el drafter DSpark; pesos de atencion, expertos compartidos, capas densas, norms y embeddings en BF16/F32 |
| Idiomas soportados | No disponible |
| Licencia | Amazon Ergo Open-Weights License (incluye Exhibit A Acceptable Use Policy) |
| Formato de pesos | GGUF (shards MXFP4 unidos automaticamente por Jucee) |

## Arquitectura y entrenamiento

La informacion disponible confirma que Amazon Ergo es un transformer con arquitectura mixture-of-experts: la model card distingue explicitamente entre "routed expert weights", "shared experts", "dense layers", "norms" y "embeddings", lo que indica un esquema MoE con expertos enrutados y al menos un experto compartido, ademas de capas densas convencionales. Los pesos de los expertos enrutados se publican nativamente en MXFP4 en safetensors y el quant de jucee los reempaqueta de forma sin perdida, sin recuantizar; el resto de componentes se preserva en BF16/F32 para mantener la fidelidad numerica.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones de atencion (linear attention, decodificacion especulativa nativa, etc.). La model card referencia un documento publico de Amazon, `Amazon_Ergo_Public_Summary_of_Training_Content.pdf`, que no se ha podido consultar en la informacion proporcionada. La innovacion tecnica destacable del ecosistema es externa al modelo: la decodificacion especulativa sin perdida mediante el drafter Ergo-DSpark (Q8_0), que acelera la generacion en el runtime Jucee.

## Capacidades

- Generacion de texto conversacional y de prosa, con decodificacion sostenida en contextos de hasta 128K tokens.
- Generacion de codigo: los benchmarks del quant miden prefill y decode diferenciando prosa y codigo, lo que confirma soporte funcional para este dominio.
- Razonamiento multi-turno: la etiqueta `conversational` y el pipeline `text-generation` indican uso orientado a dialogo.
- Ejecucion en cluster: soporte de tensor parallelism asimetrico sobre Thunderbolt 5 RDMA, lo que permite repartir el modelo entre dos maquinas.
- Decodificacion especulativa: integracion con el drafter Ergo-DSpark para acelerar la generacion.
- Capacidades de tool calling, function calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se especifican idiomas en la model card.

## Casos de uso

- Inferencia local de gran escala en Apple Silicon: un estudio o desarrollador individual puede ejecutar un MoE de 1,1 billones de parametros en un Mac Studio de 512 GB o en un par de Macs conectados por Thunderbolt 5, sin depender de GPUs de centro de datos.
- Procesamiento de documentos largos: con contexto evaluado de hasta 128K tokens, el modelo puede resumir, extraer y razonar sobre contratos, informes o bases de codigo extensas en una sola pasada.
- Asistencia de programacion en local: el tier Squeezed (342,83 GiB en disco) permite mantener un asistente de codigo con pesos residentes en una sola maquina de 512 GB, util para entornos con requisitos estrictos de privacidad.
- Investigacion sobre cuantizacion extrema: el repositorio sirve como caso de estudio de hasta donde se puede comprimir un MoE de este tamano (IQ2_XXS/Q2_K) manteniendo pesos criticos en BF16/F32.
- Despliegue en cluster de sobremesa: dos Macs en TB5 TP permiten servir el tier Pure (575 GiB residentes) para cargas de generacion sostenida con prefill de aproximadamente 485 tok/s de media.
- Evaluacion comparativa de decodificacion especulativa: el par Ergo + Ergo-DSpark permite medir el impacto de un drafter Q8_0 en throughput real (de 17,3 tok/s en decodificacion plana a 32,8 tok/s con DSpark, segun el autor).
- Prototipado de agentes conversacionales de contexto largo: la ventana de 128K y el caracter conversacional lo hacen adecuado para dialogos multi-turno con memoria extensa, siempre que se valide el soporte real de tool calling.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de rendimiento del runtime Jucee, medidas en un Mac Studio (M5 Ultra, 256 GB) y un MacBook Pro (M5 Max, 128 GB) en tensor parallelism asimetrico sobre Thunderbolt 5 RDMA, con KV cache en frio y 128 tokens de salida:

| Contexto | Prefill prosa / codigo (tok/s) | Decode plano (tok/s) | Decode DSpark Q8 prosa / codigo (tok/s) |
|---|---|---|---|
| 8K | 612 / 592 | 18,6 | 24,3 / 32,7 |
| 32K | 464 / 548 | 18,3 | 45,8 / 35,4 |
| 64K | 465 / 428 | 17,0 | 18,8 / 36,0 |
| 128K | 418 / 351 | 15,2 | 39,0 / 30,3 |

Medias declaradas por el autor entre 8K y 128K: 485 tok/s de prefill, 17,3 tok/s de decode plano y 32,8 tok/s con Ergo-DSpark.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: tier Squeezed con 334,83 GiB de pesos residentes (8 GiB de embeddings de tokens en SSD) y 342,83 GiB en disco; tier Pure con 575,00 GiB residentes y 583,00 GiB en disco, mas aproximadamente 43 GiB libres adicionales durante la union de los 15 shards MXFP4.
- GPU recomendadas: el empaquetado esta orientado a Apple Silicon (Metal); no se documentan GPUs NVIDIA en la model card.
- Cabe en consumer GPU: no en GPUs de consumo convencionales; si en un unico Mac de 512 GB, en un par de Macs en TB5 TP (por ejemplo 256 GB + 128 GB para el tier Squeezed, o 384+ GB / 512+256 GB para el Pure) y en Macs de 64 GB o mas mediante streaming desde SSD.
- Opciones de despliegue: aplicacion Jucee para macOS (descarga, verificacion y lanzamiento automatico de los pesos); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: prefill medio de 485 tok/s, decode plano de 17,3 tok/s y decode con DSpark de 32,8 tok/s entre 8K y 128K de contexto, segun las mediciones del autor.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de calidad ni especificaciones de modelos alternativos de la misma categoria (MoE de orden billon de parametros) que permitan una comparacion rigurosa. Como referencia estructural, el propio ecosistema cita el quant alternativo de `antirez/ergo-gguf` para DwarfStar, que corresponde al mismo modelo base y no constituye una alternativa distinta.

## Limitaciones y advertencias

- La licencia Amazon Ergo Open-Weights License incluye una Acceptable Use Policy (Exhibit A); es imprescindible revisar `LICENSE.md` antes de cualquier uso comercial, ya que las condiciones no son las de una licencia permisiva estandar.
- El modelo base es de Amazon; este repositorio es una cuantizacion de terceros (jucee) y no esta respaldada por el autor original.
- La cuantizacion IQ2_XXS/Q2_K es extremadamente agresiva y puede degradar la calidad respecto a los pesos MXFP4 o BF16 originales; no se han publicado evaluaciones de calidad que cuantifiquen esa perdida.
- Los benchmarks de rendimiento proceden del autor del quant y estan medidos en hardware Apple especifico; no son extrapolables a otras plataformas.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto nativas mas alla de los 128K evaluados.
- El despliegue requiere hardware poco habitual (Macs de gran capacidad de memoria unificada) y, en el tier Pure, un procedimiento de union de shards que consume espacio en disco adicional.
- El soporte de tool calling, agentes y otras capacidades avanzadas no esta documentado; conviene validarlo empiricamente antes de usarlo en produccion.
- El repositorio registra 0 likes y fue creado y actualizado el mismo dia (2026-12-04), lo que sugiere una publicacion reciente y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jucee/Amazon-Ergo-GGUF
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Drafter especulativo (quant): https://huggingface.co/jucee/Amazon-Ergo-DSpark
- Drafter especulativo (original): https://huggingface.co/Amazon-FMR/Ergo-dspark
- Quant alternativo de antirez: https://huggingface.co/antirez/ergo-gguf
- Proyecto DwarfStar: https://github.com/antirez/ds4
- Aplicacion Jucee: https://jucee.ai
- Releases de Jucee (DMG): https://github.com/bitnautlabs/jucee/releases/latest
- Codigo fuente de Jucee: https://github.com/bitnautlabs/jucee
