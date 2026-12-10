# mrx-31415/stash-models

## Resumen

Stash-models es un repositorio de artefactos ONNX publicado por el usuario mrx-31415 para los plugins de la aplicacion de gestion de bibliotecas multimedia Stash, concretamente Stash Curator y Auto Seek. No se trata de un modelo de lenguaje ni de un modelo generativo: es un contenedor de ficheros de modelo preentrenados, empaquetados y versionados, que los plugins descargan bajo demanda en el primer uso y verifican mediante SHA-256.

El unico artefacto documentado en la model card es `curator-visual-pecore-t-224-v1.onnx`, un export del torre de vision (image tower) del Perception Encoder PE-Core-T16-384 de Meta, con pesos sin modificar y obtenido a traves de la version de timm. El modelo produce un unico vector float32 de 512 dimensiones que representa un fotograma o un conjunto de fotogramas, lo que permite calcular similitud visual entre escenas mediante producto escalar.

Su relevancia es acotada pero clara: demuestra un patron de distribucion de modelos para plugins (pineado por commit, verificado por checksum, cache compartida por hash) y reduce el coste de inferencia de un encoder de 384 px a 224 px sin perdida apreciable de calidad en el caso de uso concreto de miniaturas de scrubber. El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y su tamano declarado es de 0.0 GB, aunque el fichero ONNX documentado ocupa 27.065.251 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (image tower de PE-Core-T16-384), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible; el artefacto documentado es float32 (sin cuantizar) |
| Idiomas soportados | no disponible (modelo de extraccion de caracteristicas visuales, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, opset 17, float32; ejecutable en ONNX Runtime 1.17 o superior |

## Arquitectura y entrenamiento

El modelo subyacente es Perception Encoder PE-Core-T16-384 de Meta, un encoder de imagenes con parcheado de 16 px y resolucion nativa de 384 px, del que este repositorio solo incluye la torre de vision con pesos sin modificar. La exportacion se realizo con open_clip 4.2.1 y PyTorch, fijando la entrada a 224 x 224 mediante `set_input_size` y envolviendo el encoder en un modulo `Scene` que realiza el preprocesado completo dentro del grafo: conversion de uint8 a float, interpolacion bilineal a 224 x 224, normalizacion a [-1, 1], embedding, normalizacion L2, media sobre el eje de fotogramas y segunda normalizacion L2. El grafo exportado con `torch.onnx.export` (opset 17, `dynamo=False`) declara ejes dinamicos para el numero de fotogramas y para altura y anchura.

No se aportan datos sobre el entrenamiento original de PE-Core (numero de tokens, composicion del dataset, si hubo RLHF o DPO); esa informacion corresponderia a la model card de facebook/PE-Core-T16-384 y no esta incluida en la informacion disponible. La innovacion tecnica destacable es de ingenieria de despliegue, no de entrenamiento: la reduccion de 384 a 224 px, justificada porque en fotogramas de scrubber de 160 px de ancho ambos tamanos coincidian igual de bien con juicios humanos de similitud y 224 px tarda aproximadamente una cuarta parte del tiempo. El autor declara que el grafo exportado coincide con el modelo PyTorch con un coseno de 1.0000 sobre fotogramas reales.

## Capacidades

- Extraccion de caracteristicas visuales: genera un vector float32 de 512 dimensiones a partir de un lote de N imagenes uint8 RGB de cualquier altura y anchura.
- Agregacion multi-fotograma: la salida es la media de los embeddings de los N fotogramas, normalizada L2, lo que permite representar una escena completa con un solo vector.
- Similitud visual: dos escenas se comparan con un producto escalar entre sus vectores, util para agrupar o buscar contenido visualmente parecido.
- Preprocesado integrado: redimensionado, escalado y normalizacion forman parte del grafo ONNX, de modo que el consumidor solo debe entregar tensores uint8.
- Ejecucion en CPU o GPU mediante ONNX Runtime 1.17 o superior, sin dependencia de PyTorch en tiempo de inferencia.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, modo thinking, vision generativa ni audio.
- No tiene capacidades multilingues: no procesa ni produce lenguaje natural.

## Casos de uso

- Busqueda de escenas visualmente similares en una biblioteca Stash: el plugin Stash Curator genera un vector por escena a partir de 12 fotogramas de su sprite de scrubber y compara vectores con producto escalar para sugerir escenas parecidas.
- Deduplicacion y agrupacion de contenido: al disponer de un vector L2-normalizado por escena, se pueden construir indices aproximados (por ejemplo, busqueda por producto interno) y agrupar escenas casi identicas sin intervencion manual.
- Etiquetado y organizacion automatica de bibliotecas grandes: los vectores sirven como entrada a un clasificador ligero o a un clustering no supervisado para proponer colecciones.
- Distribucion de modelos para plugins: el repositorio ejemplifica un patron reutilizable de artefactos pineados por commit, verificados por SHA-256 y cacheados por checksum, adecuado para cualquier plugin que necesite modelos pesados sin incluirlos en el paquete.
- Preprocesado de bajo coste en entornos sin GPU: al ejecutarse en ONNX Runtime y a 224 px, el modelo es viable en CPU para lotes pequenos, lo que encaja en instalaciones domésticas de Stash.
- Prototipado de recuperacion visual: investigadores pueden usar el ONNX como extractor de caracteristicas listo para usar en pipelines de recuperacion de imagenes o video sin montar el stack de open_clip.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica aportada por el autor es cualitativa y de validacion de exportacion: el grafo ONNX coincide con el modelo PyTorch original con un coseno de 1.0000 sobre fotogramas reales, y la resolucion de 224 px tarda aproximadamente una cuarta parte del tiempo que 384 px en el caso de uso de sprites de scrubber.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El fichero ONNX ocupa 27.065.251 bytes en float32, por lo que el modelo cabe holgadamente en cualquier GPU consumer; el consumo real dependera del lote de fotogramas.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (CUDA o DirectML); el modelo es lo bastante pequeno para no requerir A100 ni H100.
- GPU consumer: si, cabe en cualquier RTX o equivalente, e incluso en iGPU con soporte de ONNX Runtime.
- Opciones de despliegue: ONNX Runtime 1.17 o superior (CPU o GPU). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput: no disponibles. El autor solo indica que 224 px es aproximadamente cuatro veces mas rapido que 384 px en su caso de uso.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mrx-31415/stash-models (PE-Core-T16-384, tower de vision, ONNX) | Extractor de caracteristicas visuales | no disponible | no aplica | Apache-2.0 | Hugging Face |
| facebook/PE-Core-T16-384 | Extractor de caracteristicas visuales (imagen y texto) | no disponible | no aplica | Apache-2.0 (segun el repositorio derivado) | Hugging Face |
| timm/PE-Core-T-16-384 | Extractor de caracteristicas visuales (formato timm) | no disponible | no aplica | Apache-2.0 (segun el repositorio derivado) | Hugging Face |
| CLIP ViT-B/32 (alternativa de la misma categoria) | Extractor de caracteristicas visuales y texto-imagen | no disponible en la informacion proporcionada | no aplica | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no responde preguntas y no admite instrucciones. Cualquier expectativa en ese sentido es un error de categoria.
- La model card no documenta sesgos del encoder subyacente; al tratarse de un modelo de vision preentrenado, es razonable esperar sesgos heredados del dataset original de PE-Core, pero no se cuantifican en la informacion disponible.
- Riesgo de alucinacion no aplica en el sentido habitual; el riesgo real es de falsos positivos en similitud visual cuando las escenas comparten paleta o composicion sin ser equivalentes.
- El modelo esta optimizado para fotogramas de scrubber de 160 px de ancho; su comportamiento en imagenes de alta resolucion o dominios muy distintos no esta validado en la informacion disponible.
- La licencia Apache-2.0 se aplica al artefacto y al modelo base segun el autor; conviene verificar el fichero LICENSE-PE-Core incluido en el repositorio antes de un uso comercial.
- El repositorio declara 0 descargas y 0 likes y un tamano de 0.0 GB, lo que sugiere que la plataforma no esta contabilizando el contenido o que el repositorio es de creacion muy reciente; no hay garantia de mantenimiento a largo plazo.
- Los plugins dependen de ficheros pineados por commit y verificados por SHA-256; cualquier cambio en el repositorio puede romper la descarga si no se actualiza el pin.
- No se documentan requisitos de version de ONNX Runtime mas alla de 1.17, ni comportamiento en opsets distintos de 17.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mrx-31415/stash-models
- Modelo base: https://huggingface.co/facebook/PE-Core-T16-384
- Version timm del modelo base: https://huggingface.co/timm/PE-Core-T-16-384
- Plugin Stash Curator: https://github.com/mrx-31415/stash-curator
- Plugin Auto Seek: https://github.com/mrx-31415/stash-auto-seek
- Proyecto Stash: https://github.com/stashapp/stash
- Fichero de licencia del modelo base en el repositorio: curator/LICENSE-PE-Core (ruta relativa dentro del repositorio de Hugging Face)
