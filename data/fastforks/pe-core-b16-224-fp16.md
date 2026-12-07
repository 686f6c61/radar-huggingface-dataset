# fastforks/pe-core-b16-224-fp16

## Resumen

pe-core-b16-224-fp16 es una conversion a float16 del checkpoint `timm/vit_pe_core_base_patch16_224.fb`, un Vision Transformer (ViT) de tipo "base" con parches de 16x16 y resolucion de entrada 224x224, distribuido originalmente por el proyecto timm. El modelo no es un desarrollo nuevo: se trata del mismo conjunto de pesos que el original, simplemente recuantizado a media precision (float16) por el proyecto fastforks, sin reentrenamiento ni modificacion de la arquitectura. Su utilidad principal es reducir a la mitad el espacio en disco (de 374,7 MB a 187,9 MB) y acelerar la inferencia en GPU cuando se trabaja en precision mixta.

El modelo base pertenece a la familia PE-Core (Perception Encoder Core) de Meta, una arquitectura ViT entrenada para tareas de representacion visual y vision-lenguaje. Al ser un checkpoint de timm, su uso tipico es la extraccion de caracteristicas (features) de imagenes para clasificacion, retrieval o como encoder visual dentro de pipelines multimodales. La ficha se centra en la version float16 publicada por fastforks, que mantiene intactos los nombres de claves, las formas de los tensores y los tensores enteros del original.

La relevancia de esta publicacion es practica: ofrece un artefacto listo para cargar en CUDA en float16 con verificacion byte a byte frente al original, lo que simplifica el despliegue en entornos con memoria limitada. No obstante, la informacion publicada es escasa en cuanto a datos de entrenamiento, benchmarks o capacidades detalladas, por lo que muchos apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) base, patch 16x16, resolucion 224x224 |
| Parametros totales | no disponible (el repo pesa 187,9 MB en float16; el original float32, 374,7 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | float16 (con 56 de 166 tensores flotantes en float16 y el resto en float32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es un Vision Transformer base con parches de 16x16 sobre imagenes de 224x224, tal como indica el nombre del checkpoint original (`vit_pe_core_base_patch16_224.fb`). Se trata de un transformer de vision estandar que divide la imagen en parches, los proyecta a embeddings y los procesa con bloques de atencion. No hay informacion publicada en la model card sobre el numero exacto de capas, dimensiones ocultas o cabezas de atencion, ni sobre el numero de tokens de entrenamiento, la composicion del dataset o el uso de RLHF/DPO. El sufijo `fb` sugiere que el checkpoint proviene de los pesos publicados por Meta (Facebook), pero este dato no se detalla en la informacion disponible.

La innovacion tecnica de esta publicacion concreta no esta en la arquitectura, sino en el proceso de conversion a float16. El script `convert_fp16.py` de fastforks redondea cada valor float32 a float16 de forma determinista, pero conserva en float32 aquellos tensores que float16 degradaria de forma notable: estadisticas de normalizacion, embeddings de posicion y de tokens, tensores de dimension 0 y 1, y cualquier matriz con valores absolutos superiores a 65504 o con error relativo mayor que 1e-3. Como resultado, 56 de los 166 tensores flotantes quedan en float16. La verificacion reportada indica que la salida `last_hidden_state` es identica entre este archivo y el original en modos portable y kernels, con errores medios y maximos dentro de las cotas del test golden.

## Capacidades

- Extraccion de caracteristicas visuales (features) de imagenes de 224x224, adecuada para tareas de representacion y retrieval.
- Clasificacion de imagenes mediante cabezas lineales sobre las features del encoder.
- Uso como encoder visual dentro de pipelines multimodales (vision-lenguaje), siempre que se combine con el resto del sistema original.
- Inferencia en float16 sobre CUDA, con soporte de modos portable y kernels en el runner de fastforks.
- Compatibilidad con `load_state_dict` estandar de PyTorch, que convierte los tensores float16 al dtype del modelo.
- No se documentan capacidades de generacion de texto, tool calling, agentes, matematicas ni audio, al tratarse de un modelo de vision.

## Casos de uso

- Extraccion de embeddings para busqueda visual: el modelo genera representaciones de imagenes de 224x224 que pueden indexarse en un motor vectorial para retrieval por similitud; el formato float16 reduce el almacenamiento a la mitad.
- Clasificacion de imagenes en produccion: se puede congelar el encoder y entrenar una cabeza lineal sobre las features para tareas de etiquetado, con inferencia en float16 en GPU para reducir latencia y memoria.
- Preprocesamiento en pipelines multimodales: sirve como encoder visual de un sistema vision-lenguaje, alimentando las features a un modulo de lenguaje o a un adaptador.
- Deteccion de duplicados y near-duplicates en catalogos de imagenes: los embeddings permiten comparar imagenes y agrupar las visualmente similares.
- Moderacion de contenido visual: las features del encoder pueden alimentar clasificadores auxiliares para filtrar imagenes inapropiadas en plataformas.
- Prototipado e investigacion en vision: al ser un checkpoint pequeno (187,9 MB en float16) y con licencia Apache-2.0, es adecuado para experimentos en entornos con GPU de gama media.
- Despliegue en dispositivos con memoria limitada: la version float16 permite cargar el modelo en GPUs consumer con pocos GB de VRAM, aunque no se publican cifras exactas de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la verificacion de equivalencia numerica frente al original:

| Modo | Error medio / maximo (este archivo) | Error medio / maximo (original) | Salida frente al original | Resultado |
|---|---|---|---|---|
| portable | last_hidden_state: 0,01148 / 0,08429 (cota 0,018 / 0,13) | last_hidden_state: 0,01148 / 0,08429 (cota 0,018 / 0,13) | identica | PASS |
| kernels | last_hidden_state: 0,02711 / 0,2102 (cota 0,041 / 0,32) | last_hidden_state: 0,02711 / 0,2102 (cota 0,041 / 0,32) | identica | PASS |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo pesa 187,9 MB, por lo que en float16 el modelo cabe holgadamente en GPUs con 2-4 GB de VRAM, aunque no se publican cifras oficiales.
- GPU recomendadas: la verificacion se realizo en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130; al ser un modelo pequeno, cualquier GPU consumer moderna (RTX 3060, 4060, 4090, etc.) deberia poder ejecutarlo.
- Cabe en GPU consumer: si, por el tamano del checkpoint.
- Opciones de despliegue: el runner de fastforks (modos portable y kernels), PyTorch estandar con `load_state_dict`, y cualquier framework que cargue safetensors (timm, transformers si el modelo base esta soportado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| pe-core-b16-224-fp16 (este) | no disponible (187,9 MB fp16) | imagen 224x224 | Apache-2.0 | Hugging Face |
| timm/vit_pe_core_base_patch16_224.fb (original) | mismo modelo, 374,7 MB fp32 | imagen 224x224 | Apache-2.0 | Hugging Face |
| Otros ViT base de timm (p. ej. vit_base_patch16_224) | no disponible en esta busqueda | imagen 224x224 | Apache-2.0 (segun checkpoint) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al ser un encoder visual, puede heredar sesgos de los datos de entrenamiento originales, que no se detallan.
- Riesgo de alucinacion: no aplica directamente al ser un modelo de vision sin generacion de texto, pero las features pueden producir clasificaciones erroneas en dominios fuera de distribucion.
- Limitaciones de contexto o idioma: no disponibles; el modelo no procesa texto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el copyright permanece con los autores originales; el aviso NOTICE describe el cambio de formato.
- La conversion float16 conserva 110 de 166 tensores flotantes en float32, por lo que la reduccion de tamano no es exactamente la mitad y el rendimiento puede variar segun el modo (portable frente a kernels).
- fastforks no esta afiliado a los autores del modelo base; la verificacion se realizo en una unica GPU y version de torch, por lo que no se garantiza equivalencia en otros entornos.
- No se publican datos de entrenamiento, benchmarks ni evaluaciones de robustez, lo que limita la evaluacion rigurosa para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/pe-core-b16-224-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/vit_pe_core_base_patch16_224.fb/tree/0f9fb1eea04d135faa1f15af05734fb996fcaf94
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Evidencia de licencia en timm: https://huggingface.co/timm/vit_pe_core_small_patch16_384.fb
