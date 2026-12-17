# jacksonzky/PAR-7B

## Resumen

PAR-7B (Propose and Rectify) es un modelo multimodal de 7B parametros desarrollado por Keyang Zhang y colaboradores (repositorio `jacksonzky`) para la deteccion y localizacion a nivel de pixel de manipulaciones en imagenes. Se construye sobre dos modelos base: el backbone multimodal LLaVA-1.5-7B y el modelo de segmentacion LISA-7B-v1-explanatory, e integra SAM ViT-H y CLIP ViT-L/14 como componentes de vision.

Su propuesta tecnica es un paradigma en dos etapas: una fase de propuesta en la que el MLLM genera un juicio de manipulacion mediante un token `[CLS]` y una embedding de localizacion preliminar `[SEG]`, seguida de una fase de rectificacion en la que una rama forense multiescala (SRM, Sobel, Bayar y Noiseprint++) valida y refina la propuesta e inyecta evidencia forense en las embeddings de SAM ViT-H para obtener la mascara final.

Es relevante porque aborda un problema de forensics de imagen donde los MLLM genericos tienen un rendimiento pobre (localizacion precisa de zonas manipuladas), y lo hace con un unico checkpoint fusionado en `bfloat16` entrenado sobre CASIAv2 con aumento self-blended. Su licencia restringe el uso a investigacion academica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLLM multimodal (LLaVA-1.5-7B) + rama de segmentacion LISA + SAM ViT-H + rama forense multiescala (SRM, Sobel, Bayar, Noiseprint++) |
| Parametros totales | 7.483.961.089 (metadatos del Hub; incluye backbone 7B y componentes de vision) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en `bfloat16`) |
| Idiomas soportados | no disponibles |
| Licencia | llama2-community-and-research-only (uso estricto en investigacion academica; hereda terminos de LLaVA, LISA, LLaMA-2 Community License y SAM Apache-2.0) |
| Formato de pesos | safetensors (repo de 15.0 GB, `bfloat16`) |

## Arquitectura y entrenamiento

PAR-7B sigue un diseno de dos etapas. En la etapa de propuesta, un MLLM de 7B adaptado a forensics (derivado de LLaVA-1.5-7B, con `vocab_size=32005` y tokens especiales `[SEG]` y `[CLS]`) emite un juicio binario de manipulacion y una embedding de localizacion preliminar. En la etapa de rectificacion, una rama forense multiescala extrae senales de ruido y artefactos de manipulacion mediante filtros SRM, Sobel, Bayar y Noiseprint++; esas senales validan la propuesta y se inyectan en las embeddings de SAM ViT-H para delinear la mascara final a nivel de pixel.

El checkpoint publicado es un LoRA fusionado (`r=8, alpha=16`) en `bfloat16` e incluye el backbone MLLM, el encoder de imagen de SAM ViT-H, el prompt encoder, el mask decoder afinado, las capas de proyeccion `text_hidden_fcs` y la `forensics_branch`. La torre de vision CLIP (`openai/clip-vit-large-patch14`) no se duplica en los shards y se carga en tiempo de ejecucion. El entrenamiento se realizo unicamente sobre CASIAv2 con aumento self-blended; no se detalla el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Deteccion de manipulacion de imagen a nivel de imagen (juicio binario mediante token `[CLS]`).
- Localizacion de manipulacion a nivel de pixel mediante mascara generada con SAM ViT-H y refinada por la rama forense.
- Razonamiento multimodal sobre imagen y texto (heredado de LLaVA-1.5-7B).
- Extraccion de evidencia forense mediante filtros de ruido y artefactos (SRM, Sobel, Bayar, Noiseprint++).
- Segmentacion guiada por prompt `[SEG]` (herencia de LISA).
- No se documenta soporte de tool calling, function calling, modo thinking ni agentes multi-paso.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Verificacion de autenticidad de imagenes periodisticas: el modelo emite un juicio de manipulacion y una mascara de las zonas alteradas, util para triaje previo a revision humana en redacciones.
- Peritaje forense academico: como baseline reproducible en investigacion sobre localizacion de manipulaciones, comparando Pixel F1 e IoU frente a otros metodos sobre CASIAv1+, NIST16, Columbia, COVER, IMD2020, In-the-Wild, Korus, Carvalho, IFC y DEF-12k.
- Analisis de imagenes en redes sociales: deteccion de recortes o ediciones sospechosas en publicaciones virales, con localizacion de la region manipulada para priorizar casos.
- Evaluacion de pipelines de autenticacion documental: uso del juicio `[CLS]` y la mascara `[SEG]` como senal adicional en sistemas de verificacion de documentos escaneados.
- Investigacion en forensics multimodal: estudio de la combinacion de senales forenses clasicas (Noiseprint++, SRM) con MLLM y SAM, y ablaciones sobre la rama de rectificacion.
- Generacion de datasets anotados: uso de las mascaras predichas para preetiquetar imagenes manipuladas en la construccion de nuevos conjuntos de entrenamiento.

## Benchmarks y rendimiento

Resultados zero-shot sobre 10 benchmarks no vistos, entrenado solo con CASIAv2 y con umbral de pixel fijo 0.5 (datos de la model card):

| Dataset | Pixel F1 | Pixel IoU (gIoU) | Image Detection F1 |
|---|---:|---:|---:|
| CASIAv1+ | 0.555 | 0.490 | 0.811 |
| NIST16 | 0.565 | 0.474 | 0.806 |
| Columbia | 0.754 | 0.663 | 0.788 |
| COVER | 0.385 | 0.298 | 0.650 |
| IMD2020 | 0.488 | 0.401 | 0.971 |
| In-the-Wild | 0.559 | 0.459 | 0.963 |
| Korus | 0.253 | 0.193 | 0.873 |
| Carvalho | 0.332 | 0.261 | 0.833 |
| IFC | 0.145 | 0.113 | 0.609 |
| DEF-12k | 0.194 | 0.155 | 0.784 |
| **Media** | **0.423** | **0.351** | **0.809** |

No se han publicado en la informacion disponible resultados de benchmarks estandar de MLLM (MMLU, HumanEval, GSM8K, etc.) ni comparativas numericas con otros metodos.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 15-17 GB solo para los pesos, mas activaciones y la torre CLIP ViT-L/14 cargada en tiempo de ejecucion; en la practica se recomienda al menos 24 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia en `bfloat16`; en GPUs con menos VRAM seria necesario cuantizar, aunque no se documentan formatos de cuantizacion.
- No se garantiza su funcionamiento en GPU de consumo con 16 GB o menos sin cuantizacion adicional.
- Opciones de despliegue: carga directa con `PARForCausalLM.from_pretrained` desde el repositorio `JacksonZKY/Propose-Rectify` en `bfloat16`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Dependencias de inferencia: `openai/clip-vit-large-patch14` y un mapa residual de `Noiseprint++` junto a la imagen RGB de entrada.

## Comparativa con modelos similares

No se dispone de comparativas numericas publicadas en la informacion proporcionada. Como referencias de la misma categoria (MLLM para localizacion de manipulaciones o segmentacion guiada por MLLM) se pueden citar los modelos base y heredados:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PAR-7B | 7.48B | no disponible | Localizacion de manipulaciones | LLaMA-2 Community (solo investigacion) | Hugging Face (`jacksonzky/PAR-7B`) |
| LLaVA-1.5-7B | ~7B | no disponible | MLLM general | LLaMA-2 Community | Hugging Face (`liuhaotian/llava-v1.5-7b`) |
| LISA-7B-v1-explanatory | ~7B | no disponible | Segmentacion guiada por MLLM | no disponible | Hugging Face (`xinlai/LISA-7B-v1-explanatory`) |

No se han encontrado en la informacion disponible otros modelos comparables especificos de localizacion de manipulaciones.

## Limitaciones y advertencias

- Licencia restringida: `llama2-community-and-research-only`; el checkpoint se publica estrictamente para investigacion academica y no debe usarse en produccion comercial sin revisar los terminos de LLaVA, LISA, LLaMA-2 Community License y SAM (Apache-2.0).
- Rendimiento desigual entre datasets: Pixel F1 cae a 0.145 en IFC, 0.194 en DEF-12k y 0.253 en Korus, lo que indica baja generalizacion en algunos dominios.
- Entrenado solo con CASIAv2 y aumento self-blended; el rendimiento zero-shot en dominios no vistos puede degradarse.
- Riesgo de alucinacion en el juicio binario y en la mascara, especialmente en imagenes con texturas complejas o manipulaciones muy localizadas.
- Requiere dos entradas adicionales en inferencia: mapa residual de `Noiseprint++` y la torre CLIP ViT-L/14; no es un modelo autonomo de un solo archivo.
- Advertencia de carga: no re-ejecutar `initialize_par_modules()` ni envolver el modelo en un nuevo adaptador LoRA al cargar el checkpoint fusionado, ya que se sobrescribirian los pesos preentrenados de `forensics_branch` y `text_hidden_fcs`.
- Idiomas soportados no documentados; el uso principal es en ingles por herencia de LLaVA.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/jacksonzky/PAR-7B
- Paper (arXiv): https://arxiv.org/abs/2508.17976
- Repositorio de codigo: https://github.com/JacksonZKY/Propose-Rectify
- Modelo base LLaVA-1.5-7B: https://huggingface.co/liuhaotian/llava-v1.5-7b
- Modelo base LISA-7B-v1-explanatory: https://huggingface.co/xinlai/LISA-7B-v1-explanatory
- Repositorio LLaVA: https://github.com/haotian-liu/LLaVA
- Repositorio LISA: https://github.com/dvlab-research/LISA
- Repositorio SAM: https://github.com/facebookresearch/segment-anything
- Torre CLIP: https://huggingface.co/openai/clip-vit-large-patch14
