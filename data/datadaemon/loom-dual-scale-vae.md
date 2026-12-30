# dataDaemon/loom-dual-scale-vae

## Resumen

`dataDaemon/loom-dual-scale-vae` es un repositorio publicado en Hugging Face por el usuario dataDaemon cuyo contenido, segun la model card, consiste en un artefacto congelado denominado `DualScaleVaeAbi`, con una configuracion descrita como `16`-ch `f8` `L0` mas un modulo temporal `L1/L2` con comportamiento `POST_DECODE_ONLY`. Se trata, por tanto, de una pieza de tipo VAE (autoencoder variacional) de doble escala, orientada a representaciones latentes con una rama espacial y una rama temporal separada, y no de un modelo de lenguaje generativo.

La relevancia tecnica del artefacto se limita a su descripcion interna: la model card documenta un hash de ABI (`aa6813e0988b42865d6c1a619fa13f240abc227544809189702673430875435d`) y un tamano de slab de 4.785 MiB. El repositorio figura con 0.0 GB de tamano, 0 descargas y 0 likes en el momento de la consulta, y no incluye pipeline, licencia ni idiomas declarados.

No se dispone de informacion publica sobre arquitectura completa, datos de entrenamiento, parametros, contexto ni evaluaciones. La ficha siguiente documenta todo lo verificable y marca explicitamente como no disponible el resto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE de doble escala (`DualScaleVaeAbi`): rama espacial `L0` de 16 canales en `f8` y rama temporal `L1/L2` en modo `POST_DECODE_ONLY`; arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo autoregresivo; la card menciona un modulo temporal `L1/L2`) |
| Tipos de cuantizacion | no disponible (la card menciona `f8`, presumiblemente precision de 8 bits, sin mas detalle) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (identificador de ABI SHA-256: `aa6813e0988b42865d6c1a619fa13f240abc227544809189702673430875435d`) |

## Arquitectura y entrenamiento

La unica descripcion disponible procede de la propia model card: `Frozen S2 DualScaleVaeAbi` con `16` canales en `f8`, un nivel `L0` y un modulo temporal `L1/L2` marcado como `POST_DECODE_ONLY`. Esto sugiere un autoencoder variacional de dos escalas en el que la informacion temporal se procesa despues de la decodificacion, es decir, que el grueso del modelado espacio-latente ocurre en `L0` y la agregacion temporal se aplica en una etapa posterior. El termino `Frozen` indica que los pesos se distribuyen congelados, sin intencion de reentrenamiento por parte del usuario final.

No hay informacion sobre el numero de tokens o muestras de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, la funcion de perdida, ni innovaciones tecnicas adicionales. El tamano declarado del artefacto es de 4.785 MiB por slab, lo que es coherente con un componente de un pipeline mayor y no con un modelo completo autonomo.

## Capacidades

- Codificacion y decodificacion latente de tipo VAE con una rama espacial (`L0`, 16 canales) y una rama temporal (`L1/L2`).
- Modulo temporal restringido a la etapa posterior a la decodificacion (`POST_DECODE_ONLY`), pensado para agregacion o suavizado temporal.
- Identificacion estricta de compatibilidad mediante hash de ABI (`vae_abi_sha256`). sin ese hash no se garantiza la carga correcta de los pesos.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, uso de agentes ni multilingues.
- No se documenta ningun modo especial (thinking mode, audio, vision) ni interfaz de chat.

## Casos de uso

- Compresion de latentes en un pipeline de generacion visual o de video interno: el tag `vae_abi_sha256` permite verificar que el checkpoint coincide con la version esperada antes de decodificar, evitando mezclar pesos de distintas revisiones.
- Descarga y carga de un VAE estandar dentro de un servidor de inferencia: el paquete de 4.785 MiB por slab cabe en memoria sin GPU dedicada en la mayoria de despliegues, aunque no se especifica el pipeline asociado.
- Integracion en un pipeline ya existente de otra herramienta o libreria que consuma el ABI `DualScaleVaeAbi`: el hash proporcionado sirve como control de integridad en un registro de artefactos o en un repositorio de modelos interno.
- Versionado de checkpoints congelados en un gestor de modelos: al ser un artefacto `Frozen`, es adecuado como referencia estable para reproducibilidad de experimentos, siempre que la aplicacion conozca el ABI esperado.
- Conjunto con otros modelos no generativos en una arquitectura de doble etapa: la separacion en `L0` (espacial) y `L1/L2` (temporal, solo despues de decodificar) encaja con pipelines que generan por cuadros y luego aplican agregacion temporal posterior.
- Estudio experimental de la contribucion de la rama temporal en `POST_DECODE_ONLY`: al estar congelado con un ABI fijo, sirve como punto de partida para comparaciones con variantes que muevan esa rama a otra fase del pipeline, aunque la evaluacion no se publica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas (tasa de bits, PSNR, SSIM, FID ni equivalencias en tareas de texto) ni comparativas con otros VAEs.

## Requisitos de hardware

- Tamano del artefacto: 4.785 MiB por slab segun la model card; el repositorio publica 0.0 GB de tamano, lo que sugiere que los pesos no estan materializados en el propio repo o se almacenan por referencia.
- VRAM estimada para inferencia: no disponible. Como referencia orientativa, un checkpoint de ~4.8 GiB por slab cabe en GPUs de 8 GB o superiores, pero no se especifica cuantos slabs son necesarios.
- GPU recomendadas: no disponibles.
- Capacidad en GPU de consumo: no determinada, aunque por el tamano declarado cabe previsiblemente en una GPU de 8-16 GB (RTX 3060, RTX 4060 Ti, RTX 4080) si solo se carga un slab; no confirmado.
- Opciones de despliegue: no se documentan (no hay indicios de soporte para vLLM, llama.cpp, Ollama o TGI; al ser un VAE, la carga seria mediante PyTorch o el framework del autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado referencias publicas del ABI `DualScaleVaeAbi` ni de variantes comparables de VAE de doble escala con modulo temporal `POST_DECODE_ONLY`. A nivel generico, los VAE de mayor difusion para imagenes y video (Stable Diffusion VAE, Wan VAE, CogVideoX VAE) tienen ordenes de magnitud y funciones distintas, pero la informacion de esta ficha no permite una comparacion de parametros, contexto ni licencia.

## Limitaciones y advertencias

- Sin licencia declarada: no se conoce si el uso comercial, la redistribucion o la modificacion estan permitidos.
- Sin datos de entrenamiento, evaluaciones ni autores mas alla del nombre de usuario: no es posible verificar calidad, sesgos ni adecuacion para produccion.
- Compatibilidad fragile: la carga requiere que el hash de ABI coincida exactamente; un cambio de version silencioso puede producir fallos de decodificacion no evidentes.
- No hay pipeline declarado en Hugging Face ni ejemplos de uso, por lo que la integracion debe inferirse del ABI.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta; no existe verificacion comunitaria ni garantia de mantenimiento.
- El tamano declarado por la model card (4.785 MiB por slab) no coincide con el tamano del repositorio (0.0 GB), lo que puede indicar que los pesos no estan disponibles publicamente.
- Al ser un artefacto `Frozen` no esta pensado para fine-tuning directo, y no se documenta el procedimiento para adaptarlo.
- No se puede confirmar ni descartar la existencia de sesgos, alucinacion o limitaciones de idioma, porque el modelo no tiene capacidades de texto declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dataDaemon/loom-dual-scale-vae
- Paper: no disponible
- Blog o anuncio: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
