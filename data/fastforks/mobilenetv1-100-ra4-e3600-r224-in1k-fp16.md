# fastforks/mobilenetv1-100-ra4-e3600-r224-in1k-fp16

## Resumen

`fastforks/mobilenetv1-100-ra4-e3600-r224-in1k-fp16` es una conversion a precision mixta (FP16) del checkpoint original `timm/mobilenetv1_100.ra4_e3600_r224_in1k`, una red neuronal convolucional MobileNet V1 para clasificacion de imagenes a 224x224 píxeles entrenada sobre ImageNet-1k. El modelo original fue entrenado por Ross Wightman y se distribuye a traves de la libreria `timm`; FastForks se limita a convertir el checkpoint sin reentrenamiento.

No es un modelo de lenguaje ni un modelo multimodal generativo: es un clasificador de imagenes puro de tipo CNN, pensado para inferencia en el borde y entornos con recursos limitados. La relevancia de esta ficha radica en que el checkpoint pasa de 17,03 MB a 8,47 MB, lo que reduce el coste de descarga y almacenamiento para despliegues en CUDA FP16.

La ficha se centra en las caracteristicas de la conversion y del modelo base; los datos de entrenamiento detallados, benchmarks y requisitos de hardware no estan publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNet V1 (CNN con convoluciones separables en profundidad) |
| Parametros totales | no disponible (checkpoint de 8,47 MB en FP16; original de 17,03 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 224x224) |
| Tipos de cuantizacion | FP16 con vectores y tensores sensibles a la precision en FP32 |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint FP16 de FastForks) |

## Arquitectura y entrenamiento

La arquitectura subyacente es MobileNet V1, una red convolucional disenada para eficiencia computacional mediante convoluciones separables en profundidad (depthwise separable convolutions). El checkpoint base corresponde a la variante `mobilenetv1_100.ra4_e3600_r224_in1k` de `timm`, con resolucion de entrada de 224x224 y entrenamiento sobre ImageNet-1k. No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste fino adicionales.

La conversion realizada por FastForks es una conversion de precision mixta sin reentrenamiento: pliega 27 capas BatchNorm en capas adyacentes usando la misma aritmetica que el cargador de inferencia, mantiene vectores y tensores sensibles a la precision en FP32 y verifica que los pliegues funcionan en ambos modos CUDA. El resultado es un checkpoint mas pequeno (de 17,03 MB a 8,47 MB) que, segun la model card, produce tensores de runner y salidas golden identicas al original en modo CUDA FP16 sobre una RTX 5060 Ti. El script de conversion (`convert_fp16.py`) depende de metadatos BatchNorm de FastForks y requiere un cargador compatible de FastForks; para uso general se recomienda el checkpoint original.

## Capacidades

- Clasificacion de imagenes a 224x224 píxeles sobre las clases de ImageNet-1k.
- Inferencia en precision FP16 en CUDA, con vectores y tensores sensibles mantenidos en FP32.
- Modelo de vision puro: no soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues ni modos de pensamiento.
- No dispone de capacidades de audio, vision generativa ni deteccion de objetos; su salida es una distribucion de clases.

## Casos de uso

- Clasificacion de imagenes en el borde: el checkpoint de 8,47 MB en FP16 cabe en dispositivos con memoria muy limitada y permite etiquetar imagenes en tiempo real en camaras o dispositivos IoT con GPU integrada.
- Filtrado y moderacion de contenido visual: como clasificador ImageNet-1k puede actuar como primera etapa para descartar o etiquetar imagenes antes de enviarlas a modelos mas costosos.
- Prototipado rapido de pipelines de vision: al ser una CNN ligera y con licencia Apache-2.0, sirve como linea base para comparar con modelos mas grandes en tareas de clasificacion.
- Extraccion de caracteristicas para busqueda visual: las activaciones de la red pueden usarse como embeddings para indexar y recuperar imagenes similares.
- Despliegue en produccion con CUDA FP16: la conversion reduce el tamano de descarga y almacenamiento, lo que simplifica la distribucion de contenedores y el arranque en entornos con ancho de banda limitado.
- Validacion de conversiones de precision: el checkpoint incluye datos de reproduccion (SHA-256, modos portable y kernels) que permiten verificar la equivalencia numerica frente al original en pipelines de CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo reporta una validacion de equivalencia numerica sobre una RTX 5060 Ti: el checkpoint original cargado en CUDA FP16 y esta copia produjeron tensores de runner y salidas golden identicas en cada modo.

| Modo | Tensores | Llamadas golden |
|---|---:|---:|
| portable | 56 | 1 |
| kernels | 78 | 2 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el checkpoint pesa 8,47 MB en FP16, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: la model card cita una RTX 5060 Ti para la validacion; al ser una CNN ligera, cualquier GPU CUDA compatible con FP16 es suficiente.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer con soporte CUDA FP16.
- Opciones de despliegue: cargador de FastForks (requerido para esta conversion por los metadatos BatchNorm); para uso general, el checkpoint original de `timm` con PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/mobilenetv1-100-ra4-e3600-r224-in1k-fp16 | no disponible (checkpoint 8,47 MB FP16) | no aplica (224x224) | equivalencia numerica con el original en CUDA FP16 | Apache-2.0 | Hugging Face |
| timm/mobilenetv1_100.ra4_e3600_r224_in1k | no disponible (checkpoint 17,03 MB) | no aplica (224x224) | checkpoint original de referencia | Apache-2.0 | Hugging Face |
| Otras variantes MobileNet V1 de timm | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks para comparar el rendimiento frente a alternativas como MobileNet V2, MobileNet V3 o EfficientNet.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre ImageNet-1k hereda los sesgos de etiquetado de ese dataset.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la clasificacion puede ser erronea en clases fuera de la distribucion de ImageNet-1k.
- Limitaciones de contexto o idioma: no aplica; el modelo solo procesa imagenes de 224x224 y no tiene componente textual.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y aviso de licencia; el checkpoint base es de Ross Wightman y se distribuye bajo la misma licencia.
- Caveat importante para produccion: el script `convert_fp16.py` usa metadatos BatchNorm de FastForks y requiere un cargador compatible de FastForks; para un checkpoint de proposito general debe usarse el original de `timm`.
- La equivalencia numerica solo se ha verificado en una RTX 5060 Ti con PyTorch 2.14.1+cu130; no hay garantia de comportamiento identico en otras GPU o versiones de CUDA.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/mobilenetv1-100-ra4-e3600-r224-in1k-fp16
- Modelo base: https://huggingface.co/timm/mobilenetv1_100.ra4_e3600_r224_in1k
- Checkpoint original: https://huggingface.co/timm/mobilenetv1_100.ra4_e3600_r224_in1k/resolve/6e88b523abded44469eafcd52f7832d5e0300b1b/model.safetensors
- Repositorio FastForks: https://github.com/kleinicke/fastforks
- Conversor fijado: https://github.com/kleinicke/fastforks/blob/270dd2f67a985fb11bb6f6a06f825529b64bab80/tools/fp16_autokeep.py
