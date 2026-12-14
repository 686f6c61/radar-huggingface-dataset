# alaintural/synctile-h3

## Resumen

SyncTile for MiniMax H3 es un nodo y conjunto de herramientas de codigo abierto (no un modelo con pesos) desarrollado por Alain Tural en Pixedi AI Lab, que permite reescalar y refinar video generado con MiniMax H3 hasta 1080p, 2K y 4K sin costuras visibles. El problema que resuelve es una limitacion practica de MiniMax H3: en una GPU de 24 GB el modelo base no pasa de aproximadamente 1344 x 768, mientras que SyncTile lleva el mismo clip a 3840 x 2160 en la misma tarjeta.

La tecnica se basa en MultiDiffusion (Bar-Tal et al., ICML 2023) aplicada al latente audio-video de MiniMax H3: un upscaler latente amplia la resolucion y, a continuacion, tiles solapados refinan el resultado fusionandose en espacio latente despues de cada paso de muestreo, de modo que los tiles convergen antes del siguiente paso y se evita la costura. Incluye dos piezas principales: el nodo `SyncTileRefine` para ComfyUI y SyncTile Studio, un pipeline que genera video completo a partir de un fichero JSON de escena con pases de ojos, cara y movimiento, mas un pase opcional de RTX Video Super Resolution.

Es relevante ahora porque demuestra que es posible producir video 4K local en hardware de consumo (una RTX 4090) sin depender de servicios en la nube, y porque la version 0.3.0 anade ventanas temporales para clips largos (30 segundos a 1080 en unos 10 minutos) y guardado en streaming durante la decodificacion, reduciendo el uso de RAM de ComfyUI de 93 GB a unos 62 GB en ese caso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal propio; es un pipeline de refinado por tiles (MultiDiffusion) sobre el latente audio-video de MiniMax H3 |
| Parametros totales | No disponible (el repositorio no contiene pesos; se usan los pesos de MiniMax H3 aportados por el usuario) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el pipeline; el paso de tiles usa una variante int8 de 20 GB del modelo MiniMax H3 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | MIT para el codigo; la licencia no cubre el modelo MiniMax H3 |
| Formato de pesos | No aplica: el repositorio de Hugging Face no contiene pesos, solo codigo y workflow |

## Arquitectura y entrenamiento

SyncTile no entrena ningun modelo. Es una capa de inferencia que envuelve a MiniMax H3 y aplica refinado por tiles solapados: primero el upscaler latente de MiniMax H3 amplia el latente del clip, despues varios tiles se muestrean de forma coordinada y se fusionan en espacio latente tras cada paso, y finalmente una unica decodificacion produce el video. El nodo `SyncTileStreamSave` escribe el mp4 mientras decodifica, de forma que el consumo de RAM no crece con la duracion del clip. Para clips largos, el pipeline divide el video en ventanas temporales.

La innovacion tecnica principal es trasladar la fusion por pasos de MultiDiffusion al latente audio-video de MiniMax H3, lo que elimina las costuras entre tiles que aparecen cuando se refinan por separado. SyncTile Studio anade pases especificos de ojos, cara y movimiento, y un pase final de RTX Video Super Resolution para 4K horizontal. No hay informacion sobre datos de entrenamiento, RLHF ni DPO porque no se entrena ningun modelo.

## Capacidades

- Reescalado de video generado con MiniMax H3 a 1080p (1920 x 1088), 2K (2560 x 1440) y 4K (3840 x 2160) sin costuras.
- Refinado por tiles solapados con fusion en espacio latente en cada paso de muestreo.
- Procesamiento de clips largos mediante ventanas temporales (probado con clips horizontales de 5, 15 y 30 segundos).
- Generacion de video completo desde un fichero JSON de escena con planos, personas e imagenes de referencia, de 720 a 4K (SyncTile Studio).
- Pases especializados de ojos, cara y movimiento dentro de Studio.
- Pase opcional de RTX Video Super Resolution para 4K horizontal.
- Guardado en streaming durante la decodificacion para limitar el uso de RAM.
- Integracion con ComfyUI mediante un nodo y un workflow listo para usar (`workflow_synctile_upscale.json`).
- No soporta tool calling, agentes ni razonamiento multi-paso: es una herramienta de video, no un modelo de lenguaje.

## Casos de uso

- Postproduccion de video generado localmente: un estudio con una RTX 4090 puede generar clips con MiniMax H3 a 1344 x 768 y subirlos a 1080p, 2K o 4K con SyncTile sin salir de ComfyUI, evitando servicios de upscaling en la nube.
- Creacion de contenido para redes y publicidad: clips de 5 segundos a 4K en unos 3,5 minutos permiten iterar rapido sobre planos de producto o escenas cortas con calidad de entrega final.
- Generacion de escenas completas desde guion JSON: SyncTile Studio produce un video entero (planos, personas, imagenes de referencia) a partir de un fichero de escena, util para prototipado de anuncios o storyboards animados.
- Clips largos de 30 segundos en 1080p: las ventanas temporales y el guardado en streaming permiten renderizar tomas continuas de 30 segundos en unos 10 minutos con un consumo de RAM controlado (unos 62 GB en ComfyUI).
- Flujos de trabajo en ComfyUI para equipos tecnicos: al ser un nodo con workflow JSON, se integra en pipelines existentes de generacion de video y se puede versionar y automatizar como cualquier otro grafo.
- Restauracion y mejora de video de baja resolucion con el pase de RTX Video Super Resolution: el pipeline combinado (SyncTile + pase de cara y movimiento + pase RTX) mejora detalle fino en rostros y texto en movimiento en 4K horizontal.
- Investigacion sobre refinado por tiles: el codigo y las mediciones de velocidad y calidad de `synctile_h3.py` sirven como referencia reproducible para experimentar con MultiDiffusion sobre latentes audio-video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye mediciones de tiempo de render en una RTX 4090 para un clip de 5 segundos:

| Tamano | Resolucion | Tiles | Tiempo |
|---|---|---|---|
| 1080 | 1920 x 1088 | 4 | unos 2 minutos |
| 2K | 2560 x 1440 | 4 | unos 2 minutos |
| 4K | 3840 x 2160 | 9 | unos 3,5 minutos |

Datos adicionales de la version 0.3.0: un clip de 30 segundos a 1080 tardo unos 10 minutos en una RTX 4090, y el uso de RAM de ComfyUI bajo de 93 GB a unos 62 GB con `SyncTileStreamSave`.

## Requisitos de hardware

- VRAM: con tiles pequenos, ComfyUI uso unos 11 GB de VRAM; el autor no probo una tarjeta real de 12 GB.
- GPU recomendada: RTX 4090 (unico hardware en el que se ha probado, sobre una maquina Windows).
- Cabe en GPU de consumo: si, segun las mediciones, en una RTX 4090 de 24 GB; no hay datos verificados para tarjetas de 12 GB.
- RAM del sistema: unos 62 GB en ComfyUI para un clip de 30 segundos a 1080 con la version 0.3.0 (antes 93 GB).
- Opciones de despliegue: ComfyUI (nodo `SyncTileRefine` y workflow JSON); el autor no menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a un pipeline de video.
- Latencia y throughput: 5 segundos de video en unos 2 minutos a 1080 y 2K, y unos 3,5 minutos a 4K, con 4 y 9 tiles respectivamente, en una RTX 4090.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con otras herramientas de upscaling de video ni con otros pipelines de refinado por tiles.

## Limitaciones y advertencias

- Probado en una unica maquina Windows con una RTX 4090; no hay validacion en otros sistemas operativos ni en GPU de otros fabricantes.
- Solo se han probado clips horizontales de 5, 15 y 30 segundos; el comportamiento con clips verticales o de mayor duracion no esta documentado.
- El nodo se probo con unos 11 GB de VRAM usando tiles pequenos, pero no se ha verificado en una tarjeta de 12 GB real.
- SyncTile Studio es una version de investigacion; el autor remite a la seccion "Limits" de `STUDIO.md` en GitHub antes de usarlo.
- La licencia MIT cubre solo el codigo; el uso de los pesos de MiniMax H3 queda sujeto a los terminos de licencia de MiniMax H3, que hay que revisar segun la region y el caso de uso.
- El repositorio de Hugging Face no contiene pesos: hay que aportar los propios pesos de MiniMax H3.
- Riesgo de artefactos en las zonas de solape de tiles si se usan configuraciones distintas de las probadas; no hay garantia de ausencia de costuras fuera de los casos documentados.
- No hay informacion sobre sesgos, alucinacion o calidad multilingue porque el pipeline no genera texto ni razona.

## Enlaces

- Hugging Face: https://huggingface.co/alaintural/synctile-h3
- GitHub del proyecto: https://github.com/alaintural/synctile-h3
- Ejemplo 4K con RTX: https://github.com/alaintural/synctile-h3/releases/download/v0.2.0/pickle-jar-4k-rtx.mp4
- Ejemplo 4K sin pase RTX: https://github.com/alaintural/synctile-h3/releases/download/v0.2.0/pickle-jar-4k.mp4
- Ejemplo 1080: https://github.com/alaintural/synctile-h3/releases/download/v0.2.0/pickle-jar-1080.mp4
- Ejemplo 720, toma unica de 30 segundos: https://github.com/alaintural/synctile-h3/releases/download/v0.2.0/coffee-single-take-720.mp4
- Cita Zenodo: https://doi.org/10.5281/zenodo.23196934
- Pixedi AI Lab: https://pixedi.com/lab
- Perfil del autor: https://github.com/alaintural
