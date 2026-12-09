# Lucasgitguy-co/Photo-Layer-2-GGUF

## Resumen

Photo-Layer-2-GGUF es la distribucion en formato GGUF del modelo Photo-Layer-2, un modelo de segmentacion de imagen especializado en matting y descomposicion de fotografias en capas (sujeto, primer plano y fondo). Lo desarrolla el autor independiente Lucasgitguy-co y se publica bajo licencia Apache 2.0. El modelo base es un checkpoint de aproximadamente 8 millones de parametros (7.995.023 segun los safetensors del repositorio original), por lo que se trata de una red compacta orientada a una tarea concreta de vision por computador y no a generacion de texto.

La relevancia de esta version GGUF es practica: empaqueta los pesos originales en un contenedor portable que puede cargarse desde un runtime propio en MLX, lo que facilita su uso en entornos Apple Silicon. El autor verifica que los 240 tensores de los dos ficheros del repositorio son identicos, valor a valor, al checkpoint original en el commit `55569ec`, de modo que el comportamiento del modelo no cambia respecto al original.

Conviene subrayar una advertencia importante que el propio autor incluye: llama.cpp no puede ejecutar esta arquitectura. El formato GGUF aqui es solo un contenedor de pesos; la inferencia requiere el runtime `photo_runtime.py` proporcionado por el autor, que opera en MLX. No es, por tanto, un modelo de lenguaje ni un modelo compatible con el ecosistema habitual de llama.cpp, Ollama o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de segmentacion/matting de imagen (arquitectura especifica no detallada en la informacion disponible) |
| Parametros totales | 7.995.023 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; el repositorio contiene 2 ficheros GGUF, pero no se detallan los niveles de cuantizacion |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (contenedor); runtime de inferencia en MLX. Tambien existe version original y version MLX |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de una red de segmentacion de imagen que produce tres salidas: logits de matte (canal alfa), primer plano (foreground) y fondo (background). La interfaz del runtime es `PhotoLayers(path)(rgb)`, donde la entrada es un array MLX en float32 con forma `[batch, height, width, 3]` en el rango 0..1. El modelo base cuenta con 7.995.023 parametros, lo que lo situa en la categoria de modelos ligeros.

Sobre el entrenamiento, el autor remite a la carpeta `training/` del repositorio de GitHub para la descripcion del proceso y las instrucciones de ajuste fino, y a `calibration/README.md` para la calibracion aplicable a este repositorio. No se especifican en la informacion proporcionada el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a una tarea de segmentacion). La innovacion tecnica destacable es la verificacion de equivalencia exacta entre los pesos GGUF y el checkpoint original, documentada en `validation.json` y en los scripts `verify_container.py` y `verify_pair.py`.

## Capacidades

- Matting de imagen: genera un canal alfa (matte) que separa el sujeto del fondo.
- Descomposicion en capas: produce simultaneamente primer plano (foreground) y fondo (background) ademas del matte.
- Segmentacion de imagen como tarea principal (`pipeline_tag: image-segmentation`).
- Procesamiento por lotes: la entrada admite una dimension de batch explicita.
- Inferencia en MLX: pensado para ejecutarse en el runtime propio del autor sobre Apple Silicon.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision generativa, audio ni otras capacidades multimodales mas alla de la imagen de entrada.

## Casos de uso

- Edicion fotografica con capas: el modelo genera matte, primer plano y fondo de forma conjunta, lo que permite al editor manipular cada capa por separado sin recortes manuales, aprovechando las tres salidas del runtime.
- Eliminacion o sustitucion de fondos en catalogos de producto: dado que devuelve foreground y background alineados, se puede recomponer la imagen sobre un fondo nuevo manteniendo bordes suaves gracias al matte.
- Composicion en pipelines de diseno grafico: la salida por lotes permite procesar varias imagenes en una sola llamada, integrándose en flujos de generacion de creatividades.
- Prototipado en Apple Silicon: al ejecutarse en MLX, es adecuado para experimentar localmente en equipos Mac sin depender de GPU dedicadas, cargando los pesos GGUF mediante el paquete `gguf`.
- Investigacion en matting y segmentacion: al ser un modelo ligero de 8 millones de parametros con scripts de entrenamiento y calibracion publicos, sirve como base para experimentos de ajuste fino y comparativas de metodos.
- Verificacion de reproducibilidad: los scripts de validacion incluidos permiten comprobar que una exportacion GGUF reproduce exactamente el checkpoint original, util en auditorias de pipelines de conversion de pesos.

## Benchmarks y rendimiento

El autor no publica en esta ficha resultados numericos de benchmarks de calidad de matting o segmentacion (tipo SAD, MSE o IoU). Lo que si se documenta es una comprobacion de equivalencia: los 240 tensores de los dos ficheros del repositorio son identicos, valor a valor, al checkpoint original de Photo-Layer-2 en el commit `55569ec`, verificada el 2026-12-08. El autor indica que los resultados de la model card del modelo original aplican sin cambios a esta copia GGUF.

| Comprobacion | Resultado |
|---|---|
| Tensores comparados | 240 (2 ficheros) |
| Equivalencia con checkpoint original | Identica, valor a valor |
| Commit de referencia | 55569ec |
| Fecha de verificacion | 2026-12-08 |
| Benchmarks de calidad (SAD, IoU, etc.) | No disponibles en la informacion proporcionada |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamano del modelo (8 millones de parametros, repositorio de 0,1 GB); no se proporcionan cifras exactas de memoria.
- GPU recomendadas: el runtime oficial es MLX, orientado a Apple Silicon (chips de la serie M). No se documentan requisitos para GPU NVIDIA o AMD.
- Compatibilidad con GPU de consumo: por el tamano, cabria en cualquier GPU de consumo, pero la ruta de ejecucion documentada es MLX, no CUDA.
- Opciones de despliegue: `photo_runtime.py` en MLX con el paquete `gguf`. llama.cpp no puede ejecutar esta arquitectura, y no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros modelos de matting comparables (parametros, contexto, rendimiento, licencia) para establecer una comparativa fiable. Se indica, por tanto, no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Photo-Layer-2-GGUF | 7.995.023 | No aplica | Apache 2.0 | Hugging Face (GGUF) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y las etiquetas de contexto o idioma no aplican.
- llama.cpp no puede ejecutar esta arquitectura; el formato GGUF aqui no implica compatibilidad con el ecosistema habitual de inferencia GGUF.
- La inferencia depende de un runtime propietario del autor (`photo_runtime.py`) y del ecosistema MLX, lo que limita su portabilidad fuera de Apple Silicon.
- El autor no publica metricas de calidad de matting en esta ficha; la evaluacion cuantitativa debe consultarse en la model card del modelo original.
- Riesgo de alucinacion no aplica en el sentido de texto, pero si existe riesgo de errores de segmentacion en imagenes con bordes complejos, pelo o transparencias, sin datos publicados que lo cuantifiquen.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base y del codigo del runtime en el repositorio de GitHub.
- El repositorio tiene pocas descargas (143) y ningun like, lo que sugiere una validacion comunitaria limitada; conviene probar exhaustivamente antes de usarlo en produccion.
- La fecha de creacion indicada (2026-12-06) y la de actualizacion (2026-12-08) deben contrastarse con la fuente original.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Lucasgitguy-co/Photo-Layer-2-GGUF
- Modelo original: https://huggingface.co/Lucasgitguy-co/Photo-Layer-2
- Version MLX: https://huggingface.co/Lucasgitguy-co/Photo-Layer-2-MLX
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/photo-layer-2
- Scripts de verificacion (verify_container.py / verify_pair.py): https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramientas de calibracion: https://github.com/Gitguy268/lvw-calibrate
