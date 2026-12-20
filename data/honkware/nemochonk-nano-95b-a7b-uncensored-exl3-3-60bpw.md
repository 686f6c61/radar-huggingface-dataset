# Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-3.60bpw

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-exl3-3.60bpw es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, realizada por Honkware. Se trata de una variante MoE (Mixture of Experts) de 95.000 millones de parametros totales con aproximadamente 7.000 millones activos por token, segun la nomenclatura A7B del nombre, orientada a tareas de image-text-to-text y conversacion, con las capas de seguridad eliminadas mediante tecnicas de abliteration.

La relevancia de esta ficha radica en su formato de cuantizacion extremadamente agresivo: 3,6 bits por peso (bpw), lo que reduce el peso del modelo a 47,2 GB (42,4 GiB de VRAM), permitiendo ejecutar un modelo de 95B en GPU de consumo de gama alta o en configuraciones multi-GPU economicas. El repositorio incluye una coleccion de cuantizaciones hermanas desde 1,60 bpw hasta 4,12 bpw con metricas de divergencia KL, lo que permite ajustar el equilibrio entre calidad y requisitos de memoria.

El modelo soporta vision (image-text-to-text), decodificacion especulativa mediante un drafter MTP (Multi-Token Prediction) cuantizado a 3 bits, y se distribuye bajo la licencia mistral-5-ecosystem-open-weight-license. En el momento de redactar esta ficha, el repositorio registra 0 descargas y 0 likes, lo que indica que es un artefacto reciente y poco evaluado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), con torre de vision y drafter MTP |
| Parametros totales | 23.575.567.071 (metadatos del Hub; el nombre indica 95B, discrepancia no aclarada en la model card) |
| Parametros activos | ~7B (segun nomenclatura A7B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3,6 bpw; coleccion completa: 1,60 (SCT), 2,12, 2,60, 3,12, 3,60, 4,12 bpw |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (hereda la del modelo base) |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base ni los datos de entrenamiento. Por la nomenclatura (NemoChonk-Nano-95B-A7B) se infiere una arquitectura MoE con 95B de parametros totales y ~7B activos, pero los metadatos del Hub reportan 23.575.567.071 parametros de pesos completos, una discrepancia que la model card no explica. El modelo base es OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, una variante "uncensored" y "abliterated" (capas de rechazo eliminadas mediante abliteration) de un modelo no identificado en la informacion disponible.

La cuantizacion EXL3 se realizo con la herramienta BlockQuant de Honkware usando ExLlamaV3 1.7.4. La receta incluye codebook `mul1`, head bits a 5, torre de vision a 6 bits, drafter MTP a 3 bits, out-scales en modo `auto`, y calibracion con 250 filas y 2048 columnas. La model card reporta una divergencia KL mediana de 0,0080 para este quant de 3,60 bpw, una de las mas bajas de la coleccion (solo superada por el quant de 4,12 bpw con 0,0047). No se dispone de informacion sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el modelo acepta imagenes como entrada junto a texto.
- Razonamiento y generacion de codigo: capacidades inferidas del tipo de modelo, no verificadas en la model card.
- Decodificacion especulativa mediante drafter MTP (Multi-Token Prediction) cuantizado a 3 bits, incluido en el quant.
- Modo "uncensored" / "abliterated": el modelo base ha eliminado las capas de rechazo, por lo que no aplica filtros de seguridad en las respuestas.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local con vision: el modelo puede mantener conversaciones multi-turno con entrada de imagenes, adecuado para entornos donde la privacidad impide usar APIs en la nube y se dispone de 42,4 GiB de VRAM.
- Analisis de documentos e imagenes en produccion: al soportar image-text-to-text, puede integrarse en pipelines de extraccion de informacion de capturas, formularios o diagramas, siempre que el caso de uso no requiera filtros de contenido.
- Investigacion en seguridad y alineacion: al ser una variante abliterated, sirve como objeto de estudio para evaluar el impacto de la eliminacion de capas de rechazo en el comportamiento del modelo.
- Despliegue en servidor compatible con OpenAI: mediante TabbyAPI se expone una API HTTP compatible con clientes OpenAI, lo que permite sustituir endpoints comerciales sin cambiar el codigo cliente.
- Generacion de codigo en pipelines de CI/CD: si se confirma la capacidad de codigo del modelo base, el quant de 3,6 bpw permite ejecutarlo en GPUs de 48 GB para tareas de autocompletado y revision.
- Evaluacion comparativa de cuantizaciones: la coleccion de quants de 1,60 a 4,12 bpw con metricas KL permite estudiar el compromiso calidad/memoria en modelos MoE de gran tamano.
- Chat local con interfaz web: usando text-generation-webui con el loader ExLlamaV3 se obtiene una UI de chat local sin dependencias de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento reportada es la divergencia KL mediana frente al modelo base para cada cuantizacion:

| BPW | Tamano | VRAM | KL mediana |
|---|---:|---:|---:|
| 1,60 (SCT) | 23,2 GB | 20,1 GiB | 0,3011 |
| 2,12 | 29,7 GB | 26,1 GiB | 0,0585 |
| 2,60 | 35,4 GB | 31,4 GiB | 0,0253 |
| 3,12 | 41,5 GB | 37,1 GiB | 0,0134 |
| 3,60 | 47,2 GB | 42,4 GiB | 0,0080 |
| 4,12 | 53,3 GB | 48,1 GiB | 0,0047 |

## Requisitos de hardware

- VRAM estimada para inferencia: 42,4 GiB para el quant de 3,60 bpw (segun la model card); el resto de la coleccion requiere entre 20,1 GiB (1,60 bpw) y 48,1 GiB (4,12 bpw).
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX A6000 48 GB, o configuraciones multi-GPU que sumen al menos 48 GB de VRAM.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) en este quant; los quants de 1,60 bpw (20,1 GiB) y 2,12 bpw (26,1 GiB) son los unicos candidatos cercanos a GPUs de consumo de 24 GB, con el de 1,60 bpw siendo el unico que cabe estrictamente.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3), y la API Python directa de ExLlamaV3.
- Latencia y throughput: no disponible. La presencia de un drafter MTP a 3 bits sugiere soporte de decodificacion especulativa, pero no se reportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. La unica comparativa posible es interna, entre las cuantizaciones de la coleccion del mismo modelo:

| Variante | BPW | VRAM | KL mediana | Licencia |
|---|---:|---:|---:|---|
| 1,60 SCT | 1,60 | 20,1 GiB | 0,3011 | mistral-5-ecosystem-open-weight-license |
| 2,60 | 2,60 | 31,4 GiB | 0,0253 | mistral-5-ecosystem-open-weight-license |
| 3,60 (este) | 3,60 | 42,4 GiB | 0,0080 | mistral-5-ecosystem-open-weight-license |
| 4,12 | 4,12 | 48,1 GiB | 0,0047 | mistral-5-ecosystem-open-weight-license |

## Limitaciones y advertencias

- El modelo base es "uncensored" y "abliterated": no aplica filtros de seguridad, lo que lo hace inadecuado para aplicaciones orientadas al publico sin capas de moderacion externas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks que permitan cuantificarlo.
- Discrepancia de parametros: el nombre indica 95B totales pero los metadatos del Hub reportan 23.575.567.071 parametros de pesos completos; la model card no aclara la diferencia.
- La cuantizacion a 3,6 bpw introduce una divergencia KL mediana de 0,0080 frente al modelo base, aceptable pero no nula; para tareas sensibles a la precision conviene usar el quant de 4,12 bpw.
- La licencia mistral-5-ecosystem-open-weight-license impone terminos que deben revisarse antes de uso comercial; la model card remite al repositorio del modelo base para los terminos completos.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar el comportamiento en castellano o en contextos largos.
- El repositorio tiene 0 descargas y 0 likes, sin evaluaciones de la comunidad; se recomienda validar el modelo en el caso de uso concreto antes de llevarlo a produccion.
- Requiere ExLlamaV3 1.7.4 o superior y no es compatible con llama.cpp, Ollama ni vLLM en este formato.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-3.60bpw
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Coleccion de cuantizaciones: https://huggingface.co/collections/Honkware/nemochonk-nano-95b-a7b-uncensored-exl3-6b264c204f572e3dc363b3f2
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- BlockQuant: https://github.com/Honkware/blockquant
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
