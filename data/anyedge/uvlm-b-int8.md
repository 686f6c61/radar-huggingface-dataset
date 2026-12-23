# AnyEdge/uVLM-b-INT8

## Resumen

μVLM-b INT8 es un modelo de visión-lenguaje (VLM) ultraligero desarrollado por AnyEdge, diseñado específicamente para generación de descripciones de imágenes (image captioning) en entornos de IA embebida y micro-NPUs (μNPUs). Con tan solo 29,0 millones de parámetros y un checkpoint INT8 de 29,69 MB, el modelo combina un codificador visual OverMod con un decodificador basado en un State Space Model (AttSSM) de tipo Mamba, lo que reduce drásticamente el coste computacional y de memoria frente a arquitecturas transformer convencionales.

El modelo se presenta junto a un paper aceptado en CVPR 2026 y está orientado a dispositivos con recursos muy limitados, donde un VLM tradicional no cabría en memoria. A pesar de su tamaño reducido, alcanza un CIDEr de 118,13 en el conjunto COCO Karpathy test con beam 5, compitiendo con baselines más grandes como ConvNeXt V2 Pico + Transformer o NeuralTalk.

Su relevancia actual radica en demostrar que es posible obtener calidad de captioning competitiva con un presupuesto de parámetros de un orden de magnitud inferior al habitual, habilitando aplicaciones de visión por computador en hardware de bajo consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OverMod (codificador visual) + AttSSM/Mamba (decodificador) |
| Parametros totales | 29,0M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (checkpoint con escalas en punto flotante y algunos tensores en mayor precision) |
| Idiomas soportados | en |
| Licencia | uvlm-research-license-1.0 |
| Formato de pesos | safetensors (checkpoint INT8 de 29,69 MB) + extension PyTorch personalizada `_uvlm.so` |

## Arquitectura y entrenamiento

μVLM-b combina dos componentes principales: un codificador visual denominado OverMod y un decodificador basado en un State Space Model (AttSSM) de inspiración Mamba. Esta elección arquitectónica sustituye la atención cuadrática de los transformers por recurrencias de estado, lo que reduce la complejidad computacional y el uso de memoria, algo crítico en micro-NPUs. El modelo procesa cuatro vistas de la imagen para generar la descripción final.

El checkpoint se distribuye cuantizado a INT8, almacenando los pesos en ese formato junto con escalas en punto flotante y algunos tensores seleccionados en mayor precisión; el runtime descomprime los pesos según sea necesario. Los detalles concretos sobre el número de tokens de entrenamiento, la composición del dataset o si se aplicó RLHF/DPO no están disponibles en la información proporcionada. El modelo se evaluó sobre el conjunto COCO Karpathy test (5.000 imágenes frente a 25.010 captions humanos) con decodificación por beam search (beam 3 y beam 5).

## Capacidades

- Generación de descripciones de imágenes (image captioning) en inglés.
- Procesamiento de múltiples vistas de una misma imagen (cuatro vistas) para enriquecer la descripción.
- Decodificación mediante beam search configurable (beam 3 y beam 5 documentados).
- Inferencia en CPU y en GPU CUDA (se recomienda BF16 para el benchmark completo).
- Ejecución mediante una extensión PyTorch personalizada (`_uvlm.so`) para Linux x86-64 con glibc y CPython 3.12.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas, código ni multimodalidad más allá de imagen-a-texto.

## Casos de uso

- Descripción automática de imágenes en dispositivos embebidos: el modelo cabe en 29,69 MB en INT8, por lo que puede desplegarse en micro-NPUs o sistemas con memoria muy limitada para etiquetar imágenes capturadas por cámaras locales sin conexión a la nube.
- Accesibilidad para personas con discapacidad visual: integrado en aplicaciones móviles o wearables, genera descripciones en inglés de escenas capturadas por la cámara en tiempo real, aprovechando la inferencia en CPU.
- Indexación y búsqueda de imágenes en archivos locales: generar captions para un repositorio de fotografías permite construir índices de texto asociados a cada imagen y habilitar búsqueda semántica básica sin infraestructura de servidor.
- Monitorización de cámaras de seguridad en el borde: el modelo puede describir eventos capturados por cámaras IP en dispositivos de bajo consumo, generando registros textuales de lo observado sin enviar vídeo a la nube.
- Automatización de metadatos en pipelines de gestión de activos digitales: generar descripciones automáticas para catálogos de imágenes en flujos de trabajo donde el coste de un VLM grande no está justificado.
- Prototipado e investigación en eficiencia de modelos: sirve como referencia reproducible (con scripts de puntuación y captions de ejemplo incluidos) para estudiar técnicas de cuantización INT8 y arquitecturas SSM aplicadas a visión-lenguaje.
- Clasificación y etiquetado asistido en datasets: generar captions preliminares sobre grandes volúmenes de imágenes en entornos con GPU modesta, que luego se revisan manualmente.

## Benchmarks y rendimiento

Resultados en COCO Karpathy test (5.000 imágenes, 25.010 captions humanos; puntuaciones escaladas por 100):

| Decodificacion | BLEU-1 | BLEU-4 | METEOR | SPICE | CIDEr |
|---|---:|---:|---:|---:|---:|
| Beam 3 | 78,33 | 36,62 | 27,38 | 20,83 | 118,00 |
| Beam 5 (por defecto) | 78,34 | 36,66 | 27,39 | 20,82 | 118,13 |

La model card menciona comparaciones cualitativas con dos baselines: ConvNeXt V2 Pico + Transformer (decodificador de dos capas, pesos INT8, beam 3) y NeuralTalk (VGG + LSTM, beam 1), pero no se proporcionan sus puntuaciones numéricas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en INT8 (checkpoint de 29,69 MB más buffers de activación), aunque no se publica una cifra exacta.
- GPU recomendadas: cualquier GPU CUDA con soporte BF16 para regenerar el benchmark completo; para inferencia puntual se documenta ejecución en CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU: la model card incluye un ejemplo de inferencia con `--device cpu`.
- Opciones de despliegue: extensión PyTorch personalizada `_uvlm.so` (Linux x86-64, glibc, CPython 3.12, probado en Ubuntu 22.04); dependencias torch 2.7.0, numpy 2.2.6, Pillow 11.2.1 y safetensors 0.8.0. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CIDEr (COCO Karpathy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| μVLM-b INT8 | 29,0M | no disponible | 118,13 (beam 5) | uvlm-research-license-1.0 | Hugging Face (repo AnyEdge/uVLM-b-INT8) |
| ConvNeXt V2 Pico + Transformer | no disponible | no disponible | no disponible | no disponible | baseline citado en la model card |
| NeuralTalk (VGG + LSTM) | no disponible | no disponible | no disponible | no disponible | público (cs.stanford.edu) |

Los baselines se mencionan únicamente de forma cualitativa en la galería de ejemplos; no se han publicado sus métricas numéricas en la información disponible.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en image captioning en inglés; no soporta otros idiomas ni tareas generativas generales.
- Licencia uvlm-research-license-1.0: es una licencia de investigación, por lo que el uso comercial puede estar restringido; debe revisarse el texto completo en el enlace de la licencia antes de cualquier despliegue productivo.
- Riesgo de alucinación inherente a modelos generativos de descripción: la model card muestra ejemplos donde el modelo confunde objetos (por ejemplo, describe una silla como mesa en el baseline, aunque μVLM también comete errores en escenas ambiguas).
- Dependencia de una extensión nativa (`_uvlm.so`) compilada para Linux x86-64 con glibc y CPython 3.12; no hay soporte documentado para Windows, macOS ni otras versiones de Python.
- El repositorio figura con 0 descargas y 0 likes, y el tamaño del repo es 0.0 GB en los metadatos de Hugging Face, lo que sugiere que los artefactos pueden no estar completamente disponibles o que el modelo es muy reciente.
- No se documentan sesgos específicos, pero al entrenarse sobre COCO (dataset mayoritariamente occidental) es esperable sesgo cultural y de vocabulario limitado a escenas comunes.
- No hay información sobre longitud de contexto, latencia ni throughput, lo que dificulta estimar su comportamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/AnyEdge/uVLM-b-INT8
- Pesos (safetensors): https://huggingface.co/AnyEdge/uVLM-b-INT8/resolve/main/uvlm-b-int8.safetensors?download=true
- Runtime (`_uvlm.so`): https://huggingface.co/AnyEdge/uVLM-b-INT8/resolve/main/_uvlm.so?download=true
- Repositorio GitHub: https://github.com/chenzj66/uVLM
- Licencia: https://huggingface.co/AnyEdge/uVLM-b-INT8/blob/main/LICENSE
- Guía de puntuación: https://huggingface.co/AnyEdge/uVLM-b-INT8/blob/main/SCORING.md
- Créditos de imágenes: https://huggingface.co/AnyEdge/uVLM-b-INT8/blob/main/CREDITS.md
- Captions beam 3: https://huggingface.co/AnyEdge/uVLM-b-INT8/blob/main/data/int8-beam3.json
- Captions beam 5: https://huggingface.co/AnyEdge/uVLM-b-INT8/blob/main/data/int8.json
- Ground truth: https://huggingface.co/AnyEdge/uVLM-b-INT8/blob/main/data/references.json
- Puntuaciones beam 3: https://huggingface.co/AnyEdge/uVLM-b-INT8/blob/main/data/scores-beam3.json
- Puntuaciones beam 5: https://huggingface.co/AnyEdge/uVLM-b-INT8/blob/main/data/scores.json
- Imágenes COCO 2014 val: https://s3.amazonaws.com/images.cocodataset.org/zips/val2014.zip
- NeuralTalk: https://cs.stanford.edu/people/karpathy/neuraltalk/
