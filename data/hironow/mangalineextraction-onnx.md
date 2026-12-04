# hironow/MangaLineExtraction-ONNX

## Resumen

MangaLineExtraction-ONNX es la exportacion a formato ONNX del modelo MangaLineExtraction, una red neuronal convolucional disenada para extraer las lineas estructurales de una pagina de manga. El modelo elimina los tramados (screentones) y el sombreado, conservando unicamente el dibujo de linea, lo que lo convierte en una herramienta util para pipelines de restauracion, coloreado automatico o vectorizacion de manga.

El modelo original fue desarrollado por Chengze Li, Xueting Liu y Tien-Tsin Wong (repositorio ljsabc/MangaLineExtraction_PyTorch) y entrenado sobre un dataset de manga no publicado por los autores. Esta version concreta ha sido exportada por el usuario hironow a partir de los pesos originales `erika.pth` de la release v1, con verificacion de hashes SHA-256 y comprobaciones de equivalencia numerica frente al modelo PyTorch original.

La relevancia de esta ficha radica en que ofrece el modelo en un formato portable (ONNX) con dos precisiones (fp32 y fp16), lo que facilita su despliegue en entornos sin PyTorch, incluidos navegadores o runtimes ligeros. No es un modelo de lenguaje ni un transformer generativo, sino una red de image-to-image especializada y de proposito muy concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional (CNN) de image-to-image, exportada a ONNX (opset 17) |
| Parametros totales | no disponible (el repo contiene 707 tensores: 610 float32 y 97 int64) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp32 y fp16 (no se documentan otras cuantizaciones) |
| Idiomas soportados | no aplica (procesamiento de imagen, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | ONNX (`line-fp32.onnx`, `line-fp16.onnx`) |
| Entrada | `image`: tensor `[1, 1, H, W]` float32 en escala de grises, rango 0-255, H y W multiplos de 16 |
| Salida | `line`: tensor `[1, 1, H, W]`, 0 para linea y 255 para blanco, recortado dentro del grafo |
| Tamano del repo | 0.3 GB (fp32: 172.524.987 bytes; fp16: 86.477.077 bytes) |
| Libreria | onnx / onnxruntime |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional de image-to-image, no un transformer. El modelo original incluye un modulo `res_skip` con conexiones residuales, cuyas claves se renombraron durante la conversion para cargar los pesos con `strict=True` y garantizar que no se descartara ningun tensor. La exportacion se realizo con `torch.onnx.export` (`dynamo=False`, opset 17), con ejes dinamicos en altura y anchura.

El entrenamiento original se llevo a cabo sobre un dataset de manga no publicado por los autores (Chengze Li, Xueting Liu y Tien-Tsin Wong), por lo que no se dispone de informacion sobre el numero de tokens, la composicion del dataset ni si hubo tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). La innovacion tecnica destacable de esta version es la conversion a fp16 con `keep_io_types=True` y `max_finite_val=65504`, anadiendo `BatchNormalization` a la lista de operaciones excluidas de la conversion porque las varianzas en ejecucion alcanzan 245408, fuera del rango de float16; por ello la normalizacion permanece en float32 y las entradas y salidas siguen siendo float32.

## Capacidades

- Extraccion de lineas estructurales de paginas de manga: separa el dibujo de linea del tramado y el sombreado.
- Procesamiento de imagen en escala de grises con entrada `[1, 1, H, W]` y salida de la misma forma.
- Salida binaria aproximada (0 para linea, 255 para blanco), lista para umbralizacion o postprocesado.
- Ejecucion en ONNX Runtime, incluido CPU, sin dependencia de PyTorch.
- Dos variantes de precision (fp32 y fp16) con entradas y salidas en float32 en ambos casos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual y de una sola pasada.

## Casos de uso

- Restauracion de manga escaneado: se alimenta la pagina en grises y se obtiene una capa de lineas limpia que puede recomponerse con el color original para eliminar ruido de escaneo o tramado defectuoso.
- Coloreado automatico: la salida de lineas sirve como guia estructural para modelos de colorizacion, ya que separa el trazo del relleno de tramas.
- Vectorizacion de dibujo: al aislar las lineas sobre fondo blanco, la salida es adecuada como entrada a un trazador de vectores (por ejemplo, potrace) para producir SVG.
- Limpieza de bocetos y entintado: util para convertir bocetos con sombreado en lineas limpias antes de un entintado digital.
- Preprocesado en pipelines de OCR de manga: al eliminar tramados y sombreado se facilita la deteccion de globos de texto y la lectura posterior.
- Despliegue en aplicaciones ligeras o web: al estar en ONNX y en fp16 (86 MB), puede ejecutarse en entornos sin GPU o en el navegador via ONNX Runtime Web, con latencia baja en imagenes de tamano moderado.
- Creacion de datasets de line-art: generacion masiva de pares (pagina, lineas) para entrenar otros modelos de difusion o de restauracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (PSNR, SSIM, FID, etc.) en la informacion disponible. La model card unicamente documenta comprobaciones de equivalencia numerica frente al modelo PyTorch original sobre 10 imagenes sinteticas (trazos negros sobre blanco, imagenes en blanco y negro, margen blanco y ruido uniforme; no paginas de manga reales):

| Comparacion | Diferencia maxima absoluta | Limite | Diferencia media | Limite |
|---|---|---|---|---|
| fp32 ONNX vs PyTorch | 0.0027 | 0.255 (0.1% del rango 0-255) | no disponible | no disponible |
| fp16 ONNX vs fp32 ONNX | 3.97 | 16 | 0.0216 | 1 |

Ademas, todos los ficheros pasan `onnx.checker.check_model(full_check=True)` y la compilacion es reproducible byte a byte en dos ejecuciones en la misma maquina.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo fp16 ocupa aproximadamente 86 MB y el fp32 unos 172 MB en disco, por lo que la memoria necesaria en ejecucion es del orden de cientos de MB, dominada por las activaciones segun el tamano de la imagen.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (CUDA o TensorRT); no requiere GPU de gama alta. Una RTX 3060 o superior es mas que suficiente; tambien funciona en CPU.
- Cabe en cualquier GPU consumer, e incluso en CPU y en entornos sin GPU.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, DirectML), ONNX Runtime Web para navegador, y conversion adicional a otros runtimes compatibles con ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y del tamano de la imagen (H y W multiplos de 16).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MangaLineExtraction-ONNX (este) | CNN image-to-image | no disponible | no aplica | MIT | ONNX |
| ljsabc/MangaLineExtraction_PyTorch | CNN image-to-image (original) | no disponible | no aplica | MIT | PyTorch (`erika.pth`) |
| Otros extractores de line-art (p. ej. Anime2Sketch, Informative Drawings) | CNN / GAN image-to-image | no disponible | no aplica | variable | PyTorch |

La comparacion cuantitativa de rendimiento frente a alternativas no esta disponible en la informacion proporcionada. La diferencia principal de esta version es el formato ONNX con verificacion de hashes y equivalencia numerica documentada, frente al original en PyTorch.

## Limitaciones y advertencias

- El modelo fue entrenado sobre un dataset de manga no publicado; no se dispone de informacion sobre sesgos, composicion ni cobertura de estilos.
- Riesgo de artefactos en imagenes que no sean paginas de manga (fotografias, ilustraciones a color, textos): la validacion documentada se hizo solo con imagenes sinteticas.
- La entrada debe ser escala de grises en rango 0-255 y con H y W multiplos de 16; el padding corre a cargo del llamador (la app original usa blanco 255, mientras que el script upstream usa 1).
- La salida es una imagen de lineas, no un texto ni una estructura semantica; no ofrece deteccion de globos, personajes ni paneles.
- La variante fp16 mantiene la normalizacion por lotes en float32 por limitaciones de rango; no es una conversion fp16 completa.
- No hay distribucion ONNX de referencia con la que comparar hashes ni grafo, segun indica la propia model card.
- Licencia MIT: permite uso comercial, pero se recomienda conservar los avisos de `LICENSE` y `NOTICE` y citar a los autores originales.
- El repositorio no contiene el dataset de entrenamiento original.

## Enlaces

- Hugging Face: https://huggingface.co/hironow/MangaLineExtraction-ONNX
- Repositorio original en PyTorch: https://github.com/ljsabc/MangaLineExtraction_PyTorch
- Ficheros del modelo: `line-fp32.onnx`, `line-fp16.onnx` (incluidos en el repositorio de Hugging Face)
- Pesos originales: `erika.pth` de la release v1 del repositorio ljsabc/MangaLineExtraction_PyTorch (commit `88e757abf6cd0c43da7a04048590216fd9b38d6b`)
