# AbstractPhil/clip-vitb-mini-distilled

## Resumen

clip-vitb-mini-distilled es un codificador de imagenes ViT de 8,66 millones de parametros desarrollado por AbstractPhil, que produce embeddings de 512 dimensiones compatibles con la torre de texto de CLIP-B/16 LAION-2B. Se trata de un modelo de destilacion de conocimiento disenado para reducir el coste computacional del tower visual de CLIP manteniendo la compatibilidad con el espacio de embeddings del modelo profesor, lo que permite reutilizar texto y pipeline de CLIP original.

El checkpoint principal se destilo sobre CC12M (10.968.539 imagenes) contra la consensus generalizada de Procrustes de cinco profesores CLIP, nunca contra el profesor de despliegue. Incluye una rotacion ortogonal congelada de 512x512 que mapea sus salidas al marco del profesor de despliegue (LAION-B/16), donde supera al estudiante destilado directamente contra ese profesor en todas las metricas evaluadas.

Es relevante ahora porque demuestra que la destilacion por consenso con correccion de marco puede superar a la destilacion directa con un 10 por ciento de los parametros del tower visual original, abriendo la puerta a codificadores visuales de muy bajo coste compatibles con ecosistemas CLIP existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT con readout de token CLS y cabeza de proyeccion lineal |
| Parametros totales | 8.664.752 (8.541.360 tronco + 123.392 cabeza) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada 160x160 px) |
| Tipos de cuantizacion | no disponible (pesos safetensors fp32/fp16 segun uso) |
| Idiomas soportados | no disponible (modelo de imagen; texto asociado via CLIP-B/16 LAION-2B) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (mas checkpoints .pt crudos en el repo) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de 12 capas, hidden size 240, 4 cabezas de atencion y parches de 16x16 sobre entradas de 160x160 pixeles. La lectura se realiza mediante token CLS y una cabeza de proyeccion lineal que produce embeddings de 512 dimensiones en el espacio de proyeccion del profesor de despliegue. Incluye un buffer de rotacion ortogonal 512x512 congelado, ajustado a posteriori sobre 2.500 pares de COCO-val mediante Procrustes ortogonal en fp64, que mapea el marco de consenso al marco LAION-B/16.

El entrenamiento se realizo sobre CC12M (10.968.539 imagenes) con 88.000 pasos. El objetivo principal es destilacion por consenso: la diana es la media corriente de Procrustes generalizada de cinco profesores CLIP, no un profesor individual. El repo incluye 18 finales de CC12M (variantes InfoNCE, feature-MSE, SigLIP-pairwise, affinity-KL, consensus pure-MSE, consensus composite y variantes de bateria gradient-operator/spread/verbatim, ambas semillas) y 24 finales de generacion uno sobre COCO (8.000 pasos). El preprocesado es borde corto a 182 con bicubica, recorte central a 160 y normalizacion CLIP mean/std. Se documenta una nota sobre la ruta de evaluacion: los numeros publicados usan pipeline tensor-bicubic (interpolar a 160 px, normalizacion CLIP), y en entradas de 32 px la ruta CLIPImageProcessor da 0.5545 frente a 0.5708 zero-shot con los mismos pesos.

## Capacidades

- Extraccion de caracteristicas de imagen: genera embeddings L2-normalizados de 512 dimensiones compatibles con la torre de texto de CLIP-B/16 LAION-2B.
- Recuperacion imagen-texto: permite busqueda cross-modal reutilizando el text tower de CLIP.
- Clasificacion zero-shot: evaluado en CIFAR-10 y CIFAR-100 con resultados publicados.
- Destilacion y ajuste fino: el repo incluye codigo de entrenamiento, objetivos y constructor de dianas de consenso para reproducir o adaptar el modelo.
- Rotacion de marco configurable: `apply_rotation=True` por defecto para el marco de despliegue; `apply_rotation=False` para el marco de consenso crudo.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un codificador de imagen.
- Capacidades multilingues: no aplicables directamente; dependen del text tower de CLIP asociado.

## Casos de uso

- Busqueda visual y recuperacion imagen-texto: el modelo genera embeddings compatibles con el text tower de CLIP-B/16 LAION-2B, por lo que se puede indexar un catalogo de imagenes y consultar por texto sin reentrenar el codificador de texto.
- Clasificacion zero-shot de imagenes: adecuado para prototipado rapido en dominios sin datos etiquetados, usando prompts de texto y similitud coseno; los resultados publicados en CIFAR-10 (.5708) y CIFAR-100 (.2487) orientan sobre el rendimiento esperado.
- Filtrado y moderacion de contenido visual a gran escala: al tener solo 8,66 M de parametros, permite procesar lotes masivos en CPU o GPU de gama baja con coste energetico reducido.
- Sistemas de recomendacion visual: los embeddings de 512 dimensiones sirven como representacion compacta para similitud entre items en motores de recomendacion.
- Preprocesado en pipelines multimodales: puede sustituir al tower visual de CLIP-B/16 en pipelines existentes cuando el coste del encoder original es prohibitivo, manteniendo compatibilidad de espacio de embeddings.
- Investigacion en destilacion: el repo incluye 18 finales de CC12M, 24 de COCO, snapshots intermedios, ledgers y codigo de entrenamiento, lo que permite estudiar objetivos de destilacion y estrategias de consenso.
- Deteccion de duplicados y deduplicacion de datasets de imagen: embeddings normalizados para agrupar imagenes visualmente similares a bajo coste.

## Benchmarks y rendimiento

Resultados publicados en la model card (campeon rotado frente a estudiante destilado directamente contra el profesor de despliegue, CC12M, semilla 0 / semilla 1):

| Metrica | Consensus composite + rotacion | InfoNCE vs profesor de despliegue | Profesor | Suelo aleatorio |
|---|---|---|---|---|
| Zero-shot CIFAR-10 | .5412 / .5708 | .5208 / .4979 | .946 | .0996 |
| Zero-shot CIFAR-100 | .2210 / .2487 | .1958 / .2092 | .759 | .0068 |
| COCO R@1 (i->t), mitad held-out | .1744 / .1728 | .1668 / .1664 | .4868 | .0004 |
| COCO R@5, mitad held-out | .3940 / .4104 | .3852 / .3908 | .7472 | .0020 |

Nota de la model card: las filas de COCO se corrigieron el 2026-10-08 para puntuar solo las 2.500 imagenes no usadas en el ajuste de la rotacion (galeria de 2.500 imagenes), por lo que no son comparables con cifras de 5.000 imagenes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (8,66 M de parametros, aproximadamente 35 MB de pesos) mas memoria para activaciones de lotes de imagenes 160x160.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 y H100. En CPU es viable para lotes moderados.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers con `trust_remote_code=True` (AutoModel + AutoImageProcessor); el repo incluye `loader.py` sin dependencias para checkpoints crudos. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son frameworks orientados a LLM).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clip-vitb-mini-distilled | 8,66 M | 160x160 px | CIFAR-10 zero-shot .5708 | apache-2.0 | Hugging Face |
| CLIP ViT-B/16 LAION-2B (profesor) | ~86 M (tower visual) | 224x224 px | CIFAR-10 zero-shot .946 | open (LAION) | Hugging Face |
| CLIP ViT-B/32 | ~88 M (tower visual) | 224x224 px | no disponible en la informacion | open | Hugging Face |

La comparativa con alternativas de tamano similar (por ejemplo, MobileCLIP o TinyCLIP) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento muy inferior al profesor: .5708 frente a .946 en CIFAR-10 zero-shot y .2487 frente a .759 en CIFAR-100, por lo que no sustituye al modelo completo en tareas de alta exigencia.
- Recuperacion imagen-texto limitada: R@1 de .1744 frente a .4868 del profesor en COCO held-out.
- La rotacion de marco se ajusto sobre 2.500 pares de COCO-val; las evaluaciones corregidas excluyen esas imagenes para evitar fuga de datos, pero conviene tenerlo en cuenta al comparar cifras.
- Dependencia de la ruta de preprocesado: en imagenes muy pequenas (32 px) la ruta CLIPImageProcessor degrada el resultado (.5545 frente a .5708); verificar con la ruta tensor-bicubic.
- No es un modelo generativo ni conversacional: no soporta tool calling, agentes ni razonamiento multi-paso.
- Idiomas: no disponible; el comportamiento multilingue depende del text tower de CLIP asociado, no del encoder visual.
- Licencia apache-2.0 permite uso comercial, pero el modelo se distribuye con codigo custom (`trust_remote_code=True`), lo que implica ejecutar codigo del autor.
- Sesgos: no documentados en la informacion proporcionada; al derivar de profesores CLIP entrenados sobre datos web, es esperable heredar sesgos de esos datos, aunque no se cuantifican.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/clip-vitb-mini-distilled
- Profesor de despliegue (CLIP-B/16 LAION-2B): https://huggingface.co/laion/CLIP-ViT-B-16-laion2B-s34B-b88K
- Paper CLIP (arxiv:2103.00020): https://arxiv.org/abs/2103.00020
- Paper InfoNCE/CPC (arxiv:1807.03748): https://arxiv.org/abs/1807.03748
- Paper SigLIP (arxiv:2303.15343): https://arxiv.org/abs/2303.15343
- Paper Procrustes/alineamiento de representaciones (arxiv:2102.08981): https://arxiv.org/abs/2102.08981
- Referencias adicionales citadas en tags (arxiv:2307.12732, arxiv:2309.12314, arxiv:2212.07143): disponibles en arxiv.org
- Informe de campana en el repo: `article_cc12m_distillation.md`
- Guia de reproduccion: `train/TRAINING.md`
