# Klarka/SEAR-DINOv3

## Resumen

SEAR-DINOv3 es un adaptador de reconocimiento de regiones en abierto (open-vocabulary) construido sobre el backbone congelado DINOv3 ViT-L/16 de Meta. Forma parte del trabajo *SEAR-VLM: Semantic Embedding for Any Region Learned with Structured MLLM Annotations* (arXiv:2612.35003, AAAI 2027), desarrollado por Klara Janouskova y colaboradores. El modelo codifica una imagen una sola vez y agrupa (pool) los tokens de parche almacenados en cache sobre una máscara o caja de consulta para producir un embedding de región que se compara con embeddings de texto.

La relevancia práctica está en que permite reconocimiento de regiones sin entrenamiento específico de clases: basta con describir la región con texto en el momento de la inferencia. El repositorio publicado contiene únicamente los pesos aprendidos durante el entrenamiento SEAR (12,74 M de parámetros en 43 tensores), no el backbone ni el codificador de texto, que se descargan de sus fuentes originales al construir el modelo. El checkpoint liberado corresponde al paso de entrenamiento 28.777, seleccionado sobre el conjunto de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador SEAR sobre DINOv3 ViT-L/16 (vision transformer con pooling de tokens de parche y comparación con embeddings de texto dino.txt) |
| Parametros totales | 12,74 M entrenables (43 tensores en `sear_weights.safetensors`); el backbone DINOv3 ViT-L/16 y el codificador de texto son congelados y no se incluyen en el repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; el contexto depende del número de tokens de parche de la imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el codificador de texto dino.txt no declara cobertura multilingüe en la información proporcionada) |
| Licencia | DINOv3 License (`license: other`, `license_name: dinov3-license`), con restricciones de uso |
| Formato de pesos | safetensors (`sear_weights.safetensors`), más `config.yaml` y `sear_release.json` |

## Arquitectura y entrenamiento

El modelo sigue el esquema SEAR (Semantic Embedding for Any Region): un backbone visual DINOv3 ViT-L/16 congelado procesa la imagen una vez y expone los tokens de parche; un cabezal de pooling agrupa esos tokens según una máscara booleana o una caja delimitadora para obtener un vector de región. Ese vector se compara mediante producto escalar (con escala logit aprendida) contra embeddings de texto producidos por el codificador de texto de dino.txt, también congelado. Durante el entrenamiento SEAR solo se actualizan el último bloque del cabezal visual de dino.txt, su layer norm final y la escala de logits; el backbone, el primer bloque del cabezal y el codificador de texto permanecen fijos.

El entrenamiento se realizó sobre las anotaciones estructuradas región-texto del dataset STRAP (`vrg-prague/STRAP`) con la receta `conf/finetune/aaai_s1_qwen_dino_hn.yaml` del repositorio SEAR-VLM. El checkpoint publicado es el seleccionado sobre el conjunto de desarrollo en el paso 28.777. La innovación principal es el diseño de "codificar una vez, consultar muchas veces": al cachear los tokens de parche de la imagen, evaluar múltiples regiones y múltiples etiquetas de texto resulta barato en cómputo, lo que habilita reconocimiento de regiones en abierto sin reentrenar por cada conjunto de clases.

## Capacidades

- Clasificación de imagen zero-shot a nivel de región (pipeline declarado: `zero-shot-image-classification`).
- Codificación de imagen única con pooling de tokens de parche sobre cajas (`encode_boxes`) o máscaras booleanas (`encode_masks`).
- Comparación de embeddings de región con embeddings de texto para reconocimiento open-vocabulary (las clases se definen en inferencia mediante texto).
- Puntuación por logits (`model.logits(regions, texts)`) para elegir la etiqueta más probable entre un conjunto de descripciones.
- Evaluación sobre benchmarks de reconocimiento denso de regiones (LVIS v1 val, subconjunto de 5.000 imágenes y 1.203 clases).
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, visión-a-texto generativa ni audio en la información disponible.

## Casos de uso

- Etiquetado automático de regiones en imágenes de catálogo: se codifica cada imagen una vez y se consultan cajas de producto contra descripciones textuales generadas dinámicamente, lo que permite añadir o cambiar categorías sin reentrenar el modelo.
- Anotación asistida de datasets de visión: dado un conjunto de propuestas de región (cajas o máscaras de un detector), el modelo asigna etiquetas open-vocabulary para acelerar el etiquetado humano y reducir el coste de anotación.
- Búsqueda visual por región: indexar embeddings de región de una base de imágenes y recuperar las regiones más similares a una consulta textual, útil en archivos fotográficos o inventarios visuales.
- Reconocimiento denso en imágenes médicas o de inspección industrial: con vocabulario abierto se pueden describir hallazgos o defectos mediante texto y localizarlos por región sin entrenamiento específico por clase.
- Filtrado y moderación de contenido por zona de la imagen: evaluar regiones concretas (por ejemplo, rostros, texto sobreimpreso o marcas) contra descripciones textuales de políticas, aprovechando el pooling por máscara.
- Robótica y percepción de escena: consultar regiones candidatas de una escena contra instrucciones textuales para seleccionar objetos o zonas de interés en un pipeline de manipulación o navegación.
- Evaluación comparativa de modelos de reconocimiento de regiones: el checkpoint sirve como referencia reproducible en el benchmark LVIS del repositorio SEAR-VLM.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| LVIS v1 val (subconjunto de 5.000 imágenes, 1.203 clases) | Micro top-1 de reconocimiento de región (máscaras GT, readout `region_pool`) | 43,06 | El checkpoint completo de entrenamiento da 43,06 en las mismas condiciones |

No se han publicado en la información disponible resultados adicionales (por ejemplo, comparativas numéricas frente a otros métodos) más allá del dato anterior; la model card remite al paper para los resultados completos.

## Requisitos de hardware

- El repositorio publicado ocupa 0,1 GB y contiene solo los 12,74 M de parámetros aprendidos; el backbone DINOv3 ViT-L/16 y el codificador de texto dino.txt se descargan aparte y dominan el consumo de memoria.
- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; depende del backbone ViT-L/16 congelado y de la resolución de imagen. El ejemplo de uso declara `device="cuda"`.
- GPU recomendadas: no disponibles en la información; el ejemplo oficial usa CUDA y el script de evaluación admite `models.device=cuda`.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: librería `sear-vlm` desde el repositorio de código (`SEAR.from_pretrained("hf://Klarka/SEAR-DINOv3", device="cuda")`), con evaluación mediante `scripts/eval/dense_bench.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos comparativos frente a alternativas en la información disponible. Como referencia estructural, el propio backbone base DINOv3 ViT-L/16 (`facebook/dinov3-vitl16-pretrain-lvd1689m`) es el punto de partida congelado sobre el que se añade este adaptador, pero no se ofrecen métricas comparativas entre ambos en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SEAR-DINOv3 | 12,74 M entrenables sobre DINOv3 ViT-L/16 congelado | No disponible | LVIS micro top-1 43,06 | DINOv3 License | Hugging Face (`Klarka/SEAR-DINOv3`) |
| DINOv3 ViT-L/16 (base) | No disponible en la información | No disponible | No disponible | DINOv3 License (gated) | Hugging Face (`facebook/dinov3-vitl16-pretrain-lvd1689m`) |
| Otros adaptadores SEAR | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La licencia DINOv3 impone restricciones de uso y redistribución; hay que leerla antes de emplear los pesos en producción o en productos comerciales.
- El backbone DINOv3 ViT-L/16 está protegido (gated): es necesario aceptar la licencia de Meta en la página del backbone o a través del repositorio DINOv3 antes de cargarlo.
- El repositorio no incluye el modelo base ni el codificador de texto; el uso requiere descargarlos de sus fuentes originales y aplicar sus licencias.
- El modelo no genera texto: es un codificador de región y texto para clasificación open-vocabulary; no debe esperarse razonamiento, generación ni diálogo.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al depender de descripciones textuales, la calidad de las etiquetas está condicionada por la formulación de los prompts de texto.
- Cobertura de idiomas no declarada; el codificador de texto dino.txt no especifica soporte multilingüe en la información proporcionada.
- El checkpoint publicado corresponde a un paso concreto (28.777) seleccionado sobre el conjunto de desarrollo; el rendimiento puede variar fuera de las condiciones de evaluación del benchmark LVIS.
- El número de descargas y likes es muy bajo (2 descargas, 0 likes en el momento de la consulta), lo que sugiere poca validación externa de la comunidad.
- La evaluación reportada se limita a un subconjunto de LVIS con máscaras ground truth y un readout concreto (`region_pool`); no hay datos de rendimiento con cajas ruidosas ni con propuestas de detectores.

## Enlaces

- Hugging Face: https://huggingface.co/Klarka/SEAR-DINOv3
- Paper (arXiv): https://arxiv.org/abs/2612.35003
- Código: https://github.com/klarajanouskova/SEAR-VLM
- Página del proyecto: https://klarajanouskova.github.io/SEAR-VLM/
- Dataset STRAP: https://huggingface.co/datasets/vrg-prague/STRAP
- Backbone DINOv3 ViT-L/16: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Repositorio DINOv3: https://github.com/facebookresearch/dinov3
