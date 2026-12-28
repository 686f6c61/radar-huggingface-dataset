# Lithreal/DeepSeek-V4.1-Flash-1214-VTQ-T2.5

## Resumen

DeepSeek-V4.1-Flash-1214-VTQ-T2.5 es una conversion cuantizada en formato VTQ 1.0 del checkpoint original DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por el usuario Lithreal en Hugging Face. El modelo se distribuye como un paquete compuesto por el nucleo en 12 shards GGUF, un sidecar DSpark, un sidecar de vision y dos shards Safetensors del Engram original en FP8, con un total de 397,4 GB en el repositorio.

La relevancia de esta publicacion radica en que comprime los pesos enrutados del modelo a 2,625 bits almacenados por peso (42 bytes por cada 128 pesos enrutados en el perfil T2.5), manteniendo tensores criticos a mayor precision. La inferencia requiere CUDAXceed con el backend de DeepSeek V4.1 y soporte VTQ T2.5; el autor indica que el nucleo y el Engram FP8 se probaron juntos en ocho V100 PCIe con el commit `fddef87dca41`.

La ficha se limita a los datos publicados en el repositorio; no hay informacion sobre arquitectura interna, parametros, contexto nativo ni benchmarks en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint base DeepSeek-V4.1-Flash-1214; formato VTQ 1.0) |
| Parametros totales | no disponible (la model card no declara el recuento; no debe inferirse del tamano de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--ctx 8192` |
| Tipos de cuantizacion | VTQ T2.5 (2,625 bits almacenados por peso enrutado; 42 bytes por 128 pesos enrutados); tensores del nucleo a mayor precision; Engram en FP8 original |
| Idiomas soportados | no disponible |
| Licencia | MIT (modelo); el metadata de Engram tiene licencia separada (LICENSE-CUDAXceed) |
| Formato de pesos | GGUF (12 shards del nucleo), Safetensors (dos shards del Engram FP8) y sidecars GGUF (DSpark, vision) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni su proceso de entrenamiento. Lo que si documenta es la estructura del paquete de inferencia:

- Nucleo y tokenizador embebido: 12 shards GGUF repartidos, 188,21 GB.
- DSpark: `official-dspark.gguf`, 5,18 GB (sidecar para builds compatibles, orientado a decodificacion con drafter; desactivado en el ejemplo de arranque con `--no-drafter`).
- Vision: `official-vision.gguf`, 0,97 GB (sidecar para builds compatibles; desactivado en el ejemplo con `--no-vision`).
- Engram original en FP8: dos shards Safetensors con indice compacto y metadatos de lookup en `engram-source/`, 203,07 GB.

El rol del componente Engram dentro del modelo no se detalla en la informacion disponible. La cuantizacion VTQ 1.0 en perfil T2.5 reduce los pesos enrutados a 2,625 bits almacenados por peso, manteniendo tensores del nucleo a mayor precision; no se especifican detalles del esquema de cuantizacion ni de calibracion, ni si hubo RLHF, DPO u otras fases de ajuste en el checkpoint base citado (revision `8108c1f477ea07125394e8be834696f6f9b13cfe`).

## Capacidades

- Generacion de texto autoregresiva (`pipeline_tag: text-generation`).
- Soporte de drafting mediante el sidecar DSpark en builds compatibles (desactivado por defecto en el ejemplo de la model card con `--no-drafter`).
- Soporte de vision mediante el sidecar de vision en builds compatibles (desactivado por defecto con `--no-vision`).
- Ejecucion con masters `--stages 0,1,2,3,4,5,6,7` para repartir por etapas entre dispositivos.
- Uso de Engram en FP8 con carga desde SSD (`VX_DS41_ENGRAM_IO=ssd`) o desde memoria.
- Capacidades de tool calling, agentes, razonamiento multietapa, matematicas y codigo: no disponibles en la informacion publicada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Despliegue multi-GPU de un checkpoint de gran tamano sobre hardware V100: es el escenario validado por el autor (ocho V100 PCIe con el commit `fddef87dca41`), util cuando no se dispone de H100 o A100.
- Servidor de texto en intranet con API HTTP: el ejemplo arranca `vx serve` en `127.0.0.1:8080` con `--ctx 8192` y `--max-active 1`, adecuado para servicios internos con una peticion activa por instancia.
- Generacion de texto con contexto de 8192 tokens: el ejemplo de despliegue fija esa ventana, por lo que encaja en tareas de longitud moderada (resumenes, extraccion, clasificacion) sin reclamar capacidad de contexto largo.
- Evaluacion comparativa de cuantizacion VTQ: el paquete permite contrastar el nucleo a 2,625 bits mas el Engram FP8 frente al checkpoint original de DeepSeek en la misma revision, lo que resulta util para estudiar perdida de calidad por compresion.
- Validacion de integridad de artefactos en pipelines de despliegue: el repositorio incluye `SHA256SUMS` y `manifest.json` con tamanos, hashes, revision de origen y formato; el ejemplo ejecuta `sha256sum -c SHA256SUMS` antes de servir.
- Uso con capacitacion de vision en builds que la habiliten: el sidecar `official-vision.gguf` permite activar modalidad de imagen en backend CUDAXceed compatible, aunque no se detallan las tareas soportadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 397,4 GB (nucleo 188,21 GB + DSpark 5,18 GB + vision 0,97 GB + Engram FP8 203,07 GB).
- VRAM y memoria estimadas: no disponibles; no deben inferirse del recuento de parametros ni del tamano de los pesos.
- Hardware de referencia probado por el autor: ocho GPU V100 PCIe con el commit `fddef87dca41`, usando el nucleo y el Engram FP8 juntos.
- Compatibilidad con GPU de consumo: no disponible.
- Software de despliegue: CUDAXceed con backend DeepSeek V4.1 y soporte VTQ T2.5; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion publicada.
- Variables de entorno relevantes: `VXDS_ENGRAM_PATH`, `VXDS_ENGRAM_META`, `VX_DS41_ENGRAM_IO=ssd`.
- Estructura de directorios: debe conservarse la publicada para que el indice de Engram localice sus dos shards.
- Latencia y throughput: no disponibles.
- Nota: el ejemplo de despliegue usa `--max-active 1 --no-drafter --no-relax --no-vision --ctx 8192`.

## Comparativa con modelos similares

| Modelo | Formato | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-VTQ-T2.5 (este) | GGUF VTQ + Safetensors FP8 | no disponible | no disponible (ejemplo: 8192) | sin benchmarks publicados | MIT (modelo) y LICENSE-CUDAXceed (metadata Engram) | Hugging Face; requiere CUDAXceed |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (origen) | Safetensors originales | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Hugging Face, revision `8108c1f477ea07125394e8be834696f6f9b13cfe` |

Otras alternativas comparables: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no declara parametros totales, arquitectura, idiomas ni contexto nativo; cualquier cifra de despliegue debe obtenerse del repositorio del modelo base o de mediciones propias.
- La inferencia depende de un runtime concreto (CUDAXceed) en un commit especifico de prueba; no hay documentado soporte en vLLM, llama.cpp, Ollama o TGI.
- El ejemplo publicado desactiva drafting, relajacion y vision, y fija `--max-active 1`; el comportamiento con estas opciones activadas no esta validado en la documentacion.
- El Engram se almacena en FP8 original (203,07 GB) y, segun el ejemplo, se sirve desde SSD; esto afecta a los requisitos de almacenamiento y a la latencia de carga.
- Existe licencia MIT para el modelo y una licencia separada para el metadata de Engram; deben revisarse ambas antes de uso comercial.
- No hay resultados de benchmarks, por lo que no es posible valorar la perdida de calidad frente al checkpoint original.
- No se documentan sesgos conocidos, riesgo de alucinacion ni cobertura linguistica; como modelo de generacion de texto debe aplicarse validacion de salidas en produccion.
- El repositorio muestra 0 descargas y 0 likes, y la model card no indica validacion por parte de DeepSeek; se trata de una cuantizacion de terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lithreal/DeepSeek-V4.1-Flash-1214-VTQ-T2.5
- Checkpoint base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214 (revision `8108c1f477ea07125394e8be834696f6f9b13cfe`: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe)
- CUDAXceed (commit de referencia): https://github.com/whguswka/CUDAXceed/tree/fddef87dca41f36575e41e555a7a4ee8a71a97dd
- Manifest del paquete: https://huggingface.co/Lithreal/DeepSeek-V4.1-Flash-1214-VTQ-T2.5/blob/main/manifest.json
- Licencia del modelo: https://huggingface.co/Lithreal/DeepSeek-V4.1-Flash-1214-VTQ-T2.5/blob/main/LICENSE
- Licencia del metadata de Engram: https://huggingface.co/Lithreal/DeepSeek-V4.1-Flash-1214-VTQ-T2.5/blob/main/LICENSE-CUDAXceed
