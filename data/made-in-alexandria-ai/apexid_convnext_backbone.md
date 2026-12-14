# Made-In-Alexandria-AI/ApexID_ConvNext_Backbone

## Resumen

ApexID_ConvNeXt_Backbone es el codificador de imagen ConvNeXt-Small del sistema ApexID, un marco de aprendizaje jerarquico para la re-identificacion de individuos de multiples especies animales. Lo desarrolla el equipo Made-In-Alexandria-AI y se publica junto al articulo arXiv 2611.29723. El modelo resuelve un problema concreto: dado un recorte segmentado de un animal, produce una representacion vectorial que permite emparejar al mismo individuo contra una galeria de imagenes conocidas o agrupar avistamientos de individuos no vistos previamente.

A diferencia de los modelos de re-identificacion de personas, el reto aqui es la heterogeneidad entre especies (elefantes, gorilas, jaguares, etc.), donde los patrones discriminativos varian drasticamente. ApexID aborda esto con una perdida jerarquica entrenada sobre un corpus de 132.533 imagenes y 13.348 identidades procedentes de 19 conjuntos de datos publicos. El codificador parte de pesos ImageNet-1k de TorchVision y se ajusta con aprendizaje metrico.

El modelo es relevante para investigadores en vision por computador y conservacion de fauna: ofrece un backbone ligero (49,45 M de parametros, 0,2 GB) con licencia MIT, embeddings L2-normalizados de 2048 dimensiones y un rendimiento Rank-1 medio del 64,89 % en cuatro conjuntos externos, superior a las alternativas de perdida (ArcFace, SphereFace2) evaluadas en el mismo articulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Small (red convolucional) |
| Parametros totales | 49,45 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 440 × 440 RGB) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch state dict, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | no aplica (modelo de imagen); no disponible en la model card |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`best_backbone.pt`) |
| Dimension del embedding | 2048-d, L2-normalizado |
| Inicializacion | ImageNet-1k de TorchVision (`ConvNeXt_Small_Weights.IMAGENET1K_V1`) |
| Normalizacion de entrada | media (0.485, 0.456, 0.406), desviacion (0.229, 0.224, 0.225) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El backbone es un ConvNeXt-Small estandar, una red convolucional pura con bloques estilo transformer (convoluciones depthwise de 7×7, LayerNorm y MLP invertida), inicializada con pesos ImageNet-1k de TorchVision. Sobre esa base se aplica un ajuste fino con la ApexID Hierarchical Loss, una perdida de aprendizaje metrico disenada para explotar la estructura taxonomica de las especies y las identidades. La salida es un vector de 2048 dimensiones normalizado en norma L2, de modo que la similitud coseno entre dos embeddings sirve directamente como medida de parecido entre individuos.

El entrenamiento utiliza el corpus ApexID: 132.533 imagenes curadas de 13.348 identidades provenientes de 19 conjuntos de datos publicos de re-identificacion animal. La model card no detalla el numero de tokens (no aplica), la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (no disponibles). La evaluacion se realiza en regimen closed-set con particiones disjuntas por observacion y cinco semillas, ademas de una prueba de transferencia a ELPephants, una categoria ausente del entrenamiento.

## Capacidades

- Extraccion de caracteristicas de imagen: convierte un recorte de animal en un embedding de 2048 dimensiones listo para comparacion por similitud coseno.
- Re-identificacion closed-set: ordena una galeria de individuos conocidos frente a una imagen de consulta.
- Agrupamiento open-set: permite clusterizar imagenes de individuos no vistos previamente.
- Generalizacion entre especies: entrenado sobre 19 conjuntos de datos de fauna, cubre una amplia variedad de especies.
- Transferencia a categorias no vistas: evaluado en ELPephants, con Rank-1 del 17,69 % y mAP del 6,63 %.
- Entrada: imagenes RGB de 440 × 440; funciona mejor con primer plano segmentado del animal.
- No soporta tool calling, agentes, texto, audio ni razonamiento multi-paso: es exclusivamente un codificador visual.

## Casos de uso

- Monitorizacion de fauna con camaras trampa: el codificador genera embeddings de cada avistamiento y permite emparejarlos contra un catalogo de individuos conocidos, facilitando el seguimiento de poblaciones sin identificacion manual.
- Conservacion de especies amenazadas: en estudios de elefantes, gorilas o jaguares, el modelo ayuda a estimar tamanos poblacionales y patrones de movimiento agrupando avistamientos del mismo individuo.
- Catalogacion automatica de bases de datos fotograficas: integrado en un pipeline de ingesta, ordena y agrupa miles de imagenes por identidad, reduciendo el trabajo de curaduria manual.
- Verificacion de individuos en programas de reintroduccion: compara una nueva imagen con la galeria historica de un ejemplar para confirmar su identidad antes de tomar decisiones de gestion.
- Investigacion en aprendizaje metrico: sirve como backbone de referencia para experimentar con perdidas jerarquicas y comparar frente a ArcFace, SphereFace2 o Dynamic ArcFace sobre el mismo corpus.
- Deteccion de recapturas en estudios de marca-recaptura: al emparejar avistamientos por similitud coseno, permite estimar tasas de recaptura y supervivencia con menor esfuerzo de campo.
- Preprocesado para modelos de segmentacion o clasificacion: sus embeddings pueden alimentar clasificadores descendentes de especie o estado de salud a partir de recortes segmentados.

## Benchmarks y rendimiento

Recuperacion closed-set promediada sobre cuatro conjuntos externos (ELPephants, GCN-ID, Bristol Gorillas y datos privados de jaguares) y cinco semillas de particion disjunta por observacion, en porcentaje. Todas las filas usan el backbone ConvNeXt-Small.

| Modelo | Rank-1 | mAP | mINP |
|---|---:|---:|---:|
| ArcFace | 62,24 | 29,54 | 14,57 |
| Dynamic ArcFace | 61,75 | 29,23 | 14,51 |
| SphereFace2 | 63,60 | 30,24 | 15,31 |
| ApexID Hierarchical (este modelo) | 64,89 | 30,84 | 15,71 |

Transferencia a ELPephants, categoria ausente de todo el entrenamiento de re-identificacion animal, en porcentaje:

| Modelo | Rank-1 | mAP |
|---|---:|---:|
| ApexID Hierarchical (este modelo) | 17,69 | 6,63 |

La pagina del proyecto incluye la comparacion completa de las catorce configuraciones, la evaluacion open-set y los mapas ScoreCAM.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en FP32 para un unico lote de 440 × 440 (49,45 M de parametros, ~0,2 GB de pesos); en FP16 o bfloat16 baja a ~0,1 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. Tambien es viable en CPU para inferencia por lotes pequenos.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2 GB de VRAM, incluidas GTX 1650, RTX 3050 o superiores.
- Opciones de despliegue: el repositorio oficial de ApexID (adaptador `ApexIDModelAdapter`), PyTorch nativo, TorchScript o exportacion a ONNX (no se publican artefactos listos para vLLM, llama.cpp u Ollama, que no aplican a un modelo de vision).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rank-1 (media 4 datasets) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ApexID ConvNeXt-Small (este) | 49,45 M | 440 × 440 RGB | 64,89 | MIT | Hugging Face |
| ApexID MiewID Backbone | no disponible | no disponible | no disponible | MIT (segun repo) | Hugging Face |
| ApexID MegaDescriptor Backbone | no disponible | no disponible | no disponible | MIT (segun repo) | Hugging Face |
| ArcFace (backbone ConvNeXt-Small) | 49,45 M | 440 × 440 RGB | 62,24 | no disponible | referencia en el paper |
| SphereFace2 (backbone ConvNeXt-Small) | 49,45 M | 440 × 440 RGB | 63,60 | no disponible | referencia en el paper |

Los otros dos codificadores ApexID (MiewID y MegaDescriptor) forman parte del mismo articulo y comparten la perdida jerarquica; la model card no detalla sus especificaciones ni sus resultados individuales en esta pagina.

## Limitaciones y advertencias

- Funciona mejor con primeros planos segmentados del animal; con fondos sin segmentar o recortes deficientes el rendimiento puede degradarse.
- Los resultados open-set varian segun el conjunto de datos y las puntuaciones absolutas en especies no vistas son bajas (17,69 % Rank-1 en ELPephants); conviene verificar los emparejamientos con un experto antes de actuar.
- Riesgo de falsos positivos en especies visualmente similares o con individuos poco discriminativos; la similitud coseno no garantiza identidad.
- No es un modelo de lenguaje ni de proposito general: no genera texto, no soporta tool calling ni agentes.
- No se han documentado sesgos especificos, pero el corpus de 19 conjuntos publicos puede sobrerrepresentar ciertas especies, regiones geograficas o condiciones de captura.
- Licencia MIT permite uso comercial, pero el dataset subyacente tiene sus propias licencias por fuente; conviene revisar la dataset card antes de reutilizar los datos.
- No se publican versiones cuantizadas, ONNX ni artefactos listos para despliegue en servidores de inferencia estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Made-In-Alexandria-AI/ApexID_ConvNext_Backbone
- Dataset ApexID: https://huggingface.co/datasets/Made-In-Alexandria-AI/ApexID-Dataset
- Pagina del proyecto: https://mia-ai-team.github.io/ApexID-Hierarchical-Learning-for-Multi-Species-Animal-Re-Identification-Official-Repo/
- Codigo: https://github.com/MIA-AI-Team/ApexID-Hierarchical-Learning-for-Multi-Species-Animal-Re-Identification-Official-Repo
- Articulo arXiv: https://arxiv.org/abs/2611.29723
- HF Papers: https://huggingface.co/papers/2611.29723
- Codificador MiewID: https://huggingface.co/Made-In-Alexandria-AI/ApexID_MiewID_Backbone
- Codificador MegaDescriptor: https://huggingface.co/Made-In-Alexandria-AI/ApexID_MegaDescriptor_Backbone
- Configuracion de emparejamiento: https://github.com/MIA-AI-Team/ApexID-Hierarchical-Learning-for-Multi-Species-Animal-Re-Identification-Official-Repo/blob/main/configs/default.yaml
