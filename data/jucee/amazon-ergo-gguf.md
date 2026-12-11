# jucee/Amazon-Ergo-GGUF

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon FMR, con 1,105 billones de parametros totales y aproximadamente 55.000 millones de parametros activos por token. Esta ficha corresponde a la version cuantizada en GGUF publicada por el usuario jucee, orientada especificamente a su ejecucion en Apple Silicon mediante la aplicacion Jucee, que permite repartir el modelo entre varios Macs conectados por Thunderbolt 5 RDMA. El modelo es de tipo text-generation y no incluye codificador de vision.

La relevancia de esta publicacion radica en que hace accesible un modelo de escala de billon de parametros en hardware de consumo profesional (Mac Studio y MacBook Pro con chips M5), algo impensable con cuantizaciones convencionales en una sola maquina. El repositorio ocupa 994,1 GB e incluye dos niveles de cuantizacion: Pure (MXFP4, 583,02 GiB en 15 shards) y Squeezed (IQ2_XXS-Q2_K, 342,83 GiB), ademas de un drafter de decodificacion especulativa denominado Ergo-DSpark.

La licencia es la Amazon Ergo Open Weights License, una licencia "other" que conviene revisar antes de cualquier uso comercial. El modelo base es Amazon-FMR/Ergo y la cuantizacion ha sido realizada por jucee sin reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; sin vision encoder |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | ~55.000 millones por token |
| Longitud de contexto | Hasta 131.072 tokens (128K) medidos en el tier Squeezed sobre un par de Macs; recomendado 32K-64K para dejar margen al KV cache |
| Tipos de cuantizacion | MXFP4 (Pure, pesos de expertos en MXFP4 nativo, atencion y capas densas en BF16/F32) e IQ2_XXS-Q2_K (Squeezed); drafter DSpark en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weights-license |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Ergo es un transformer con arquitectura mixture-of-experts: de un total de 1,1 billones de parametros solo se activan aproximadamente 55.000 millones por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La model card de esta version cuantizada no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponderia al modelo base Amazon-FMR/Ergo y no se incluye en la informacion disponible.

La innovacion tecnica mas destacable de esta publicacion es el proceso de cuantizacion: los pesos de los expertos enrutados se reempaquetan sin perdida desde los safetensors MXFP4 nativos de Amazon, sin recuantizar, mientras que atencion, expertos compartidos, capas densas, normas y embeddings se conservan en BF16/F32. Ademas, el modelo se acompaña de un drafter de decodificacion especulativa sin perdida (Ergo-DSpark, Q8_0, 3,32 GiB) que acelera la generacion: el modelo objetivo verifica cada token propuesto, de modo que la salida es identica a la decodificacion sin drafter.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline text-generation).
- Razonamiento y generacion de codigo, segun los benchmarks de prefill y decode medidos por separado para prosa y codigo.
- Ejecucion distribuida entre varias maquinas Apple Silicon mediante Tensor Parallelism asimetrico sobre Thunderbolt 5 RDMA.
- Decodificacion especulativa con el drafter Ergo-DSpark, con ganancias de throughput de hasta aproximadamente el doble en algunos contextos.
- Soporte de contextos largos de hasta 128K tokens medidos.
- Modelo exclusivamente de texto: no dispone de codificador de vision ni capacidades de audio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de gran escala en estudio de desarrollo: un equipo con un Mac Studio de 256 GB y un MacBook Pro de 128 GB puede ejecutar el tier Squeezed (342,83 GiB) repartido entre ambas maquinas, lo que permite trabajar con un modelo de billon de parametros sin depender de la nube.
- Procesamiento de documentos largos: con hasta 128K tokens de contexto medidos, el modelo puede resumir o analizar contratos, informes o bases de codigo extensas en una sola pasada, aunque se recomienda operar en 32K-64K para no agotar la memoria del KV cache.
- Generacion de codigo en flujos de desarrollo: los benchmarks muestran velocidades de decode especificas para codigo (hasta 36 tok/s con DSpark a 64K), lo que lo hace util para autocompletado y generacion asistida en entornos locales.
- Prototipado de asistentes conversacionales: el modelo es de tipo conversacional y puede gestionar dialogos multi-turno con contexto largo; su ejecucion local evita enviar datos sensibles a terceros.
- Investigacion en decodificacion especulativa: el par Ergo + Ergo-DSpark sirve como banco de pruebas para estudiar tecnicas de drafting y verificacion sin perdida en modelos MoE de gran escala.
- Despliegue en clústeres de Macs: organizaciones con parque de equipos Apple Silicon pueden montar inferencia distribuida mediante la app Jucee o el codigo fuente, sin necesidad de GPUs dedicadas.
- Evaluacion comparativa de cuantizaciones: los tiers Pure (MXFP4) y Squeezed (IQ2_XXS-Q2_K) permiten medir el impacto de la cuantizacion en calidad y velocidad sobre el mismo modelo base.

## Benchmarks y rendimiento

Los datos publicados corresponden a mediciones de inferencia (no a benchmarks de calidad tipo MMLU o HumanEval), realizadas en un Mac Studio M5 Ultra de 256 GB y un MacBook Pro M5 Max de 128 GB con Tensor Parallelism asimetrico sobre Thunderbolt 5 RDMA, usando Ergo-IQ2_XXS-Q2_K + Ergo-DSpark-Q8, KV cache en frio y 128 tokens de salida:

| Contexto | Prefill prosa / codigo (tok/s) | Decode simple (tok/s) | Decode DSpark Q8 prosa / codigo (tok/s) |
|---|---|---|---|
| 8K | 612 / 592 | 18,6 | 24,3 / 32,7 |
| 32K | 464 / 548 | 18,3 | 45,8 / 35,4 |
| 64K | 465 / 428 | 17,0 | 18,8 / 36,0 |
| 128K | 418 / 351 | 15,2 | 39,0 / 30,3 |

Promedios entre 8K y 128K: 485 tok/s de prefill, 17,3 tok/s de decode simple y 32,8 tok/s con Ergo-DSpark. Una ejecucion posterior del 5 de diciembre de 2026 en el mismo par de Macs midio 743 tok/s de prefill en prosa y 657 tok/s en codigo sobre un prompt de 8K, y 34-36 tok/s en turnos de seguimiento de un prompt de 14K.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: tier Pure, 575,00 GiB en memoria (768 GB+ entre varios Macs, o 128 GB+ con streaming desde SSD); tier Squeezed, 334,83 GiB en memoria (512 GB en total; 384 GB+ repartidos, por ejemplo 256 GB + 128 GB; o 64 GB+ con streaming desde SSD).
- GPU recomendadas: Apple Silicon de gama alta (M5 Ultra, M5 Max); no se documenta soporte para A100, H100 ni RTX 4090 en esta publicacion, orientada a Metal y Apple Silicon.
- Cabe en GPU de consumo: no en el sentido habitual; requiere varios Macs de gama alta o streaming desde SSD. El tier Squeezed necesita al menos 64 GB de memoria unificada con streaming.
- Opciones de despliegue: aplicacion Jucee (macOS 15 o posterior, instalacion via script o DMG), o compilacion desde el codigo fuente (ds4) con los scripts download_model.sh y ds4-gguf-join; el formato es GGUF, pero no se menciona compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: 485 tok/s de prefill y 17,3 tok/s de decode simple en promedio; hasta 32,8 tok/s con DSpark y picos de 45,8 tok/s a 32K en prosa.
- Espacio en disco: 583,02 GiB (15 shards MXFP4, que se unen en un solo archivo y requieren otros 43 GiB libres durante la union) o 342,83 GiB (Squeezed), mas 3,32 GiB del drafter.
- En el par de 256 GB + 128 GB, el contexto maximo medido es de 131.072 tokens con sesiones batched a 1, dejando menos de 1 GiB libre en cada Mac.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos MoE de escala comparable ni benchmarks de calidad que permitan una comparacion rigurosa. Como referencia estructural, el propio modelo base Amazon-FMR/Ergo (safetensors, sin cuantizar) seria el punto de comparacion natural frente a esta version GGUF, pero no se dispone de sus especificaciones completas ni de resultados de calidad en la informacion disponible.

## Limitaciones y advertencias

- La licencia amazon-ergo-open-weights-license es de tipo "other"; es imprescindible revisar el archivo LICENSE.md antes de cualquier uso comercial o redistribucion.
- No se dispone de informacion sobre sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad del modelo.
- El modelo es exclusivamente de texto; no procesa imagenes ni audio.
- Los idiomas soportados no estan documentados en la informacion disponible.
- El contexto maximo medido (128K) deja menos de 1 GiB de memoria libre en el par de Macs de referencia; en produccion conviene limitarse a 32K-64K para acomodar el KV cache.
- El despliegue esta ligado al ecosistema Jucee y a Apple Silicon con Metal; no se documenta compatibilidad con otros runners GGUF, lo que limita la portabilidad.
- El tamano del repositorio (994,1 GB) y de los archivos individuales exige planificacion de almacenamiento y descargas reanudables; la union de los 15 shards MXFP4 requiere espacio temporal adicional.
- Los benchmarks publicados miden rendimiento de inferencia, no calidad del modelo; no hay evidencia en la informacion disponible sobre su precision en tareas de razonamiento o codigo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jucee/Amazon-Ergo-GGUF
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Drafter DSpark: https://huggingface.co/jucee/Amazon-Ergo-DSpark
- Drafter original: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Aplicacion Jucee: https://jucee.ai
- Codigo fuente de Jucee: https://github.com/bitnautlabs/jucee
- Releases de Jucee: https://github.com/bitnautlabs/jucee/releases/latest
- Benchmarks de Jucee: https://github.com/bitnautlabs/jucee#benchmarks
