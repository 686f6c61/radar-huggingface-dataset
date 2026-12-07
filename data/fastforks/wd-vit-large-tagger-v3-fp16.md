# fastforks/wd-vit-large-tagger-v3-fp16

## Resumen

wd-vit-large-tagger-v3-fp16 es una conversion a float16 del modelo de clasificacion de imagenes SmilingWolf/wd-vit-large-tagger-v3, un tagger basado en Vision Transformer (ViT-Large) entrenado para etiquetar imagenes con un vocabulario extenso de tags. La conversion la publica fastforks, un proyecto de herramientas de conversion de pesos, y no implica reentrenamiento: cada valor float16 es el redondeo del float32 original. El modelo base lo desarrolla SmilingWolf y esta orientado a la anotacion automatica de imagenes, tarea habitual en la preparacion de datasets para generacion de imagenes.

La relevancia de esta variante es practica: reduce el peso del repositorio de 1260,4 MB a 633,0 MB, lo que facilita su despliegue en GPU con menos VRAM y acelera la carga. El modelo conserva la arquitectura y los pesos del original, con 98 de 295 tensores en float16 y el resto mantenidos en float32 (estadisticas de normalizacion, embeddings, tensores 0-d/1-d y matrices sensibles a la precision). La licencia es Apache-2.0.

Se trata de un modelo de clasificacion multietiqueta, no de un modelo generativo: produce puntuaciones por tag sobre una imagen de entrada. Su contexto, parametros activos y capacidades conversacionales no aplican en el sentido habitual de los LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Large) para clasificacion multietiqueta de imagenes |
| Parametros totales | no disponible (repo de 633,0 MB en float16; original de 1260,4 MB en float32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | float16 (98 de 295 tensores); resto en float32 |
| Idiomas soportados | no disponible (los tags del vocabulario estan en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`wd-vit-large-tagger-v3-fp16.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un Vision Transformer de tamano Large que procesa la imagen y emite logits sobre un vocabulario de tags, funcionando como clasificador multietiqueta. Esta variante no modifica la arquitectura ni los nombres de las claves: mantiene formas, tensores enteros y estructura del original. La conversion a float16 es determinista y se realiza con el script `convert_fp16.py` del repositorio fastforks.

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de imagenes, el vocabulario exacto de tags ni si hubo etapas de ajuste fino en la informacion proporcionada. La model card de esta variante solo documenta el proceso de conversion y su verificacion, no el entrenamiento del modelo base.

La verificacion publicada indica que, al cargar el archivo en float16 sobre CUDA, cada tensor que el runner mantiene es byte-identico al que se obtendria casteando el float32 original, tanto en modo portable como en modo kernels. El golden test pasa con errores de logits de 0,00618 de media y 0,02204 maximo en modo portable, y 0,00643 / 0,02243 en modo kernels, dentro de los limites establecidos (0,015 / 0,052), con salida identica a la del original.

## Capacidades

- Clasificacion multietiqueta de imagenes: asigna puntuaciones a un vocabulario amplio de tags descriptivos.
- Anotacion automatica de imagenes para curación de datasets.
- Etiquetado de contenido visual con vocabulario tipo danbooru/wd (tags en ingles).
- Inferencia en float16 sobre CUDA con resultados equivalentes al modelo float32.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No es un modelo generativo: no produce texto libre ni conversacion.
- Capacidades multilingues: no disponibles; el vocabulario de salida esta en ingles.

## Casos de uso

- Anotacion de datasets para entrenamiento de modelos de generacion de imagenes: el tagger etiqueta lotes de imagenes y genera metadatos de texto que alimentan el pipeline de entrenamiento; la version float16 reduce el coste de almacenamiento y acelera la carga en GPU.
- Moderacion y filtrado de contenido visual: las puntuaciones por tag permiten clasificar imagenes por categorias y aplicar umbrales para revision.
- Busqueda y recuperacion de imagenes: los tags generados sirven como indices para motores de busqueda internos sobre grandes colecciones.
- Curacion de archivos multimedia: etiquetado masivo de bibliotecas de imagenes para organizacion automatica por contenido.
- Preprocesado en pipelines de vision: el modelo actua como extractor de etiquetas previo a etapas de clasificacion o generacion.
- Despliegue en hardware modesto: al ocupar 633,0 MB en float16, cabe en GPU de consumo y permite procesar lotes en entornos con VRAM limitada.
- Evaluacion de calidad de datasets: comparar los tags generados con los metadatos existentes para detectar imagenes mal etiquetadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es la verificacion de equivalencia numerica frente al modelo original:

| Modo | Error medio / maximo en logits (este archivo) | Error medio / maximo (original) | Salida frente al original | Resultado |
|---|---|---|---|---|
| portable | 0,00618 / 0,02204 | 0,00618 / 0,02204 | identica | PASS |
| kernels | 0,00643 / 0,02243 | 0,00643 / 0,02243 | identica | PASS |

## Requisitos de hardware

- VRAM estimada: el archivo pesa 633,0 MB; en inferencia con activaciones y buffers adicionales se estima un consumo de 1-2 GB, aunque no se dispone de una cifra oficial.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 2 GB de VRAM; la verificacion se realizo en una NVIDIA GeForce RTX 5060 Ti.
- Cabe en GPU de consumo: si, incluidas tarjetas de gama media y baja con 4 GB o mas de VRAM.
- Opciones de despliegue: el modelo esta pensado para el runner de fastforks; como safetensors plano puede cargarse con `load_state_dict` en PyTorch, que castea los tensores float16 al dtype del modelo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wd-vit-large-tagger-v3-fp16 | no disponible (633,0 MB fp16) | no aplica | safetensors fp16 | Apache-2.0 | Hugging Face (fastforks) |
| SmilingWolf/wd-vit-large-tagger-v3 | no disponible (1260,4 MB fp32) | no aplica | safetensors fp32 | Apache-2.0 | Hugging Face (SmilingWolf) |
| Otros taggers wd-vit (v2, v3) | no disponible | no aplica | safetensors | Apache-2.0 | Hugging Face (SmilingWolf) |

La comparativa se limita al modelo original y sus variantes de la misma familia; no se dispone de datos de rendimiento de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion de pesos sin reentrenamiento: hereda cualquier sesgo o limitacion del modelo base, sobre el que no se aporta documentacion en esta ficha.
- Riesgo de etiquetado impreciso: como clasificador multietiqueta, puede producir tags incorrectos o incompletos en imagenes fuera de su dominio de entrenamiento.
- Vocabulario de tags en ingles: no cubre etiquetas en castellano ni en otros idiomas.
- No es un modelo generativo ni conversacional; no debe usarse para tareas de texto.
- La licencia Apache-2.0 permite uso comercial, pero los derechos de autor del modelo base permanecen con sus autores originales.
- fastforks no esta afiliado a los autores del modelo base; la responsabilidad del mantenimiento de esta variante recae en sus publicadores.
- El modelo esta disenado para el runner de fastforks; fuera de el, la integracion depende de la carga manual de safetensors y del casteo de tipos.
- No se dispone de informacion sobre el rendimiento en tareas de clasificacion concretas ni sobre su comportamiento en produccion a gran escala.

## Enlaces

- Repositorio Hugging Face de esta variante: https://huggingface.co/fastforks/wd-vit-large-tagger-v3-fp16
- Modelo base: https://huggingface.co/SmilingWolf/wd-vit-large-tagger-v3
- Revision concreta del modelo base: https://huggingface.co/SmilingWolf/wd-vit-large-tagger-v3/tree/ae469aa2e4706a3af08d3673cf73a11d1add314c
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Evidencia de licencia del modelo base: https://huggingface.co/SmilingWolf/wd-vit-tagger-v3
