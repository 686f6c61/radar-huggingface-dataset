# keochansothea/BiRefNet-V2-DIS5K

## Resumen

BiRefNet-V2-DIS5K es un checkpoint de segmentacion binaria de imagenes de alta resolucion (dichotomous image segmentation, DIS) que emplea la arquitectura BiRefNet-V2 con un backbone DINOv3-L. Lo publica el usuario keochansothea en Hugging Face a partir del trabajo del repositorio ZhengPeng7/BiRefNet-V2, asociado al articulo arXiv:2611.11272. Su proposito es generar mascaras de primer plano de alta calidad para tareas de eliminacion de fondo, segmentacion de objetos salientes y deteccion de objetos camuflados.

El modelo resuelve el problema de separar un objeto de interes del fondo con contornos muy finos, algo critico en flujos de edicion de imagen, comercio electronico y procesado automatico de assets. Se ha entrenado sobre el conjunto DIS5K-TR y se evalua sobre los subconjuntos de test DIS-TE1 a DIS-TE4 y DIS-VD, con resultados declarados de max F entre 0,914 y 0,951.

Es relevante porque combina un backbone de ultima generacion (DINOv3-L) con una cabeza de segmentacion bilateral, y se distribuye con pesos en safetensors y ONNX, ademas de soporte nativo en transformers.js y ComfyUI, lo que facilita su despliegue tanto en servidor como en navegador o en pipelines de generacion de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet-V2 (segmentacion bilateral con backbone DINOv3-L) |
| Parametros totales | 312.370.807 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos safetensors y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

BiRefNet-V2 es una red de segmentacion binaria de imagen completa que emplea un esquema de referencia bilateral: combina caracteristicas de alto nivel (semanticas) y de bajo nivel (detalle espacial) mediante modulos de fusion bidireccional para producir mascaras de alta resolucion con bordes precisos. En este checkpoint el extractor de caracteristicas es DINOv3-L, un backbone de vision auto-supervisado de gran capacidad, lo que eleva el numero de parametros hasta aproximadamente 312 millones.

El entrenamiento se realizo sobre DIS5K-TR, el conjunto de entrenamiento de DIS5K (ECCV 2022), orientado a segmentacion dicotomica de imagenes con objetos de formas complejas. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se aplicaron etapas de refinamiento o ajuste fino adicionales; tampoco se documentan innovaciones de inferencia como decodificacion especulativa, al no tratarse de un modelo generativo de texto.

## Capacidades

- Segmentacion binaria de imagenes de alta resolucion (mascara primer plano/fondo).
- Eliminacion de fondo (background removal) con contornos finos.
- Generacion de mascaras para objetos salientes (Salient Object Detection).
- Deteccion de objetos camuflados (Camouflaged Object Detection).
- Segmentacion dicotomica de imagenes (DIS) con objetos de geometria compleja.
- Exportacion a ONNX para inferencia en entornos sin PyTorch.
- Ejecucion en navegador mediante transformers.js.
- Integracion nativa en ComfyUI desde la version v0.48.0.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Eliminacion de fondo en comercio electronico: el modelo genera mascaras de producto con bordes precisos (max F 0,932 en DIS-VD), adecuadas para fichas de catalogo y publicacion automatica de imagenes.
- Edicion fotografica y composicion: permite extraer sujetos complejos (pelo, ramas, transparencias) para reencuadres y montajes, aprovechando la fusion bilateral de detalles de alto y bajo nivel.
- Procesado por lotes en pipelines de diseno grafico: al exportarse a ONNX y soportar transformers.js, puede integrarse en servicios web o en el navegador para generar assets sin backend pesado.
- Segmentacion de objetos camuflados en imagen cientifica o de vigilancia: el entrenamiento en DIS5K y la evaluacion en objetos de forma compleja lo hacen util para separar sujetos poco contrastados del entorno.
- Generacion de mascaras en flujos de difusion (ComfyUI): su soporte nativo permite usarlo como nodo de segmentacion previo a inpainting o control de composicion.
- Automatizacion de catalogos y moderacion visual: la generacion de mascaras binarias facilita recortes consistentes y verificacion de presencia de objetos en imagenes de usuario.
- Preprocesado para modelos de vision posteriores: la mascara resultante puede alimentar tareas de clasificacion, deteccion o reidentificacion al aislar el objeto de interes.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (fila `fish_d_2--epoch_32`); mayor es mejor salvo en MAE y HCE.

| Test set | max F | weighted F | MAE | S-measure | mean E | HCE |
|---|---|---|---|---|---|---|
| DIS-TE1 | 0,914 | 0,890 | 0,022 | 0,927 | 0,949 | 94 |
| DIS-TE2 | 0,939 | 0,915 | 0,020 | 0,940 | 0,960 | 225 |
| DIS-TE3 | 0,951 | 0,926 | 0,019 | 0,942 | 0,968 | 473 |
| DIS-TE4 | 0,939 | 0,908 | 0,027 | 0,933 | 0,959 | 2150 |
| DIS-VD | 0,932 | 0,907 | 0,024 | 0,935 | 0,956 | 731 |

Los conjuntos DIS-TE1 a DIS-TE4 corresponden a los cuatro subconjuntos de test de DIS5K (500 imagenes cada uno, ordenados por complejidad de forma creciente); DIS-VD es el conjunto de validacion. No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 312 millones de parametros, en fp32 los pesos ocupan aproximadamente 1,25 GB y en fp16 alrededor de 0,62 GB, a lo que se suman las activaciones de la imagen de entrada.
- GPU recomendadas: no disponible en la documentacion; por tamano, cabe en GPUs de consumo con 8 GB o mas (por ejemplo, RTX 3060, RTX 4070, RTX 4090) y en GPUs de datacenter como A100 o H100 para lotes grandes.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 6-8 GB de VRAM en fp16, aunque el dato no esta confirmado por el autor.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js (navegador), ComfyUI (soporte nativo desde v0.48.0).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de modelos comparables (por ejemplo, otros checkpoints de BiRefNet o modelos de eliminacion de fondo como U2-Net o IS-Net) para construir una comparativa con datos verificables. Los datos disponibles solo cubren los resultados de este checkpoint en DIS5K.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiRefNet-V2-DIS5K | 312.370.807 | no aplica (vision) | max F 0,914-0,951 en DIS-TE1 a DIS-TE4 | MIT | Hugging Face, ONNX, transformers.js, ComfyUI |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre DIS5K, el rendimiento puede degradarse en dominios alejados de ese dataset.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de mascaras incorrectas en imagenes con objetos ambiguos o fondos muy complejos.
- Limitaciones de contexto o idioma: no aplica (modelo de vision); no se documenta resolucion maxima de entrada ni comportamiento fuera de la distribucion de DIS5K.
- Restricciones de licencia: los pesos se publican con licencia MIT, pero el dataset DIS5K tiene terminos de uso no comerciales y prohibicion de redistribucion; conviene revisar si el uso comercial de los pesos derivados esta condicionado por esos terminos.
- Caveat para produccion: los resultados de benchmarks estan declarados por el autor y no verificados (`verified: false` en el model-index); ademas, el repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria.
- El checkpoint procede de un usuario distinto al autor original del proyecto BiRefNet-V2; se recomienda contrastar con los checkpoints oficiales del repositorio ZhengPeng7/BiRefNet-V2.

## Enlaces

- Hugging Face: https://huggingface.co/keochansothea/BiRefNet-V2-DIS5K
- Repositorio oficial BiRefNet-V2: https://github.com/ZhengPeng7/BiRefNet-V2
- Articulo BiRefNet-V2: https://arxiv.org/pdf/2611.11272
- Articulo DIS5K (ECCV 2022): https://arxiv.org/abs/2203.03041
- Pagina del dataset DIS5K: https://xuebinqin.github.io/dis/index.html
- Terminos de uso de DIS5K: https://github.com/xuebinqin/DIS/blob/main/DIS5K-Dataset-Terms-of-Use.pdf
- Demo online: https://huggingface.co/spaces/ZhengPeng7/BiRefNet_demo
- Documentacion ComfyUI: https://docs.comfy.org/tutorials/utility/remove-background-birefnet-v2
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
