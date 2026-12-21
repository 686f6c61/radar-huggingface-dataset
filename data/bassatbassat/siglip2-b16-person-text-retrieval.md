# bassatbassat/siglip2-b16-person-text-retrieval

## Resumen

`siglip2-b16-person-text-retrieval` es un modelo de recuperacion texto-persona (text-to-person retrieval) desarrollado por el usuario `bassatbassat` como parte del benchmark SHAWAF. Se trata de un fine-tune de `timm/ViT-B-16-SigLIP2` (arquitectura ViT-B/16 con torre de texto y torre de vision) especializado en localizar a una persona en video a partir de una descripcion textual, como "a woman with long hair in a red dress carrying a white bag". El modelo produce embeddings de 768 dimensiones y se distribuye en formato open_clip (safetensors FP16) y ONNX para la torre de vision.

El modelo resuelve el problema de la busqueda de personas por descripcion en galerias de tracklets de video, una tarea relevante para vigilancia, analisis forense y sistemas de re-identificacion. Segun la model card, es el modelo con mayor Rank-1 de los tres fine-tunes del benchmark SHAWAF sobre los conjuntos de video reservados (held out), con mejoras de entre +7.6 y +37.7 puntos porcentuales sobre el base zero-shot.

Su relevancia actual radica en que demuestra que un fine-tune con LoRA (rank 16) sobre un modelo SigLIP2 de tamano base puede mejorar sustancialmente la recuperacion texto-persona en video con un coste de entrenamiento modesto (14.2 GPU-horas en 2x Tesla T4), aunque su licencia es estrictamente de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 (SigLIP2) con torre de texto y torre de vision, fine-tune con LoRA rank 16 |
| Parametros totales | no disponible (modelo base ViT-B/16; repo de 2.6 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | FP16 (safetensors), FP32 (ONNX) |
| Idiomas soportados | no disponible (entrenado con datasets de descripciones en ingles, segun los datasets citados) |
| Licencia | research-only (license: other, license_name: research-only) |
| Formato de pesos | safetensors (open_clip FP16), ONNX (vision FP32), best.pt (checkpoint raw) |

## Arquitectura y entrenamiento

El modelo parte de `timm/ViT-B-16-SigLIP2`, un modelo vision-lenguaje de tipo CLIP/SigLIP con torre de vision ViT-B/16 y torre de texto, que produce embeddings de 768 dimensiones. El fine-tune se realizo con LoRA de rango 16 sobre las capas de atencion y MLP de ambas torres (fusionado en los pesos finales) mas la cabeza de proyeccion de vision. La funcion de perdida combina InfoNCE con conciencia de identidad (identity-aware InfoNCE) y SDM loss. Se entreno durante 15 epocas con batch 128 por GPU en 2x Tesla T4, learning rate 0.0002, con mejor epoca de validacion la 10 (14.2 GPU-horas).

Los datos de entrenamiento provienen exclusivamente de splits de train de AVA actions, CUHK-PEDES, HICO-DET, ICFG-PEDES, RSTPReid, SYNTH-PEDES y TVPReid; nunca se entreno con Alexandria ni GroOT. Los pesos distribuidos son un blend WiSE-FT con alpha = 0.5 (mitad fine-tune, mitad base), fijado por el protocolo para todas las familias de modelos, que conserva la mayor parte de la ganancia in-domain manteniendo robustez en video held-out. En inferencia, cada tracklet se codifica como ventanas de 8 fotogramas de recortes con letterbox, y una consulta se puntua contra su mejor ventana.

## Capacidades

- Recuperacion texto-persona en video: dado un texto descriptivo, localiza la persona correspondiente entre tracklets o recortes.
- Clasificacion zero-shot de imagenes (pipeline declarado: `zero-shot-image-classification`).
- Generacion de embeddings de 768 dimensiones para imagenes y texto, comparables por similitud coseno.
- Busqueda sobre galerias de hasta 1M de vectores con busqueda exacta top-10 en GPU FP16 (11.5 ms segun la model card).
- Soporte de inferencia en PyTorch FP16 y en ONNX Runtime (torre de vision).
- Capacidad de procesar ventanas de 8 fotogramas por tracklet para agregacion temporal.
- No dispone de generacion de texto, tool calling, agentes, vision generativa ni modo de razonamiento.

## Casos de uso

- Busqueda de personas en archivos de video de vigilancia: el modelo codifica recortes de tracklets y permite recuperar los candidatos mas probables a partir de una descripcion textual como "hombre con chaqueta negra y vaqueros azules", usando los embeddings de 768 dimensiones y la busqueda top-10 sobre la galeria.
- Analisis forense de grabaciones: dada una descripcion de un individuo (ropa, color de pelo, accesorios), el modelo puntua tracklets y reduce el espacio de busqueda manual en horas de video.
- Re-identificacion de personas entre camaras: al codificar tracklets de distintas camaras en el mismo espacio de embeddings, se pueden emparejar apariciones de la misma persona mediante similitud coseno.
- Sistemas de alerta en tiempo real: con 2.63 ms por fotograma en PyTorch FP16 (batch 32) en Tesla T4, el modelo puede procesar flujos de video a velocidad superior a tiempo real para detectar coincidencias con descripciones predefinidas.
- Indexacion y busqueda semantica de archivos audiovisuales: generacion offline de embeddings de tracklets para construir un indice vectorial consultable por texto, con la torre de texto ejecutandose solo en tiempo de consulta (7.0 ms por consulta).
- Evaluacion comparativa de modelos vision-lenguaje: el modelo sirve como referencia dentro del benchmark SHAWAF para medir el rendimiento de recuperacion texto-persona en conjuntos como RSTPReid, ICFG-PEDES o TVPReid.
- Investigacion en re-identificacion de personas: permite experimentar con tecnicas de agregacion temporal (ventanas de 8 fotogramas, promedio de embeddings) y con el compromiso entre rendimiento in-domain y generalizacion held-out.

## Benchmarks y rendimiento

Resultados del protocolo congelado `shawaf-protocol-1.0` (tracklet Rank-1, %). "Zero-shot base" es `timm/ViT-B-16-SigLIP2` antes del fine-tune, con el mismo protocolo.

| Dataset | Zero-shot base | Este modelo | Cambio |
|---|---:|---:|---:|
| Alexandria (video de campus, held out) | 72.1 | 83.7 | +11.6 |
| GroOT-MOT17 combined (held out) | 22.7 | 31.4 | +8.7 |
| GroOT-MOT17 appearance (held out) | 22.1 | 29.6 | +7.6 |
| RSTPReid test | 31.5 | 55.2 | +23.7 |
| ICFG-PEDES test | 21.9 | 43.3 | +21.5 |
| TVPReid PRID | 26.8 | 64.4 | +37.7 |
| TVPReid iLIDS | 15.3 | 40.0 | +24.7 |
| TVPReid Duke | 13.8 | 43.4 | +29.6 |

Coste de despliegue medido en Kaggle Tesla T4:

| Paso | Coste |
|---|---:|
| Torre de vision, PyTorch FP16 (batch 32) | 2.63 ms / fotograma |
| Torre de vision, PyTorch FP16 + torch.compile | 2.19 ms / fotograma |
| Torre de vision, ONNX Runtime CUDA FP32 | 10.31 ms / fotograma |
| Consulta de texto, PyTorch FP16 (batch 1) | 7.0 ms |
| Busqueda exacta top-10 sobre 1M de vectores (GPU FP16) | 11.5 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo safetensors FP16 pesa 716 MB y el ONNX FP32 de la torre de vision 354 MB, por lo que cabe holgadamente en GPUs consumer.
- GPU recomendadas: Tesla T4 (usada en los benchmarks de despliegue), cualquier GPU con soporte CUDA para PyTorch FP16 u ONNX Runtime CUDA.
- Cabe en GPU consumer: si, con los pesos FP16 de 716 MB es viable en GPUs de gama media y baja con al menos unos pocos GB de VRAM.
- Opciones de despliegue: open_clip con PyTorch (FP16), ONNX Runtime (torre de vision), torch.compile para acelerar la torre de vision.
- Latencia y throughput estimados: 2.63 ms por fotograma (batch 32, PyTorch FP16 en T4), 2.19 ms con torch.compile, 10.31 ms por fotograma en ONNX Runtime CUDA FP32, 7.0 ms por consulta de texto (batch 1), 11.5 ms para busqueda exacta top-10 sobre 1M de vectores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Rendimiento (Rank-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `siglip2-b16-person-text-retrieval` (este) | ViT-B/16, embeddings de 768 | Recuperacion texto-persona en video | Alexandria 83.7; RSTPReid 55.2; TVPReid PRID 64.4 | research-only | Hugging Face (open_clip, ONNX) |
| `timm/ViT-B-16-SigLIP2` (base zero-shot) | ViT-B/16, embeddings de 768 | Vision-lenguaje general | Alexandria 72.1; RSTPReid 31.5; TVPReid PRID 26.8 | no disponible | Hugging Face / timm |
| Otros fine-tunes SHAWAF | no disponible | Recuperacion texto-persona en video | Este modelo es el de mayor Rank-1 de los tres fine-tunes segun la model card | research-only | no disponible |

## Limitaciones y advertencias

- Licencia research-only: no esta permitido el uso comercial sin autorizacion expresa.
- La precision cae en configuraciones de camara no vistas y en consultas que describen acciones en lugar de apariencia; el Rank-1 de GroOT en modo solo-accion se mantiene en un solo digito.
- Entrenado con datasets publicos de re-identificacion y captioning de personas, lo que puede introducir sesgos demograficos y de apariencia presentes en esas fuentes.
- Riesgo de falsos positivos y negativos en recuperacion: el Rank-1 en GroOT-MOT17 combined es de 31.4, insuficiente para decisiones automatizadas de alta criticidad.
- Uso potencial para vigilancia: la model card advierte explicitamente que solo debe usarse donde las personas hayan sido informadas y sea legal, y no para identificar o rastrear individuos sin consentimiento.
- El modelo no es generativo: no produce texto ni razonamiento, solo embeddings para similitud coseno.
- El protocolo exige preprocesamiento especifico (letterbox a cuadrado, ventanas de 8 fotogramas); no aplicarlo degrada los resultados.
- El blend WiSE-FT con alpha = 0.5 sacrifica parte de la ganancia in-domain a cambio de robustez held-out; los pesos `best.pt` sin blend pueden comportarse distinto.
- Idiomas soportados no documentados; los datasets de entrenamiento citados son en ingles.

## Enlaces

- Hugging Face: https://huggingface.co/bassatbassat/siglip2-b16-person-text-retrieval
- Modelo base: https://huggingface.co/timm/ViT-B-16-SigLIP2
- GitHub del benchmark SHAWAF: https://github.com/BASSAT-BASSAT/Benchmarking-Video-Image-language-models-for-Tracklet-retrieval-
- Sitio de resultados: https://bassat-bassat.github.io/Benchmarking-Video-Image-language-models-for-Tracklet-retrieval-/site/
