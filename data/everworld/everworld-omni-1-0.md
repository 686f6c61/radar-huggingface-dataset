# EverWorld/EverWorld-Omni-1.0

## Resumen

EverWorld-Omni-1.0 es un modelo generativo multimodal de 33.100 millones de parametros desarrollado por EverWorld, especializado en la generacion conjunta y sincronizada de video (24 fps) y audio estereo (32 kHz) a partir de multiples condiciones de entrada. Se trata de un ajuste fino (finetune) del modelo MiniMax-H3 de MiniMaxAI, orientado a una tarea que el autor denomina Compose2VA: combinar un fotograma inicial o un par de fotogramas clave con referencias de imagen, video o audio para "componer" una escena audiovisual coherente.

A diferencia de los modelos texto-a-video convencionales, EverWorld-Omni-1.0 acepta condicionamiento compuesto (COMPOSED2VA), lo que permite fijar tanto el primer como el ultimo fotograma y, ademas, inyectar referencias de personajes, voz u otros elementos. El modelo se distribuye en formato safetensors dentro de la libreria diffusers (pipeline MiniMaxH3ModularPipeline) y cuenta con variantes complementarias como una version Turbo de 6 pasos y una integracion para ComfyUI.

Su relevancia actual radica en la generacion audiovisual sincronizada en un unico modelo de gran tamano, con soporte para flujos de produccion creativa (cine, videojuegos, publicidad) y una licencia comunitaria con restricciones geograficas relevantes para su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion multimodal derivado de MiniMax-H3; pipeline MiniMaxH3ModularPipeline en diffusers) |
| Parametros totales | 33.122.992.896 (~33,1 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (licencia comunitaria de MiniMax-H3, con territorio aplicable restringido) |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

EverWorld-Omni-1.0 es un ajuste fino del modelo base MiniMax-H3, un modelo generativo multimodal de 33,1 B de parametros. La model card no detalla la arquitectura interna (tipo de backbone, mecanismo de atencion o diseno del modulo de audio), por lo que este dato debe considerarse no disponible. El pipeline de inferencia declarado es `MiniMaxH3ModularPipeline` dentro de diffusers, lo que sugiere una arquitectura modular con componentes diferenciados para video y audio.

El entrenamiento se realizo sobre el dataset EverWorld/EverWorld-Omni-1.0-MultiRef300, un conjunto de 300 pares de referencia orientado a condicionamiento multi-referencia. La model card no especifica el numero total de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es el paradigma Compose2VA / COMPOSED2VA, que permite combinar fotogramas clave (primero y ultimo) con referencias de imagen, video o audio en una misma generacion, manteniendo sincronizacion entre la pista de video a 24 fps y el audio estereo a 32 kHz.

## Capacidades

- Generacion de video a 24 fps con resoluciones configurables (el ejemplo de la model card usa 1344x768).
- Generacion de audio estereo sincronizado a 32 kHz junto con el video, en una sola pasada.
- Texto-a-video (text-to-video) e imagen-a-video (image-to-video).
- Condicionamiento compuesto: imagen+texto a video (image-text-to-video), texto a audio-video, imagen a audio-video y referencia a audio-video.
- Fijacion de primer fotograma y ultimo fotograma (keyframes) para controlar el inicio y el final de la escena.
- Inyeccion de referencias de personaje (imagen) y de voz (audio) mediante marcadores como `<Picture 1>`, `<Picture 2>`, etc.
- Soporte de generacion con 50 pasos (variante Base) y con 6 pasos (variante Turbo).
- Integracion con ComfyUI mediante un nodo dedicado.
- Capacidades multilingues: no disponible (los idiomas no estan declarados en los metadatos).

## Casos de uso

- Produccion de cortometrajes y piezas publicitarias: el modelo permite fijar el primer y el ultimo fotograma de un plano y generar la transicion intermedia con audio sincronizado, lo que reduce el numero de iteraciones de montaje y facilita el control creativo sobre la continuidad de la escena.
- Creacion de personajes consistentes en video: usando una imagen de referencia de personaje junto con el primer fotograma, el modelo puede "castear" al personaje en la escena y mantener su apariencia a lo largo del plano, algo util en series animadas o videojuegos.
- Doblaje y clonacion de voz en escenas generadas: al aceptar una referencia de audio (`--ref audio:voice.wav`), el modelo puede generar video con una voz concreta, lo que sirve para prototipos de doblaje o narraciones personalizadas.
- Generacion de videojuegos y cinemáticas: la combinacion de keyframes y referencias permite producir cinemáticas con audio integrado para prototipos de juego, reduciendo la dependencia de pipelines separados de video y audio.
- Iteracion rapida en previsualizacion creativa: la variante Turbo de 6 pasos permite generar borradores rapidos de escenas para validar ideas antes de lanzar la generacion final con la variante Base de 50 pasos.
- Flujos de trabajo en ComfyUI: la integracion con ComfyUI permite encadenar el modelo con otros nodos (por ejemplo, upscaling, edicion o composicion) dentro de un grafo de produccion visual, lo que facilita su adopcion por estudios pequenos.
- Generacion de contenido audiovisual para redes: la capacidad de producir video y audio sincronizados en una sola pasada simplifica la creacion de clips cortos con sonido ambiental o musical.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 33,1 B de parametros en safetensors y un repo de 66,4 GB, la inferencia en precision completa requiere del orden de 66 GB o mas de VRAM; la model card menciona la opcion `--cpu-offload`, lo que indica que el modelo puede ejecutarse con descarga parcial a CPU cuando la VRAM es insuficiente.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del modelo, se requiere hardware de gama alta (A100/H100 de 80 GB o configuraciones multi-GPU); no se confirma compatibilidad con GPUs de consumo.
- Cabe en GPU de consumo: no disponible; el uso de `--cpu-offload` sugiere que no cabe de forma nativa en GPUs de consumo sin descarga a CPU.
- Opciones de despliegue: diffusers (pipeline `MiniMaxH3ModularPipeline`), CLI `everworld-omni`, ComfyUI y la variante Turbo de 6 pasos. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EverWorld-Omni-1.0 | 33,1 B | no disponible | sin benchmarks publicados | MiniMax H3 Community License (territorio restringido) | Hugging Face, diffusers, ComfyUI |
| MiniMax-H3 (modelo base) | no disponible | no disponible | no disponible | MiniMax H3 Community License | Hugging Face |
| EverWorld-Omni-1.0-Turbo | no disponible | no disponible | no disponible (variante de 6 pasos) | MiniMax H3 Community License | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Restriccion geografica de licencia: el territorio aplicable de la MiniMax H3 Community License excluye la Union Europea, el Reino Unido, la Republica de Corea y Estados Unidos. Al descargar los pesos, el usuario confirma que se encuentra en el territorio aplicable; esto impide su uso comercial en esos mercados.
- Los pesos son un "Model Derivative" de MiniMax-H3, por lo que heredan las obligaciones de la licencia del modelo base y de su Acceptable Use Policy.
- Riesgo de alucinacion y artefactos generativos: como modelo de difusion, puede producir contenido visual o auditivo incoherente, especialmente en escenas con multiples referencias o con audio complejo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto o idioma: no disponibles; los idiomas soportados no estan declarados.
- Requisitos de hardware elevados: 33,1 B de parametros y 66,4 GB de repo implican infraestructura de gama alta; la opcion `--cpu-offload` mitiga parcialmente la falta de VRAM pero no elimina la necesidad de recursos.
- Uso de referencias de audio: la model card advierte explicitamente de usar solo audio sobre el que se tenga permiso, lo que introduce una responsabilidad legal adicional para el usuario.
- La model card distingue entre funcionalidades actuales y hoja de ruta; algunas capacidades mencionadas en el video de presentacion pueden no estar disponibles en la version actual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EverWorld/EverWorld-Omni-1.0
- Variante Turbo (6 pasos): https://huggingface.co/EverWorld/EverWorld-Omni-1.0-Turbo
- Integracion ComfyUI: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI
- Explorador de evaluacion (archivo de 300 pares): https://huggingface.co/spaces/EverWorld/EverWorld-Omni-1.0-Evaluation-Explorer
- Repositorio GitHub: https://github.com/everworld-games/EverWorld-Omni
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/EverWorld/EverWorld-Omni-1.0/blob/main/LICENSE
- NOTICE: https://huggingface.co/EverWorld/EverWorld-Omni-1.0/blob/main/NOTICE
- Dataset MultiRef300: https://huggingface.co/datasets/EverWorld/EverWorld-Omni-1.0-MultiRef300
- Dataset MultiRef-Compass (referencias de ejemplo): https://huggingface.co/datasets/zxhhhhhh/MultiRef-Compass
- Pelicula de presentacion (ingles): https://huggingface.co/EverWorld/EverWorld-Omni-1.0/resolve/main/assets/film-v3/omni.en.mp4
- Pelicula de presentacion (chino): https://huggingface.co/EverWorld/EverWorld-Omni-1.0/resolve/main/assets/film-v3/omni.zh.mp4
- Reproductor del proyecto: https://everworld.games/en/omni/#film
