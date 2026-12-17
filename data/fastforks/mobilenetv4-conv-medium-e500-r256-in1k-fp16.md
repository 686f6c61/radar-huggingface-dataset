# fastforks/mobilenetv4-conv-medium-e500-r256-in1k-fp16

## Resumen

`fastforks/mobilenetv4-conv-medium-e500-r256-in1k-fp16` es una conversion a precision mixta (FP16) del checkpoint `timm/mobilenetv4_conv_medium.e500_r256_in1k`, una red neuronal convolucional MobileNet V4 de tamano medio entrenada por Ross Wightman y distribuida a traves de la libreria `timm`. No es un modelo de lenguaje ni un modelo generativo: es un backbone de vision por computador para clasificacion de imagenes en ImageNet-1k (resolucion de entrenamiento 256x256, 500 epocas).

El modelo original ha sido convertido por el proyecto FastForks sin reentrenamiento, con el objetivo de reducir el peso del checkpoint de 39,18 MB a 19,46 MB (aproximadamente un 50% menos) manteniendo los tensores sensibles a la precision y los vectores en FP32. La validacion publicada por el autor indica que, en una RTX 5060 Ti cargando ambos checkpoints en CUDA FP16, se obtuvieron tensores de salida y golden outputs identicos en los modos "portable" (158 tensores, 1 llamada golden) y "kernels" (193 tensores, 2 llamadas golden).

Su relevancia es practica: ofrece una version mas ligera del backbone MobileNet V4 medium para despliegue en inferencia FP16 sobre CUDA, util en pipelines de vision con restricciones de almacenamiento o ancho de banda, siempre que se use un loader compatible con FastForks (el propio README advierte que para uso general conviene el checkpoint original).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN MobileNet V4 (variante conv, medium) |
| Parametros totales | no disponible (checkpoint de 19,46 MB en FP16; el original pesa 39,18 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP16 con precision mixta (vectores y tensores sensibles en FP32); no se documentan otras cuantizaciones |
| Idiomas soportados | no aplica (vision por computador) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint `mobilenetv4_conv_medium.e500_r256_in1k-fp16.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es MobileNet V4 en su variante convolucional "conv medium", un backbone de vision disenado para eficiencia en dispositivos moviles y edge. El identificador del modelo base (`mobilenetv4_conv_medium.e500_r256_in1k`) indica entrenamiento durante 500 epocas a resolucion de entrada 256x256 sobre ImageNet-1k. No se dispone en la informacion proporcionada de detalles adicionales sobre el dataset, el numero de tokens (no aplica), ni sobre tecnicas de alineacion como RLHF o DPO (no aplican a un clasificador de vision).

La innovacion tecnica de esta ficha concreta es el proceso de conversion realizado por FastForks: el script `fp16_autokeep.py` pliega 77 capas BatchNorm en capas adyacentes usando la misma aritmetica que el loader de inferencia, comprueba que los pliegues funcionan en ambos modos CUDA y conserva el checkpoint exacto mas pequeno. El resultado es un fichero FP16 con metadatos de BatchNorm propios de FastForks que requiere un loader compatible con FastForks. La reproducibilidad esta documentada con SHA-256 del checkpoint original (`35ca23dc...`) y del convertido (`be0586f6...`), con PyTorch 2.14.1+cu130.

## Capacidades

- Clasificacion de imagenes en ImageNet-1k (1.000 clases) como tarea principal del backbone.
- Extraccion de caracteristicas visuales (feature extraction) para tareas downstream de vision.
- Inferencia en precision FP16 sobre CUDA con reduccion de huella de almacenamiento.
- No soporta generacion de texto, razonamiento, codigo ni matematicas (no es un modelo de lenguaje).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de audio.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Clasificacion de imagenes en produccion: el modelo puede etiquetar imagenes en 1.000 clases de ImageNet con un checkpoint de 19,46 MB, adecuado para servicios con limite de almacenamiento o despliegue en contenedores pequenos.
- Backbone para fine-tuning de tareas visuales: al ser un MobileNet V4 medium preentrenado en ImageNet-1k, sirve como inicializacion para clasificacion de dominios especificos (medico, industrial, retail) con coste computacional reducido.
- Deteccion y segmentacion como extractor de caracteristicas: se puede integrar como columna vertebral en arquitecturas tipo detector o segmentador que consuman mapas de caracteristicas de un backbone CNN.
- Clasificacion en edge con GPU consumer: el formato FP16 reduce el peso a la mitad y permite cargar el modelo en GPUs de gama baja (por ejemplo, RTX 5060 Ti, donde el autor valido la conversion) para inferencia en tiempo real.
- Filtrado y moderacion de contenido visual: clasificacion rapida de imagenes en categorias predefinidas dentro de pipelines de moderacion o catalogacion automatica.
- Prototipado e investigacion en vision: al estar bajo Apache-2.0 y disponible en `timm`, facilita experimentos reproducibles de comparacion de backbones sin coste de licencia.
- Validacion de pipelines de conversion FP16: el propio checkpoint y su script de reproduccion sirven como caso de prueba para verificar que un loader FastForks produce salidas identicas al checkpoint original en CUDA FP16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es la equivalencia funcional entre el checkpoint original y el convertido en CUDA FP16 (tensores y golden outputs identicos en los modos portable y kernels), sin metricas de precision como top-1 o top-5 en ImageNet.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint pesa 19,46 MB en FP16, por lo que la huella de pesos es minima (del orden de decenas de MB) y el consumo dominante sera el de activaciones segun el tamano de lote y la resolucion de entrada.
- GPU recomendadas: el autor valido la conversion en una RTX 5060 Ti; por el tamano del modelo, cabe en practicamente cualquier GPU consumer moderna con soporte CUDA FP16.
- Cabe en GPU consumer: si, incluidas GPUs de gama baja y media (RTX 5060 Ti y similares).
- Opciones de despliegue: el checkpoint esta pensado para loaders compatibles con FastForks en CUDA FP16; para uso general se recomienda el checkpoint original de `timm`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/mobilenetv4-conv-medium-e500-r256-in1k-fp16` | no disponible (checkpoint 19,46 MB FP16) | no aplica | equivalencia funcional con el original en CUDA FP16; sin metricas top-1/top-5 publicadas | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| `timm/mobilenetv4_conv_medium.e500_r256_in1k` | no disponible (checkpoint 39,18 MB) | no aplica | checkpoint original de referencia; sin metricas en la informacion proporcionada | Apache-2.0 | Hugging Face (modelo base) |
| Otras variantes MobileNet V4 (small, large) | no disponible | no aplica | no disponible | Apache-2.0 (segun `timm`) | Hugging Face / `timm` |

La comparativa se limita al modelo base y a variantes de la misma familia; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas como EfficientNet, ConvNeXt o ResNet.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al estar entrenado en ImageNet-1k, hereda los sesgos de dicho dataset.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero un clasificador puede producir etiquetas erroneas con alta confianza en imagenes fuera de distribucion.
- Limitaciones de contexto o idioma: no aplica (modelo de vision); la resolucion de entrenamiento es 256x256 y no se documenta comportamiento fuera de esa escala.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y cumplimiento de la licencia; se debe conservar el aviso NOTICE del proyecto FastForks.
- Caveat importante para produccion: el checkpoint usa metadatos de BatchNorm propios de FastForks y requiere un loader compatible con FastForks; el README indica explicitamente que para un checkpoint de proposito general se use el original. Ademas, el repositorio tiene 0 descargas y 0 likes, y el tamano del repo figura como 0.0 GB, lo que sugiere que el fichero puede no estar disponible o ser de reciente publicacion.
- El modelo no es un LLM: no debe evaluarse ni desplegarse como modelo de texto, razonamiento o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/mobilenetv4-conv-medium-e500-r256-in1k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/mobilenetv4_conv_medium.e500_r256_in1k
- README del modelo base: https://huggingface.co/timm/mobilenetv4_conv_medium.e500_r256_in1k/blob/ad66898c045c1b5223ea3f2c0830b74cf2e75bac/README.md
- Checkpoint original: https://huggingface.co/timm/mobilenetv4_conv_medium.e500_r256_in1k/resolve/ad66898c045c1b5223ea3f2c0830b74cf2e75bac/model.safetensors
- Repositorio FastForks: https://github.com/kleinicke/fastforks
- Script de conversion FP16: https://github.com/kleinicke/fastforks/blob/270dd2f67a985fb11bb6f6a06f825529b64bab80/tools/fp16_autokeep.py
- Licencia Apache-2.0: https://huggingface.co/fastforks/mobilenetv4-conv-medium-e500-r256-in1k-fp16/blob/main/LICENSE
