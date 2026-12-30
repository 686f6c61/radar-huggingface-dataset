# Amr-185/sapiens2-pretrain-5b

## Resumen

Sapiens2-5B es el backbone de vision transformer de mayor tamano de la familia Sapiens2, desarrollada por Meta para tareas centradas en el cuerpo humano. Se distribuye como checkpoint preentrenado de extraccion de caracteristicas densas por parche, pensado como inicializacion para cabezas de tarea como estimacion de pose, segmentacion de partes del cuerpo, normales de superficie y pointmaps. La arquitectura emplea RoPE, GQA, SwiGLU, RMSNorm y QK-norm, con 56 capas, dimension de embedding de 2432 y 32 cabezas de atencion.

El modelo se ha preentrenado sobre 1.000 millones de imagenes de personas a una resolucion de 1024 x 768 con parches de 16 x 16, lo que da 5.071 millones de parametros y 15.722 TFLOPs por pase. Frente a la version previa de la familia, Sapiens, esta iteracion introduce atencion con RoPE y agrupacion de consultas, ademas de una variante de 5B que amplia la capacidad del backbone en casi 3,5 veces respecto a Sapiens2-1B.

Es relevante ahora porque las tareas human-centric de alta resolucion (pose, normales, pointmaps) exigen backbones densos de gran capacidad y este checkpoint ofrece una base preentrenada especifica para ese dominio, aunque su licencia es restrictiva y su despliegue requiere GPUs de alta gama por el coste computacional de la resolucion nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (Sapiens2 ViT con RoPE, GQA, SwiGLU, RMSNorm y QK-norm) |
| Parametros totales | 5,071 B (5.066.902.995 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; resolucion de preentrenamiento 1024 x 768 (H x W), parche 16 x 16 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision; no procesa texto) |
| Licencia | Sapiens2 License (license: other) |
| Formato de pesos | safetensors (`sapiens2_5b_pretrain.safetensors`) |

## Arquitectura y entrenamiento

Sapiens2-5B es un transformer de vision con 56 capas, dimension de embedding 2432 y 32 cabezas de atencion. Emplea codificacion posicional rotatoria (RoPE), atencion con consultas agrupadas (GQA), activaciones SwiGLU, normalizacion RMSNorm y QK-norm. El modelo opera sobre imagenes RGB normalizadas con estadisticos de ImageNet y parches de 16 x 16, produciendo caracteristicas densas por token con forma (B, num_tokens, embed_dim). Sin cabeza de tarea, el checkpoint devuelve directamente las caracteristicas del backbone.

El preentrenamiento se realizo sobre 1.000 millones de imagenes de personas a 1024 x 768, orientado a tareas human-centric. No se detallan en la informacion disponible la composicion exacta del dataset, el numero total de tokens o si se emplearon tecnicas de alineacion como RLHF o DPO (no aplicables directamente a un backbone de vision auto-supervisado). El paper asociado es arXiv:2604.21681.

## Capacidades

- Extraccion de caracteristicas densas por parche a alta resolucion (1024 x 768) para imagenes con personas.
- Inicializacion para fine-tuning de cabezas de tarea: estimacion de pose, segmentacion de partes del cuerpo, normales de superficie y pointmaps.
- Procesamiento de imagenes RGB con normalizacion de ImageNet.
- Backbone de proposito general para investigacion en vision centrada en el ser humano.
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades multilingues: es un modelo puramente visual de extraccion de caracteristicas.
- No se documentan modos especiales como thinking, vision-a-texto ni audio en la informacion disponible.

## Casos de uso

- Estimacion de pose humana: se congela o ajusta el backbone y se le anade una cabeza de keypoints; la resolucion nativa de 1024 x 768 permite localizar articulaciones con precision en imagenes de cuerpo completo.
- Segmentacion de partes del cuerpo: las caracteristicas densas por parche sirven de entrada a cabezas de segmentacion semantica o de instancia para aplicaciones de analisis corporal.
- Reconstruccion de normales de superficie y pointmaps: el backbone alimenta cabezas de prediccion geometrica para modelado 3D de personas a partir de una sola imagen.
- Investigacion academica en vision human-centric: uso como base preentrenada para comparar metodos de fine-tuning o disenar nuevas tareas derivadas.
- Analisis de imagen medica o deportiva (uso potencial con fine-tuning): la capacidad de capturar estructura corporal a alta resolucion puede adaptarse a evaluacion de postura o biomecanica.
- Generacion de embeddings para busqueda y recuperacion de imagenes de personas: las caracteristicas por parche permiten construir descriptores ricos para indexado y similitud.
- Pipelines de vision por computador en produccion con requisitos de precision: combinado con cuantizacion y batching en GPUs de datacenter para procesar lotes de imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de coste computacional (5,071 B de parametros y 15,722 TFLOPs por pase) y no incluye tablas de precision en tareas como COCO o MPII.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16 el checkpoint de 5,071 B ocupa aproximadamente 10,1 GB, mas activaciones; una imagen a 1024 x 768 genera (1024/16) x (768/16) = 64 x 48 = 3072 tokens, con atencion cuadratica sobre esa secuencia, lo que aumenta el pico de memoria.
- GPU recomendadas: A100 (40/80 GB), H100, o GPUs de datacenter con al menos 24 GB para fp16 con batch pequeno; para lotes mayores o resolucion superior se recomienda A100 80 GB o H100.
- Consumidor: puede caber en una RTX 4090 de 24 GB en fp16 con batch 1, aunque el margen es ajustado por las activaciones a 1024 x 768; en GPUs de 16 GB no es viable sin cuantizacion o reduccion de resolucion.
- Opciones de despliegue: el modelo se carga con el paquete `sapiens2` (pip install -e . del repositorio de GitHub) y safetensors; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Embed dim | Capas | Cabezas | Licencia |
|---|---|---|---|---|---|---|
| Sapiens2-5B | 5,071 B | 1024 x 768 | 2432 | 56 | 32 | Sapiens2 License |
| Sapiens2-1B | 1,462 B | 1024 x 768 | 1536 | 40 | 24 | Sapiens2 License |
| Sapiens2-0.8B | 0,818 B | 1024 x 768 | 1280 | 32 | 16 | Sapiens2 License |
| Sapiens2-0.4B | 0,398 B | 1024 x 768 | 1024 | 24 | 16 | Sapiens2 License |
| Sapiens2-0.1B | 0,114 B | 1024 x 768 | 768 | 12 | 12 | Sapiens2 License |

Dentro de la misma familia, Sapiens2-5B multiplica por 3,5 los parametros de 1B y por 44 los de 0.1B, con un coste de 15,722 TFLOPs frente a 4,715 TFLOPs de 1B. No se dispone de comparativas con backbones externos (DINOv2, ViT-H, EVA) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia Sapiens2 License: no es de codigo abierto estandar; conviene revisar el archivo LICENSE.md del repositorio antes de cualquier uso comercial o de redistribucion, ya que puede incluir restricciones.
- Modelo de vision sin capacidades linguisticas: no genera texto ni interpreta instrucciones; su uso requiere cabezas de tarea y pipelines de vision.
- Riesgo de sesgo: el preentrenamiento sobre imagenes de personas puede heredar sesgos de representacion demografica del dataset, no analizado en la informacion disponible.
- Resolucion fija de preentrenamiento (1024 x 768): el rendimiento puede degradarse fuera de ese rango y el coste de atencion crece de forma cuadratica con la resolucion.
- Alucinacion en el sentido de predicciones erroneas: al ser un backbone, cualquier error de las cabezas aguas abajo depende del fine-tuning; no hay garantias de calibracion.
- Repositorio con 0 descargas y creado el 2026-12-29: se trata de un mirror o copia del checkpoint oficial `facebook/sapiens2-pretrain-5b`; se recomienda usar el repositorio oficial de Meta.
- No se documentan tipos de cuantizacion ni soporte de despliegue en motores de inferencia estandar, lo que limita la puesta en produccion sin trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Amr-185/sapiens2-pretrain-5b
- Repositorio oficial en Hugging Face: https://huggingface.co/facebook/sapiens2-pretrain-5b
- Paper: https://arxiv.org/pdf/2604.21681
- Pagina del proyecto: https://rawalkhirodkar.github.io/sapiens2
- Codigo: https://github.com/facebookresearch/sapiens2
- Licencia: https://github.com/facebookresearch/sapiens2/blob/main/LICENSE.md
- Coleccion Sapiens2: https://huggingface.co/collections/facebook/sapiens2
