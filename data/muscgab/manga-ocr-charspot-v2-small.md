# muscgab/manga-ocr-charspot-v2-small

## Resumen

manga-ocr-charspot-v2-small es un modelo de reconocimiento optico de caracteres (OCR) especializado en bocadillos de texto de manga japones. Lo desarrolla muscgab y se publica bajo licencia Apache-2.0 con 10,3 millones de parametros. A diferencia de los OCR clasicos de tipo secuencia a secuencia, este modelo no emplea decodificador de texto: detecta cada caracter del recorte, lo clasifica y predice el orden de lectura, devolviendo ademas la caja delimitadora y una puntuacion de confianza por caracter.

El modelo forma parte de la segunda generacion de la familia charspot, que incluye variantes de 47,2 M (base), 10,3 M (small), 5,3 M (tiny) y 1,9 M (nano). Su relevancia actual radica en la relacion entre precision y coste: con 10,3 M de parametros alcanza un 95,88 % de coincidencia exacta en el benchmark JMangaBench_Read y un 91,83 % en JMangaBench_Hard, superando a modelos de 111 M a 959 M parametros y ejecutandose en CPU a unos 11-12,5 ms por recorte en modo `fast`. El repositorio ocupa 0,1 GB e incluye pesos en safetensors y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (detector y clasificador de caracteres sin decodificador de texto; el autor no detalla el backbone) |
| Parametros totales | 10.324.821 (10,3 M) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (entrada: recorte de un unico bocadillo de texto, no una pagina completa) |
| Tipos de cuantizacion | no disponible; se ofrecen ficheros ONNX por defecto y `fast` (41,8 y 41,9 MB) y pesos safetensors (41,3 MB) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (`model.onnx`, `model_fast.onnx`, `model.safetensors`) |

## Arquitectura y entrenamiento

El modelo opera como un sistema de deteccion de personajes: recibe un recorte de imagen RGB de un solo bocadillo (`img [1, 3, H, W]`, float32, rango 0-255) y produce para cada caracter su etiqueta, su caja y su puntuacion, junto con el texto ordenado segun el orden de lectura japones. La salida no pasa por un decodificador autoregresivo, lo que elimina el coste asociado a la generacion secuencial y explica la baja latencia en CPU. La arquitectura concreta del backbone no esta detallada en la informacion disponible.

El entrenamiento se realizo sobre el dataset `JustANormalTinkerer/animetext-ocr`. Segun la model card, se eliminaron los recortes de entrenamiento de 8 o mas caracteres cuyo texto coincidia con una etiqueta de JMangaBench_Read para evitar contaminacion. No se aplico deduplicacion de imagenes a nivel de pagina, por lo que no se puede descartar una pequena superposicion. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion; el modelo devuelve directamente cadenas de texto y anotaciones por caracter.

## Capacidades

- Reconocimiento de texto japones en recortes de bocadillos de manga, con devolucion de cadena de texto.
- Deteccion de la posicion de cada caracter (caja delimitadora) y puntuacion de confianza individual.
- Prediccion del orden de lectura propio del manga a partir de la disposicion espacial de los personajes.
- Modo `read` que devuelve texto mas la lista de caracteres con caja y score.
- Procesamiento por lotes de recortes (`ocr([...])`).
- Variante `fast` con lectura de imagen reducida previa y reevaluacion a resolucion completa solo en caso de duda.
- Ejecucion en CPU mediante ONNX Runtime y exportacion a PyTorch.
- No soporta tool calling, function calling, agentes, vision general, audio ni otros idiomas distintos del japones.

## Casos de uso

- Traduccion automatica de manga: el modelo extrae el texto y el orden de lectura de cada bocadillo como paso previo al pipeline de traduccion, gracias a su precision exacta del 95,88 % en JMangaBench_Read sin necesidad de GPU.
- Digitalizacion de colecciones de manga: procesado masivo por lotes de miles de recortes en CPU (11-12,5 ms por recorte en modo `fast` con Xeon Gold 6148) para construir bases de texto indexables.
- Sistemas de lectura asistida: superposicion del texto reconocido sobre la imagen original usando las cajas por caracter que devuelve `read`.
- Control de calidad editorial: deteccion de errores de OCR a partir de las puntuaciones de confianza por caracter, que permiten marcar los bocadillos que requieren revision humana.
- Integracion en aplicaciones de escritorio o moviles de bajo recurso: el modelo cabe en 0,1 GB de repositorio y funciona con ONNX Runtime en CPU, sin dependencia de GPU ni de servicios en la nube.
- Investigacion en OCR de manga: punto de partida ligero para comparar estrategias de deteccion de personajes frente a decodificadores secuenciales en los benchmarks JMangaBench_Read y JMangaBench_Hard.
- Preprocesado para pipelines multimodales: extraccion de texto y geometria de bocadillos para alimentar modelos de vision y lenguaje o sistemas de busqueda sobre contenido de manga.

## Benchmarks y rendimiento

| Modelo | Parametros | Read EM % ↑ | Read CER % ↓ | Hard EM % ↑ | Hard CER % ↓ |
|---|---:|---:|---:|---:|---:|
| v2-base | 47,2 M | 96,69 | 0,45 | 93,77 | 2,42 |
| **v2-small** | **10,3 M** | **95,88** | **0,60** | **91,83** | **3,13** |
| v2-tiny | 5,3 M | 95,40 | 0,68 | 90,81 | 3,55 |
| v2-nano | 1,9 M | 93,09 | 0,99 | 87,14 | 5,28 |
| base (primera serie) | 44,2 M | 95,44 | 0,84 | 90,23 | 4,05 |
| small (primera serie) | 11,0 M | 93,01 | 1,28 | 75,77 | 10,68 |
| nano (primera serie) | 1,7 M | 90,10 | 2,01 | 66,59 | 17,15 |
| ns3-98k | 131 M | 96,58 | 0,65 | 93,16 | 2,78 |
| Hayai v2.7 Supernova (auto) | 158 M | 96,20 | 0,73 | 91,90 | 3,10 |
| manga-ocr-base-CPT-flex | 111 M | 92,21 | 1,44 | 76,45 | 10,39 |
| PaddleOCR-VL-1.6 manga LoRA v6 | 959 M | 90,06 | 1,93 | 80,40 | 8,56 |
| PaddleOCR-VL-1.6 manga LoRA v8_preview | 906 M | no medido | no medido | 86,83 | 5,76 |
| PaddleOCR-VL-For-Manga | 959 M | 88,52 | 1,88 | no medido | no medido |
| mangaOCR | 111 M | 79,08 | 4,68 | 31,71 | 47,96 |

Los benchmarks son JMangaBench_Read v1.3.4 (7.745 recortes) y JMangaBench_Hard v1.2 (2.939 recortes), evaluados con `eval/score.py` (RIN v1.2). EM es el porcentaje de recortes leidos sin ningun error y CER la tasa de error por caracter. En los 4.638 recortes anadidos en Read v1.3 no usados para seleccion de checkpoint, v2-small obtiene un 95,92 % de EM.

Velocidad en CPU (ms por recorte, media de 100 recortes, un recorte cada vez, sin redimensionado, 4 hilos):

| Modo | M1 Pro | M1 Pro, fast | Xeon 6148 | Xeon 6148, fast |
|---|---:|---:|---:|---:|
| v2-small | 28,5 | 11,0 | 27,7 | 12,5 |

En modo `fast`, el EM en ambos benchmarks queda dentro de 0,34 puntos del fichero por defecto.

## Requisitos de hardware

- Inferencia en CPU: escenario principal del modelo. Con el fichero `model.onnx` ocupa unos 42 MB en disco y requiere poca memoria RAM; se recomienda ONNX Runtime en CPU.
- GPU consumer: no es el entorno recomendado. Como referencia, una RTX 2080 Ti tarda 14,5 ms por recorte, por debajo del rendimiento en CPU con `fast`. En una RTX 4070 con cuDNN 9.10 y PyTorch 2.10 se detecta un problema conocido de latencia (unos 0,4 s cuando el tamano del recorte cambia respecto al anterior; con cuDNN 9.1 baja a unos 0,03 s). El texto no se ve afectado y `v2-base` no presenta este problema.
- Despliegue: la libreria `manga-ocr-charspot` (instalacion con extras `[cpu]`) soporta los backends ONNX (`onnx`) y PyTorch. No se indica soporte para vLLM, TGI, llama.cpp ni Ollama.
- Latencia: 11-12,5 ms por recorte en modo `fast` y 27,7-28,5 ms en modo por defecto, con 4 hilos de CPU.
- Flujos de trabajo: el primer uso descarga automaticamente los ficheros necesarios y verifica su SHA-256.

## Comparativa con modelos similares

| Modelo | Parametros | Read EM % | Hard EM % | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| manga-ocr-charspot-v2-small | 10,3 M | 95,88 | 91,83 | Apache-2.0 | Hub de Hugging Face (ONNX y safetensors) |
| ns3-98k | 131 M | 96,58 | 93,16 | no disponible | listado en el leaderboard de JMangaBench |
| Hayai v2.7 Supernova (auto) | 158 M | 96,20 | 91,90 | no disponible | listado en el leaderboard de JMangaBench |
| mangaOCR | 111 M | 79,08 | 31,71 | no disponible | listado en el leaderboard de JMangaBench |
| PaddleOCR-VL-For-Manga | 959 M | 88,52 | no medido | no disponible | listado en el leaderboard de JMangaBench |

## Limitaciones y advertencias

- La entrada debe ser un recorte de un unico bocadillo de texto; el modelo no procesa paginas completas ni localiza bocadillos en una pagina.
- Solo soporta japones. No hay datos de otros idiomas ni de escritura horizontal mixta.
- Conflicto de interes: los benchmarks JMangaBench_Read y JMangaBench_Hard y estos modelos provienen del mismo autor. Las versiones del 26 de diciembre de 2026 corrigieron y eliminaron recortes, en parte seleccionados segun donde los modelos OCR diferian de las etiquetas, por lo que favorecen ligeramente a la serie v2.
- Las puntuaciones de otros modelos proceden de los leaderboards publicos y corresponden a los pesos probados alli; versiones mas recientes podrian obtener resultados superiores.
- El conjunto de desarrollo (Read v1.2 y 500 recortes fijos de Hard) se uso para parar el entrenamiento y elegir checkpoints, por lo que los resultados en esos recortes son ligeramente optimistas.
- No se aplico deduplicacion de imagenes a nivel de pagina, por lo que podria existir una pequena superposicion entre entrenamiento y evaluacion.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda validar el rendimiento sobre datos propios antes de llevarlo a produccion.
- En GPU con cuDNN 9.10 se ha observado un aumento considerable de la latencia cuando cambia el tamano del recorte; solo se ha probado en la RTX 4070 y con este fichero.
- No se han documentado sesgos especificos, riesgo de alucinacion ni comportamiento fuera del dominio de bocadillos de manga; al no existir decodificador de texto, el modelo no genera texto que no corresponda a caracteres detectados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muscgab/manga-ocr-charspot-v2-small
- Variante v2-base: https://huggingface.co/muscgab/manga-ocr-charspot-v2-base
- Variante v2-tiny: https://huggingface.co/muscgab/manga-ocr-charspot-v2-tiny
- Variante v2-nano: https://huggingface.co/muscgab/manga-ocr-charspot-v2-nano
- Repositorio GitHub: https://github.com/muscgab/manga-ocr-charspot
- Benchmark JMangaBench_Read: https://github.com/muscgab/JMangaBench_Read
- Benchmark JMangaBench_Hard: https://github.com/muscgab/JMangaBench_Hard
- Dataset de entrenamiento: https://huggingface.co/datasets/JustANormalTinkerer/animetext-ocr
