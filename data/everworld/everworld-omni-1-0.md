# EverWorld/EverWorld-Omni-1.0

## Resumen

EverWorld-Omni-1.0 es un modelo de generacion conjunta de video y audio sincronizados desarrollado por EverWorld, construido como un ajuste fino (finetune) de MiniMaxAI/MiniMax-H3. Su propuesta central, denominada Compose2VA, permite combinar un primer fotograma o un par de fotogramas clave con referencias de imagen, video o audio para generar una toma con video a 24 fps y audio estereo a 32 kHz de forma simultanea. Resuelve el problema de la generacion desacoplada de video y sonido, ofreciendo una unica pasada de inferencia con condicionamiento compuesto multicanal.

Con 33.122.992.896 parametros (aproximadamente 33B) y un repositorio de 66,4 GB, el modelo se distribuye en formato safetensors para la libreria diffusers mediante la pipeline `MiniMaxH3ModularPipeline`. Una variante Turbo de 6 pasos y pesos podados de AdaLN reducidos a unos 19,68 GiB permiten ejecucion completa en una GPU de 32 GB como la RTX 5090, lo que amplia el acceso mas alla de entornos de datacenter.

El modelo es relevante ahora porque integra generacion audiovisual sincronizada con condicionamiento compuesto (first-frame, keyframes, referencias de imagen, video y audio) en un unico modelo, y porque cuenta con integracion con ComfyUI, un espacio de demostracion y un SDK de linea de comandos. La licencia comunitaria de MiniMax-H3 restringe el territorio aplicable y excluye la Union Europea, el Reino Unido, la Republica de Corea y Estados Unidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo de difusion multimodal para generacion de video y audio; finetune de MiniMaxAI/MiniMax-H3, pipeline `MiniMaxH3ModularPipeline` en diffusers) |
| Parametros totales | 33.122.992.896 (aproximadamente 33B) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se mencionan pesos pruned AdaLN para Turbo de 6 pasos; no se detallan esquemas de cuantizacion como int8/int4/GGUF Q) |
| Idiomas soportados | No disponibles (el prompt de ejemplos se muestra en ingles; no se declara lista de idiomas) |
| Licencia | minimax-h3-community-license-agreement (Model Derivative de MiniMax-H3 bajo MiniMax H3 Community License Agreement; territorio aplicable excluye UE, Reino Unido, Republica de Corea y EE. UU.) |
| Formato de pesos | safetensors (libreria diffusers) |
| Resolucion de video | Ejemplos con 1344x768 |
| Frecuencia de fotogramas | 24 fps |
| Audio generado | 32 kHz estereo, sincronizado con el video |
| Duracion | Ejemplos con `--duration 5` (5 segundos); no se detallan maximos |
| Tamano del repositorio | 66,4 GB |
| Descargas / likes | 587 descargas, 7 likes |

## Arquitectura y entrenamiento

El modelo se presenta como un finetune de MiniMaxAI/MiniMax-H3, con relacion de modelo base `finetune`. Se distribuye exclusivamente a traves de diffusers bajo la pipeline `MiniMaxH3ModularPipeline`, lo que indica una arquitectura de difusion modular para la generacion conjunta de video y audio. El modelo recibe condicionamiento compuesto (*composed conditioning*): primer fotograma, pares de fotogramas clave y referencias de imagen, video o audio etiquetadas dentro del prompt (por ejemplo `<Picture 1>`, `<Picture 2>`). La variante Turbo aplica una poda sin perdida de capas AdaLN que reduce el peso de aproximadamente 31,7 GiB a unos 19,68 GiB, habilitando inferencia en 6 pasos frente a los 50 pasos del modelo Base.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; esos datos figuran como no disponibles. Como innovacion tecnica destacable, el modelo unifica en una sola pasada la generacion de video a 24 fps y audio estereo a 32 kHz sincronizados, con condicionamiento compuesto multicanal y variantes optimizadas (Turbo de 6 pasos, pesos podados, flujo de trabajo ComfyUI y SDK CLI `everworld-omni`). Se anuncia tambien un modelo de prompt multimodal EverWorld-Omni-PE-1.0 y una version 1.1 como proximos lanzamientos.

## Capacidades

- Generacion de video a texto (text-to-video) e imagen a video (image-to-video).
- Generacion de video y audio sincronizados a partir de imagen y texto (image-text-to-video, image-to-audio-video, text-to-audio-video).
- Generacion a partir de referencias (reference-to-audio-video) con condicionamiento compuesto: primer fotograma, pares de fotogramas clave y referencias de imagen, video o audio.
- Compose2VA / COMPOSED2VA: combinacion automatica de `--first-frame` y `--ref` para condicionar la generacion.
- Salida de video a 24 fps con resolucion configurable (ejemplo: 1344x768) y audio estereo a 32 kHz sincronizado.
- Control de semilla (`--seed`) y duracion (`--duration`) para reproducibilidad.
- Variante Base de 50 pasos (mayor calidad para planos con dos extremos y multiples referencias) y variante Turbo de 6 pasos (iteracion rapida).
- Integracion con ComfyUI mediante flujo de trabajo JSON (Compose2VA).
- No se documenta tool calling, agentes ni razonamiento multi-paso, dado que no es un modelo de lenguaje general sino un modelo generativo audiovisual.

## Casos de uso

- Creacion de cortos generativos con audio integrado: generar una toma de 5 segundos a 24 fps con audio estereo a 32 kHz sincronizado en una sola pasada, evitando pipelines separados de video y sonido.
- Prototipado de storyboards animados: usar un primer fotograma y referencias de personajes para fijar composicion y casting sin rodaje, con la variante Turbo de 6 pasos para iterar rapidamente.
- Produccion publicitaria de plano corto: combinar un fotograma clave con referencias de producto y audio para obtener tomas promocionales coherentes de forma local en una RTX 5090 (19,68 GiB en Turbo).
- Edicion audiovisual en ComfyUI: integrar el flujo JSON de Compose2VA en un grafo de ComfyUI para generar clips condicionados dentro de un flujo de trabajo de postproduccion.
- Creacion de contenido con personajes recurrentes: utilizar referencias de imagen etiquetadas para mantener la consistencia de un personaje a lo largo de varias tomas generadas con la misma semilla.
- Demostraciones academicas y benchmarking: aprovechar el archivo de 300 pares de evaluacion y el espacio Evaluation Explorer para estudios comparativos de generacion audiovisual sincronizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos completos: repositorio de 66,4 GB; los pesos en safetensors requieren un entorno con RAM/VRAM considerable para carga en precision completa.
- Variante Turbo con pesos podados AdaLN: aproximadamente 19,68 GiB, cabe completa en una GPU de 32 GB (RTX 5090).
- No se especifica VRAM exacta para la variante Base de 50 pasos; como referencia, el ahorro de la poda es de 12,02 GiB frente a los pesos sin podar.
- Se contempla descarga parcial a CPU mediante `--cpu-offload` en el SDK `everworld-omni`.
- Opciones de despliegue: diffusers (`MiniMaxH3ModularPipeline`), ComfyUI (flujo JSON de Compose2VA), SDK CLI `everworld-omni` y el espacio de demostracion online `everworld-omni-1-0`.
- Latencia y throughput: no disponibles; se indica que Turbo usa 6 pasos frente a 50 pasos del modelo Base como referencia de coste computacional.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de alternativas comparables en la informacion proporcionada. La unica referencia directa es el modelo base MiniMaxAI/MiniMax-H3, del que EverWorld-Omni-1.0 es un finetune.

| Modelo | Parametros | Contexto/duracion | Audio sincronizado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EverWorld-Omni-1.0 | 33.122.992.896 | No disponible (ejemplo 5 s a 24 fps) | Si, estereo 32 kHz | minimax-h3-community-license-agreement (territorio restringido) | Hugging Face, ComfyUI, demo Space, GitHub |
| MiniMaxAI/MiniMax-H3 (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| EverWorld-Omni-1.0-Turbo | Derivado del Base (6 pasos, pesos podados ~19,68 GiB) | No disponible | Si | minimax-h3-community-license-agreement | Hugging Face |

## Limitaciones y advertencias

- Territorio y licencia: los pesos son un Model Derivative de MiniMax-H3 bajo la MiniMax H3 Community License Agreement; el territorio aplicable excluye la Union Europea, el Reino Unido, la Republica de Corea y Estados Unidos. Descargar implica declarar que se esta en el territorio aplicable y aceptar la licencia y la Acceptable Use Policy.
- Las muestras del film introductorio son generadas por IA y narradas sinteticamente; el propio autor advierte de que el film compara Turbo de 6 pasos con Base de 50 pasos e ilustra la hoja de ruta futura frente a las funciones actuales.
- No se declara una lista de idiomas soportados; los ejemplos de prompt estan en ingles.
- No se documenta longitud de contexto, ni si el modelo maneja dialogos o narrativas extensas; las duraciones de ejemplo son de 5 segundos.
- Riesgo de artefactos propios de la generacion audiovisual (desajustes de sincronizacion, coherencia temporal y fidelidad de referencias) no cuantificado en la informacion disponible.
- La generacion de audio y video sincronizados puede requerir prompts estructurados con etiquetas de referencia (`<Picture 1>`, `<Picture 2>`); mal etiquetado degrada el condicionamiento compuesto.
- No se detallan esquemas de cuantizacion, lo que dificulta estimar requisitos de memoria en GPUs de menos de 32 GB.
- El modelo Base de 50 pasos se recomienda para planos con dos extremos y varias referencias; usar Turbo en esos casos puede reducir la calidad.

## Enlaces

- Hugging Face: https://huggingface.co/EverWorld/EverWorld-Omni-1.0
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Variante Turbo: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-Turbo
- ComfyUI y flujo Compose2VA: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI
- Flujo JSON Compose2VA: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI/resolve/main/workflows/everworld_omni_compose2va.json?download=true
- Demo Space: https://huggingface.co/spaces/hugging-apps/everworld-omni-1-0
- Archivo de 300 pares de evaluacion: https://huggingface.co/spaces/EverWorld/EverWorld-Omni-1.0-Evaluation-Explorer
- GitHub: https://github.com/everworld-games/EverWorld-Omni
- Release v1.0.1: https://github.com/everworld-games/EverWorld-Omni/releases/tag/v1.0.1
- Anuncio y consejos Compose2VA: https://huggingface.co/EverWorld/EverWorld-Omni-1.0/discussions/3
- Licencia: https://huggingface.co/EverWorld/EverWorld-Omni-1.0/blob/main/LICENSE
- NOTICE: https://huggingface.co/EverWorld/EverWorld-Omni-1.0/blob/main/NOTICE
- Film de introduccion (ingles): https://huggingface.co/EverWorld/EverWorld-Omni-1.0/resolve/main/assets/film-v3/omni.en.mp4
- Film de introduccion (chino): https://huggingface.co/EverWorld/EverWorld-Omni-1.0/resolve/main/assets/film-v3/omni.zh.mp4
- Reproduccion del proyecto: https://everworld.games/en/omni/#film
- Reproduccion del proyecto (chino): https://everworld.games/zh/omni/#film
- Creditos del film: https://huggingface.co/EverWorld/EverWorld-Omni-1.0/blob/main/assets/film-v3/credits.txt
- Dataset MultiRef-Compass: https://huggingface.co/datasets/zxhhhhhh/MultiRef-Compass
