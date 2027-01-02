# Hearmeman/minimax-h3-loras

## Resumen

`Hearmeman/minimax-h3-loras` es un repositorio de adaptadores LoRA para el modelo de generacion de video MiniMax-H3 (`MiniMaxAI/MiniMax-H3`), publicado por el usuario Hearmeman. No se trata de un modelo base, sino de una coleccion de LoRAs de un solo concepto (adaptadores de "anatomia" y de "accion") que ensenan al modelo de video a representar contenido sexual explicito y combinaciones de partes del cuerpo, pensados para apilarse sobre un LoRA de personaje o de escena ya existente.

El repositorio es un espejo de los LoRAs publicados por el autor en CivitAI, con checksums SHA-256 coincidentes, y existe para poder descargar los pesos con una URL `resolve` sin necesidad de cuenta. El modelo base es MiniMax-H3, un sistema text-to-video e image-to-video de MiniMaxAI, y los adaptadores se ejecutan en ComfyUI a traves de la libreria `minimax-h3`.

Su relevancia practica es acotada pero muy concreta: para flujos de trabajo de generacion de video en ComfyUI con personajes consistentes, el repositorio agrupa adaptadores de concepto con tamanos de fichero de entre 78 MB y 626 MB, lo que permite cargar y descargar rapidamente solo lo necesario. Es, ademas, un caso ilustrativo de como se organizan y versionan LoRAs de caracter explicito y de las implicaciones de licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre el modelo base MiniMax-H3 |
| Parametros totales | No disponible (no se indica el rango ni el numero de parametros de los adaptadores; el tamano del repo es 7.2 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | `minimax-h3-community-license` (etiquetada como "other") |
| Formato de pesos | safetensors |
| Modelo base | MiniMaxAI/MiniMax-H3 |
| Libreria de inferencia | minimax-h3 |
| Pipeline | text-to-video (tambien image-to-video segun los tags) |
| Entorno recomendado | ComfyUI (plantillas de Runpod del autor) |

## Arquitectura y entrenamiento

Se trata de adaptadores LoRA de rango bajo sobre MiniMax-H3, disenados como modulos de un solo concepto que se suman al modelo base y se apilan entre si. El autor los separa en dos familias: adaptadores de "anatomia" (entrenados con imagenes fijas) que ensenan al modelo el aspecto de una parte del cuerpo concreta, y adaptadores de "accion" (entrenados con video) que ensenan el movimiento. El uso previsto es colocarlos por debajo de un LoRA de personaje o de escena ya activo en la pila de ComfyUI.

Los adaptadores suelen requerir una palabra de disparo (`hmmotion`, `cumshot`, `hmsquirt`, `Pussy`/`vagina`/`anus`, entre otras) y tienen rangos de fuerza recomendados entre 0.5 y 1.0 segun la version. Los tamanos de fichero oscilan entre 78 MB (`PenisV2_minimax-h3_epoch60.safetensors`) y 626 MB (`HMCumshot_V2.safetensors`), lo que sugiere epocas, rangos y conjuntos de modulos distintos segun el adaptador. Datos concretos de entrenamiento (numero de imanes o clips, tokens, dataset, procesos de ajuste) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de video a partir de texto (text-to-video) e imagen (image-to-video) mediante el modelo base MiniMax-H3.
- Adaptadores de accion entrenados con video, capaces de ensenar movimientos especificos al modelo.
- Adaptadores de anatomia entrenados con imagenes fijas, capaces de ensenar el aspecto de una parte del cuerpo concreta.
- Apilamiento de LoRAs: los adaptadores de un solo concepto se combinan con LoRAs de personaje o de escena.
- Palabras de disparo y ajustes de fuerza documentados por adaptador.
- Compatible con ComfyUI y con la plantilla "All-in-One" de Runpod del autor.
- Contenido para adultos (NSFW), etiquetado como `not-for-all-audiences`.
- Versionado por adaptador, con coincidencia de SHA-256 frente a las versiones publicadas en CivitAI.
- No se documentan capacidades de tool calling, agentes, multilingue ni modos de razonamiento: el material es exclusivamente de generacion de video.

## Casos de uso

- Produccion de video para adultos en ComfyUI: el entorno recomendado por el autor. Se carga MiniMax-H3, se inserta el LoRA de personaje o escena habitual y se anaden debajo los adaptadores de anatomia y accion necesarios, ajustando la fuerza entre 0.5 y 1.0 segun la version.
- Control fino de una accion concreta en un clip: emplear un adaptador de accion entrenado con video (por ejemplo, un LoRA con palabra de disparo y fuerza indicada) permite introducir un movimiento especifico sin reentrenar el modelo base.
- Consistencia de personaje anadiendo conceptos: apilar uno o varios adaptadores de anatomia (78-310 MB cada uno) sobre un LoRA de personaje mantiene el estilo del personaje y anade detalles anatomicos de forma modular.
- Descarga automatizada de pesos en pipelines: el repositorio existe para que los pesos se obtengan con una URL `resolve` sin cuenta, lo que permite integrar la descarga en un script que prepare un entorno de ComfyUI en un pod o contenedor.
- Comparativa de versiones de un mismo adaptador: el repositorio conserva versiones antiguas (v1.0, v2.0, V2.5, V3, V4...) con identico SHA-256 que sus contrapartidas en CivitAI, lo que facilita reproducir un resultado conocido o evaluar cambios entre versiones.
- Despliegue en Runpod: la plantilla "All-in-One" del autor instala MiniMax-H3 y permite pegar la URL de descarga de un LoRA en la pestana LoRAs, reduciendo el tiempo de puesta en marcha en entornos efimeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El coste depende casi por completo del modelo base MiniMax-H3, no de los LoRAs; los adaptadores anaden solo entre 78 MB y 626 MB de pesos por fichero.
- GPU recomendadas: no disponibles. El autor propone desplegar el conjunto (modelo base mas LoRAs) mediante una plantilla de Runpod, lo que implica GPU de centro de datos, aunque no se especifica modelo ni VRAM.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con la libreria `minimax-h3`; plantilla "All-in-One" de Runpod para despliegue en la nube. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa cuantitativa. El repositorio es un espejo de LoRAs publicados en CivitAI y no incluye referencias a adaptadores equivalentes para MiniMax-H3, ni comparaciones con otros modelos de video. A efectos estructurales:

| Aspecto | Hearmeman/minimax-h3-loras | LoRA destino de CivitAI | Modelo base MiniMax-H3 |
|---|---|---|---|
| Tipo | Adaptadores LoRA de concepto | Mismo contenido, con videos de muestra | Modelo text-to-video |
| Formato | safetensors | safetensors | No disponible |
| Licencia | minimax-h3-community-license | Terminos de CivitAI del autor | minimax-h3-community-license |
| Descarga sin cuenta | Si (URL resolve) | No | Depende del repositorio |

## Limitaciones y advertencias

- Contenido explicito: el repositorio esta etiquetado `not-for-all-audiences` y `nsfw`; su uso esta restringido a entornos y audiencias adultos.
- Licencia: los pesos del modelo base MiniMax-H3 se rigen por la `minimax-h3-community-license`, cuyo texto completo no aparece en la informacion proporcionada. Antes de cualquier uso comercial debe revisarse dicha licencia en el repositorio del modelo base.
- Politica de las plataformas: la distribucion y el almacenamiento de contenido sexual generado pueden incumplir los terminos de servicio de las plataformas de despliegue; la plantilla de Runpod del autor no implica permiso para publicar el material generado.
- Riesgo de alucinacion: no disponible. En generacion de video se traduce en artefactos visuales y anatomia incorrecta, especialmente al apilar varios LoRAs.
- Compatibilidad de versiones: el autor advierte que las notas de las versiones antiguas no describen las subidas recientes; hay que comprobar la version concreta del adaptador que se carga.
- Incompletitud del espejo: HMMisDog v1.0, presente en CivitAI, no esta replicado en este repositorio.
- Dependencia del entorno: los adaptadores dependen del modelo base y de la libreria `minimax-h3`; no son utilizables por si solos.
- Idiomas, contexto y cuantizaciones no documentados; no hay garantia de soporte multilingue en los prompts.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hearmeman/minimax-h3-loras
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Perfil del autor en CivitAI: https://civitai.com/user/HearmemanAI
- Plantilla ComfyUI All-in-One en Runpod: https://get.runpod.io/comfyui-all-in-one
- Guia escrita de setup (CivitAI): https://civitai.com/articles/42096
- Video de setup: https://www.youtube.com/watch?v=IFBi1PAi0tk
- Discord del autor: https://discord.gg/ZVWVhT43GW
- Otros LoRAs del autor (Krea 2): https://huggingface.co/Hearmeman/krea2-loras
- Starter kit del autor: https://hearmemanai.com/influencer-maxxing/
