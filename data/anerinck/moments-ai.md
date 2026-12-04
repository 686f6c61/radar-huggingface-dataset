# anerinck/moments-ai

## Resumen

`anerinck/moments-ai` no es un modelo de lenguaje en sentido estricto, sino un repositorio de distribucion de pesos en formato ONNX que el servidor de IA local "moments-ai" descarga bajo demanda en su primer uso. Lo publica el usuario anerinck y agrupa cuatro artefactos exportados desde modelos originales de terceros: dos codificadores vision-lenguaje SigLIP 2 de Google (base-patch16-256 y so400m-patch16-384), un clasificador NSFW basado en ViT-Base (Falconsai) y un par de modelos de deteccion y reconocimiento facial de OpenCV (YuNet + SFace). El repositorio ocupa 6,5 GB y esta pensado para que moments-ai apunte a el mediante la variable `MOMENTS_AI_MODEL_URL`.

La relevancia de este repositorio es operativa: actua como espejo reproducible de modelos que un servidor de inferencia necesita para tareas de vision (embeddings de imagen y texto, moderacion de contenido y biometria facial). Cada carpeta incluye un `model.json` con los ajustes de preprocesado, las salidas de referencia con las que se valida cada backend y el SHA-256 de cada fichero, lo que permite verificar integridad y consistencia entre implementaciones.

No hay informacion sobre arquitectura de lenguaje, contexto, cuantizacion ni idiomas porque el repositorio no contiene un LLM: contiene exportaciones ONNX de modelos de vision y clasificacion. Los pesos son identicos a los originales y conservan sus licencias respectivas (Apache-2.0, y MIT AND Apache-2.0 en el caso del par facial).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un unico modelo: SigLIP 2 (ViT + text encoder), ViT-Base clasificador y YuNet/SFace para rostros; todo exportado a ONNX |
| Parametros totales | No disponible (depende de cada submodelo; so400m implica ~400M en el encoder visual de SigLIP 2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelos de vision; SigLIP 2 usa contexto de texto corto, no especificado) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos ONNX sin indicar cuantizacion) |
| Idiomas soportados | No disponibles (el text encoder de SigLIP 2 es multilingue en origen, pero no se detalla en el repo) |
| Licencia | Apache-2.0 en el repositorio; el submodelo facial es MIT AND Apache-2.0 |
| Formato de pesos | ONNX (`.onnx`, `.onnx.data`, `tokenizer.json`, `model.json`) |

## Arquitectura y entrenamiento

El repositorio no entrena nada: es un contenedor de exportaciones. Los dos SigLIP 2 son codificadores de imagen y texto de tipo transformer (ViT con patch size 16, resoluciones 256 y 384) que producen embeddings alineados para busqueda y clasificacion zero-shot. El `nsfw-vit-base-patch16-224` es un ViT-Base de clasificacion de imagenes en 224x224. El par `face-yunet-sface` combina un detector YuNet y un reconocedor SFace de OpenCV, ambos exportados a ONNX.

Cada carpeta incluye `model.json` con los ajustes de preprocesado, las salidas de referencia para validar backends y los hashes SHA-256 de todos los ficheros. Las exportaciones se generaron con la herramienta `tools/export` del propio proyecto moments-ai, y los pesos no se modifican respecto a los originales. No hay informacion sobre datos de entrenamiento, tokens, RLHF ni innovaciones tecnicas propias, ya que el autor no entrena modelos.

## Capacidades

- Embeddings de imagen y texto alineados (SigLIP 2 base-patch16-256) para busqueda semantica y clasificacion zero-shot.
- Embeddings de mayor calidad y resolucion (SigLIP 2 so400m-patch16-384) para tareas que requieren mas precision.
- Clasificacion de contenido NSFW en imagenes 224x224 (ViT-Base).
- Deteccion de rostros (YuNet) y reconocimiento/identificacion facial (SFace).
- Verificacion de integridad mediante SHA-256 por fichero y salidas de referencia por backend.
- Descarga bajo demanda integrada en el servidor moments-ai mediante `MOMENTS_AI_MODEL_URL`.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: no es un LLM.

## Casos de uso

- Busqueda semantica de imagenes en una biblioteca local: usar SigLIP 2 para indexar embeddings de imagen y texto y recuperar fotos por consulta en lenguaje natural.
- Moderacion automatica de contenido subido por usuarios: el clasificador NSFW filtra imagenes antes de almacenarlas o publicarlas.
- Etiquetado zero-shot de un catalogo de imagenes: SigLIP 2 permite asignar categorias sin reentrenar, definiendo las clases como prompts de texto.
- Organizacion de albumes por similitud visual: agrupar fotos por embeddings del encoder de vision.
- Deteccion y agrupacion de rostros en fotos familiares: YuNet localiza caras y SFace genera embeddings para agrupar por persona.
- Verificacion de identidad en un flujo local: comparar el embedding facial de una captura con el de referencia usando SFace, sin salir del servidor.
- Servidor de inferencia offline en el borde: moments-ai descarga estos ONNX una vez y ejecuta vision y moderacion sin dependencia de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; el repo pesa 6,5 GB en disco, pero el consumo en VRAM depende del submodelo cargado (SigLIP 2 so400m es el mas exigente).
- GPU recomendadas: no especificadas por el autor; por tamano, una GPU consumer con 8-16 GB deberia bastar para los submodelos individuales, pero no hay datos confirmados.
- Cabe en GPU consumer: probablemente si para los submodelos por separado, sin confirmacion en la model card.
- Opciones de despliegue: ONNX Runtime (formato nativo), integracion con el servidor moments-ai; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a estos modelos de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anerinck/moments-ai | Paquete ONNX de vision (SigLIP 2, NSFW ViT, YuNet/SFace) | No disponible | No aplica | Apache-2.0 (facial: MIT AND Apache-2.0) | Hugging Face |
| google/siglip2-base-patch16-256 | Vision-lenguaje | ~base | No disponible | Apache-2.0 | Hugging Face |
| google/siglip2-so400m-patch16-384 | Vision-lenguaje | ~400M (encoder visual) | No disponible | Apache-2.0 | Hugging Face |
| Falconsai/nsfw_image_detection | Clasificador ViT-Base | ~86M (ViT-Base) | No aplica | Apache-2.0 | Hugging Face |

La comparativa directa no es homogenea: moments-ai empaqueta varios modelos de tareas distintas, mientras que las alternativas son modelos individuales. En rendimiento no hay datos publicados en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- El autor no aporta datos de entrenamiento, evaluacion ni benchmarks; la calidad depende de los modelos originales.
- El clasificador NSFW puede producir falsos positivos y falsos negativos; no debe ser el unico filtro en produccion.
- El reconocimiento facial implica datos biometricos: revisar RGPD y consentimiento antes de desplegarlo.
- Licencias mixtas: el submodelo facial es MIT AND Apache-2.0 y arrastra `LICENSE-YuNet.txt`; verificar compatibilidad antes de uso comercial.
- Los pesos se distribuyen sin cuantizar; el consumo de VRAM y latencia no esta documentado.
- La fecha de creacion del repositorio (2026-11-30) y las 0 descargas indican un proyecto muy reciente y sin validacion comunitaria.
- Dependencia del formato ONNX y de la herramienta de exportacion de moments-ai para reproducir el pipeline.

## Enlaces

- Repositorio: https://huggingface.co/anerinck/moments-ai
- SigLIP 2 base: https://huggingface.co/google/siglip2-base-patch16-256
- SigLIP 2 so400m: https://huggingface.co/google/siglip2-so400m-patch16-384
- NSFW ViT: https://huggingface.co/Falconsai/nsfw_image_detection/tree/96cb0d0342c7afb80cab76ecc58b265fa44da256
- YuNet: https://huggingface.co/opencv/face_detection_yunet/tree/3cc26e7f1014a5ee5d74a42acee58bafc9d0a310
- SFace: https://huggingface.co/opencv/face_recognition_sface/tree/3d7082438a6e4551e840c9b2bb60b71e8da4b524
