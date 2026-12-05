# DeepFaune/deepfaune-vit_large_patch16_dinov3.lvd1689m

## Resumen

DeepFaune es un modelo de clasificación de imágenes especializado en fauna salvaje europea, desarrollado por la iniciativa DeepFaune del CNRS (Centre national de la recherche scientifique) en colaboración con varias instituciones francesas. El modelo resuelve el problema de la clasificación automática de especies en imágenes de cámaras trampa (camera traps), una tarea crítica para el seguimiento de biodiversidad, estudios de ecología y conservación. Reconoce 40 clases de animales (principalmente mamíferos europeos, además de aves y algunos grupos taxonómicos agregados como micromamíferos o mustélidos).

Técnicamente se trata de un Vision Transformer (ViT-Large, patch 16) basado en la arquitectura DINOv3, fine-tuneado específicamente para clasificación de fauna a resolución 224x224 (en lugar de los 256x256 por defecto de DINOv3, para acelerar la inferencia sin pérdida de precisión). El repositorio ocupa 1,2 GB, coherente con un ViT-Large en precisión completa. Es relevante ahora porque DINOv3 es una de las familias de modelos visuales autosupervisados más potentes del momento, y su aplicación a un dominio tan concreto como el monitoreo de fauna demuestra el valor del fine-tuning de foundation models en nichos científicos.

El modelo forma parte de un ecosistema más amplio: la iniciativa DeepFaune también distribuye un software de escritorio gratuito que integra estos modelos para que ecólogos y gestores de espacios naturales puedan clasificar imágenes y vídeos de cámaras trampa sin conocimientos de programación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Large, patch 16), backbone DINOv3 |
| Parametros totales | no disponible (coherente con ViT-Large, ~300 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes; entrada 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos probablemente en fp32/fp16; no se documentan GGUF ni ONNX) |
| Idiomas soportados | no aplica (modelo de visión); etiquetas de clase en inglés y francés |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | no disponible (repo de 1,2 GB; presumiblemente safetensors/PyTorch vía timm) |

## Arquitectura y entrenamiento

El modelo es un ViT-Large con parches de 16x16, inicializado desde los pesos de DINOv3 (variante lvd1689m, entrenada de forma autosupervisada sobre el dataset LVD-1689M) y posteriormente fine-tuneado de forma supervisada para la tarea de clasificación de especies. La entrada se redimensiona a 224x224 píxeles, una decisión deliberada del equipo para reducir el coste computacional en inferencia manteniendo una precisión equivalente a la resolución nativa de DINOv3.

Los datos de entrenamiento provienen de la base de imágenes de cámaras trampa recopilada por la red DeepFaune, con volúmenes por clase muy variables: desde 616 imágenes (mangosta) hasta 484.170 (corzo) y 370.657 (ciervo rojo). El desbalanceo es notable y algunas clases tienen soporte de test muy reducido (por ejemplo, nutria con 2 imágenes, mangosta con 23 o rata almizclera con 24), lo que hace que las métricas de esas clases sean poco fiables estadísticamente. No se documenta en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF/DPO (poco habituales en clasificación de imágenes). Tampoco se detalla si hubo aumento de datos, balanceo de clases o estrategias de destilación.

## Capacidades

- Clasificación de imágenes en 40 clases de fauna: bisonte, tejón, íbice, castor, ciervo rojo, chacal dorado, gamuza, gato, cabra, corzo, perro, perro mapache, gamo, ardilla, alce, équido, jineta, glotón, erizo, lagomorfo, lobo, nutria, lince, mangosta, marmota, micromamífero, muflón, oveja, mustélido, ave, oso, puercoespín, coipo, rata almizclera, mapache, zorro, zorro ártico, reno, jabalí y vaca.
- Detección implícita mediante recorte: el código de inferencia de ejemplo incluye una función para recortar la región de interés (bounding box) antes de clasificar, lo que sugiere un flujo de trabajo en dos etapas (detección + clasificación).
- Clasificación de imágenes individuales; no se documenta soporte nativo de vídeo en el modelo (aunque el software DeepFaune sí procesa vídeos extrayendo fotogramas).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador puro de imágenes.
- Capacidades multilingües: no aplica; las etiquetas de clase se ofrecen en inglés y francés.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la clasificación visual.

## Casos de uso

- Seguimiento de biodiversidad en reservas naturales: procesar grandes volúmenes de imágenes de cámaras trampa para estimar presencia y abundancia relativa de especies, sustituyendo la revisión manual de miles de fotos por una clasificación automática con precisión superior al 95 % en clases bien representadas.
- Estudios ecológicos a largo plazo: analizar series temporales de imágenes para detectar cambios en la distribución de especies (por ejemplo, expansión del chacal dorado o del lobo) con un modelo entrenado específicamente en fauna europea.
- Gestión de conflictos fauna-humanos: identificar jabalíes, zorros o mustélidos en proximidades de núcleos urbanos o explotaciones agrícolas para activar protocolos de gestión.
- Monitorización de especies invasoras: detectar coipo, rata almizclera o mapache en ecosistemas donde son exóticas, con la cautela de que algunas de estas clases tienen recall más bajo (75-88 %).
- Investigación en ecología del comportamiento: clasificar automáticamente fotogramas de vídeo para estudiar patrones de actividad horaria o estacional por especie.
- Educación y divulgación científica: integrar el modelo en aplicaciones de identificación de fauna para público general o estudiantes, aprovechando la licencia CC BY-SA 4.0.
- Automatización de inventarios en proyectos de ciencia ciudadana: preclasificar imágenes enviadas por voluntarios antes de la validación experta, reduciendo la carga de trabajo de los taxónomos.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son las recall por clase sobre un conjunto de test out-of-sample. Se reproducen a continuación las clases con mayor soporte de test (las más fiables estadísticamente):

| Clase | Recall (test out-of-sample) | Soporte test | Soporte train |
|---|---|---|---|
| Jabalí / wild boar | 99,05 % | 172.129 | 292.876 |
| Ciervo rojo / red deer | 97,77 % | 126.686 | 370.657 |
| Corzo / roe deer | 98,57 % | 63.557 | 484.170 |
| Ave / bird | 99,65 % | 57.884 | 213.822 |
| Zorro / fox | 97,43 % | 49.444 | 254.662 |
| Gato / cat | 97,81 % | 22.263 | 63.646 |
| Lagomorfo / lagomorph | 99,16 % | 17.980 | 76.669 |
| Mapache / raccoon | 93,56 % | 11.419 | 60.071 |
| Zorro ártico / arctic fox | 94,37 % | 8.746 | 336.544 |
| Muflón / mouflon | 88,97 % | 7.848 | 4.758 |
| Vaca / cow | 98,16 % | 7.647 | 148.429 |
| Tejón / badger | 98,10 % | 7.490 | 110.525 |
| Lobo / wolf | 97,10 % | 2.383 | 37.136 |
| Chacal dorado / golden jackal | 89,39 % | 2.394 | 10.449 |
| Cabra / goat | 79,06 % | 1.237 | 6.442 |

Clases con soporte de test muy bajo (recall poco fiable): nutria (100 %, n=2), mangosta (100 %, n=23), rata almizclera (75 %, n=24), erizo (95,38 %, n=65), castor (98,57 %, n=70). El íbice no tiene datos de test (NA, n=0). No se han publicado métricas globales (accuracy, F1 macro) ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un ViT-Large a 224x224 en fp32 requiere aproximadamente 1,2-1,5 GB de VRAM; en fp16 o bf16 baja a unos 600-800 MB. El repo de 1,2 GB es consistente con pesos en fp32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia por lotes pequeños. Para procesar grandes volúmenes de imágenes (miles por hora) se recomienda una RTX 3090/4090, A100 o H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna (GTX 1660, RTX 3060, RTX 4060, etc.) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: el código de ejemplo usa `timm` + PyTorch + torchvision + OpenCV. No se documentan exportaciones a ONNX, TensorRT, GGUF ni integraciones con vLLM/TGI (no aplicables a clasificación de imágenes). El software oficial DeepFaune es la vía de despliegue recomendada para usuarios no técnicos.
- Latencia y throughput: no disponibles en la información proporcionada. Un ViT-Large a 224x224 en una RTX 4090 puede procesar cientos de imágenes por segundo en batch, pero no hay cifras oficiales.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas directas con otros clasificadores de fauna (por ejemplo, MegaDetector, SpeciesNet o modelos específicos de cámaras trampa). Se indica "no disponible". Como referencia cualitativa, MegaDetector se centra en detección genérica (animal/persona/vehículo) y no en clasificación de especie, mientras que SpeciesNet (Google) cubre un espectro taxonómico más amplio pero global; DeepFaune está especializado en fauna europea con 40 clases y métricas por clase publicadas. No se dispone de datos para una tabla comparativa rigurosa.

## Limitaciones y advertencias

- Cobertura geográfica limitada: el modelo está entrenado principalmente con fauna europea (Francia y países vecinos); su rendimiento en otras regiones (África, América, Asia) no está documentado y probablemente sea deficiente.
- Desbalanceo de clases severo: algunas clases tienen muy pocas imágenes de test (nutria, mangosta, rata almizclera), por lo que sus métricas de recall son estadísticamente poco fiables.
- Clases agregadas: "micromamífero", "mustélido", "lagomorfo" o "équido" agrupan varias especies; el modelo no distingue entre especies dentro de esos grupos.
- Riesgo de confusión entre especies similares: cabra (79,06 %), muflón (88,97 %), chacal dorado (89,39 %) y coipo (88,18 %) presentan los recalls más bajos y pueden confundirse con clases afines.
- Dependencia del recorte: el modelo espera una región de interés recortada; la calidad de la detección previa condiciona la clasificación final.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- No es un modelo generativo: no produce descripciones, no responde a preguntas y no admite prompts en lenguaje natural; su salida es una etiqueta de clase con probabilidad.
- No se documentan sesgos específicos (por ejemplo, de iluminación nocturna, ángulo de cámara o estación), aunque son esperables en datos de cámaras trampa.
- Para producción: validar el modelo sobre el dominio concreto de despliegue (tipo de cámara, hábitat, especies locales) antes de confiar en las predicciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepFaune/deepfaune-vit_large_patch16_dinov3.lvd1689m
- Sitio oficial DeepFaune (CNRS): https://www.deepfaune.cnrs.fr/
- Sitio oficial en inglés: https://www.deepfaune.cnrs.fr/en/
- Documentación del software: https://deepfaune.pages.math.cnrs.fr/software/
- Página en CNRS Sciences informatiques: https://www.ins2i.cnrs.fr/fr/deepfaune
- Artículo divulgativo de la Université Savoie Mont Blanc: https://www.univ-smb.fr/2025/05/27/deepfaune-lintelligence-artificielle-au-service-de-la-biodiversite/
