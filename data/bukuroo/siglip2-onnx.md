# bukuroo/SigLIP2-ONNX

## Resumen

SigLIP2-ONNX es un repositorio de redistribucion que empaqueta en formato ONNX los pesos completos (full-precision) de la familia SigLIP2, el modelo de vision-lenguaje contrastivo desarrollado por Google. SigLIP2 (Sigmoid Loss for Language-Image Pre-training, version 2) es la evolucion del modelo SigLIP original y se emplea principalmente como codificador de imagen y texto para tareas de alineacion vision-lenguaje: clasificacion zero-shot, retrieval imagen-texto, segmentacion guiada por texto y como torre visual en pipelines multimodales (por ejemplo, PaliGemma 2). Este repositorio concreto no entrena ni modifica el modelo, sino que republica los grafos ONNX con nombres de fichero compatibles con la herramienta ezonnx.

El autor (bukuroo) recopila 15 variantes de la familia, cubriendo tamanos base, large, so400m y giant-opt, con resoluciones de parche 14 o 16 y tamanos de imagen de entrada de 224, 256, 384 o 512 pixeles. El repositorio ocupa 55,8 GB porque incluye todas las variantes en precision completa (fp32), sin cuantizar. La licencia es Apache 2.0, heredada de los modelos originales de Google y de los ONNX de onnx-community.

Su relevancia practica reside en que ofrece los pesos ONNX listos para desplegar en runtimes de inferencia (ONNX Runtime, TensorRT, OpenVINO) sin depender de PyTorch, algo util para servir modelos de vision-lenguaje en produccion con latencia controlada y en entornos donde el stack Python/PyTorch no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer dual (codificador de imagen ViT + codificador de texto), preentrenamiento contrastivo con perdida sigmoide |
| Parametros totales | no disponible (varia por variante: base, large, so400m, giant-opt) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision-lenguaje; longitud de secuencia de texto no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos en precision completa; no se listan variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (full-precision) |

Variantes incluidas en el repositorio:

| Variante | Resolucion de entrada | Tamano de parche |
|---|---|---|
| base-patch16-224 | 224 | 16 |
| base-patch16-256 | 256 | 16 |
| base-patch16-384 | 384 | 16 |
| base-patch16-512 | 512 | 16 |
| base-patch32-256 | 256 | 32 |
| large-patch16-256 | 256 | 16 |
| large-patch16-384 | 384 | 16 |
| large-patch16-512 | 512 | 16 |
| so400m-patch14-224 | 224 | 14 |
| so400m-patch14-384 | 384 | 14 |
| so400m-patch16-256 | 256 | 16 |
| so400m-patch16-384 | 384 | 16 |
| so400m-patch16-512 | 512 | 16 |
| giant-opt-patch16-256 | 256 | 16 |
| giant-opt-patch16-384 | 384 | 16 |

## Arquitectura y entrenamiento

SigLIP2 es un modelo de alineacion vision-lenguaje compuesto por dos torres transformer: un Vision Transformer (ViT) que procesa la imagen dividida en parches y un codificador de texto que procesa la descripcion. A diferencia de CLIP, que usa una perdida softmax sobre el lote, SigLIP emplea una perdida sigmoide por par imagen-texto, lo que mejora la eficiencia del entrenamiento y permite lotes mas grandes sin normalizacion global. La version 2 incorpora mejoras de entrenamiento y datos respecto a SigLIP original, aunque la model card de este repositorio no detalla el numero de tokens de entrenamiento ni la composicion del dataset.

El repositorio no aporta informacion sobre el proceso de entrenamiento (RLHF, DPO, datos de preentrenamiento, innovaciones tecnicas adicionales). Los grafos ONNX y los pesos son identicos a los publicados por onnx-community; el autor solo renombra los ficheros para compatibilidad con ezonnx. No se documentan tecnicas como decodificacion especulativa ni atencion lineal, ya que no aplican a un modelo contrastivo de este tipo.

## Capacidades

- Codificacion de imagenes y textos en un espacio latente compartido para comparacion directa (similitud coseno).
- Clasificacion zero-shot de imagenes mediante prompts de texto, sin reentrenamiento.
- Retrieval imagen-texto y texto-imagen (busqueda semantica multimodal).
- Segmentacion guiada por texto (text-conditioned segmentation) cuando se combina con cabezas de segmentacion.
- Base para modelos vision-lenguaje generativos: la torre visual de SigLIP2 se usa en PaliGemma 2 y otras arquitecturas VLM.
- Soporte de multiples resoluciones de entrada (224, 256, 384, 512) y tamanos de parche (14, 16, 32) segun variante.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling, agentes y razonamiento multi-paso: no aplica (no es un modelo generativo de texto).

## Casos de uso

- Busqueda visual en catalogos de producto: indexar embeddings de imagen con la torre visual y consultar con texto para recuperar articulos similares; el modelo es adecuado por su alineacion contrastiva y su licencia Apache 2.0 para uso comercial.
- Moderacion de contenido asistida por texto: clasificar imagenes contra descripciones textuales de politicas (zero-shot) sin entrenar un clasificador especifico, aprovechando la flexibilidad de prompts.
- Etiquetado automatico de imagenes en pipelines de datos: generar etiquetas zero-shot para grandes volumenes de imagenes antes de un entrenamiento supervisado, reduciendo el coste de anotacion manual.
- Componente visual de un VLM en produccion: usar la variante so400m o giant-opt como torre de imagen dentro de un pipeline multimodal (por ejemplo, PaliGemma 2) desplegado con ONNX Runtime.
- Recuperacion multimodal en sistemas de documentacion: indexar capturas, diagramas y figuras tecnicas junto a sus pies de foto para busqueda cruzada texto-imagen.
- Segmentacion guiada por texto en imagenes medicas o industriales: combinar el codificador con cabezas de segmentacion para aislar regiones descritas por texto (por ejemplo, "defecto en la superficie").
- Despliegue en entornos sin PyTorch: servir el modelo en C++, C# o Java mediante ONNX Runtime, util en aplicaciones de escritorio o dispositivos edge donde el stack Python no esta disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la variante. Las variantes base (ViT-B) en fp32 requieren del orden de 1-2 GB; las variantes large y so400m, entre 2 y 4 GB; la variante giant-opt, varios GB adicionales. No se dispone de cifras exactas en la informacion proporcionada.
- GPU recomendadas: para las variantes base y large, una RTX 4090 (24 GB) o A100 40 GB son suficientes; para giant-opt en fp32 se recomienda A100 80 GB o H100.
- Cabe en GPU de consumo: si, las variantes base, large y so400m caben en GPUs consumer con 8-24 GB (RTX 3060, 4070, 4090) en fp32; las variantes giant-opt pueden requerir cuantizacion o GPUs de mayor memoria.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), TensorRT, OpenVINO, y cualquier runtime compatible con ONNX. El repositorio esta pensado para ezonnx.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| SigLIP2-ONNX (este repo) | base, large, so400m, giant-opt | 224-512 px | Apache 2.0 | ONNX fp32 | Hugging Face |
| SigLIP original (google/siglip) | base, large, so400m | 224-384 px | Apache 2.0 | PyTorch, ONNX | Hugging Face |
| CLIP (openai/clip-vit-*) | ViT-B/L | 224 px | MIT | PyTorch, ONNX | Hugging Face |
| OpenCLIP | ViT-B/L/H | 224-256 px | MIT / Apache 2.0 segun variante | PyTorch | Hugging Face |

La comparativa se limita a datos de disponibilidad y licencia; no se dispone de resultados de benchmarks en la informacion proporcionada para comparar rendimiento numerico.

## Limitaciones y advertencias

- El repositorio es una redistribucion: no aporta mejoras ni cambios respecto a los ONNX de onnx-community; cualquier problema de calidad es heredado de los modelos originales.
- Pesos en precision completa (fp32): el repositorio ocupa 55,8 GB y no incluye variantes cuantizadas, lo que limita su uso en entornos con poca memoria.
- Sesgos conocidos: no documentados en la informacion; los modelos contrastivos de vision-lenguaje suelen heredar sesgos de sus datasets de entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la clasificacion zero-shot puede producir etiquetas incorrectas cuando las descripciones textuales no se alinean bien con el contenido visual.
- Limitaciones de contexto o idioma: no disponibles; el rendimiento en idiomas distintos del ingles no esta documentado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento originales de SigLIP2 para cumplir con requisitos de atribucion.
- Para produccion: validar cada variante (resolucion y tamano de parche) contra el caso de uso concreto, ya que el rendimiento varia significativamente entre configuraciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bukuroo/SigLIP2-ONNX
- Modelo original base-patch16-256: https://huggingface.co/google/siglip2-base-patch16-256
- Modelo original base-patch16-224: https://huggingface.co/google/siglip2-base-patch16-224
- Modelo original base-patch16-384: https://huggingface.co/google/siglip2-base-patch16-384
- Modelo original base-patch16-512: https://huggingface.co/google/siglip2-base-patch16-512
- Modelo original base-patch32-256: https://huggingface.co/google/siglip2-base-patch32-256
- Modelo original giant-opt-patch16-256: https://huggingface.co/google/siglip2-giant-opt-patch16-256
- Modelo original giant-opt-patch16-384: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Modelo original large-patch16-256: https://huggingface.co/google/siglip2-large-patch16-256
- Modelo original large-patch16-384: https://huggingface.co/google/siglip2-large-patch16-384
- Modelo original large-patch16-512: https://huggingface.co/google/siglip2-large-patch16-512
- Modelo original so400m-patch14-224: https://huggingface.co/google/siglip2-so400m-patch14-224
- Modelo original so400m-patch14-384: https://huggingface.co/google/siglip2-so400m-patch14-384
- Modelo original so400m-patch16-256: https://huggingface.co/google/siglip2-so400m-patch16-256
- Modelo original so400m-patch16-384: https://huggingface.co/google/siglip2-so400m-patch16-384
- Modelo original so400m-patch16-512: https://huggingface.co/google/siglip2-so400m-patch16-512
- ONNX de referencia base-patch16-256: https://huggingface.co/onnx-community/siglip2-base-patch16-256-ONNX
- ONNX de referencia giant-opt-patch16-384: https://huggingface.co/onnx-community/siglip2-giant-opt-patch16-384-ONNX
- ONNX de referencia so400m-patch14-384: https://huggingface.co/onnx-community/siglip2-so400m-patch14-384-ONNX
