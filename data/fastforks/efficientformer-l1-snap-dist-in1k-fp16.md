# fastforks/efficientformer-l1-snap-dist-in1k-fp16

## Resumen

`fastforks/efficientformer-l1-snap-dist-in1k-fp16` es una conversion a float16 del checkpoint `timm/efficientformer_l1.snap_dist_in1k`, un EfficientFormer-L1 de la familia EfficientFormer pensada para clasificacion de imagenes (ImageNet-1k). No es un modelo nuevo ni ha sido reentrenado: es una reempaquetado de pesos publicado por el proyecto fastforks que pliega las 33 capas BatchNorm en las convoluciones o capas lineales previas y convierte a float16 los tensores que toleran esa precision sin degradar la salida. El resultado pasa de 49,3 MB a 33,5 MB, una reduccion de aproximadamente el 32 %.

El modelo base EfficientFormer-L1 es una red de vision con atencion tipo transformer pero disenada para eficiencia en dispositivos, con unos 12,3 millones de parametros y arquitectura hibrida de etapas convolucionales y bloques con atencion. Este reempaquetado mantiene los nombres de claves, las formas y los tensores enteros intactos, y solo altera el dtype de 18 de los 115 tensores de coma flotante. Es relevante para quien despliegue clasificacion de imagenes en CUDA con fastforks y quiera ahorrar memoria y ancho de banda sin reentrenar.

El interes practico es acotado: se trata de un artefacto de infraestructura, no de un modelo con capacidades generativas. La model card documenta de forma exhaustiva la verificacion de equivalencia numerica frente al original, lo que lo hace util como ejemplo de conversion fp16 con garantias de bit-identidad en los tensores que el runner calcula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientFormer-L1 (CNN + bloques con atencion, familia EfficientFormer) |
| Parametros totales | no disponible en la informacion proporcionada (EfficientFormer-L1 ronda los 12,3 M en la literatura, no confirmado aqui) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, clasificacion de imagenes) |
| Tipos de cuantizacion | float16 (pesos); el original es float32 |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`efficientformer-l1-snap-dist-in1k-fp16.safetensors`, 33.450.528 bytes) |

## Arquitectura y entrenamiento

El modelo base es un EfficientFormer-L1 de timm, una red de vision que combina etapas convolucionales con bloques que incorporan atencion, disenada para reducir coste computacional manteniendo precision en clasificacion. El checkpoint `snap_dist_in1k` esta entrenado sobre ImageNet-1k mediante destilacion (snap distillation), segun la nomenclatura del propio checkpoint de timm. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO, algo que no aplica a un clasificador de imagenes.

La innovacion tecnica de este reempaquetado es el plegado de BatchNorm: las 33 capas BatchNorm se integran en la convolucion o capa lineal previa en float32 con la formula `w' = w * gamma / sqrt(var + eps)` y `b' = (b - mean) * gamma / sqrt(var + eps) + beta`, y sus tensores se eliminan del fichero. Los metadatos `fastforks_folded_bn` listan las capas plegadas y `fastforks_folded_from` guarda el SHA-256 del origen float32. Solo 18 de los 115 tensores flotantes pasan a float16; se mantienen en float32 las estadisticas de normalizacion, embeddings de posicion y tokens, tensores 0-d y 1-d, matrices que float16 alteraria de forma perceptible y los tensores bajo determinadas rutas de `stages.*` que el runner de fastforks calcula en float32. La conversion es determinista y se verifico con `tools/fp16_autokeep.py` en una RTX 5060 Ti con torch 2.14.1+cu130.

## Capacidades

- Clasificacion de imagenes en ImageNet-1k (1000 clases), heredada del checkpoint base de timm.
- Extraccion de caracteristicas visuales a partir de las activaciones intermedias, si se usa como backbone.
- Inferencia en float16 sobre CUDA con el runner de fastforks, con equivalencia byte a byte respecto al original en los tensores que el runner mantiene.
- Carga como safetensors estandar fuera de fastforks, con conversion de dtype por `load_state_dict`.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision generativa, audio ni capacidades multilingues.

## Casos de uso

- Clasificacion de imagenes en produccion con restricciones de memoria: el fichero de 33,5 MB frente a 49,3 MB del original reduce el uso de VRAM y el tiempo de carga en pipelines de inferencia en CUDA, adecuado para servir lotes de imagenes en GPUs modestas.
- Etiquetado automatico de catalogos de producto: usar las 1000 clases de ImageNet como taxonomia aproximada para preclasificar imagenes y reducir la revision manual, con la ventaja de que el modelo es pequeno y rapido de desplegar.
- Backbone para tareas de vision downstream: al conservar nombres de claves y formas, se puede cargar como extractor de caracteristicas en modelos de deteccion o segmentacion que partan de EfficientFormer-L1.
- Filtrado previo en pipelines de datos: descartar imagenes irrelevantes o clasificar grandes volumenes de imagenes antes de un modelo mayor, aprovechando el bajo coste por inferencia del formato fp16.
- Verificacion de pipelines de conversion de pesos: el modelo sirve como referencia reproducible para validar herramientas de plegado de BatchNorm y conversion a fp16, dado que la model card documenta la equivalencia numerica frente al original.
- Despliegue en entornos con memoria limitada: al ser un checkpoint pequeno y con licencia Apache-2.0, encaja en servicios contenerizados que necesitan un clasificador de imagenes sin dependencias pesadas.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de precision (top-1, top-5) ni de latencia. Unicamente documenta la verificacion de equivalencia numerica frente al checkpoint original:

| Modo | Este fichero: error medio / maximo | Original: error medio / maximo | Salida este fichero vs original | Resultado |
|---|---|---|---|---|
| portable | logits: 0,002114 / 0,007146 (cota 0,0046 / 0,019) | logits: 0,002114 / 0,007146 (cota 0,0046 / 0,019) | identica | PASS |
| kernels | logits: 0,002457 / 0,009825 (cota 0,0046 / 0,019) | logits: 0,002457 / 0,009825 (cota 0,0046 / 0,019) | identica | PASS |

No se han publicado resultados de benchmarks de precision en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero de pesos ocupa 33,5 MB en float16 y el modelo completo cabe holgadamente en cualquier GPU consumer con al menos 1 GB de VRAM libre, incluyendo tarjetas integradas.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; la verificacion se realizo en una RTX 5060 Ti. Tambien funciona en A100, H100, RTX 4090 y gamas inferiores.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas y en muchas integradas.
- Opciones de despliegue: runner de fastforks en modo portable o kernels; fuera de fastforks, carga como safetensors estandar con `load_state_dict` tras sustituir las BatchNorm plegadas por `torch.nn.Identity()`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a un clasificador de vision.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| fastforks/efficientformer-l1-snap-dist-in1k-fp16 | no disponible (EfficientFormer-L1) | Clasificacion ImageNet-1k | Apache-2.0 | Hugging Face (fastforks) |
| timm/efficientformer_l1.snap_dist_in1k | no disponible (EfficientFormer-L1) | Clasificacion ImageNet-1k | Apache-2.0 | Hugging Face (timm) |
| Otros checkpoints EfficientFormer de timm (p. ej. variantes L3, L7) | no disponible en la informacion | Clasificacion ImageNet-1k | Apache-2.0 | Hugging Face (timm) |

La comparativa se limita al propio checkpoint original y a otras variantes de la familia EfficientFormer en timm; no se dispone de datos de rendimiento para comparar numericamente.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso; cualquier caso de uso de ese tipo queda fuera de su alcance.
- La precision de clasificacion no se documenta en la model card; no hay garantia publicada de top-1 o top-5 sobre ImageNet-1k para este fichero concreto, aunque la equivalencia numerica con el original sugiere el mismo comportamiento.
- Fuera de fastforks, es obligatorio sustituir cada BatchNorm listada en `fastforks_folded_bn` por `torch.nn.Identity()` antes de `load_state_dict`; una BatchNorm inicializada por defecto no es la identidad y dividiria por `sqrt(1 + eps)`.
- El modelo base esta entrenado sobre ImageNet-1k, por lo que hereda los sesgos de esa taxonomia y de su distribucion de imagenes; puede fallar en dominios alejados (imagenes medicas, satelitales, etc.).
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de clasificaciones erroneas con alta confianza en clases fuera de distribucion.
- Licencia Apache-2.0 permite uso comercial, pero los derechos de autor del modelo base siguen siendo de sus autores; la conversion float16 es de los mantenedores de fastforks.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion indicada (2026-12-09) es futura respecto a la redaccion habitual de fichas; conviene verificar la integridad del artefacto antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/efficientformer-l1-snap-dist-in1k-fp16
- Modelo base en timm: https://huggingface.co/timm/efficientformer_l1.snap_dist_in1k
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversion fp16: https://github.com/kleinicke/fastforks/blob/2d336cac46fc4adf2f242c197ff615e1a09e6a71/tools/fp16_autokeep.py
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
