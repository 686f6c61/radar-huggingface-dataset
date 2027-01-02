# hletrd/MAGI-2-NVFP4

## Resumen

MAGI-2-NVFP4 es una cuantizacion no oficial de MAGI-2, un modelo generativo de video con audio estereo que desarrolla sand-ai (SANDAI PTE. LIMITED). La modificacion, publicada por el usuario hletrd, convierte los pesos de los expertos a formato NVFP4 calibrado mientras el resto de matrices conserva BF16, reduciendo el tamano del repositorio de 965 GB a 298,3 GB. El modelo base integra generacion de video a partir de texto (text-to-video), imagen a video (image-to-video) y audio a partir de texto (text-to-audio), ademas de variantes de referencia (R2V).

La relevancia de esta version radica en hacer viable el despliegue de un modelo de 279.322.553.320 parametros en hardware de consumo o estaciones de trabajo como NVIDIA DGX Spark, donde el modelo original no cabria. El autor reporta errores medios de salida del 5,0 % en imagen y 4,7 % en sonido frente al original, medidos sobre 16 muestras retenidas. Esta pensado para integrarse en ComfyUI mediante el wrapper ComfyUI-MAGI2Wrapper y requiere una GPU NVIDIA Ampere o superior.

La licencia MAGI Model Community License restringe el uso a fines no comerciales y prohibe expresamente utilizar el modelo o sus salidas para entrenar o mejorar otros modelos de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se detalla en la informacion proporcionada; el modelo base MAGI-2 usa expertos, segun la descripcion de pesos cuantizados) |
| Parametros totales | 279.322.553.320 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 calibrado en expertos; BF16 en el resto de matrices; 8-bit segun metadatos; text encoder en q4_k_m |
| Idiomas soportados | no disponibles |
| Licencia | MAGI Model Community License (uso no comercial) |
| Formato de pesos | safetensors (NVFP4), 40 archivos de modelo; tamano de repo 298,3 GB |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base MAGI-2 ni el proceso de entrenamiento. La model card indica que MAGI-2 genera video y sonido estereo de forma conjunta y que esta version cuantizada conserva los pesos originales en BF16 salvo en los expertos de las capas 2 a 37, almacenadas en los archivos `model-00004` a `model-00039`, que han sido recalibradas a NVFP4. El resto de archivos es identico al original.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO ni innovaciones tecnicas como decodificacion especulativa. El autor menciona un archivo W4A8 alternativo (MAGI-2-W4A8) con 15 GB menos de tamano y precision comparable segun sus propias pruebas, lo que sugiere que la familia de cuantizaciones se ha explorado en varias configuraciones, pero sin detallar la metodologia de calibracion.

## Capacidades

- Generacion de video a partir de texto (pipeline declarado `text-to-video`), con resolucion de ejemplo de 848 × 480 y clips de 5 segundos a 16 pasos.
- Generacion de audio estereo sincronizado con el video, mediante la capacidad text-to-audio integrada.
- Generacion de video a partir de una imagen inicial (image-to-video), accesible mediante plantilla I2V y el flag `--i2v`.
- Generacion de video a partir de imagenes de referencia (R2V), accesible mediante plantilla R2V y el flag `--r2v`.
- Coherencia de escenas, movimiento, rostros, manos y rotulos, segun la evaluacion cualitativa del autor sobre seis clips comparados con el modelo original.
- No se reportan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni multilingues.

## Casos de uso

- Generacion de clips de producto para prototipado creativo: el modelo produce video y audio estereo en una sola llamada, util para generar maquetas de anuncios de 5 segundos a 480p antes de pasar a produccion final con herramientas convencionales.
- Animacion de imagenes fijas (I2V): a partir de una fotografia se genera un clip con movimiento y sonido sincronizado, aplicable a la creacion de trailers, portadas animadas o contenido para redes sociales en fase de concepto.
- Generacion de video por referencia (R2V): en proyectos con personajes recurrentes se puede pasar una imagen de referencia para mantener consistencia visual entre clips, reduciendo el retrabajo en series cortas.
- Prototipado de narrativa audiovisual en estudio: gracias a la generacion conjunta de imagen y sonido, guionistas pueden validar escenas concretas con dialogo o ambiente sonoro antes de rodar.
- Evaluacion de cuantizaciones en investigacion: el repositorio incluye un metodo reproducible de comparacion (16 muestras retenidas por paso de muestreo, seis clips completos con la misma semilla) que sirve como referencia para investigar el impacto de NVFP4 en modelos generativos de gran escala.
- Despliegue en estaciones DGX Spark o entornos de laboratorio con SSD rapido: la reduccion a 298 GB permite ejecutar el modelo en hardware donde la version original de 965 GB no cabe, con un rendimiento documentado de 24 minutos por clip de 5 s en dicha plataforma.
- Generacion de audio a partir de texto: la capacidad text-to-audio del modelo base puede aprovecharse para crear pistas o ambientes sonoros estereo independientes del video.

## Benchmarks y rendimiento

El autor publica los siguientes datos de fidelidad respecto al modelo original (error medio de una llamada del modelo sobre 16 muestras retenidas, una por paso de muestreo):

| Metrica | Este archivo (NVFP4 calibrado) | NVFP4 plano |
|---|---:|---:|
| Error de salida, imagen | 5,0 % | 9,8 % |
| Error de salida, sonido | 4,7 % | 15,0 % |

El autor compara ademas con un archivo publico de 291 GB, que obtiene un error ligeramente menor en imagen (4,7 %) y ligeramente mayor en sonido (4,9 %). En la comparacion cualitativa de seis clips completos con el mismo prompt y semilla, este archivo queda mas cerca de la imagen del original en cinco de los seis; se observan diferencias en detalles pequenos (por ejemplo, faltan dos postes junto al embarcadero en el clip del lago) y el autor reporta la misma tasa de parpadeo y nitidez, sin retardo en el audio.

Tiempos medidos por el autor:

| Hardware | Configuracion | Resultado |
|---|---|---|
| NVIDIA DGX Spark | Patch del wrapper `f5a3b7b` y `--disable-cuda-malloc`, caches a 0 | 24 minutos por clip de 5 s, 848 × 480, 16 pasos |
| NVIDIA H200 | Wrapper sin modificar, sin patch | Solo se ejecutaron 4 de las 40 capas; clip completo no ejecutado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, VBench u otros) en la informacion disponible. El detalle completo de las pruebas del autor se encuentra en el archivo `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- VRAM y RAM: el modelo completo pesa 298,3 GB en disco, con aproximadamente 320 GB libres recomendados en un SSD local rapido. La model card no desglosa requisitos de VRAM por resolucion; el autor indica que cada paso lee todas las capas, por lo que la velocidad del SSD condiciona el tiempo por clip.
- GPU: NVIDIA Ampere o superior para el formato NVFP4. Se citan pruebas en NVIDIA DGX Spark y en NVIDIA H200. No se indica compatibilidad con GPUs de consumo como RTX 4090, y el volumen de pesos hace improbable que quepa completa en VRAM de una GPU de consumo.
- Ruta de despliegue: ComfyUI con el wrapper ComfyUI-MAGI2Wrapper (repositorio `mesmerlord/ComfyUI-MAGI2Wrapper`), text encoder q4_k_m descargado mediante el script `download.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 24 minutos por clip de 5 s a 848 × 480 y 16 pasos en DGX Spark. En H200 no hay datos de clip completo porque solo se ejecutaron 4 de las 40 capas.
- Ajuste de memoria: en DGX Spark se requiere aplicar el patch `dgx-spark.patch`, arrancar con `--disable-cuda-malloc` y fijar `ram_cache_gb` y `vram_cache_gb` a 0 en los ajustes del nodo.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2 (original, sand-ai) | no disponible | 965 GB | BF16 | MAGI Model Community License (no comercial) | Hugging Face: `sand-ai/MAGI-2` |
| MAGI-2-NVFP4 (este archivo) | 279.322.553.320 | 298,3 GB | NVFP4 calibrado en expertos, BF16 en el resto | MAGI Model Community License (no comercial) | Hugging Face: `hletrd/MAGI-2-NVFP4` |
| MAGI-2-W4A8 (mismo autor) | no disponible | 15 GB menos que este archivo | W4A8 | MAGI Model Community License (no comercial) | Hugging Face: `hletrd/MAGI-2-W4A8` |
| Archivo publico de 291 GB citado por el autor | no disponible | 291 GB | no disponible | no disponible | no disponible |

No se dispone de datos comparativos frente a otros modelos generativos de video-audio de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: la MAGI Model Community License y su Acceptable Use Policy prohiben el uso comercial del modelo y de sus salidas.
- Prohibicion de entrenamiento: no se puede usar el modelo ni sus salidas para entrenar o mejorar otros modelos de IA.
- No es una publicacion oficial de sand-ai: es una cuantizacion de terceros; el autor lo indica expresamente. Cualquier soporte o correccion depende de hletrd.
- Perdida de fidelidad: el error medido respecto al original es del 5,0 % en imagen y del 4,7 % en sonido sobre 16 muestras; en clips completos se observan omisiones de detalle pequeno (postes desaparecidos en un clip de lago). No se reportan resultados sobre otros prompts ni dominios.
- Riesgo de alucinacion en contenido generativo: no hay evaluacion publicada sobre coherencia temporal, fisica o contenido sensible; el unico analisis es la comparacion cualitativa del autor sobre seis clips.
- Hardware limitado: requiere GPU NVIDIA Ampere o superior con NVFP4 y aproximadamente 320 GB de SSD rapido; no hay datos de consumo en RTX 4090 u otras GPU de consumo, ni de latencia en H200 completa.
- Dependencia de ComfyUI: el flujo documentado pasa por ComfyUI y un wrapper con patch especifico para DGX Spark; no hay integracion documentada con frameworks de inferencia de servidor.
- Idiomas no documentados: la model card no declara idiomas soportados, por lo que el multilingues no esta verificado.
- Dowload: descargas 0 y 1 like en el momento de la consulta, con repositorio creado el 29 de diciembre de 2026; ecosistema de usuario practicamente inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/MAGI-2-NVFP4
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Cuantizacion alternativa del mismo autor: https://huggingface.co/hletrd/MAGI-2-W4A8
- Wrapper para ComfyUI: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper
- Benchmarks del autor: BENCHMARKS.md en el repositorio del modelo
- Lista de archivos modificados: CHANGES.md en el repositorio del modelo
- Licencia y aceptacion de uso: LICENSE y NOTICE en el repositorio del modelo
- Muestras de video: https://huggingface.co/hletrd/MAGI-2-NVFP4/tree/main/samples (baker.mp4, cafe.mp4, lakedog.mp4, potter.mp4)
- Patch para DGX Spark: dgx-spark.patch en el repositorio del modelo
