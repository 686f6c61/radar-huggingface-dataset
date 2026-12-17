# fastforks/hgnetv2-b0-ssld-stage2-ft-in1k-fp16

## Resumen

`fastforks/hgnetv2-b0-ssld-stage2-ft-in1k-fp16` es una conversion a precision mixta (FP16) del checkpoint `timm/hgnetv2_b0.ssld_stage2_ft_in1k`, un clasificador de imagenes basado en PP-HGNetV2 (arquitectura de red convolucional de PaddleClas) afinado sobre ImageNet-1k con preentrenamiento auto-supervisado SSLD. Lo publica el usuario `fastforks` como parte de su catalogo de checkpoints optimizados para inferencia en CUDA FP16, sin reentrenamiento: se parte del modelo original de timm y se aplica un proceso de conversion que reduce el peso en disco de 24,07 MB a 12,02 MB.

El modelo no es un modelo de lenguaje ni un sistema generativo: es un backbone/classifier de vision por computadora para tareas de clasificacion de imagenes (y, por extension, extraccion de caracteristicas visuales). Su relevancia practica radica en que permite desplegar el clasificador con la mitad del tamano de descarga y almacenamiento manteniendo, segun la validacion del autor, salidas identicas al checkpoint original en modo CUDA FP16.

La ficha se centra en lo que la informacion disponible permite afirmar; los datos no publicados (parametros exactos, contexto, benchmarks propios) se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PP-HGNetV2 (red convolucional, familia HGNetV2 de PaddleClas), variante B0 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | FP16 con vectores y tensores sensibles a precision conservados en FP32; checkpoint original en precision completa disponible en timm |
| Idiomas soportados | no disponible (modelo de vision; etiquetas de ImageNet-1k en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (12,02 MB en esta conversion FP16; 24,07 MB en el original) |

## Arquitectura y entrenamiento

El modelo base es PP-HGNetV2 B0, una red neuronal convolucional disenada por los autores de PaddleClas para clasificacion de imagenes eficiente. El sufijo `ssld_stage2_ft_in1k` indica que el backbone fue preentrenado con el metodo SSLD (Self-Supervised Learning Distillation) en una segunda etapa y posteriormente afinado (fine-tuning) sobre ImageNet-1k. No se dispone de datos sobre el numero de tokens/imagenes de entrenamiento, composicion del dataset ni uso de tecnicas de alineacion como RLHF (no aplicables a un clasificador).

La innovacion tecnica de esta publicacion concreta es el proceso de conversion a FP16 implementado en FastForks: el conversor `fp16_autokeep.py` pliega 42 capas BatchNorm en capas adyacentes usando la misma aritmetica que el loader de inferencia, comprueba que los pliegues funcionan en ambos modos CUDA (portable y kernels) y conserva el checkpoint exacto de menor tamano. Los vectores y ciertos tensores sensibles a precision permanecen en FP32. La validacion en una RTX 5060 Ti reporta tensores y salidas golden identicas entre el original y la copia en cada modo (211 tensores y 1 llamada golden en modo portable; 240 tensores y 2 llamadas golden en modo kernels). La reproduccion se verifico dos veces con PyTorch 2.14.1+cu130 y el SHA-256 esperado del fichero convertido es `57be7621678c0796c59efd1b3a47e0b945466f0a2a19d6745a6004f9ac6a87a2`.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k (el fine-tuning es `ft_in1k`).
- Extraccion de caracteristicas visuales como backbone convolucional para tareas downstream (deteccion, segmentacion, recuperacion de imagenes) si se usa sin la cabeza de clasificacion.
- Inferencia en precision mixta FP16 en CUDA con resultados equivalentes al checkpoint original segun la validacion del autor.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, modo thinking, vision generativa ni audio: es un clasificador discriminativo.
- Capacidades multilingues: no aplicables; las etiquetas de salida corresponden a las clases de ImageNet-1k.

## Casos de uso

- Clasificacion de imagenes en produccion con requisitos de almacenamiento reducidos: el checkpoint FP16 ocupa 12,02 MB frente a 24,07 MB del original, lo que facilita empaquetar el modelo en contenedores, edge devices o despliegues con cuotas de disco estrictas, manteniendo salidas identicas en CUDA FP16.
- Etiquetado automatico de catalogos de producto: usar el clasificador para asignar categorias ImageNet a imagenes de inventario en pipelines de ingesta, aprovechando la licencia Apache-2.0 para uso comercial sin restricciones de atribucion adicionales.
- Filtrado y moderacion de contenido visual: clasificar imagenes entrantes en categorias conocidas para enrutar revision manual o descartar contenido no deseado en plataformas de usuario.
- Backbone para transfer learning en dominios especificos: cargar el modelo como extractor de caracteristicas congelado y entrenar una cabeza ligera para tareas de clasificacion binaria o multiclase en datasets propios pequenos.
- Prototipado rapido en investigacion: servir como linea base de clasificacion con un modelo pequeno (12 MB) que cabe en cualquier GPU consumer y permite iterar rapido en experimentos de vision.
- Inferencia en dispositivos con GPU de gama media: la validacion se realizo en una RTX 5060 Ti, lo que indica que el modelo es apto para GPUs consumer actuales en modo FP16 sin requisitos de VRAM elevados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es de equivalencia funcional: en una RTX 5060 Ti, el checkpoint original cargado en CUDA FP16 y esta copia produjeron tensores y salidas golden identicas en modo portable (211 tensores, 1 llamada golden) y en modo kernels (240 tensores, 2 llamadas golden). No se proporcionan metricas de precision (top-1/top-5 en ImageNet) ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 12,02 MB de pesos FP16, el modelo es lo suficientemente pequeno para caber en cualquier GPU consumer, pero el consumo real depende del tamano de lote y de la resolucion de entrada, datos no publicados.
- GPU recomendadas: la validacion del autor se ejecuto en una RTX 5060 Ti; por el tamano del modelo, es razonable esperar compatibilidad con GPUs consumer de gama media y baja, aunque no se documentan pruebas en otras tarjetas.
- Cabe en GPU consumer: si, segun la validacion en RTX 5060 Ti.
- Opciones de despliegue: el modelo usa la libreria `fastforks` y su loader especifico; la model card indica que el fichero `convert_fp16.py` requiere metadatos BatchNorm de FastForks y un loader compatible, y recomienda usar el checkpoint original para propositos generales. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de vision de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/hgnetv2-b0-ssld-stage2-ft-in1k-fp16 | no disponible | no aplica (vision) | equivalencia funcional con el original en CUDA FP16; sin metricas top-1 publicadas | Apache-2.0 | Hugging Face, libreria fastforks |
| timm/hgnetv2_b0.ssld_stage2_ft_in1k | no disponible | no aplica (vision) | checkpoint original de referencia; sin metricas en la informacion disponible | Apache-2.0 | Hugging Face, timm |
| Otras variantes PP-HGNetV2 (B1-B4 de PaddleClas) | no disponible | no aplica (vision) | no disponible | Apache-2.0 | PaddleClas / timm |

La comparativa se limita al modelo original y a la familia PP-HGNetV2; no se dispone de datos de rendimiento para comparar con alternativas como ResNet o EfficientNet dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Es un clasificador de vision, no un modelo de lenguaje: no genera texto ni mantiene conversaciones; cualquier uso en ese sentido seria un error de categoria.
- Sesgos conocidos: no documentados en la informacion disponible; al estar afinado en ImageNet-1k hereda las limitaciones de ese dataset (clases sesgadas hacia categorias de objetos occidentales, posible sesgo demografico si se usa para personas).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si puede producir clasificaciones erroneas con alta confianza en imagenes fuera de distribucion.
- Limitaciones de contexto o idioma: no aplica ventana de contexto; las etiquetas estan en ingles y limitadas a las 1.000 clases de ImageNet-1k.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; el fichero NOTICE del repo debe conservarse.
- Caveat de produccion: la model card advierte que `convert_fp16.py` usa metadatos BatchNorm de FastForks y requiere un loader compatible; para un checkpoint de proposito general debe usarse el original de timm. La conversion se valido solo en una RTX 5060 Ti con PyTorch 2.14.1+cu130; no hay garantia de equivalencia en otras GPUs o versiones de CUDA.
- El repositorio figura con 0 descargas y 0 likes y un tamano de repo de 0,0 GB en los metadatos de Hugging Face, lo que sugiere que la informacion de plataforma puede estar incompleta o el modelo es de reciente creacion.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/hgnetv2-b0-ssld-stage2-ft-in1k-fp16
- Modelo base en timm: https://huggingface.co/timm/hgnetv2_b0.ssld_stage2_ft_in1k
- Checkpoint original (safetensors): https://huggingface.co/timm/hgnetv2_b0.ssld_stage2_ft_in1k/resolve/9e0a904b210d65e4fcd6582f8ca6e0921fac2650/model.safetensors
- Conversor FastForks (pinned): https://github.com/kleinicke/fastforks/blob/270dd2f67a985fb11bb6f6a06f825529b64bab80/tools/fp16_autokeep.py
- Repositorio FastForks: https://github.com/kleinicke/fastforks
