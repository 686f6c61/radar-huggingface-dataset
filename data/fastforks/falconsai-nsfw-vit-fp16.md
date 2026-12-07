# fastforks/falconsai-nsfw-vit-fp16

## Resumen

`fastforks/falconsai-nsfw-vit-fp16` es una conversion a float16 del modelo `Falconsai/nsfw_image_detection`, un clasificador de imagenes basado en Vision Transformer (ViT) disenado para detectar contenido no apto para todo publico (NSFW). El modelo original fue publicado por Falconsai; esta version la mantiene el proyecto fastforks, que se dedica a redistribuir pesos en precision reducida sin reentrenamiento. La relevancia de esta ficha es practica: se trata de un artefacto de cuantizacion reproducible, no de un modelo nuevo, y su utilidad depende enteramente del modelo base.

El modelo resuelve un problema acotado de moderacion automatica de imagenes: clasificar una imagen como `normal` o `nsfw`. No es un modelo generativo ni un LLM, por lo que no tiene ventana de contexto, no soporta tool calling ni razonamiento multi-paso. La conversion a float16 reduce el peso del fichero de pesos de 343,2 MB a 172,2 MB, aproximadamente la mitad, manteniendo las mismas claves, formas y tensores enteros que el original.

La relevancia actual es de tipo operativo: permite desplegar el clasificador con menor huella de memoria y menor ancho de banda de descarga, con una verificacion explicita de que las salidas coinciden con las del modelo float32 original en las pruebas del publicador. Para cualquier decision de produccion, sin embargo, conviene evaluar el modelo base, su dataset de entrenamiento y sus tasas de error reales, que no se documentan en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) para clasificacion de imagenes; deriva de `Falconsai/nsfw_image_detection` |
| Parametros totales | no disponible (el tamano del fichero de pesos es de 172,2 MB en float16) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | float16 (74 de 200 tensores en coma flotante convertidos; el resto se mantiene en float32) |
| Idiomas soportados | no disponible (clasificador de imagenes; las etiquetas son `normal` y `nsfw`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`falconsai-nsfw-vit-fp16.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base: un Vision Transformer para clasificacion binaria de imagenes. Esta version no introduce cambios arquitectonicos; solo reduce la precision de parte de los pesos. Segun la model card, cada valor float16 es el redondeo del valor float32 original, y se conservan en float32 las estadisticas de normalizacion, los embeddings de posicion y de token, los tensores de dimension 0 y 1, y cualquier matriz que float16 alteraria de forma perceptible (valores absolutos superiores a 65504 o error relativo superior a 1e-3). Las claves, las formas y los tensores enteros no cambian.

El proceso de conversion es determinista y se realiza con el script `convert_fp16.py` del repositorio fastforks (commit `ab4505eba`). No hay reentrenamiento, ajuste fino, RLHF ni DPO en esta publicacion. La verificacion reportada por el publicador compara la salida del fichero float16 con la del float32 original en CUDA (NVIDIA GeForce RTX 5060 Ti, torch 2.14.1+cu130): en modo portable el error medio y maximo de los logits es 0,004038 / 0,004751 frente a los limites 0,009 / 0,011, y en modo kernels 0,005991 / 0,007191; la salida del fichero float16 es identica a la del original en ambos modos. La model card no documenta el dataset de entrenamiento del modelo base ni el numero de imagenes utilizadas.

## Capacidades

- Clasificacion de imagenes en dos clases: `normal` y `nsfw`.
- Deteccion de contenido no apto para todo publico en imagenes, como tarea de moderacion.
- Inferencia en CUDA en precision float16, con soporte del runner fastforks en modos portable y kernels.
- Carga como safetensors estandar: `load_state_dict` convierte los tensores float16 al dtype del modelo si no se usa fastforks.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision descriptiva, tool calling, agentes ni modo thinking.
- No tiene capacidades multilingues ni procesamiento de audio o video.

## Casos de uso

- Moderacion de subidas de imagen en plataformas UGC: el clasificador se ejecuta sobre cada imagen antes de publicarla y descarta o deriva a revision humana las que se etiquetan como `nsfw`; el menor tamano del fichero float16 reduce el coste de despliegue en flotas de inferencia.
- Filtrado previo en pipelines de generacion de imagenes: se aplica como etapa de seguridad despues del modelo generativo para bloquear salidas no aptas antes de mostrarlas al usuario.
- Moderacion de conjuntos de datos de entrenamiento: se recorre un corpus de imagenes y se eliminan las muestras `nsfw` antes de usarlas para entrenar o evaluar otros modelos.
- Control parental o filtrado en aplicaciones de galeria: clasificacion local de imagenes en dispositivos o servidores pequenos, donde el ahorro de memoria del float16 facilita el despliegue.
- Prefiltrado en sistemas de revision de anuncios clasificados: se marca automaticamente el contenido sospechoso y se reduce la cola de revision manual.
- Servicio interno de moderacion por API: se expone el clasificador como endpoint y se aplica a imagenes enviadas por otros servicios; la licencia Apache-2.0 permite integrarlo en productos comerciales.
- Evaluacion comparativa de cuantizacion: sirve como caso de estudio de conversion float32 a float16 con verificacion de equivalencia de salidas, util para equipos que preparan sus propios artefactos reducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la verificacion de equivalencia de la conversion, que no es un benchmark de calidad del clasificador:

| Modo | Error medio / maximo de logits (este fichero) | Error medio / maximo de logits (original) | Salida frente al original | Resultado |
|---|---|---|---|---|
| portable | 0,004038 / 0,004751 (limites 0,009 / 0,011) | 0,004038 / 0,004751 (limites 0,009 / 0,011) | identica | PASS |
| kernels | 0,005991 / 0,007191 (limites 0,009 / 0,011) | 0,005991 / 0,007191 (limites 0,009 / 0,011) | identica | PASS |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 172,2 MB en float16; con activaciones y buffers de un ViT pequeno, el consumo cabe holgadamente en cualquier GPU consumer con 2 GB o mas de VRAM.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; la verificacion del publicador se hizo en una GeForce RTX 5060 Ti. Tambien es viable en CPU para volumenes moderados.
- Cabe en GPU consumer: si, practicamente en todas las GPU consumer modernas, incluidas las de gama baja.
- Opciones de despliegue: el runner fastforks en modos portable y kernels; como safetensors estandar se puede cargar con PyTorch (`load_state_dict`) y servir con frameworks de clasificacion de imagenes. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un clasificador de vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/falconsai-nsfw-vit-fp16` | no disponible (pesos de 172,2 MB en float16) | no aplica | sin benchmarks publicados; equivalencia verificada frente al original | Apache-2.0 | Hugging Face |
| `Falconsai/nsfw_image_detection` (modelo base) | no disponible (pesos de 343,2 MB en float32) | no aplica | sin benchmarks publicados en esta ficha | Apache-2.0 | Hugging Face |
| Otros clasificadores NSFW de ViT | no disponible | no aplica | no disponible | variable | no disponible |

La unica comparacion documentada es con el modelo base: misma arquitectura y mismas salidas verificadas, con la mitad de tamano del fichero de pesos. No se dispone de datos para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo nuevo: hereda todas las limitaciones del modelo base `Falconsai/nsfw_image_detection`, cuyo dataset de entrenamiento y tasas de error no se documentan en esta ficha.
- Riesgo de falsos positivos y falsos negativos en moderacion: un clasificador binario puede marcar imagenes legitimas como `nsfw` o dejar pasar contenido no apto; se recomienda umbral configurable y revision humana en casos limite.
- Sesgos desconocidos: no hay informacion sobre la composicion del dataset original ni sobre sesgos por demografia, estilo artistico o contexto cultural.
- El modelo clasifica imagenes; no procesa texto, audio ni video, y no debe presentarse como un LLM.
- La licencia Apache-2.0 permite uso comercial, pero el copyright del modelo base sigue siendo de sus autores; el `NOTICE` del repositorio describe el cambio realizado.
- El publicador (fastforks) no esta afiliado a los autores del modelo base; la verificacion de equivalencia la realiza el propio publicador y no una entidad independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-07; la adopcion en produccion es inexistente por ahora.
- El tag `not-for-all-audiences` indica que el modelo esta pensado para contenido sensible; conviene revisar las politicas de la plataforma donde se despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/falconsai-nsfw-vit-fp16
- Modelo base: https://huggingface.co/Falconsai/nsfw_image_detection
- Revision concreta del modelo base: https://huggingface.co/Falconsai/nsfw_image_detection/tree/96cb0d0342c7afb80cab76ecc58b265fa44da256
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversion: `tools/convert_fp16.py` del repositorio fastforks (commit `ab4505eba`)
