# mtphotos/mt-photos-ai

## Resumen

MT Photos AI es un repositorio de espejos de modelos ONNX en formato fijado (pinned) destinado al servicio de inferencia MT Photos AI. No es un modelo entrenado por el autor: agrupa pesos preentrenados de terceros redistribuidos sin modificar, con el objetivo de garantizar descargas reproducibles y verificacion de integridad mediante SHA-256. El repositorio ocupa 3,5 GB e incluye dos familias funcionales: modelos de vision-lenguaje tipo CLIP para busqueda semantica de imagenes y modelos de reconocimiento facial de InsightFace.

La relevancia de este repositorio radica en su uso como dependencia de infraestructura para aplicaciones de gestion de fotos autoalojadas (estilo Immich o PhotoPrism), donde la reproducibilidad de las descargas y la trazabilidad de licencias son criticas. Al fijar versiones concretas mediante hashes de commit, se evita que cambios upstream rompan el pipeline de inferencia o alteren los pesos sin control.

El repositorio no contiene un modelo generativo de texto ni un LLM: su contenido son codificadores de imagen y texto (CLIP ViT-B/32, FG-CLIP2-base) y modelos de deteccion y reconocimiento facial (SCRFD, ArcFace/GlintR100). La licencia declarada a nivel de repositorio es Apache-2.0, pero los modelos de reconocimiento facial estan sujetos a una licencia no comercial de InsightFace, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificadores vision-lenguaje tipo CLIP (ViT-B/32 + transformer de texto XLM-RoBERTa / FG-CLIP2) y redes de deteccion y reconocimiento facial (SCRFD, ArcFace/GlintR100) |
| Parametros totales | No disponible (el repositorio contiene varios modelos independientes; ViT-B/32 y XLM-RoBERTa-base se situan en el orden de ~100-150 M parametros cada codificador, cifra no confirmada en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en FP32/FP16 ONNX sin cuantizacion declarada) |
| Idiomas soportados | No disponibles de forma explicita; el codificador de texto XLM-RoBERTa es multilingue por diseno |
| Licencia | Apache-2.0 a nivel de repositorio; los modelos de la carpeta `face/` son Non-Commercial Research Only segun InsightFace |
| Formato de pesos | ONNX (`model.onnx`, `det_10g.onnx`, `w600k_r50.onnx`, `scrfd_10g_bnkps.onnx`, `glintr100.onnx`) acompanado de `tokenizer.json` |

## Arquitectura y entrenamiento

El repositorio no entrena ni ajusta ningun modelo: redistribuye pesos preentrenados convertidos a ONNX. La carpeta `clip/` contiene dos variantes de codificadores vision-lenguaje con estructura textual y visual separadas (`textual/model.onnx`, `visual/model.onnx` mas `tokenizer.json`): `fg-clip2-base` de 360 AI Research (licencia Apache-2.0) y `XLM-Roberta-Base-ViT-B-32__laion5b_s13b_b90k` de LAION (licencia MIT), ambos con origen de conversion en repositorios de Immich y derivados.

La carpeta `face/` incorpora dos pipelines de InsightFace: `buffalo_l` (detector `det_10g.onnx` y extractor de embeddings `w600k_r50.onnx`) y `antelopev2` (detector `scrfd_10g_bnkps.onnx` y extractor `glintr100.onnx`). Estos modelos realizan deteccion de caras con puntos clave y extraccion de embeddings de identidad. No consta informacion sobre volumen de datos de entrenamiento, composicion de datasets ni procesos de RLHF/DPO, ya que el repositorio es unicamente un espejo.

## Capacidades

- Codificacion conjunta imagen-texto para busqueda semantica y recuperacion por similitud (CLIP).
- Generacion de embeddings de imagen y de texto en espacios vectoriales comparables.
- Procesamiento multilingue en el componente de texto mediante el tokenizador basado en XLM-RoBERTa (no confirmado en detalle por el autor).
- Deteccion de rostros con cajas delimitadoras y puntos clave faciales (SCRFD / det_10g).
- Extraccion de embeddings de identidad facial para reconocimiento y agrupacion de personas.
- Ejecucion en runtime ONNX (portable entre CPU y GPU mediante ONNX Runtime o TensorRT).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni modo de pensamiento: no es un modelo de lenguaje generativo.

## Casos de uso

- Busqueda semantica en bibliotecas de fotos: usar los modelos CLIP de `clip/` para indexar imagenes y recuperar resultados a partir de consultas en lenguaje natural ("playa al atardecer", "perro en la nieve"), aprovechando la separacion textual/visual para precomputar embeddings.
- Agrupacion de personas en album familiar: emplear `buffalo_l` o `antelopev2` para detectar caras en cada foto y agrupar por similitud de embeddings de identidad, permitiendo crear albums automaticos por individuo.
- Etiquetado automatico de fotos: calcular embeddings visuales con CLIP y asignar etiquetas top-k frente a un vocabulario de texto, como paso previo a la organizacion de un archivo fotografico.
- Deteccion de duplicados y similitud visual: comparar embeddings de imagen para identificar fotos casi identicas o variantes de una misma toma.
- Pipeline de inferencia autoalojado con verificacion de integridad: un servicio de gestion de fotos (Immich, PhotoPrism o MT Photos AI) descarga los ONNX fijados y verifica el SHA-256 antes de cargarlos, evitando ejecutar pesos alterados.
- Prototipado local en CPU: gracias al formato ONNX, los modelos pueden ejecutarse con ONNX Runtime en equipos sin GPU para tareas de indexacion por lotes de colecciones pequenas.
- Filtrado de contenido y control parental basico: usar similitud texto-imagen para detectar categorias no deseadas en una biblioteca antes de publicarla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo pesa 3,5 GB en disco; los codificadores ViT-B/32 y XLM-RoBERTa-base en ONNX caben holgadamente en GPUs de 4-8 GB de VRAM de forma individual. Cifras por modelo no disponibles en la model card.
- GPU recomendadas: cualquiera con soporte de ONNX Runtime CUDA o TensorRT; una RTX 3060/4060 de 8 GB es suficiente para ejecutar cualquiera de los componentes por separado.
- Cabe en consumer GPU: si, tanto CLIP ViT-B/32 como los modelos de InsightFace `buffalo_l` y `antelopev2` (detectores SCRFD de ~10 GFLOPs) se ejecutan sin problemas en GPUs de consumo.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), TensorRT, o el servicio MT Photos AI que consume el repositorio; no estan declaradas integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a estos modelos).
- Latencia y throughput estimados: no disponibles en la model card.

## Comparativa con modelos similares

| Modelo | Tamano/parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt-photos-ai (este repositorio) | Varios modelos ONNX, 3,5 GB totales | No disponible | No disponible | Apache-2.0 en CLIP; Non-Commercial Research Only en face/ | Hugging Face |
| Immich ONNX (immich-app) | Mismos pesos CLIP y modelos de cara | No disponible | No disponible | MIT en CLIP; Non-Commercial Research Only en face/ | Hugging Face |
| InsightFace buffalo_l / antelopev2 | Detectores SCRFD (10 GFLOPs) + ArcFace (ResNet-50/100) | No aplica | No disponible en la model card | Non-Commercial Research Only | GitHub model zoo y Hugging Face |
| laion/CLIP-ViT-B-32-xlm-roberta-base-laion5B-s13B-b90k | ~100 M parametros por codificador (aprox.) | No aplica | No disponible en la model card | MIT | Hugging Face |

## Limitaciones y advertencias

- **Licencia de reconocimiento facial:** los modelos `buffalo_l` y `antelopev2` son Non-Commercial Research Only segun InsightFace. Cualquier uso comercial exige autorizacion de InsightFace o desactivar la funcionalidad de caras (`FACE_MODEL=off`).
- **Licencia a nivel de repositorio:** el campo `license: apache-2.0` de la model card no se aplica de forma uniforme a todos los subdirectorios; prevalecen las licencias upstream de cada carpeta.
- **Sesgos:** los modelos CLIP entrenados sobre LAION-5B heredan sesgos sociodemograficos y culturales del dataset; ninguna informacion de mitigacion esta disponible.
- **Riesgo de alucinacion:** no es un modelo generativo, pero las etiquetas semanticas predichas por similitud pueden ser incorrectas en imagenes ambiguas o fuera de dominio.
- **Idiomas:** no se declaran idiomas soportados; aunque XLM-RoBERTa es multilingue, el comportamiento de las consultas en castellano no esta verificado por el autor.
- **Datos biometricos:** el uso de reconocimiento facial esta sujeto a normativa de proteccion de datos (RGPD); debe documentarse la base legal y el consentimiento.
- **Ausencia de benchmarks:** no hay evaluaciones publicadas de precision ni de latencia en esta model card.
- **Reproducibilidad:** las versiones se fijan por hash de commit; actualizar una carpeta implica revisar el SHA-256 y la licencia asociada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mtphotos/mt-photos-ai
- Upstream CLIP 1: https://huggingface.co/qihoo360/fg-clip2-base
- Conversion ONNX CLIP 1: https://huggingface.co/pigzhou/fg-clip2-base-immich
- Upstream CLIP 2: https://huggingface.co/laion/CLIP-ViT-B-32-xlm-roberta-base-laion5B-s13B-b90k
- Conversion ONNX CLIP 2: https://huggingface.co/immich-app/XLM-Roberta-Base-ViT-B-32__laion5b_s13b_b90k
- InsightFace model zoo (buffalo_l y antelopev2): https://github.com/deepinsight/insightface/tree/master/model_zoo
- Conversion ONNX buffalo_l: https://huggingface.co/immich-app/buffalo_l
- Conversion ONNX antelopev2: https://huggingface.co/immich-app/antelopev2
