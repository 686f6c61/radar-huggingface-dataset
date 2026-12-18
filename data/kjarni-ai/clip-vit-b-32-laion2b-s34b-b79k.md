# kjarni-ai/CLIP-ViT-B-32-laion2B-s34B-b79K

## Resumen

CLIP-ViT-B-32-laion2B-s34B-b79K es un modelo de vision-lenguaje de tipo CLIP (Contrastive Language-Image Pre-training) desarrollado originalmente por LAION mediante OpenCLIP. Este repositorio, publicado por kjarni-ai, aloja los pesos sin modificaciones para su uso con la libreria Kjarni, que permite ejecutar el modelo de forma local sin runtime de Python, PyTorch ni ONNX Runtime. El modelo proyecta imagenes y descripciones textuales en un mismo espacio de embeddings, lo que habilita busqueda de imagenes por descripcion y clasificacion zero-shot.

La arquitectura combina un codificador visual ViT-B/32 (Vision Transformer con parches de 32x32) y un codificador textual, con aproximadamente 151 millones de parametros totales. Fue entrenado sobre LAION-2B, la parte en ingles de LAION-5B, con 2.000 millones de pares imagen-texto extraidos de la web. Alcanza un 66,6 % de precision top-1 zero-shot en ImageNet-1k.

Su relevancia actual reside en que ofrece una via sencilla para busqueda semantica de imagenes completamente offline en aplicaciones de escritorio y moviles, con enlaces nativos para C#, Rust, Python, C++ y Go, y un peso de repositorio de aproximadamente 0,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP: Vision Transformer ViT-B/32 (codificador visual) + transformer de texto |
| Parametros totales | 151.277.439 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (las descripciones funcionan mejor en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CLIP original: un codificador visual ViT-B/32 que divide la imagen en parches de 32x32 pixeles y un codificador textual basado en transformer. Ambos producen embeddings que se comparan mediante similitud coseno, permitiendo tareas de clasificacion zero-shot y recuperacion imagen-texto sin necesidad de fine-tuning.

Fue entrenado por LAION con OpenCLIP sobre LAION-2B, un conjunto de 2.000 millones de pares imagen-caption en ingles obtenidos de la web. El repositorio de kjarni-ai no modifica el modelo: `model.safetensors`, la configuracion, los ajustes del preprocesador y los ficheros del tokenizer son identicos byte a byte a los de `laion/CLIP-ViT-B-32-laion2B-s34B-b79K` en la revision `1a25a446712ba5ee05982a381eed697ef9b435cf`. La unica diferencia es que se omiten las copias de pesos en formato OpenCLIP y PyTorch.

## Capacidades

- Clasificacion zero-shot de imagenes: asigna etiquetas textuales a imagenes sin entrenamiento adicional.
- Busqueda de imagenes por descripcion en lenguaje natural mediante embeddings compartidos.
- Generacion de embeddings de imagen y de texto comparables por similitud coseno.
- Procesamiento de imagenes JPEG y PNG con redimensionado y recorte equivalentes al procesador original.
- Ejecucion completamente offline desde una unica libreria nativa, sin Python, PyTorch, ONNX Runtime ni servidor.
- Indexacion incremental: al anadir una carpeta de nuevo, solo se embeben los ficheros nuevos o modificados.
- Persistencia de indices entre ejecuciones mediante operaciones de guardado y carga.
- Consistencia numerica: los embeddings de imagen tienen similitud coseno superior a 0,9999 respecto a los de transformers, sin diferencias superiores a 0,001 por elemento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles en las descripciones textuales.

## Casos de uso

- Busqueda de fotos en una biblioteca local: indexar una carpeta de imagenes y recuperar las coincidentes con una descripcion en ingles ("a snowy mountain", "a red car"), util para gestores de fotos de escritorio que operan sin conexion.
- Clasificacion automatica de imagenes en aplicaciones de escritorio: asignar categorias zero-shot a imagenes nuevas sin reentrenar, por ejemplo para organizar capturas o material de archivo.
- Moderacion o filtrado de contenido en pipelines locales: comparar imagenes contra descripciones textuales de categorias no deseadas sin enviar datos a servicios externos.
- Organizacion de catalogos de producto: indexar imagenes de un catalogo y recuperar articulos por descripcion textual, aprovechando la indexacion incremental para actualizar solo los ficheros nuevos.
- Herramientas de accesibilidad: generar etiquetas descriptivas para imagenes en aplicaciones nativas mediante clasificacion zero-shot contra un conjunto de etiquetas predefinido.
- Integracion en aplicaciones moviles o embebidas: al ejecutarse desde una libreria nativa sin Python ni servidor, es adecuado para apps C#, Rust, C++ o Go que necesiten busqueda visual offline con un peso de unos 600 MB.
- Deduplicacion o agrupacion visual: generar embeddings de imagen y agrupar fotos similares por similitud coseno en flujos de gestion documental o archivo.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ImageNet-1k zero-shot top-1 | 66,6 % | Dato indicado en la model card |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo tiene unos 151 millones de parametros y un peso de repositorio de aproximadamente 0,6 GB, por lo que cabe en GPU consumer de gama media.
- GPU recomendadas: no disponible; por tamano, es viable en tarjetas consumer como RTX 3060 o superiores, aunque la model card no especifica modelos concretos.
- Cabe en GPU consumer: si, segun el tamano de pesos indicado (0,6 GB de repositorio).
- Opciones de despliegue: libreria nativa Kjarni con enlaces para Python (`pip install kjarni`), Rust (`cargo add kjarni --features image-io`), C# (`dotnet add package Kjarni`), C++ (C++23 con `kjarni.hpp`) y Go (`github.com/kjarni-ai/kjarni-go`), ademas de la CLI `kjarni image index` y `kjarni image search`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. Como referencia, el modelo base original es `laion/CLIP-ViT-B-32-laion2B-s34B-b79K`, del que este repositorio es una copia byte a byte de los pesos con un README y un empaquetado distintos orientados a la libreria Kjarni.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kjarni-ai/CLIP-ViT-B-32-laion2B-s34B-b79K | 151.277.439 | no disponible | MIT | Hugging Face, libreria Kjarni |
| laion/CLIP-ViT-B-32-laion2B-s34B-b79K | no disponible en la informacion | no disponible | MIT | Hugging Face (modelo base) |

## Limitaciones y advertencias

- Sesgos conocidos: LAION lo publica como modelo de investigacion y recomienda precaucion en usos desplegados; la model card original detalla los sesgos y limitaciones.
- Riesgo de alucinacion: al ser un modelo de embeddings y clasificacion zero-shot, no genera texto libre; el riesgo se traslada a falsos positivos en la recuperacion o clasificacion.
- Limitaciones de idioma: las descripciones textuales funcionan mejor en ingles.
- Restricciones de licencia: MIT, la misma que el original; se permite uso comercial segun los terminos de dicha licencia.
- Caveats para produccion: las puntuaciones son similitudes coseno, pequenas incluso para buenas coincidencias, por lo que solo importa su orden relativo; kjarni-ai y este alojamiento no estan afiliados ni respaldados por LAION; el modelo no incluye capacidades de generacion de texto, tool calling ni agentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/CLIP-ViT-B-32-laion2B-s34B-b79K
- Modelo base original: https://huggingface.co/laion/CLIP-ViT-B-32-laion2B-s34B-b79K
- Guia de busqueda de imagenes con CLIP en C#: https://kjarni.ai/blog/imagesearch/
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Cliente Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
