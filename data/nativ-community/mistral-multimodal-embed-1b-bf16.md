# nativ-community/Mistral-Multimodal-Embed-1B-bf16

## Resumen

Mistral-Multimodal-Embed-1B-bf16 es una conversion nativa a MLX del modelo Mistral-Multimodal-Embed-1B (tambien conocido como Clipstral) desarrollado originalmente por Mistral AI. Se trata de un encoder multimodal disenado para proyectar texto, imagenes y video en un espacio compartido de 1.024 dimensiones, lo que permite calcular similitudes coseno entre modalidades y construir sistemas de recuperacion (retrieval) y busqueda semantica. No es un modelo generativo: no produce texto, solo embeddings.

La relevancia de esta ficha concreta radica en que es un port de la comunidad (nativ-community) que permite ejecutar el modelo sobre Apple silicon mediante MLX, sin necesidad de PyTorch ni de codigo remoto. Esto habilita el uso del modelo en portatiles y equipos Mac para tareas de feature extraction y retrieval multimodal en local.

El modelo cuenta con 1.241.620.225 parametros (aproximadamente 1,24 mil millones) y un tamano de repositorio de 2,5 GB en precision BF16. La conversion se ha validado numericamente contra la referencia FP32 original, con una concordancia coseno minima de 0,999909 en texto y de 0,996366 en imagen. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder contrastivo multimodal (mistral_contrastive) con encoder de texto, encoder de vision y encoder temporal de 4 capas con 3D RoPE |
| Parametros totales | 1.241.620.225 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (export sin cuantizar); el autor menciona que existen exports cuantizados en otros repos, pero este es BF16 |
| Idiomas soportados | Multilingue (la model card cita ejemplos en ingles, frances, polaco y chino); lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), libreria mlx-vlm |

## Arquitectura y entrenamiento

El modelo es un encoder contrastivo de tipo CLIP-like con tres componentes: un encoder de texto, un encoder de vision para imagenes y un encoder temporal de 4 capas con 3D RoPE para video. Las tres modalidades se proyectan a un espacio comun de 1.024 dimensiones donde se calculan similitudes coseno. El pooling de texto utiliza el primer token EOS, y los embeddings normalizados se emiten en FP32 incluso en exports cuantizados. La escala de logit (`logit_scale`) se mantiene en FP32.

El preprocesado de imagen por defecto preserva la relacion de aspecto, redimensiona el lado largo a 448 pixeles y redondea cada dimension a un multiplo de 28; para video se recomienda fijar el tamano a 224 pixeles y muestrear 16 frames equiespaciados. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La conversion a MLX fue validada tensor a tensor (418 tensores sin cuantizar) y con pruebas de concordancia numerica contra la referencia FP32.

## Capacidades

- Generacion de embeddings de texto multilingue en un espacio de 1.024 dimensiones.
- Generacion de embeddings de imagen para recuperacion imagen-texto.
- Generacion de embeddings de video mediante encoder temporal con 3D RoPE (soporte de 16 frames por clip).
- Recuperacion cruzada entre modalidades: texto-a-imagen, imagen-a-texto, texto-a-video.
- Calculo de similitudes coseno entre embeddings normalizados.
- Proyecciones de texto sin normalizar mediante `get_text_features(..., normalize=False)`.
- Procesamiento de imagenes de tamano variable sin padding ni atencion cruzada entre imagenes.
- Soporte de API Python para las tres modalidades; el endpoint `/v1/embeddings` cubre texto e imagen.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso (es un modelo de embeddings).

## Casos de uso

- Busqueda semantica de imagenes: indexar un catalogo de imagenes como embeddings y recuperar las mas relevantes para una consulta textual, aprovechando el espacio compartido de 1.024 dimensiones.
- Recuperacion texto-a-video: muestrear 16 frames por clip, generar el embedding de video y compararlo con consultas de texto para sistemas de busqueda en archivos audiovisuales.
- Deduplicacion y clustering multimodal: agrupar imagenes o videos visualmente similares calculando distancias coseno entre embeddings para tareas de curado de datasets.
- Sistemas de recomendacion visual: representar productos o contenido visual como vectores y encontrar articulos similares o complementarios mediante vecinos mas cercanos.
- Moderacion y clasificacion de contenido visual: usar los embeddings como features de entrada para clasificadores posteriores de imagenes o video.
- Prototipado en local sobre Apple silicon: ejecutar el encoder en un Mac con MLX para experimentar con retrieval multimodal sin GPU dedicada ni PyTorch.
- Filtrado previo en pipelines RAG multimodales: generar embeddings de imagenes adjuntas a documentos para enriquecer la recuperacion en sistemas de pregunta-respuesta sobre documentacion visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de retrieval en la informacion disponible. La model card solo reporta validaciones numericas de la conversion:

| Prueba | Resultado |
|---|---|
| Concordancia coseno minima texto (vs. referencia FP32) | 0,999909 |
| Concordancia coseno minima imagen (vs. referencia FP32) | 0,996366 |
| Concordancia coseno minima video (vs. referencia FP32) | 0,999348 |
| Error absoluto maximo en modelos FP32 CPU | 1,8e-7 |
| Tensores verificados tras conversion | 418 |

Estas cifras son comprobaciones de fidelidad numerica, no puntuaciones de rendimiento en tareas de retrieval.

## Requisitos de hardware

- VRAM estimada: al ser un modelo de 1,24 mil millones de parametros en BF16, los pesos ocupan aproximadamente 2,48 GB; la inferencia completa requiere del orden de 3 a 4 GB de memoria considerando activaciones.
- GPU recomendadas: el export esta pensado para Apple silicon con MLX (probado con MLX 0.32.5 y Transformers 5.23.0). Para la version original de Mistral AI en PyTorch se puede usar cualquier GPU con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, etc.).
- Cabe en GPU de consumo: si, en GPUs con 6 GB o mas de VRAM para la version original; en Apple silicon basta con memoria unificada suficiente.
- Opciones de despliegue: MLX-VLM (rama especifica del repositorio de Neywa-Labs, commit 87d5492e4711c2db754aa70dc11b05500a3487fb), API Python nativa y endpoint `/v1/embeddings` para texto e imagen. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este export.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Multimodal-Embed-1B-bf16 (esta ficha) | 1,24 B | No disponible | Texto, imagen, video | Apache 2.0 | MLX (Apple silicon), API Python |
| Mistral-Multimodal-Embed-1B (original) | 1,24 B | No disponible | Texto, imagen, video | Apache 2.0 | PyTorch, Hugging Face |
| CLIP ViT-L/14 | ~0,43 B | 77 tokens | Texto, imagen | MIT (segun variante) | Amplia (PyTorch, ONNX, etc.) |
| SigLIP | ~0,4-0,9 B | No disponible | Texto, imagen | Apache 2.0 (variantes) | Amplia |

La comparativa con CLIP y SigLIP es orientativa por categoria (encoders contrastivos multimodal); no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, codigo ni respuestas; solo embeddings.
- La model card advierte que las validaciones son comprobaciones numericas y de humo, no benchmarks de retrieval; el rendimiento real en recuperacion debe evaluarse con datos propios.
- Los errores en bits bajos pueden alterar el ranking en conjuntos de candidatos grandes; se recomienda comparar la calidad en el corpus de retrieval propio.
- No se han validado cargas de texto largo, video largo ni imagenes de alta resolucion.
- La lista completa de idiomas soportados no esta disponible; solo se citan ejemplos en ingles, frances, polaco y chino.
- El soporte MLX esta en una rama del repositorio y puede no estar incluido en una release de PyPI; hay que instalar un commit concreto.
- Requiere Apple silicon y MLX para este export; no es portable directamente a CUDA sin usar la version original de Mistral AI.
- Riesgo de sesgos: no documentado en la informacion disponible; al ser un encoder entrenado con datos web, puede heredar sesgos de representacion.
- Licencia Apache 2.0 permite uso comercial, pero se debe mantener la atribucion a Mistral AI y a nativ-community.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/Mistral-Multimodal-Embed-1B-bf16
- Modelo original de Mistral AI: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Revision del modelo fuente: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B/tree/4d0e936674cff0439f1727058fcf98fc15066090
- Implementacion de referencia: https://github.com/mistralai/mistral-multimodal-embed
- Repositorio MLX-VLM (rama validada): https://github.com/Neywa-Labs/mlx-vlm
- Commit de conversion: https://github.com/Neywa-Labs/mlx-vlm/commit/26c376dd9691128e080f9cc77c6154ec2a069ab0
- Fichero de conversion y errores medidos: conversion.json (en el repositorio del modelo)
- Licencia: LICENSE (en el repositorio del modelo)
