# jacksonzky/PAR-7B

## Resumen

PAR-7B (Propose and Rectify) es un modelo multimodal de 7.485.533.953 parametros desarrollado por Keyang Zhang y colaboradores, publicado en IEEE Transactions on Information Forensics and Security (2026). Implementa un paradigma en dos etapas para la deteccion de manipulacion de imagenes y su localizacion a nivel de pixel: una primera etapa de propuesta en la que un MLLM de 7B adaptado a forense genera un juicio inicial de manipulacion y una embedding de localizacion preliminar, y una segunda etapa de rectificacion en la que una rama multi-escala de pistas forenses (SRM, Sobel, Bayar y Noiseprint++) valida y refina la propuesta e inyecta evidencia forense en embeddings de SAM ViT-H para delinear la mascara final.

El modelo se construye sobre LLaVA v1.5 7B y LISA-7B-v1-explanatory, e integra SAM ViT-H y CLIP ViT-Large-Patch14. El checkpoint publicado es la fusion completa de LoRA (r=8, alpha=16) en bfloat16 y formato safetensors, entrenado sobre CASIAv2 con aumento self-blended. Su relevancia actual radica en que combina razonamiento multimodal con senales forenses de bajo nivel, un enfoque poco comun frente a los MLLM genericos, orientado a aplicaciones de verificacion de autenticidad de imagenes.

La licencia es llama2-community-and-research-only y el autor restringe explicitamente su uso a investigacion academica. El repositorio ocupa 15.0 GB y cuenta con 47 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLLM basado en LLaVA v1.5 7B (backbone Llama) + LISA + SAM ViT-H + rama forense multi-escala |
| Parametros totales | 7.485.533.953 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | llama2-community-and-research-only (uso academico exclusivamente) |
| Formato de pesos | safetensors (bfloat16, merged-LoRA) |

## Arquitectura y entrenamiento

PAR-7B sigue un diseno en dos etapas. La etapa de propuesta emplea un MLLM de 7B adaptado a forense (heredero de LLaVA v1.5 7B y LISA-7B-v1-explanatory) que produce un juicio de manipulacion mediante el token `[CLS]` (denotado `<ANL>` en el paper) y una embedding de localizacion preliminar mediante el token `[SEG]`. El vocabulario es de 32005 entradas e incluye ambos tokens especiales. La etapa de rectificacion anade una rama forense multi-escala (Forensics Rectification Branch) que extrae pistas de SRM, Sobel, Bayar y Noiseprint++, valida y refina la propuesta e inyecta esa evidencia en las embeddings de SAM ViT-H para obtener una mascara de segmentacion fina.

El checkpoint publicado integra el backbone MLLM fusionado con LoRA (r=8, alpha=16), el encoder de imagen de SAM ViT-H, el prompt encoder y el decoder de mascaras ajustado (`visual_model`), las capas de proyeccion (`text_hidden_fcs`) y la rama forense (`forensics_branch`). La torre de vision CLIP (`openai/clip-vit-large-patch14`) no se duplica en los shards y se carga en tiempo de ejecucion. El entrenamiento se realizo sobre CASIAv2 con aumento self-blended. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Deteccion de manipulacion de imagenes: emite un juicio binario de manipulacion mediante el token `[CLS]`.
- Localizacion a nivel de pixel: genera una mascara de segmentacion de la region manipulada mediante el token `[SEG]` y SAM ViT-H.
- Razonamiento multimodal: hereda las capacidades del backbone LLaVA v1.5 7B para comprension de imagen y texto.
- Integracion de pistas forenses de bajo nivel: SRM, Sobel, Bayar y Noiseprint++ como senales auxiliares en la rama de rectificacion.
- Requiere una imagen RGB y un mapa residual Noiseprint++ como entradas en inferencia.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Verificacion de autenticidad de imagenes en medios de comunicacion: el modelo puede analizar una imagen sospechosa, emitir un juicio de manipulacion y localizar las regiones alteradas mediante su mascara de segmentacion, lo que permite a un redactor o editor confirmar visualmente la zona manipulada.
- Analisis forense en investigacion academica: adecuado para experimentos sobre deteccion de manipulacion de imagenes, dado que su licencia restringe el uso a investigacion y el modelo expone tanto el juicio como la mascara.
- Auditoria de imagenes en plataformas de contenido: integrado en un pipeline de moderacion, el modelo puede marcar imagenes manipuladas y devolver la region afectada para revision humana, aprovechando la rama forense para reducir falsos positivos.
- Soporte a peritajes en contextos legales o de seguros: la localizacion pixel-level de la manipulacion aporta evidencia visual concreta sobre que parte de la imagen fue alterada, util en la documentacion de un peritaje.
- Deteccion de deepfakes y ediciones en redes sociales: el modelo puede procesar imagenes candidatas y generar una mascara de la zona manipulada, facilitando la priorizacion de casos en una cola de revision.
- Investigacion en tecnicas de rectificacion forense: el diseno Propose-Rectify y la rama multi-escala permiten estudiar el impacto de cada pista forense (SRM, Sobel, Bayar, Noiseprint++) en la calidad de la localizacion.
- Generacion de datasets etiquetados: el modelo puede usarse para pre-etiquetar imagenes manipuladas con mascaras a nivel de pixel, acelerando la construccion de conjuntos de datos forenses.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en bfloat16 ocupa 15.0 GB en disco, por lo que se requiere al menos ~16 GB de VRAM para cargar los pesos en bfloat16, mas el overhead de activaciones y de CLIP ViT-Large-Patch14 cargado en runtime.
- GPU recomendadas: A100, H100 o GPUs con 24 GB o mas de VRAM (RTX 3090, RTX 4090) para inferencia en bfloat16.
- Cabe en consumer GPU: si, en RTX 3090 o RTX 4090 (24 GB) en bfloat16; en GPUs de 16 GB es ajustado y puede requerir cuantizacion o descarga parcial, aunque no se documentan formatos cuantizados.
- Opciones de despliegue: el autor proporciona un script `inference.py` y carga en Python con `PARForCausalLM` desde el repositorio JacksonZKY/Propose-Rectify; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PAR-7B | 7.485.533.953 | no disponible | Localizacion de manipulacion de imagenes | llama2-community-and-research-only | Hugging Face (jacksonzky/PAR-7B) |
| LISA-7B-v1-explanatory | 7B (aprox.) | no disponible | Segmentacion guiada por texto | no disponible | Hugging Face (xinlai/LISA-7B-v1-explanatory) |
| LLaVA v1.5 7B | 7B (aprox.) | no disponible | Comprension multimodal generica | llama2-community | Hugging Face (liuhaotian/llava-v1.5-7b) |

PAR-7B se diferencia de LISA y LLaVA por anadir la rama forense multi-escala y la etapa de rectificacion orientada a localizacion de manipulacion, en lugar de segmentacion generica o comprension multimodal. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Uso restringido: la licencia llama2-community-and-research-only limita el uso a investigacion academica; no se permite uso comercial sin cumplir los terminos de LLaMA-2 Community License, LLaVA, LISA y SAM (Apache-2.0).
- Dependencia de entradas auxiliares: la inferencia requiere un mapa residual Noiseprint++ ademas de la imagen RGB; sin el, el modelo no puede ejecutarse segun lo documentado.
- Dependencia de pesos externos: CLIP ViT-Large-Patch14 se descarga en runtime y no esta incluido en los shards.
- Riesgo de sobreajuste al dataset de entrenamiento: entrenado unicamente sobre CASIAv2 con aumento self-blended, lo que puede limitar la generalizacion a otros tipos de manipulacion o dominios.
- Riesgo de alucinacion: como MLLM, puede generar juicios o descripciones incorrectas; la rama forense mitiga pero no elimina este riesgo.
- Idiomas soportados: no disponible; no se documenta el comportamiento multilingue.
- Longitud de contexto: no disponible; no se especifica la ventana maxima.
- No se documentan sesgos conocidos ni resultados de benchmarks que permitan evaluar su fiabilidad en produccion.
- Advertencia de carga: al cargar el checkpoint fusionado no se debe re-ejecutar `initialize_par_modules()` ni envolver el modelo en un nuevo adaptador LoRA, ya que se sobrescribirian los pesos preentrenados de `forensics_branch` y `text_hidden_fcs`.

## Enlaces

- Hugging Face: https://huggingface.co/jacksonzky/PAR-7B
- Paper (IEEE Xplore): https://ieeexplore.ieee.org/abstract/document/11456196
- Paper (arXiv): https://arxiv.org/abs/2508.17976
- Repositorio de codigo: https://github.com/JacksonZKY/Propose-Rectify
- LLaVA: https://github.com/haotian-liu/LLaVA
- LISA: https://github.com/dvlab-research/LISA
- SAM: https://github.com/facebookresearch/segment-anything
- Modelo base LLaVA v1.5 7B: https://huggingface.co/liuhaotian/llava-v1.5-7b
- Modelo base LISA-7B-v1-explanatory: https://huggingface.co/xinlai/LISA-7B-v1-explanatory
- CLIP ViT-Large-Patch14: https://huggingface.co/openai/clip-vit-large-patch14
