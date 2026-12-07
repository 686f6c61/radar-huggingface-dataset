# jancirnodziewiaty/Artemis-31B-v1.2-exl3-mtp

## Resumen

Artemis-31B-v1.2-exl3-mtp es una distribucion cuantizada del modelo TheDrummer/Artemis-31B-v1.2, publicada por el usuario jancirnodziewiaty. No se trata de un modelo entrenado desde cero, sino de un "shelf" de pesos cuantizados en formato exl3 (exllamav3) a 2,5 bits por peso, acompanado de un drafter MTP (multi-token prediction) de 4 capas que permite decodificacion especulativa. El paquete resuelve el problema de desplegar un modelo de 31B de parametros en GPUs de consumo: los pesos cuantizados ocupan 12,6 GiB (13,5 GB decimales) y, junto con el drafter de 0,31 GiB, caben en una tarjeta de 16 GB manteniendo un contexto de aproximadamente 131k tokens.

La relevancia de esta publicacion es practica: empaqueta en un unico repositorio los pesos cuantizados y el cabezal MTP especificamente convertido para Artemis, evitando el emparejamiento incorrecto del drafter con otro modelo. El modelo base es un finetune de 31B sin detalles publicados en la informacion disponible, por lo que las capacidades y el rendimiento heredan las del modelo original de TheDrummer.

Al no disponer de model card detallada del modelo base ni de datos de benchmarks, esta ficha se limita a los datos verificables del repositorio de cuantizacion: formato, tamanos, requisitos de carga y contexto maximo soportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle no disponible); incluye cabezal MTP de 4 capas para decodificacion especulativa |
| Parametros totales | 31B (segun nombre del modelo base); parametros exactos no disponibles |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | ~131k tokens con MTP drafting en GPU de 16 GB (segun model card) |
| Tipos de cuantizacion | exl3 a 2,5 bits por peso (scale mul 1.25); drafter MTP en exl3 |
| Idiomas soportados | no disponible |
| Licencia | hereda la licencia upstream del modelo base; no especificada en el repo |
| Formato de pesos | exl3 (exllamav3), dos shards mas indice; drafter en carpeta `mtp-b4/` |

## Arquitectura y entrenamiento

El repositorio no contiene entrenamiento propio: los pesos derivan del finetune TheDrummer/Artemis-31B-v1.2 y han sido cuantizados con exllamav3 a 2,5 bits por peso. La innovacion tecnica del paquete es la integracion del drafter MTP, un cabezal de 4 capas convertido desde TheDrummer/Artemis-31B-v1.2-MTP, que habilita decodificacion especulativa multi-token. Este drafter esta dedicado especificamente a Artemis y, segun la model card, no debe emparejarse con otro modelo.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, la composicion de datos ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla la arquitectura interna del transformer original (numero de capas, dimensiones, atencion) mas alla del tamano nominal de 31B.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del finetune Artemis-31B-v1.2 (capacidades especificas no documentadas en la informacion disponible).
- Decodificacion especulativa mediante drafter MTP de 4 capas, que acelera la generacion al proponer varios tokens por paso.
- Contexto largo de aproximadamente 131k tokens en configuracion de 16 GB con MTP activo.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue local en GPU de consumo: cargar la variante `exl3-2.5bpw/` junto con `mtp-b4/` en una tarjeta de 16 GB permite ejecutar un modelo de 31B con contexto de ~131k tokens, adecuado para prototipado e investigacion en estaciones de trabajo sin GPUs de datacenter.
- Procesamiento de documentos largos: el contexto de ~131k tokens permite analizar contratos, informes o bases de codigo extensas en una sola pasada, manteniendo todo el material en memoria de una GPU de 16 GB.
- Generacion asistida con baja latencia: el drafter MTP acelera la decodificacion, lo que resulta util en aplicaciones interactivas de chat o autocompletado donde el tiempo por token es critico.
- Evaluacion comparativa de cuantizaciones: investigadores pueden usar este shelf para medir la degradacion de calidad de un modelo de 31B a 2,5 bpw frente a precisiones mayores, gracias al empaquetado reproducible de pesos y drafter.
- Fine-tuning y experimentacion downstream: al estar los pesos en formato exl3 cargable con exllamav3, sirve como base para pruebas de inferencia antes de invertir en versiones de mayor precision.
- Servicio de inferencia en entornos con VRAM limitada: integrable en pipelines que usan exllamav3 como backend cuando no es viable desplegar el modelo en bf16 (que requeriria del orden de 62 GB solo para pesos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,6 GiB para los pesos cuantizados a 2,5 bpw, mas 0,31 GiB del drafter MTP; con cache KV para contexto largo, la model card indica que cabe en una GPU de 16 GB a ~131k tokens con MTP drafting.
- GPU recomendadas: tarjetas de 16 GB o mas (por ejemplo, RTX 4080, RTX 4090, RTX 5070 Ti, A4000); GPUs de datacenter (A100, H100) sobran para esta cuantizacion pero permitirian contextos mayores o mayor throughput.
- Cabe en GPU de consumo: si, en modelos de 16 GB o superiores.
- Opciones de despliegue: exclusivamente exllamav3 (https://github.com/turboderp-org/exllamav3); no es compatible con llama.cpp, Ollama, vLLM ni TGI al usar formato exl3.
- Latencia y throughput: no disponibles; el drafter MTP esta disenado para reducir la latencia de decodificacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Artemis-31B-v1.2-exl3-mtp (este) | 31B | ~131k (16 GB, con MTP) | exl3 2,5 bpw | hereda upstream (no especificada) | Hugging Face, requiere exllamav3 |
| TheDrummer/Artemis-31B-v1.2 (base) | 31B | no disponible | bf16/fp16 (pesos originales) | no disponible | Hugging Face |
| TheDrummer/Artemis-31B-v1.2-MTP (drafter) | cabezal de 4 capas | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bits por peso puede introducir degradacion de calidad frente al modelo base en bf16; no se publican evaluaciones que cuantifiquen esa perdida.
- El drafter MTP esta dedicado a Artemis-31B-v1.2 y no debe emparejarse con otro modelo; hacerlo producira resultados incorrectos.
- Solo es cargable con exllamav3, lo que limita la portabilidad frente a formatos GGUF o safetensors estandar.
- Licencia no especificada en el repositorio; hereda la del modelo base, por lo que es imprescindible verificar los terminos upstream antes de uso comercial.
- Sin informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.
- El contexto de ~131k tokens depende de la configuracion de cache KV y de la GPU; en tarjetas de menos de 16 GB habra que reducirlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jancirnodziewiaty/Artemis-31B-v1.2-exl3-mtp
- Modelo base: https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- Drafter MTP upstream: https://huggingface.co/TheDrummer/Artemis-31B-v1.2-MTP
- Loader exllamav3: https://github.com/turboderp-org/exllamav3
