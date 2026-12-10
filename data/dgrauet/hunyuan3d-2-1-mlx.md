# dgrauet/hunyuan3d-2.1-mlx

## Resumen

Hunyuan3D-2.1 es un sistema de generacion de activos 3D en dos etapas desarrollado por Tencent Hunyuan: un primer modulo de forma (shape) que produce la geometria a partir de una imagen y un segundo modulo de texturizado (paint) que aplica color y material sobre la malla resultante. Este repositorio concreto, `dgrauet/hunyuan3d-2.1-mlx`, es una conversion no oficial de los pesos originales al formato MLX, realizada por un tercero (dgrauet) mediante la herramienta mlx-forge, con el objetivo de ejecutar el modelo en hardware Apple Silicon (chips M-series) en lugar de GPUs NVIDIA.

La relevancia de esta conversion es practica: el modelo original de Tencent esta pensado para CUDA y requiere VRAM de GPU dedicada, mientras que esta version permite generar mallas 3D con textura en un Mac. El pipeline completo ocupa aproximadamente 14 GB en safetensors distribuidos en varios ficheros (dit, image_encoder, paint_unet, paint_clip, paint_dino, paint_vae, vae y un upscaler Real-ESRGAN), y el repo total pesa 19 GB.

Se trata de un modelo de difusion para 3D, no de un modelo de lenguaje: no genera texto ni mantiene conversaciones, sino geometria y texturas exportables a GLB. La licencia es la Tencent Hunyuan Community License, con las restricciones que esta impone, y los pesos aqui publicados son una obra derivada sujeta a esos mismos terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion en dos etapas: DiT para generacion de forma (SDF/voxeles) y UNet de difusion para texturizado; encoders de imagen CLIP y DINOv2 |
| Parametros totales | no disponible (pesos distribuidos en multiples submodelos; el fichero mayor, `dit.safetensors`, pesa 5,68 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo imagen-a-3D, sin contexto textual) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en safetensors en el formato de la conversion MLX |
| Idiomas soportados | no disponible (no procesa lenguaje natural; las entradas son imagenes) |
| Licencia | tencent-hunyuan-community (ver enlace al texto en el repositorio upstream) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El sistema sigue un diseno de dos etapas. La primera, `hy3dshape`, emplea un transformer de difusion (DiT, `dit.safetensors`, 5,68 GB) que, condicionado por un encoder de imagen (`image_encoder.safetensors`, 580 MB), genera un campo de distancia con signo que se convierte en malla mediante extraccion de superficie a una resolucion de octree configurable (por ejemplo 256). La segunda etapa, `paint`, usa un UNet de difusion (`paint_unet.safetensors`, 3,66 GB) condicionado por CLIP (`paint_clip.safetensors`, 1,18 GB) y DINOv2 (`paint_dino.safetensors`, 2,12 GB) para proyectar textura sobre la geometria, con un VAE (`paint_vae.safetensors`, 159 MB) y un upscaler Real-ESRGAN x4 (`realesrgan_x4plus.safetensors`, 63 MB) para mejorar la resolucion de las texturas.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. El paper asociado es arXiv:2506.15442, que documenta el modelo original de Tencent. La conversion a MLX no modifica la arquitectura, solo el formato y el backend de ejecucion; el autor indica que se realizo con mlx-forge y que los pesos son una obra derivada de `tencent/Hunyuan3D-2.1`.

## Capacidades

- Generacion de mallas 3D a partir de una unica imagen de entrada (image-to-3D).
- Texturizado con color y material de la malla generada mediante difusion condicionada por CLIP y DINOv2.
- Control de la calidad geometrica mediante parametros de inferencia: `num_inference_steps`, `guidance_scale` y `octree_resolution`.
- Exportacion del resultado a formatos estandar de malla, como GLB (via trimesh).
- Ejecucion en Apple Silicon mediante MLX, sin necesidad de CUDA.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No procesa texto ni mantiene conversaciones; la entrada es exclusivamente visual.
- Capacidades multilingues: no aplica.

## Casos de uso

- Prototipado rapido de assets 3D en un Mac: un artista o disenador puede convertir un boceto o foto en una malla texturizada y exportarla a GLB para importarla en Blender o Unity, sin depender de una estacion con GPU NVIDIA.
- Generacion de props para videojuegos indie: a partir de concept art 2D se obtienen mallas base que luego se retocan en el editor 3D, reduciendo el tiempo de modelado inicial.
- Previsualizacion de producto en e-commerce: convertir una foto de producto en un modelo 3D texturizado para visores web o configuradores, ajustando la resolucion de octree segun el nivel de detalle necesario.
- Creacion de contenido para realidad aumentada: generar modelos ligeros exportables a GLB para visores AR en movil o web, con la ventaja de que todo el pipeline corre en local.
- Docencia e investigacion en vision 3D: el repositorio permite reproducir el pipeline de Hunyuan3D-2.1 en hardware Apple para experimentos de ablation sobre pasos de inferencia y escala de guiado sin acceso a cluster.
- Iteracion offline y privada: al ejecutarse en local, es adecuado para entornos donde no se pueden enviar imagenes a servicios en la nube por motivos de confidencialidad.
- Generacion de variantes de un mismo objeto: modificando la semilla o los parametros de difusion se obtienen distintas interpretaciones de la misma imagen de entrada para explorar disenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversion no incluye metricas (Chamfer distance, F-score, CLIP score u otras) y no se dispone de comparaciones numericas con el modelo original ni con alternativas.

## Requisitos de hardware

- VRAM/RAM unificada estimada: el conjunto de pesos suma aproximadamente 14 GB en safetensors; se recomienda al menos 16 GB de memoria unificada y, para trabajar con holgura (pasos de inferencia altos, octree 256 o superior), 32 GB o mas.
- Hardware objetivo: Apple Silicon (familias M1, M2, M3, M4 y superiores). No esta pensado para GPUs NVIDIA ni AMD en este formato.
- Cabe en equipos consumer Apple: si, en configuraciones con memoria unificada suficiente; en Macs de 8 GB es previsible que no quepa el pipeline completo.
- Opciones de despliegue: el repositorio `Hunyuan3D-2.1-mlx` con las dependencias `mlx`, `mlx-arsenal`, `safetensors`, `Pillow`, `trimesh`, `scikit-image`, `PyMCubes` y `scipy`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. Dependen del chip, de `num_inference_steps` y de `octree_resolution`; no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dgrauet/hunyuan3d-2.1-mlx | Difusion image-to-3D (forma + textura) | no disponible (repo 19 GB) | no aplica | tencent-hunyuan-community | Hugging Face, MLX |
| tencent/Hunyuan3D-2.1 | Difusion image-to-3D (forma + textura) | no disponible | no aplica | tencent-hunyuan-community | Hugging Face, CUDA |
| Otros modelos image-to-3D de la misma categoria (p. ej. Trellis, TripoSR, Stable Fast 3D) | Difusion / feed-forward 3D | no disponible en la informacion proporcionada | no aplica | varian segun modelo | varian segun modelo |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; no se han publicado metricas en esta model card.

## Limitaciones y advertencias

- La conversion a MLX es no oficial y realizada por un tercero; no hay garantia de paridad numerica exacta con los pesos originales de Tencent.
- La licencia tencent-hunyuan-community impone restricciones de uso; es imprescindible revisar el texto completo (enlace en el repositorio upstream) antes de cualquier uso comercial. Los pesos aqui publicados son una obra derivada y heredan esos terminos.
- Al ser un modelo generativo de 3D, puede producir geometrias con artefactos, agujeros, topologia no manifold o texturas inconsistentes; requiere validacion y, a menudo, retoque manual.
- La calidad depende fuertemente de la imagen de entrada: fotos con oclusiones, iluminacion dura o fondos complejos degradan el resultado.
- El texturizado puede presentar costuras visibles o proyecciones incorrectas en zonas no visibles en la imagen original.
- No procesa texto ni instrucciones en lenguaje natural; no debe presentarse como un modelo conversacional.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni sobre su composicion, lo que limita la evaluacion de riesgos.
- El rendimiento en Apple Silicon depende de la memoria unificada disponible; en equipos con poca RAM el pipeline puede fallar por falta de memoria.
- No hay benchmarks publicados para esta conversion, por lo que no se puede afirmar su equivalencia de calidad frente al modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dgrauet/hunyuan3d-2.1-mlx
- Codigo de la conversion MLX: https://github.com/dgrauet/Hunyuan3D-2.1-mlx
- Herramienta de conversion mlx-forge: https://github.com/dgrauet/mlx-forge
- Modelo original: https://huggingface.co/tencent/Hunyuan3D-2.1
- Paper: https://arxiv.org/pdf/2506.15442
- Licencia upstream: https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1/blob/main/LICENSE
