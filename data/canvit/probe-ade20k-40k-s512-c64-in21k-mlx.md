# canvit/probe-ade20k-40k-s512-c64-in21k-mlx

## Resumen

`canvit/probe-ade20k-40k-s512-c64-in21k-mlx` es una sonda (probe) de segmentacion semantica lineal para ADE20K, publicada en el formato de checkpoint de la libreria `canvit-mlx`. No es un modelo autonomo: se carga junto al checkpoint base de CanViT (Canvas Vision Transformer) y anade una cabeza de clasificacion de 150 clases sobre las representaciones del canvas del modelo principal. Lo desarrolla el equipo de CanViT (Berreby, Du, Durand y Krishna), presentado en NeurIPS 2026.

CanViT es un modelo fundacional de vision activa: observa una escena mediante una secuencia de vistazos (glimpses) de 128 px y acumula la informacion en un canvas de 64 x 64 celdas, en lugar de procesar la imagen completa de una vez. Esta sonda concreta evalua y explota esas representaciones para segmentacion semantica densa sobre escenas de 512 px, con 150 clases del dataset ADE20K.

La relevancia de esta publicacion es practica: permite reproducir la evaluacion de segmentacion del paper en hardware Apple Silicon mediante MLX, y sirve como ejemplo de como adaptar un modelo de vision activa a una tarea densa sin reentrenar el backbone. El checkpoint es un artefacto de evaluacion (linear probe), no un modelo generativo ni un segmentador de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal de segmentacion sobre Vision Transformer con canvas (CanViT, active-vision) |
| Parametros totales | 159.894 (solo la sonda; el backbone CanViT se carga aparte) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; geometria de 512 px de escena, vistazos de 128 px y canvas de 64 x 64) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT (el backbone CanViT deriva de DINOv3, con su propia licencia) |
| Formato de pesos | safetensors (formato de checkpoint `canvit-mlx`) |

## Arquitectura y entrenamiento

La sonda es una `SegmentationProbe` de tipo lineal que proyecta las features del canvas de CanViT a 150 clases de ADE20K. El backbone CanViT es un Vision Transformer de vision activa: recibe vistazos de 128 px muestreados en posiciones arbitrarias de la escena, los codifica con un ViT (variante B/16, segun el nombre del checkpoint base `canvitb16`) y actualiza un estado persistente de 64 x 64 celdas que representa la escena completa. La inferencia puede hacerse con un unico vistazo de escena completa (`Viewpoint.full_scene`) o con una secuencia de vistazos parciales.

El entrenamiento de la sonda es un linear probe sobre ADE20K con escenas de 512 px, 40.000 pasos de entrenamiento (segun el identificador `40k`) y un canvas de 64 x 64. El backbone CanViT se preentrena por destilacion desde DINOv3, lo que explica que la licencia MIT de la sonda herede la restriccion de la licencia DINOv3 para el modelo base. No se dispone de informacion sobre composicion exacta del dataset, aumento de datos ni hiperparametros del probe en la informacion proporcionada.

## Capacidades

- Segmentacion semantica densa de 150 clases sobre escenas de 512 px, con salida de logits de forma `[batch, 64, 64, 150]`.
- Procesamiento por vistazos: admite vistazos parciales y actualizacion incremental de un estado de canvas, lo que habilita vision activa y selectiva.
- Evaluacion de representaciones: sirve como linear probe para medir la calidad de las features de CanViT en tareas densas.
- Ejecucion en Apple Silicon mediante MLX (`canvit-mlx`).
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto ni capacidades multilingues: es un modelo puramente visual y discriminativo.
- No dispone de modo thinking, vision generativa, audio ni entrada de lenguaje.

## Casos de uso

- Evaluacion de modelos fundacionales de vision: usar la sonda para reproducir la metrica de segmentacion del paper CanViT sobre ADE20K y comparar variantes del backbone con un protocolo fijo.
- Investigacion en vision activa: medir como cambia la calidad de segmentacion cuando el canvas se construye con vistazos parciales en lugar de la escena completa, cuantificando la perdida por muestreo selectivo.
- Prototipado en macOS: desplegar segmentacion semantica de 150 clases en un Mac con MLX sin GPU dedicada, aprovechando el backend unificado de Apple Silicon.
- Segmentacion de interiores y escenas: ADE20K cubre clases de interior y exterior (muebles, superficies, vegetacion), util para anotacion asistida de imagenes en pipelines de etiquetado.
- Generacion de mascaras para post-procesado: producir mapas de clases a 64 x 64 para tareas de edicion de imagen, inpainting o composicion donde no se requiere resolucion de pixel.
- Referencia para destilacion y adaptacion: servir de ejemplo de linear probe sobre un backbone con canvas para equipos que quieran adaptar CanViT a otras taxonomias o datasets densos.
- Docencia y reproduccion: ejemplo minimo y autocontenido de carga de un probe junto a un backbone en MLX, con codigo de inferencia de pocas lineas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. La sonda tiene 159.894 parametros (menos de 1 MB en fp32), pero el consumo dominante lo marca el backbone CanViT B/16, cuyos pesos no se detallan.
- GPU recomendadas: no disponible. El checkpoint esta empaquetado para MLX, por lo que el entorno objetivo es Apple Silicon (serie M) con memoria unificada.
- Cabe en GPU consumer: previsiblemente si para el backbone B/16 en precision completa en GPUs con 8-16 GB, pero no hay cifras confirmadas en la informacion disponible.
- Opciones de despliegue: libreria `canvit-mlx` (instalacion con `uv add canvit-mlx`); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / geometria | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| probe-ade20k-40k-s512-c64-in21k-mlx (este) | 159.894 (sonda) + backbone CanViT | Escena 512 px, canvas 64 x 64 | Segmentacion ADE20K, 150 clases | MIT (backbone con licencia DINOv3) | Hugging Face, MLX |
| CanViT backbone (`canvitb16-...-mlx`) | no disponible | Escena 512 px, vistazos 128 px | Representaciones visuales generales | Licencia DINOv3 | Hugging Face, MLX |
| DINOv3 (ViT-B/16) | no disponible en la informacion | Parches densos sobre imagen completa | Features visuales, linear probes | Licencia DINOv3 | GitHub / Hugging Face |

La comparativa con segmentadores dedicados (por ejemplo, cabezas tipo UperNet sobre backbones ViT) no esta disponible en la informacion proporcionada. La diferencia conceptual clave frente a un ViT estandar es el mecanismo de canvas y vistazos, que permite construir la representacion de forma incremental.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar el backbone CanViT por separado; usarlo solo no produce resultados.
- Resolucion de salida limitada: los logits son de 64 x 64 para escenas de 512 px (8 px por celda), insuficiente para segmentacion de alta resolucion o bordes finos.
- Taxonomia fija de 150 clases de ADE20K; no generaliza a clases fuera de ese vocabulario.
- Entrenado como linear probe: su rendimiento esta acotado por la calidad de las features del backbone y no incorpora refinamiento multi-escala.
- Riesgo de sesgo heredado de ADE20K y de DINOv3: distribucion de escenas sesgada hacia interiores y entornos comunes en el dataset.
- Riesgo de falsos positivos en clases poco representadas o en dominios visuales alejados del entrenamiento; no hay calibracion documentada.
- Restriccion de licencia: aunque la sonda es MIT, el backbone CanViT deriva de DINOv3 y queda sujeto a la DINOv3 License, que puede imponer condiciones al uso comercial del conjunto.
- Dependencia de MLX: no hay pesos en formato PyTorch ni GGUF publicados en la informacion disponible, lo que limita el despliegue fuera de Apple Silicon.
- Modelo de investigacion con 67 descargas y 0 likes: ecosistema pequeno, poca validacion externa y sin garantias de mantenimiento.
- Sin soporte de texto, agentes ni tool calling: no debe plantearse como sustituto de un LLM en pipelines multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/canvit/probe-ade20k-40k-s512-c64-in21k-mlx
- Modelo base (formato original): https://huggingface.co/canvit/probe-ade20k-40k-s512-c64-in21k
- Checkpoint CanViT asociado: https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02-mlx
- Paper (NeurIPS 2026, OpenReview): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Codigo: https://github.com/m2b3/CanViT
- Pagina del proyecto: https://m2b3.github.io/CanViT/
- Todos los checkpoints: https://huggingface.co/canvit
- DINOv3 (modelo del que se destila el backbone): https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
