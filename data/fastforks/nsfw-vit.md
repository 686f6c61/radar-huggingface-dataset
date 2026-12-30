# fastforks/nsfw-vit

## Resumen

`fastforks/nsfw-vit` es un paquete de model card (sin pesos alojados) para el clasificador de imagenes NSFW de Falconsai, un Vision Transformer ViT-B/16 preentrenado en ImageNet-21k y ajustado para clasificacion binaria entre las clases normal y nsfw. El repositorio lo mantiene el proyecto fastforks y actua como capa de verificacion y ejecucion: descarga los pesos originales del autor desde Hugging Face, los valida contra un hash SHA-256 y ofrece dos backends de inferencia (portable y kernels), ademas de benchmarks de latencia, memoria y precision frente al codigo de referencia.

El modelo resuelve la deteccion automatica de contenido para adultos en imagenes RGB de 224x224, una tarea de moderacion habitual en plataformas UGC. Es relevante ahora porque el proyecto aporta reproducibilidad (hashes fijados al commit `96cb0d0342c7`), mediciones comparadas con torch.compile y TensorRT, y una aceleracion de 4,4x frente al codigo original en fp32 (1,30 ms frente a 6,76 ms por imagen en una RTX 5060 Ti).

El tamano de parametros no se indica en la informacion disponible, aunque el backbone ViT-B/16 corresponde a la familia de aproximadamente 86 millones de parametros; la salida son logits de dos clases y la longitud de contexto no aplica al tratarse de un clasificador de imagen fija.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 (Vision Transformer, patch 16x16), entrada fija 224x224 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imagen; entrada 224x224) |
| Tipos de cuantizacion | fp16 (por defecto en GPU), fp32, TensorRT fp16; no se documentan cuantizaciones de 8 o 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos del autor) |
| Formato de pesos | safetensors (alojados en el repo del autor, no en este repo) |
| Tarea | image-classification (clases: normal / nsfw) |
| Base model | Falconsai/nsfw_image_detection (commit 96cb0d0342c7) |
| Backends | portable, kernels |
| Salida | logits |
| Repo de pesos | Falconsai/nsfw_image_detection |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer ViT-B/16 preentrenado en ImageNet-21k y posteriormente ajustado (fine-tuning) para clasificacion binaria de contenido para adultos. El procesado de entrada fija la imagen a 224x224 redimensionando el lado corto a 224 y aplicando recorte central, tal como hace el procesador original; el autor advierte de que la imagen se estira a 224x224 sin conservar la relacion de aspecto. La salida es un vector de logits sobre las clases normal y nsfw.

El entrenamiento parte de ImageNet-21k / ImageNet-22k en su publicacion completa (release de otono de 2011) y de un conjunto propietario de Falconsai con aproximadamente 80 000 imagenes etiquetadas como normal o nsfw. No se documenta en la informacion disponible si hubo tecnicas de alineamiento adicionales como RLHF o DPO, ni la composicion detallada del dataset privado. La innovacion del proyecto fastforks es de infraestructura: dos implementaciones de inferencia verificadas contra las salidas de referencia del codigo original (diferencia maxima absoluta de 1e-05 en CPU fp32; error medio de 0,009 y p99 de 0,011 en GPU fp16 sobre los logits) y mediciones reproducibles de rendimiento.

## Capacidades

- Clasificacion binaria de imagenes RGB en las clases normal y nsfw, con salida en logits y acceso a top-k (el ejemplo oficial muestra `result.top(5)`).
- Deteccion de contenido para adultos con alta precision (96,72 % en la clase unsafe del split Sexual de UnsafeBench), orientada a moderacion automatica.
- Inferencia sobre GPU CUDA en fp16 y en CPU en fp32, con backend portable o backend kernels.
- Ejecucion acelerada documentada con torch.compile y exportacion a ONNX + TensorRT (fp16).
- No soporta generacion de texto, tool calling, agentes, vision generalista, audio ni capacidades multilingues: es un clasificador de imagen de una sola salida.

## Casos de uso

- Moderacion de subidas en plataformas UGC: prefiltrar imagenes antes de revision humana; con 1,30 ms por imagen en kernels y 203 MiB de pico asignado, permite procesar lotes grandes en una sola GPU consumer.
- Pipelines de catalogacion de contenido: clasificar imagenes en grados de confianza (top-k de logits) para enrutar a revision automatica o humana segun el umbral de precision.
- Control de seguridad en aplicaciones de mensajeria o redes sociales: inspeccion previa de adjuntos en tiempo real, donde la latencia sub-2 ms por imagen evita cuellos de botella.
- Filtrado de datasets de investigacion: descartar imagenes no aptas en corpus de entrenamiento o evaluacion; util porque el modelo puede ejecutarse en CPU en fp32 sin GPU.
- Despliegue en borde con GPU modesta: el pico de ~200-234 MiB asignados y el modelo en fp16 permiten ejecutarlo junto a otros servicios en tarjetas como RTX 5060 Ti 16 GB.
- Servicios de API de clasificacion: empaquetado con los backends portable o kernels y verificacion de integridad via SHA-256, adecuado para entornos que exigen trazabilidad de los pesos.
- Sistemas de premoderacion combinados: usar la precision del 96,72 % como filtro de alta confianza y delegar a otra herramienta los casos dudosos.

## Benchmarks y rendimiento

Precision en el split de test Sexual de UnsafeBench (211 imagenes: 150 unsafe, 61 safe; balanced accuracy / accuracy / recall / precision / F1 en %):

| Variante | Original fp32 | Portable fp16 | Portable fp32 | Kernels |
|---|---|---|---|---|
| balanced accuracy | 69,03 | 68,21 | 69,03 | 69,03 |
| accuracy | 57,35 | 56,87 | 57,35 | 57,35 |
| recall | 41,33 | 41,33 | 41,33 | 41,33 |
| precision | 96,72 | 95,08 | 96,72 | 96,72 |
| F1 | 57,94 | 57,67 | 57,94 | 57,94 |

Latencia y memoria por imagen (sintetico, 224x224, RTX 5060 Ti 16 GB, sm_120):

| Metrica | Original fp32 | Original (fp16) | Portable | Kernels |
|---|---|---|---|---|
| tiempo (ms) | 6,76 | 5,74 | 1,44 | 1,30 |
| pico asignado (MiB) | 200 | 200 | 234 | 203 |
| pico reservado (MiB) | 226 | 226 | 288 | 228 |

Arranque y primera llamada: carga en 2,95 s (original), 1,36 s (portable) y 1,41 s (kernels); primera llamada en 0,27 s (original), 0,03 s (portable) y 0,03 s (kernels). Aceleraciones de kernels: 4,4x frente al original fp32 y 1,1x frente a portable. Con torch.compile se obtienen 2,02 ms y 8,29 s de compilacion en frio; con ONNX + TensorRT fp16, 1,12 ms y 27,4 s de construccion del motor, con 393 MiB asignados / 420 MiB reservados.

## Requisitos de hardware

- VRAM estimada: ~200-234 MiB de pico asignado por el asignador de PyTorch en fp16/fp32 segun backend (hasta 288 MiB reservados en portable); con TensorRT, 393 MiB asignados / 420 MiB reservados.
- GPU recomendadas: cualquier GPU CUDA con soporte fp16; las mediciones publicadas se hicieron en NVIDIA GeForce RTX 5060 Ti 16 GB (sm_120).
- Cabe en GPU consumer: si, con amplio margen (pico inferior a 0,5 GiB incluso con TensorRT); tambien se ha validado en CPU en fp32.
- Opciones de despliegue: libreria fastforks (backends portable y kernels), codigo original de Falconsai con PyTorch, torch.compile, y exportacion a ONNX + TensorRT fp16. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen.
- Latencia y throughput: 1,30 ms/imagen con kernels (equivale a unos 769 imagenes por segundo en un solo flujo, valor derivado y no medido en lote); 1,44 ms con portable; 1,12 ms con TensorRT fp16; 5,74 ms con el codigo original en fp16 y 6,76 ms en fp32. Carga del modelo en 1,36-1,41 s y primera llamada en 0,03 s con fastforks.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Balanced accuracy (UnsafeBench Sexual) | Recall unsafe | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| fastforks/nsfw-vit (Falconsai) | no disponible (backbone ViT-B/16) | 224x224 fija | 69,03 % (fp32/kernels), 68,21 % (portable fp16) | 41,33 % | Apache-2.0 | Card en HF; pesos en Falconsai/nsfw_image_detection |
| freepik-nsfw-eva02-base | no disponible | no disponible | no disponible | 75 % (misma precision segun la card) | no disponible | mencionado en la card |
| Alternativa ViT-B/16 de moderacion | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Segun la propia card, `freepik-nsfw-eva02-base` detecta el 75 % de las imagenes explicitas del split con la misma precision con la que este modelo detecta el 41 %, por lo que es un punto de comparacion directo si se prioriza el recall unsafe.

## Limitaciones y advertencias

- La evaluacion de precision solo cubre la categoria Sexual del split oficial de test de UnsafeBench; el rendimiento en otras categorias no esta documentado.
- Falsos negativos elevados: solo detecta el 41,33 % de las imagenes explicitas de ese split, aunque el 95 % de sus respuestas nsfw son correctas (precision 96,72 %).
- El conjunto de entrenamiento de Falconsai es privado, por lo que se desconoce si existe solapamiento con las imagenes de evaluacion.
- La imagen se estira a 224x224 sin mantener la relacion de aspecto, lo que puede degradar la clasificacion de imagenes con proporciones extremas.
- El repo `fastforks/nsfw-vit` no aloja pesos: depende de la disponibilidad del repo del autor Falconsai y del commit fijado `96cb0d0342c7`.
- El contenido es sensible: el modelo esta marcado como `not-for-all-audiences` y los datasets de entrenamiento incluyen ImageNet-21k completo y datos propietarios NSFW.
- Licencia Apache-2.0 para codigo y pesos con uso comercial permitido segun la tabla de variantes; la card senala que el paquete es de uso de investigacion y recomienda revisar las condiciones antes de otros usos.
- No usar como unico filtro en produccion dado el bajo recall en la clase unsafe; combinar con revision humana o con un segundo clasificador.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/nsfw-vit
- Repo del modelo base: https://huggingface.co/Falconsai/nsfw_image_detection
- Pesos (safetensors, commit fijado): https://huggingface.co/Falconsai/nsfw_image_detection/resolve/96cb0d0342c7afb80cab76ecc58b265fa44da256/model.safetensors
- README del autor (evidencia de licencia): https://huggingface.co/Falconsai/nsfw_image_detection/blob/96cb0d0342c7afb80cab76ecc58b265fa44da256/README.md
- Codigo fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernel-libs
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Card del modelo en fastforks: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/nsfw_vit/card.toml
