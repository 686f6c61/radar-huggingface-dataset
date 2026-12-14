# Made-In-Alexandria-AI/ApexID_MiewID_Backbone

## Resumen

ApexID_MiewID_Backbone es un encoder de imágenes para re-identificación de animales (animal re-identification, Re-ID), es decir, para reconocer individuos concretos de una misma especie a partir de fotografías. Lo desarrolla el equipo Made-In-Alexandria-AI en el marco del trabajo *ApexID: Hierarchical Learning for Multi-Species Animal Re-Identification*, y se presenta como el encoder MIEW-ID v3 afinado con la pérdida jerárquica propietaria de ApexID. El modelo parte del checkpoint `conservationxlabs/miewid-msv3` y produce un embedding de 2152 dimensiones normalizado en L2, de modo que la comparación entre individuos se reduce a una similitud coseno.

Arquitecturalmente es un modelo de visión de tipo EfficientNet (la familia MIEW-ID se construye sobre esta base) con 51,08 millones de parámetros y una entrada fija de 440 × 440 píxeles RGB. No es un modelo generativo ni un LLM: su tarea es la extracción de características de imagen (pipeline `image-feature-extraction`) para ranking de galerías y agrupamiento (clustering) de individuos desconocidos.

Su relevancia actual radica en que unifica el entrenamiento multi-especie sobre un corpus curado de 132.533 imágenes y 13.348 identidades provenientes de 19 conjuntos de datos públicos de Re-ID animal, y en que, según la model card, obtiene el mAP medio más alto (32,54 %) de las catorce configuraciones comparadas en el artículo. Es, por tanto, una pieza de infraestructura para proyectos de conservación y seguimiento de fauna, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MIEW-ID v3 (familia EfficientNet, encoder de visión) |
| Parametros totales | 51,08 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 440 × 440 RGB) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precisión original) |
| Idiomas soportados | no aplica (modelo de imagen, sin capacidades de texto) |
| Licencia | other, heredada del modelo base `conservationxlabs/miewid-msv3` (sin licencia declarada en origen) |
| Formato de pesos | PyTorch state dict (`best_backbone.pt`) |
| Dimension del embedding | 2152-d, normalizado en L2 |
| Normalizacion de entrada | media (0.485, 0.456, 0.406), desviacion (0.229, 0.224, 0.225) |
| Inicializacion | `conservationxlabs/miewid-msv3`, revision `4f1d7f2b521149e5fe34bb85f377248ce9971a7d` |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un encoder convolucional de la familia MIEW-ID v3, inicializado desde el checkpoint público de Conservation X Labs y Wild Me y afinado con la pérdida jerárquica de ApexID. La salida es un vector de 2152 dimensiones que se normaliza en L2, lo que permite usar similitud coseno como métrica de distancia entre imágenes de individuos. La entrada se estandariza a 440 × 440 píxeles RGB con la normalización indicada en la tabla; la model card señala que el rendimiento es mejor cuando la imagen contiene únicamente el animal segmentado (foreground), tal y como se usó durante el entrenamiento.

El entrenamiento se realizó sobre el corpus ApexID: 132.533 imágenes curadas de 13.348 identidades extraídas de 19 conjuntos de datos públicos de re-identificación animal. La innovación técnica destacable es la pérdida jerárquica ApexID, que organiza las identidades en una jerarquía y se compara en el artículo con alternativas de metric learning como ArcFace, Dynamic ArcFace y SphereFace2. No se detallan en la información disponible el número exacto de tokens o épocas, la composición por especie del dataset ni si hubo etapas de refinamiento adicionales más allá del fine-tuning supervisado con dicha pérdida.

## Capacidades

- Extracción de características de imagen: convierte una fotografía de un animal en un embedding de 2152 dimensiones normalizado en L2.
- Re-identificación de individuos: permite hacer ranking de una galería de individuos conocidos frente a una imagen de consulta mediante similitud coseno.
- Agrupamiento (clustering) de individuos desconocidos: los embeddings permiten agrupar imágenes de animales no vistos previamente.
- Generalización multi-especie: entrenado sobre 19 datasets y 13.348 identidades de múltiples especies.
- Transferencia a categorías ausentes del entrenamiento: la model card reporta resultados en ELPephants, una categoría no presente en los datos de entrenamiento.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un modelo de visión.
- No dispone de modo de razonamiento (thinking), visión generativa, audio ni generación de texto.

## Casos de uso

- Seguimiento de poblaciones de fauna: dado un catálogo de individuos ya identificados por expertos, el encoder permite consultar nuevas fotografías de campo y recuperar los candidatos más probables por similitud coseno, reduciendo el trabajo manual de revisión.
- Monitorización de especies en peligro: en proyectos con jaguar, gorilas o elefantes, el modelo puede integrarse en un pipeline que procese imágenes de cámaras trampa y agrupe avistamientos del mismo individuo a lo largo del tiempo.
- Aceleración del etiquetado en estudios ecológicos: los embeddings permiten agrupar imágenes no etiquetadas y proponer clusters de individuos, que después un experto valida, reduciendo el coste de anotación.
- Investigación en metric learning: sirve como baseline reproducible para comparar pérdidas de re-identificación (ArcFace, SphereFace2, pérdida jerárquica) sobre un corpus multi-especie estandarizado.
- Detección de recapturas en estudios de captura-recaptura: la similitud entre embeddings puede alimentar modelos poblacionales que estiman tamaños de población a partir de encuentros repetidos.
- Verificación asistida de coincidencias: en flujos donde un biólogo revisa posibles matches, el encoder actúa como primer filtro para priorizar candidatos, siempre con validación humana posterior.
- Prototipos de aplicaciones de conservación: al ser un modelo de 51 M de parámetros y 0,2 GB, puede desplegarse en entornos con recursos limitados para pruebas de concepto de identificación de individuos.

## Benchmarks y rendimiento

Resultados de recuperación closed-set promediados sobre cuatro datasets externos (ELPephants, GCN-ID, Bristol Gorillas y datos privados de jaguar) y cinco semillas de partición disjunta por observación, en porcentaje. Todas las filas usan el backbone MIEW-ID v3.

| Modelo | Rank-1 | mAP | mINP |
|---|---:|---:|---:|
| MIEW-ID v3 preentrenado | 58,14 | 27,40 | 13,74 |
| ArcFace | 63,65 | 32,09 | 17,71 |
| Dynamic ArcFace | 62,72 | 31,51 | 17,31 |
| SphereFace2 | 63,40 | 31,89 | 17,78 |
| ApexID Hierarchical (este modelo) | 63,88 | 32,54 | 18,28 |

Transferencia a ELPephants, categoría ausente de todo el entrenamiento en Re-ID animal, en porcentaje:

| Modelo | Rank-1 | mAP |
|---|---:|---:|
| Checkpoint original MIEW-ID v3 | 14,12 | 4,82 |
| ApexID Hierarchical (este modelo) | 14,21 | 4,87 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en FP32 para un modelo de 51 M de parámetros con entrada de 440 × 440; en la práctica, el consumo dominado por activaciones es de pocos GB.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM es suficiente; se ha validado con CUDA (`torch.device("cuda")`) y también funciona en CPU para inferencia puntual.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas para lotes pequeños.
- Opciones de despliegue: el checkpoint es un state dict de PyTorch que requiere el repositorio ApexID (`apexid.data`, `apexid.evaluation.embeddings`, `apexid.utils.config`) para cargarse; no se distribuye en GGUF, ONNX ni formatos listos para llama.cpp, Ollama o TGI. Para producción habría que exportarlo a TorchScript u ONNX manualmente.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU, pero no se aportan cifras medidas.
- Almacenamiento: el repositorio ocupa 0,2 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento Re-ID | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ApexID_MiewID_Backbone (este) | 51,08 M | imagen 440 × 440 RGB | mAP 32,54 % (media 4 datasets) | other, heredada de MIEW-ID v3 | Hugging Face |
| conservationxlabs/miewid-msv3 | no disponible en la información | imagen (entrada MIEW-ID v3) | mAP 27,40 % en la misma evaluación | sin licencia declarada | Hugging Face |
| ApexID_ConvNext_Backbone | no disponible en la información | imagen | no disponible en la información | heredada del upstream | Hugging Face |
| ApexID_MegaDescriptor_Backbone | no disponible en la información | imagen | no disponible en la información | heredada del upstream | Hugging Face |

La comparación interna del artículo incluye además variantes con ArcFace, Dynamic ArcFace y SphereFace2 sobre el mismo backbone, con mAP entre 31,51 % y 32,09 %, frente al 32,54 % de este modelo. Los otros dos encoders ApexID (ConvNeXt y MegaDescriptor) forman parte de las catorce configuraciones del paper, pero sus cifras concretas no se detallan en la información disponible.

## Limitaciones y advertencias

- Rendimiento absoluto bajo en términos generales: el mAP medio de 32,54 % y el Rank-1 de 63,88 % indican que el modelo no es fiable como decisión automática; la model card recomienda verificar las coincidencias con un experto antes de actuar sobre ellas.
- Transferencia muy limitada a especies no vistas: en ELPephants el Rank-1 cae al 14,21 % y el mAP al 4,87 %, lo que refleja una generalización débil fuera de las categorías de entrenamiento.
- Dependencia de la segmentación: funciona mejor con el animal recortado en primer plano; imágenes con fondos complejos o múltiples individuos pueden degradar los embeddings.
- Resultados open-set variables según el dataset, según advierte la propia model card.
- Licencia ambigua: el código ApexID es MIT, pero los pesos derivan de `conservationxlabs/miewid-msv3`, que no declara licencia; los términos aplicables son los que fijen Conservation X Labs y Wild Me, lo que supone un riesgo para uso comercial.
- Sin datos sobre sesgos por especie, sexo, edad o condiciones de iluminación; no se han publicado análisis de equidad.
- Riesgo de falsos positivos en galerías grandes: la similitud coseno entre individuos distintos puede ser alta en especies con patrones poco discriminativos.
- No es un modelo generativo ni un LLM: no admite prompts de texto, tool calling ni razonamiento; cualquier uso fuera de extracción de características de imagen queda fuera de su alcance.
- Requiere el repositorio ApexID y su configuración YAML específica para cargar los pesos; no es plug-and-play con `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Made-In-Alexandria-AI/ApexID_MiewID_Backbone
- Modelo base: https://huggingface.co/conservationxlabs/miewid-msv3
- Dataset ApexID: https://huggingface.co/datasets/Made-In-Alexandria-AI/ApexID-Dataset
- Paper (arXiv): https://arxiv.org/abs/2611.29723
- Paper en HF Papers: https://huggingface.co/papers/2611.29723
- Pagina del proyecto: https://mia-ai-team.github.io/ApexID-Hierarchical-Learning-for-Multi-Species-Animal-Re-Identification-Official-Repo/
- Codigo: https://github.com/MIA-AI-Team/ApexID-Hierarchical-Learning-for-Multi-Species-Animal-Re-Identification-Official-Repo
- Configuracion de matching: https://github.com/MIA-AI-Team/ApexID-Hierarchical-Learning-for-Multi-Species-Animal-Re-Identification-Official-Repo/blob/main/configs/miewid_v3/apexid_hierarchical.yaml
- Encoder ConvNeXt ApexID: https://huggingface.co/Made-In-Alexandria-AI/ApexID_ConvNext_Backbone
- Encoder MegaDescriptor ApexID: https://huggingface.co/Made-In-Alexandria-AI/ApexID_MegaDescriptor_Backbone
