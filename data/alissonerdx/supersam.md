# Alissonerdx/SuperSAM

## Resumen

SuperSAM es un modelo de segmentacion de imagenes y video desarrollado por Alissonerdx, construido como un fine-tune de `allenai/Molmo3-4B` que conecta los estados internos del modelo multimodal de Molmo directamente con SAM 3.1 Multiplex. A diferencia del flujo nativo de Molmo-3, que requiere generacion de texto y cadenas de coordenadas (x, y) para generar mascaras, SuperSAM utiliza un unico forward pass sobre los estados ocultos internos del modelo, eliminando la generacion autoregresiva y el limite de 32 tokens de CLIP. El modelo resuelve el problema del grounding espacial open-world multilingue en video, con soporte para descripciones complejas de mas de 28 tokens en siete idiomas.

La version v12 introduce una rama desacoplada de texto open-world, un refinador residual SAM-guiado de 28x28 y soporte de referencia externa por imagen (multi-referencia y referencia negativa) para re-identificacion de objetos pequenos. El modelo se distribuye como checkpoint unificado INT8 ConvRot de aproximadamente 7,0 GB, con un pico de VRAM de unos 6,3 GB, e incluye nodos personalizados para ComfyUI y una API en Python. La licencia es Apache 2.0 y el pipeline declarado es `image-segmentation`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fine-tune de `allenai/Molmo3-4B` con puente `UnifiedMolmo3Bridge` (doble rama desacoplada) hacia SAM 3.1 Multiplex; fusion multicapa L16 + L22 + L28 y refinador residual SAM-guiado 28x28 |
| Parametros totales | No disponible (el modelo base es Molmo3-4B; el checkpoint distribuido ocupa 7,0 GB en INT8) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en tokens; soporta descripciones de 28+ tokens y ventanas de contexto por chunks (`chunk_frames`) para videos de 1+ minuto |
| Tipos de cuantizacion | INT8 ConvRot (checkpoint unificado); el modelo base Molmo3-4B se usa en BF16 para comparativas |
| Idiomas soportados | en, pt, es, fr, de, ja, zh (7 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | No disponible explicitamente; checkpoint unificado INT8 ConvRot de 7,0 GB (repo de 117,7 GB) |

## Arquitectura y entrenamiento

SuperSAM conecta `allenai/Molmo3-4B` con SAM 3.1 Multiplex mediante un puente denominado `UnifiedMolmo3Bridge` de doble rama desacoplada. La representacion visual se extrae de los estados internos del modelo en una unica pasada hacia adelante, fusionando las capas L16, L22 y L28 mediante `MultiLayerFusion`, sin invocar `molmo.generate()`, sin coordenadas (x, y) y sin cajas delimitadoras. Sobre esa representacion actua un refinador residual SAM-guiado de 28x28 (`txt_sam_refine_28`) inicializado a cero. La rama de re-identificacion por imagen de referencia de la version v10.4 y los pesos `R`/`te_lora` de la v9.2 se mantienen congelados bit-exactos en la v12.

El entrenamiento de la rama open-world de texto se realizo con LatentFlow v1.0.32 sobre 14.773 pares de RefCOCO, RefCOCO+ y RefCOCOg, mas 2.400 traducciones nativas a portugues, espanol, chino y japones, junto con negativos duros entre imagenes. La rama de texto incluye las proyecciones `txt_q_proj`, `txt_k_proj`, `txt_spatial_mlp`, `txt_box_token_head` y `txt_cls_token_head`, con lectura dual causal (`add_generation_prompt=True`) en un solo forward pass. No se especifica el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Segmentacion de imagenes y video con grounding espacial open-world a partir de descripciones de texto complejas (28+ tokens) en siete idiomas.
- Segmentacion guiada por imagen de referencia externa (Ref-Only, con `prompt=""`), capaz de aislar objetos de hasta el 0,15% del area del frame con 0,00% de falsos positivos en cortes donde el objeto esta ausente.
- Multi-referencia: admite hasta 8 angulos de referencia simultaneos mediante `ImageBatch`.
- Referencia negativa (`negative_reference_image`): permite pasar de 1 a 4 imagenes negativas para suprimir o restar personas u objetos no deseados.
- Seguimiento temporal de video con deteccion automatica de cortes de escena, stride de keyframes (`molmo_every_n_frames`) y ventanas de contexto por chunks (`chunk_frames`) para videos de mas de un minuto.
- Propagacion de mascaras mediante SAM 3.1 Multiplex tras un unico forward pass de Molmo-3 sobre keyframes.
- Integracion con ComfyUI mediante nodos personalizados y API en Python.
- Capacidades multilingues de grounding espacial en en, pt, es, fr, de, ja y zh.

## Casos de uso

- Edicion de video y postproduccion: SuperSAM permite aislar y seguir sujetos concretos descritos en lenguaje natural (por ejemplo, "mujer de vestido con bolinillas blancas") a lo largo de planos con oclusiones, propagando la mascara con SAM 3.1 Multiplex y reduciendo el coste frente a segmentar cuadro a cuadro.
- Re-identificacion de objetos pequenos en metraje de vigilancia o deportivo: con la rama Ref-Only y multi-referencia, el modelo aísla objetos de hasta el 0,15% del area del frame (como una pulsera) y mantiene 0,00% de falsos positivos en cortes donde el objeto no aparece.
- Generacion de datasets de segmentacion: el modelo puede producir mascaras de alta calidad a partir de descripciones textuales multilingues sobre RefCOCO y similares, util para anotacion automatica y aumento de datos.
- Pipelines de vision en produccion con ComfyUI: los nodos personalizados permiten integrar SuperSAM en flujos de trabajo de edicion y analisis sin escribir codigo, con un pico de unos 6,3 GB de VRAM.
- Analisis de contenido multilingue: para equipos que trabajan con material en portugues, espanol, chino, japones, frances o aleman, el modelo realiza grounding espacial en el idioma de la consulta sin traduccion intermedia.
- Segmentacion interactiva con referencia negativa: en herramientas de edicion donde se quiere extraer a una persona concreta de un grupo, las imagenes negativas permiten restar sujetos no deseados y evitar fugas de mascara.
- Procesamiento de video de larga duracion: con `chunk_frames` y deteccion de cortes de escena, el modelo puede procesar videos de mas de un minuto manteniendo consistencia temporal y un coste de inferencia acotado.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un split open-world no visto (v11 frente a v12):

| Metrica | v11 (14x14) | v12 (28x28 SAM-Guiado) | Ganancia |
|---|---|---|---|
| Composite Score | 0.4110 | 0.6144 | +49.5% |
| English Attention IoU (`en_ht`) | 0.508 | 0.726 | +42.9% |
| English SAM 3.1 Mask IoU (`en_geo`) | 0.516 | 0.645 | +25.0% |
| Multilingual Attention IoU (`ml_ht`) | 0.433 | 0.709 | +63.7% |
| Multilingual SAM 3.1 Mask IoU (`ml_geo`) | 0.381 | 0.671 | +76.1% |

Comparativa en nodo ComfyUI (v9.2 frente a v12 INT8, mismos frames):

| Caso | v9.2 | v12 | Resultado |
|---|---|---|---|
| PT: "mulher de vestido com bolinhas brancas" (f=96) | 0.00% | 9.46% | v12 aísla a la mujer exacta |
| PT: misma consulta (f=60, 70% ocluida) | 0.00% | 4.68% | v12 sigue tras el hombre |
| ZH: "穿红衣服的男人" (3 amigos) | 0.00% | 8.56% | v12 aísla al hombre de rojo |
| ZH: "戴太阳镜的男人" (3 amigos) | 0.00% | 9.63% | v12 aísla al hombre con gafas |
| EN (28 tokens): persona con camisa de cuadros | 0.00% | 23.05% | v12 aísla a la persona |
| ZH: "女人" (control de fuga, pareja f=12) | 13.37% (fuga) | 5.46% | v12 elimina la fuga |
| Ref-Only (`prompt=""`): pulsera presente (030.mp4 f=64) | 0.15% | 0.15% | Paridad bit-exacta |
| Ref-Only (`prompt=""`): pulsera ausente (030.mp4 f=16) | 0.00% | 0.00% | Cero falsos positivos |

Comparativa cualitativa frente a Molmo3-4B nativo (BF16): SuperSAM v12 es entre 5 y 15 veces mas rapido en video, con consistencia temporal, y devuelve 0,00% de falsos positivos en cortes ausentes donde Molmo-3 nativo alucino una mascara del 0,08% en la correa de una mochila.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6,3 GB de pico en el checkpoint unificado INT8 ConvRot (7,0 GB en disco).
- GPU recomendadas: no se especifican modelos concretos; el consumo de 6,3 GB permite ejecucion en GPU consumer de gama media-alta (por ejemplo, RTX 3060 12 GB o superiores) y en GPUs de datacenter (A100, H100) con margen amplio.
- Cabe en GPU consumer: si, con al menos 7 GB de VRAM disponibles para el checkpoint y overhead de inferencia.
- Opciones de despliegue: nodos personalizados de ComfyUI (SuperSAM >= v0.2.0 / v0.1.7+ para checkpoints v12), API en Python, y la libreria `transformers` (pipeline `image-segmentation`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas; la model card indica que SuperSAM es 5x-15x mas rapido que Molmo-3 nativo en video, que Molmo-3 tarda aproximadamente 0,8-1,5 s por frame en BF16 y que SuperSAM ejecuta Molmo-3 en un unico forward pass solo sobre keyframes y cortes de escena.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SuperSAM v12 | Base Molmo3-4B; checkpoint INT8 de 7,0 GB | Descripciones de 28+ tokens; chunks para video de 1+ min | Composite 0.6144; IoU multilingue 0.709 | Apache 2.0 | Hugging Face, ComfyUI, Python API |
| `allenai/Molmo3-4B` nativo | 4B | No disponible | Segmentacion 2D/3D por pointing y difusion en 2 pasos; ~0,8-1,5 s por frame en BF16 | No disponible en la informacion | Hugging Face |
| SAM 3.1 Multiplex | No disponible | No disponible | Segmentacion y propagacion de mascaras; 0.00 en grounding textual open-world segun la model card | No disponible en la informacion | Uso como modulo de propagacion dentro de SuperSAM |

## Limitaciones y advertencias

- El modelo es un fine-tune de investigacion de un autor individual con 0 descargas registradas en el momento de la consulta; no hay evidencia de validacion independiente ni de uso en produccion a gran escala.
- Los benchmarks publicados provienen exclusivamente de la model card del autor, sobre splits propios y sin comparacion con terceros; deben interpretarse con cautela.
- La segmentacion depende de la calidad de la descripcion textual y de las imagenes de referencia; descripciones ambiguas o atributos poco visibles pueden degradar el IoU.
- El modelo base Molmo3-4B puede alucinar mascaras en objetos ausentes (la model card reporta un 0,08% de mascara espuria en la correa de una mochila); SuperSAM v12 lo corrige en los casos evaluados, pero no hay garantia general.
- El checkpoint distribuido es INT8 ConvRot; no se documentan versiones BF16 o FP16 del fine-tune, lo que limita la comparacion de precision.
- El repo ocupa 117,7 GB, muy por encima del checkpoint de 7,0 GB, lo que puede complicar la descarga y el almacenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `allenai/Molmo3-4B` tiene su propia licencia y condiciones que deben verificarse antes de un despliegue comercial.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a dominios fuera de RefCOCO y video de escenas naturales.

## Enlaces

- Hugging Face: https://huggingface.co/Alissonerdx/SuperSAM
- Repositorio SuperSAM: https://github.com/alisson-anjos/SuperSAM
- LatentFlow: https://github.com/alisson-anjos/LatentFlow
- Modelo base: https://huggingface.co/allenai/Molmo3-4B
