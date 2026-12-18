# Feyd89/NemoChonk-Nano-95B-A7B-Preview-capy-flash

## Resumen

NemoChonk-Nano-95B-A7B-Preview-capy-flash es un artefacto listo para servir del modelo Mistral 5 Nano - NemoChonk 95B (Preview) de Mistral, convertido por el usuario Feyd89 al formato propietario `ninfer` del motor de inferencia capy-flash (v0.18.0 o superior). Se trata de un modelo de arquitectura MoE con 95.000 millones de parametros totales y 7.000 millones activos por token, disenado para generacion de texto con capacidad de razonamiento configurable y decodificacion especulativa mediante una capa MTP (Multi-Token Prediction).

La relevancia de esta ficha radica en que el artefacto permite ejecutar un modelo de 95B en dos GPUs consumer de 16 GB (probado en dos RTX 5070 Ti, arquitectura `sm_120`) en paralelo de tensores, manteniendo los expertos enrutados en RAM del sistema (unos 60 GiB) con una cache en VRAM de los expertos mas calientes. Ademas, soporta hasta 1.048.576 tokens de contexto con la cache KV en RAM.

Los pesos son los de la release original, sin cuantizacion adicional: los expertos enrutados conservan su formato MXFP4 (codigos E2M1 con una escala UE8M0 por cada 32 elementos) y las proyecciones densas se almacenan en MXFP8, con activaciones en 16 bits (BF16) y acumulacion en FP32. El artefacto no incluye la torre de vision: capy-flash sirve unicamente el modelo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas Gated DeltaProduct, capa MTP y router; 28 capas MoE |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | 7.000 millones (7B) |
| Longitud de contexto | Hasta 1.048.576 tokens (con cache KV en RAM); 131.072 tokens por defecto en el lanzador |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (proyecciones densas, atencion, shared expert), BF16/FP32 (resto); activaciones BF16 con acumulacion FP32 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | `ninfer` (artefacto propietario de capy-flash, dos ficheros `.ninfer` y `.ninfer.part-0001`, 58.648.719.104 bytes en total); tokenizer `tekken.json` y `params.json` embebidos |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano - NemoChonk 95B (Preview), un transformer de mezcla de expertos (MoE) con 28 capas MoE, 512 expertos enrutados por capa y una capa adicional de prediccion multi-token (MTP) que tambien contiene 512 expertos. Incorpora capas Gated DeltaProduct, un router, proyecciones latentes, claves de indexador y cabezas de atencion. La arquitectura incluye un indexador de atencion que permite manejar contextos de hasta 1.048.576 tokens manteniendo las claves del indexador en las GPUs y la cache KV de las capas de atencion en RAM.

El artefacto de Feyd89 no reentrena ni cuantiza de nuevo el modelo: es una conversion de empaquetado de los pesos originales de Mistral. Los expertos enrutados se copian tal cual en MXFP4 (codigos E2M1, una escala UE8M0 por cada 32 elementos); las proyecciones almacenadas originalmente en BF16 con `qscale_weight` se convierten a MXFP8 reproduciendo bit a bit los valores que la implementacion de Mistral en vLLM calcula en tiempo de carga; el resto de parametros (capas Gated DeltaProduct, router, proyecciones latentes, embeddings, cabezas de salida y normas) permanecen en BF16 o FP32. La verificacion de conversion comparo los 30.713 parametros del artefacto con el checkpoint original y reporto 0 diferencias. La capa MTP se usa para decodificacion especulativa con un token de borrador sobre una lista corta de 81.920 tokens (construida a partir de The Pile, issues y parches de software, Wikipedia en italiano, instrucciones Alpaca en italiano y chats WildGuard).

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento activado por defecto y esfuerzo configurable (`low`, `high`, `max`; el servidor mapea `none`, `minimal` y `off` a `low`, `medium` a `high` y `xhigh` a `max`).
- Razonamiento multi-paso y cadenas de pensamiento mediante el modo de razonamiento con etiquetas think.
- Decodificacion especulativa con capa MTP y lista corta de borradores para acelerar la generacion.
- Contexto largo de hasta 1.048.576 tokens con cache KV en RAM, adecuado para documentos extensos y conversaciones prolongadas.
- Servido mediante API compatible con OpenAI y Anthropic en el puerto 8080 del lanzador de capy-flash.
- Concurrencia de hasta 8 peticiones simultaneas (configurable con `NINFER_MAX_CONCURRENCY`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision: no incluidas en el artefacto (la torre de vision no se sirve).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.048.576 tokens, manteniendo el historial completo en la cache KV en RAM y sirviendo peticiones concurrentes (hasta 8) mediante la API compatible con OpenAI.
- Analisis de documentos extensos: con la configuracion `NINFER_MAX_CONTEXT=1048576 --kv-capacity 1048576 --kv-ram-active`, el modelo procesa documentos de cientos de miles de tokens sin truncar, util para revision de contratos, informes tecnicos o codigo fuente completo.
- Generacion de codigo asistida: el modelo de 95B con 7B activos ofrece calidad de un modelo grande a coste de inferencia de uno pequeno, adecuado para autocompletado y generacion de codigo en entornos con dos GPUs de 16 GB.
- Razonamiento matematico y logico: el modo de razonamiento con esfuerzo `high` o `max` permite resolver problemas de varios pasos, con la opcion de reducir el esfuerzo a `low` para tareas simples y ahorrar latencia.
- Despliegue en infraestructura consumer: al requerir solo dos GPUs de 16 GB (probado en RTX 5070 Ti) y 60 GiB de RAM, es viable en estaciones de trabajo con hardware de gama alta para consumidor, sin necesidad de GPUs de datacenter.
- Servicio de inferencia local con API estandar: el lanzador expone endpoints compatibles con OpenAI y Anthropic, lo que permite integrar el modelo en pipelines existentes sin adaptar el cliente.
- Decodificacion especulativa para reducir latencia: la capa MTP con lista corta de 81.920 tokens acelera la generacion en tareas de texto general, con tasas de fallo de la lista corta del 1,5 % (The Pile), 2,6 % (software), 0,7 % (Wikipedia en italiano), 0,2 % (Alpaca en italiano) y 0,4 % (chats).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: dos GPUs `sm_120` con 16 GB de VRAM cada una (probado en dos RTX 5070 Ti); no se requiere peer-to-peer entre ellas.
- RAM del sistema: aproximadamente 60 GiB libres (los expertos enrutados ocupan una asignacion page-locked de 46 GiB); 4 GiB adicionales y 8 estados de RAM para conversaciones inactivas.
- Disco: 62 GB para el artefacto.
- CPU: AVX-512 (F/BW/VL, BF16) o AVX2 + FMA; un hilo por nucleo fisico por defecto (configurable con `--expert-cpu-threads N`).
- Sistema operativo y drivers: Linux x86_64, driver NVIDIA con soporte CUDA 13.1 (R580 o superior).
- Opciones de despliegue: capy-flash v0.18.0 o superior (motor propietario `ninfer`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada; el lanzador sirve una peticion a la vez por defecto, con MTP de un token de borrador, y permite hasta 8 peticiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-capy-flash (este) | 95B / 7B | Hasta 1.048.576 tokens (KV en RAM) | mistral-5-ecosystem-open-weight-license | `ninfer` (capy-flash) | Hugging Face, 0 descargas |
| Mistral 5 Nano - NemoChonk 95B (Preview) (base) | 95B / 7B | No disponible | mistral-5-ecosystem-open-weight-license | Safetensors (consolidated.safetensors.index.json) | Hugging Face (mistralai) |
| Otros modelos MoE de ~95B | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico comparable directo identificado en la informacion es el modelo base de Mistral, del que este artefacto es una conversion de empaquetado sin cambios en los valores de los pesos. No se dispone de datos de otros modelos de la misma categoria para comparar rendimiento.

## Limitaciones y advertencias

- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" y no se detallan en la informacion las restricciones de uso comercial; es necesario revisar el fichero LICENSE.md antes de usarlo en produccion.
- El artefacto no incluye la torre de vision: no puede procesar imagenes.
- El despliegue esta ligado a capy-flash v0.18.0 o superior y al formato `ninfer`, lo que limita la portabilidad frente a formatos estandar como GGUF o safetensors.
- Requiere hardware especifico: dos GPUs `sm_120` de 16 GB, CUDA 13.1 (driver R580+) y 60 GiB de RAM, lo que excluye GPUs de generaciones anteriores.
- La lista corta de borradores del MTP tiene tasas de fallo de hasta el 2,6 % en el dominio de software; los borradores fallidos solo afectan a la decodificacion especulativa, nunca al texto generado.
- El modelo es una version "Preview" del base, por lo que puede haber cambios en versiones posteriores.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados; debe evaluarse antes de un uso en produccion.
- El artefacto tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del mismo.
- La conversion se realizo con Python 3.11, PyTorch y NumPy en un Ryzen 9 9900X (164 s) y se verifico con 0 diferencias en 30.713 parametros; aun asi, conviene comprobar la integridad con `sha256sum -c SHA256SUMS`.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/Feyd89/NemoChonk-Nano-95B-A7B-Preview-capy-flash
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio capy-flash: https://github.com/ValerioDolci/capy-flash
- Script de instalacion de capy-flash: https://raw.githubusercontent.com/ValerioDolci/capy-flash/main/install.sh
