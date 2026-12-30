# Amr-185/sapiens2-pretrain-1b-4k

## Resumen

Sapiens2-1B-4K es un backbone de Vision Transformer (ViT) de 1,607 mil millones de parámetros desarrollado por Meta, perteneciente a la familia Sapiens2, orientada a visión centrada en el ser humano. Este repositorio concreto contiene el checkpoint preentrenado a resolución 4K (4096 × 3072, H × W) con un front-end de window tokenizer que mantiene un número tratable de tokens, produciendo características densas por patch directamente sobre entradas de 4K.

El modelo resuelve el problema de la extracción de características de alta resolución para tareas human-centric como estimación de pose, segmentación de partes del cuerpo, normales de superficie y pointmaps, donde los backbones estándar a 224 o 1024 píxeles pierden detalle anatómico. Se preentrena sobre 1.000 millones de imágenes de personas y se publica como inicialización para fine-tuning de cabezas específicas o para investigación en visión de alta resolución.

Es relevante ahora porque ofrece, en un único checkpoint safetensors de 6,7 GB, un backbone con RoPE, GQA, SwiGLU, RMSNorm y QK-norm que procesa 4K sin degradar la arquitectura a parches groseros. La licencia es la Sapiens2 License (no abierta estándar), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sapiens2 ViT (RoPE, GQA, SwiGLU, RMSNorm, QK-norm) + window tokenizer |
| Parametros totales | 1.607 B (backbone; 1,607 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen de 4096 × 3072 (H × W), patch size 16, window size 4 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo visual, no textual) |
| Licencia | Sapiens2 License (license: other, license_name: sapiens2-license) |
| Formato de pesos | safetensors (`sapiens2_1b_4k_pretrain.safetensors`) |

Specs adicionales del backbone: dimensión de embedding 1536, 40 capas, 24 cabezas de atención, patch size 16, window size 4, resolución de preentrenamiento 4096 × 3072 (H × W), datos de preentrenamiento de 1.000 millones de imágenes humanas.

## Arquitectura y entrenamiento

Sapiens2-1B-4K es un Vision Transformer con mejoras modernas de atención y normalización: Rotary Position Embeddings (RoPE), Grouped-Query Attention (GQA), activación SwiGLU, RMSNorm y QK-norm. La innovación específica de la variante 4K es un window tokenizer en la entrada que agrupa tokens en ventanas de tamaño 4, reduciendo el coste computacional de la atención a 4096 × 3072 píxeles con patch size 16, de modo que el modelo produce características densas por patch sin colapsar la resolución efectiva.

El preentrenamiento se realiza sobre 1.000 millones de imágenes de personas (dataset human-centric), con un objetivo de representación visual auto-supervisado del que la model card no detalla la función de pérdida exacta ni la composición por subconjuntos. No se reporta en la información disponible el uso de RLHF/DPO (no aplica a un backbone visual), el número exacto de tokens de entrenamiento, ni detalles de aumentos de datos o currículum de resolución. Para esta variante 4K, la instanciación exige `use_tokenizer=True` y una entrada de forma `(B, 3, 4096, 3072)`; el modelo devuelve las características densas como primer elemento de la salida (`model(x)[0]`).

## Capacidades

- Extracción de características visuales densas por patch sobre imágenes de 4096 × 3072 píxeles (H × W) en RGB, con normalización ImageNet recomendada.
- Backbone de inicialización para fine-tuning de cabezas human-centric: estimación de pose, segmentación de partes del cuerpo, normales de superficie y pointmaps (según la model card).
- Pipeline declarado `image-feature-extraction`; librería `sapiens`.
- Procesamiento de imágenes de alta resolución con window tokenizer integrado para controlar el número de tokens.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente visual de características.
- Capacidades multilingües: no disponibles (no maneja texto).
- Capacidades especiales: window tokenizer de tamaño 4 para 4K; RoPE, GQA, SwiGLU, RMSNorm y QK-norm en el backbone.

## Casos de uso

- Estimación de pose a alta resolución en entornos de producción de análisis deportivo o biomecánico: se usa el backbone con una cabeza de pose fine-tuneada, aprovechando el detalle de 4096 × 3072 para localizar articulaciones finas en sujetos grandes o en movimiento.
- Segmentación de partes del cuerpo para edición de imagen o análisis médico-estético: las características densas por patch a 4K permiten máscaras precisas de manos, cara o extremidades sin perder bordes.
- Estimación de normales de superficie y reconstrucción 3D de personas: sirve de inicialización para cabezas de normales y pointmaps en pipelines de captura volumétrica o avatares digitales.
- Investigación en visión centrada en el ser humano: uso como backbone congelado para extraer embeddings a 4K en estudios de reconocimiento de acciones o atributos de personas.
- Preprocesado en pipelines de vigilancia o análisis de multitudes: extracción de características a 4K para reidentificación o seguimiento cuando el detalle del sujeto es crítico.
- Base para fine-tuning de tareas de alta resolución en datos propios: al ser un checkpoint de preentrenamiento, se ajusta con cabezas específicas (pose, segmentación, normales, pointmaps) con presupuesto de etiquetado reducido.
- Análisis de imágenes de moda o e-commerce de alta resolución: segmentación de prendas y cuerpo a 4K para pruebas virtuales o catalogación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de tareas visuales (pose AP, mIoU, error angular de normales, etc.) para este checkpoint concreto. La tabla de la familia Sapiens2 sí aporta FLOPs por variante, pero para Sapiens2-1B-4K aparece como "—" (no informado). Cualquier cifra de rendimiento debería consultarse en el paper arXiv:2604.21681.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en safetensors ocupa 6,7 GB (pesos en aproximadamente 16 bits, ~3,2 GB nominales para 1,607 B parámetros). Con activaciones a 4096 × 3072 y patch 16 (en torno a 49.152 patches por imagen antes del window tokenizer, reducidos por ventanas de 4), la memoria de activaciones es elevada y puede superar con holgura la de los pesos.
- GPU recomendadas: H100, A100 80 GB o GPUs de gama profesional con 40-80 GB para inferencia cómoda a 4K en lote. No se dispone de datos oficiales de VRAM para esta variante 4K.
- Cabe en consumer GPU: improbable a 4096 × 3072 sin técnicas de memoria (activaciones, batch 1, checkpointing). No hay datos publicados sobre encaje en RTX 4090 (24 GB) o similares.
- Opciones de despliegue: el repositorio sapiens (pip install -e .) y la clase `Sapiens2` de `sapiens.backbones.standalone.sapiens2`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican al modelo visual en este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / contexto | FLOPs | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sapiens2-1B-4K (este) | 1.607 B | 4096 × 3072 (H × W), window size 4 | no informado | Sapiens2 License | Hugging Face (repo Amr-185, espejo del oficial facebook/sapiens2-pretrain-1b-4k) |
| Sapiens2-1B | 1.462 B | resolución estándar (no 4K) | 4.715 T | Sapiens2 License | Hugging Face (facebook/sapiens2-pretrain-1b) |
| Sapiens2-0.8B | 0.818 B | resolución estándar (no 4K) | 2.592 T | Sapiens2 License | Hugging Face (facebook/sapiens2-pretrain-0.8b) |
| Sapiens2-5B | 5.071 B | resolución estándar (no 4K) | 15.722 T | Sapiens2 License | Hugging Face (facebook/sapiens2-pretrain-5b) |

La comparativa dentro de la familia muestra que el 1B-4K añade 145 M de parámetros sobre el 1B estándar para soportar la resolución 4K mediante window tokenizer, manteniendo 1536 de embedding, 40 capas y 24 cabezas. No se dispone de comparativas con backbones externos (DINOv2, CLIP, SigLIP, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Licencia Sapiens2 License (license: other): no es una licencia abierta estándar; antes de usar en producción o comercialmente hay que revisar el texto en github.com/facebookresearch/sapiens2/blob/main/LICENSE.md.
- Modelo de solo características: no genera texto ni toma decisiones; no es un modelo de lenguaje ni un agente.
- Dependencia estricta del formato 4K: instanciar sin `use_tokenizer=True` o con otra resolución produce resultados incorrectos; la model card lo marca como obligatorio para esta variante.
- Alto coste de memoria y cómputo a 4096 × 3072; no hay datos publicados de VRAM ni latencia para planificar despliegues.
- Sesgos: entrenado sobre 1.000 millones de imágenes humanas, por lo que puede heredar sesgos demográficos, de género, edad o condiciones de captura del dataset; no se documentan análisis de sesgo en la información disponible.
- Alucinación: no aplica como en modelos generativos, pero las características densas pueden degradarse en oclusión, baja iluminación o personas de reducido tamaño dentro de la imagen 4K.
- Idiomas: no disponible; el modelo no procesa texto.
- Advertencia para producción: es un backbone de preentrenamiento y requiere cabezas específicas fine-tuneadas para tareas concretas; usarlo directamente solo tiene sentido como extractor de características.
- El repositorio listado es `Amr-185/sapiens2-pretrain-1b-4k` (0 descargas, 0 likes, creado y actualizado el mismo día); el repositorio oficial de referencia es `facebook/sapiens2-pretrain-1b-4k`. Conviene verificar procedencia de los pesos antes de usarlos.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Amr-185/sapiens2-pretrain-1b-4k
- Hugging Face (referencia oficial): https://huggingface.co/facebook/sapiens2-pretrain-1b-4k
- Colección Sapiens2: https://huggingface.co/collections/facebook/sapiens2
- Sapiens2-1B: https://huggingface.co/facebook/sapiens2-pretrain-1b
- Sapiens2-0.8B: https://huggingface.co/facebook/sapiens2-pretrain-0.8b
- Sapiens2-0.4B: https://huggingface.co/facebook/sapiens2-pretrain-0.4b
- Sapiens2-0.1B: https://huggingface.co/facebook/sapiens2-pretrain-0.1b
- Sapiens2-5B: https://huggingface.co/facebook/sapiens2-pretrain-5b
- Paper arXiv: https://arxiv.org/pdf/2604.21681
- Proyecto: https://rawalkhirodkar.github.io/sapiens2
- Código: https://github.com/facebookresearch/sapiens2
- Licencia: https://github.com/facebookresearch/sapiens2/blob/main/LICENSE.md
