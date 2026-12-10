# fastforks/nsfw-vit

## Resumen

fastforks/nsfw-vit es un paquete de inferencia (no un modelo con pesos propios) que envuelve el detector de contenido NSFW de Falconsai, un ViT-B/16 preentrenado en ImageNet-21k y afinado sobre aproximadamente 80 000 imagenes etiquetadas como normal o nsfw. El repositorio de Hugging Face contiene unicamente la model card y los metadatos de verificacion; los pesos se descargan del repositorio original de Falconsai y se validan contra un SHA-256 registrado. La libreria `fastforks` proporciona backends alternativos de ejecucion (portable y kernels) con el objetivo de acelerar la clasificacion manteniendo la paridad numerica con el codigo original.

El modelo resuelve un problema acotado y bien definido: clasificacion binaria de imagenes RGB en las categorias normal y nsfw, con salida de logits. Su relevancia practica esta en el rendimiento: sobre una RTX 5060 Ti 16 GB, el backend kernels procesa una imagen de 224x224 en 1,61 ms, frente a los 5,74 ms del codigo original en fp16 y los 6,76 ms en fp32, lo que supone una aceleracion de 3,6x y 4,2x respectivamente. El consumo de memoria es minimo (alrededor de 200 MiB pico), lo que permite desplegarlo en GPUs de consumo.

La arquitectura es un Vision Transformer base con parche de 16x16 y entrada fija de 224x224. La licencia es Apache-2.0 tanto para el codigo como para los pesos, y el autor declara uso comercial permitido. El modelo esta marcado como `not-for-all-audiences` por la naturaleza de su tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), preentrenado en ImageNet-21k |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen, entrada fija 224x224) |
| Tipos de cuantizacion | fp32, fp16 (fp16 por defecto en GPU); no se documentan cuantizaciones int8/int4 |
| Idiomas soportados | no aplica (clasificacion de imagen, sin componente textual) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | safetensors (pesos originales de Falconsai, verificados por SHA-256) |

## Arquitectura y entrenamiento

El modelo subyacente es un ViT-B/16 con preentrenamiento en ImageNet-21k (release completa de otoño de 2011) y posterior afinamiento supervisado sobre un conjunto propietario de Falconsai de aproximadamente 80 000 imagenes con etiquetas binarias normal/nsfw. La entrada se redimensiona (lado corto a 224) y se recorta al centro a 224x224, sin preservar la relacion de aspecto, tal como hace el procesador original. La salida son logits de clasificacion.

El paquete fastforks no reentrena el modelo: reimplementa el pipeline de inferencia con dos backends (portable y kernels) y verifica la paridad numerica contra el codigo original fijado en el commit `96cb0d0342c7`. En CPU con float32 la diferencia maxima absoluta es de 1e-05 o menos; en GPU con float16 la diferencia media absoluta es de 0,009 o menos y el p99 de 0,011 o menos sobre los logits. No se documenta RLHF, DPO ni tecnicas de decodificacion especulativa, ya que no se trata de un modelo generativo.

## Capacidades

- Clasificacion binaria de imagenes RGB en las clases normal y nsfw, con salida de logits y acceso a las top-k clases.
- Deteccion de contenido para adultos (categoria Sexual) con precision alta segun los datos publicados: 96,72 % en el split de test de UnsafeBench.
- Ejecucion en dos backends: portable (PyTorch) y kernels (implementacion optimizada), con seleccion automatica del backend preferido segun las mediciones registradas.
- Compatibilidad con torch.compile y TensorRT: el backend portable compilado baja a 2,02 ms y TensorRT en fp16 a 1,12 ms por imagen.
- Verificacion de integridad de pesos mediante SHA-256 antes de la carga.
- No soporta tool calling, agentes, razonamiento multi-paso, vision generativa, audio ni capacidades multilingues: es un clasificador de imagen puro.

## Casos de uso

- Moderacion de contenido en plataformas UGC: filtrado automatico de imagenes subidas por usuarios antes de su publicacion, con latencia de 1,6 ms por imagen en el backend kernels, lo que permite procesar decenas de miles de imagenes por minuto en una sola GPU de consumo.
- Prefiltrado en pipelines de curation de datasets: descarte de imagenes NSFW en colecciones masivas (tipo LAION) antes de entrenar otros modelos, aprovechando el bajo consumo de memoria (200 MiB) para ejecutar varios procesos en paralelo.
- Moderacion en aplicaciones moviles o edge con GPU integrada: el modelo cabe en cualquier GPU consumer y su entrada fija de 224x224 simplifica el preprocesado en dispositivos con recursos limitados.
- Verificacion de contenido en foros y sistemas de comentarios: integracion como microservicio de clasificacion que devuelve logits y permite aplicar umbrales configurables por producto.
- Auditoria de bibliotecas de imagenes corporativas: escaneo periodico de repositorios internos para detectar material inapropiado, con verificacion de integridad de pesos que garantiza reproducibilidad entre ejecuciones.
- Control de calidad en generacion de imagenes: clasificacion de salidas de modelos generativos antes de entregarlas al usuario final, usando el backend TensorRT para minimizar la latencia anadida al pipeline.
- Investigacion en seguridad de modelos: evaluacion comparativa de detectores NSFW sobre el split Sexual de UnsafeBench, con la ventaja de disponer de paridad numerica documentada frente al codigo original.

## Benchmarks y rendimiento

Resultados de precision sobre el split de test oficial de UnsafeBench (categoria Sexual, 211 imagenes: 150 unsafe, 61 safe), con prediccion top-1 por defecto:

| Variante | Precision balanceada | Accuracy | Recall | Precision | F1 |
|---|---|---|---|---|---|
| Original fp32 | 69,03 | 57,35 | 41,33 | 96,72 | 96,88 |
| Portable fp16 | 68,21 | 56,87 | 41,33 | 95,08 | 95,38 |
| Portable fp32 | 69,03 | 57,35 | 41,33 | 96,72 | 96,88 |
| Kernels | 69,03 | 57,35 | 41,33 | 96,72 | 96,88 |

Rendimiento por imagen (224x224, RTX 5060 Ti 16 GB, sm_120):

| Metrica | Original fp32 | Original fp16 | Portable | Kernels | TensorRT fp16 |
|---|---|---|---|---|---|
| Tiempo (ms) | 6,76 | 5,74 | 2,83 | 1,61 | 1,12 |
| Memoria pico asignada (MiB) | 200 | 200 | 201 | 198 | 393 |
| Carga del modelo (s) | 2,95 | 2,95 | 2,63 | 2,42 | no disponible |
| Primera llamada (s) | 0,27 | 0,27 | 0,09 | 0,09 | no disponible |

Aceleracion del backend kernels: 3,6x frente al original fp16 y 1,8x frente al portable. La preparacion de TensorRT requiere 27,4 s (construccion de ONNX y engine) y torch.compile 8,29 s en la primera llamada en frio.

## Requisitos de hardware

- VRAM estimada: alrededor de 200 MiB de memoria pico asignada en fp16 y fp32, con 226-228 MiB reservados por el allocator de PyTorch. Con TensorRT el pico sube a 393 MiB asignados y 420 reservados.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; los benchmarks se realizaron en una RTX 5060 Ti 16 GB (sm_120). Para maxima latencia, TensorRT fp16 sobre GPUs Ampere o superiores.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090, RTX 5060 Ti, entre otras. Tambien funciona en CPU en float32 (con paridad numerica de 1e-05).
- Opciones de despliegue: libreria `fastforks` (pip install fastforks), con backends portable y kernels; exportacion a ONNX y TensorRT documentada; torch.compile disponible en el backend portable.
- Latencia y throughput: 1,61 ms por imagen con kernels, 2,83 ms con portable y 1,12 ms con TensorRT fp16. En una sola RTX 5060 Ti esto permite del orden de 600 imagenes por segundo con kernels y cerca de 900 con TensorRT, sin contar el preprocesado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Precision (UnsafeBench Sexual) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/nsfw-vit (Falconsai) | ViT-B/16, no disponible | 224x224 fija | 69,03 bal. acc. | Apache-2.0 | Hugging Face (pesos en repo original) |
| Falconsai/nsfw_image_detection (original) | ViT-B/16, no disponible | 224x224 fija | 69,03 bal. acc. (fp32) | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros detectores NSFW en la informacion proporcionada, por lo que la comparativa se limita al modelo original frente a su envoltorio optimizado.

## Limitaciones y advertencias

- La evaluacion de precision cubre unicamente la categoria Sexual del split oficial de UnsafeBench; no se han publicado resultados para otras categorias (violencia, desnudos parciales, contenido sugerente).
- El conjunto de entrenamiento de Falconsai es privado, por lo que se desconoce el solapamiento con las imagenes de evaluacion y el riesgo de sobreajuste a la distribucion de test.
- La imagen se estira a 224x224 sin preservar la relacion de aspecto, lo que puede degradar la deteccion en imagenes con formatos extremos.
- El recall es bajo (41,33 %) con precision alta (96,72 %): el modelo es conservador y tiende a clasificar como normal contenido que podria ser inapropiado. Los umbrales deben calibrarse segun el caso de uso.
- Riesgo de sesgos derivado de los datos de entrenamiento (ImageNet-21k y datos propietarios de Falconsai): no se documenta la composicion demografica ni la cobertura de dominios.
- El repositorio no aloja pesos: depende de la disponibilidad del repositorio original de Falconsai y de la verificacion SHA-256. Si el autor original elimina o modifica los archivos, la carga fallara.
- La model card indica que las cadenas de licencia del codigo original se registran tal cual y que el paquete es de uso de investigacion; conviene revisar la licencia antes de un despliegue comercial, aunque los pesos figuran como Apache-2.0 y el uso comercial se marca como permitido.
- El modelo esta etiquetado como `not-for-all-audiences`; su uso en produccion debe acompanarse de revision humana en casos limite.

## Enlaces

- Repositorio del paquete: https://huggingface.co/fastforks/nsfw-vit
- Modelo original: https://huggingface.co/Falconsai/nsfw_image_detection
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend kernels: https://huggingface.co/fastforks/kernels
- Metadatos de variantes (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/nsfw_vit/card.toml
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Pesos originales (safetensors): https://huggingface.co/Falconsai/nsfw_image_detection/resolve/96cb0d0342c7afb80cab76ecc58b265fa44da256/model.safetensors
- Evidencia de licencia del modelo original: https://huggingface.co/Falconsai/nsfw_image_detection/blob/96cb0d0342c7afb80cab76ecc58b265fa44da256/README.md
