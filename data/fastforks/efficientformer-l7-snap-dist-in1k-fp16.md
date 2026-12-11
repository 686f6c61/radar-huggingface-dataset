# fastforks/efficientformer-l7-snap-dist-in1k-fp16

## Resumen

Efficientformer-l7-snap-dist-in1k-fp16 es una version cuantizada a float16 del checkpoint EfficientFormer-L7 de timm, un modelo de vision transformer para clasificacion de imagenes a 224x224 sobre ImageNet-1k. Lo publica el proyecto fastforks, que no tiene relacion con los autores originales del modelo, y su unico cambio respecto al original es la fusion de las capas BatchNorm en las capas convolucionales o lineales previas y la conversion de parte de los tensores a float16, sin reentrenamiento.

El modelo base, EfficientFormer-L7, es un transformer de vision con una arquitectura en cuatro etapas que combina bloques de atencion local y global con capas convolucionales, disenado para ofrecer una buena relacion entre precision y coste computacional. El checkpoint original fue entrenado por los autores de EfficientFormer y redistribuido por timm con el nombre efficientformer_l7.snap_dist_in1k, que hace referencia a la tecnica de destilacion snap_dist empleada en su entrenamiento.

La relevancia de esta ficha es practica: el archivo resultante ocupa 240,0 MB frente a los 329,5 MB del original, lo que reduce el espacio en disco y la memoria necesaria para inferencia en CUDA. La conversion esta verificada tensor a tensor contra el original en modo portable y kernels, con diferencias de logits identicas entre ambos ficheros. No es un modelo de lenguaje ni un modelo generativo: es un clasificador de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientFormer-L7 (vision transformer por etapas con atencion local/global y convoluciones) |
| Parametros totales | no disponible en la informacion proporcionada (el fichero pesa 240,0 MB en float16 mixto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 224x224) |
| Tipos de cuantizacion | float16 mixto (41 de 316 tensores en float16; el resto en float32) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un unico fichero) |

## Arquitectura y entrenamiento

EfficientFormer-L7 es un transformer de vision organizado en cuatro etapas que reduce progresivamente la resolucion espacial y aumenta el numero de canales. Combina bloques de atencion con capas convolucionales y utiliza atencion local en las primeras etapas y atencion global en las ultimas, lo que reduce el coste cuadratico de la atencion. El checkpoint base fue entrenado sobre ImageNet-1k con destilacion tipo snap_dist, segun indica el sufijo del nombre del checkpoint de timm. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, algo que en cualquier caso no aplica a un clasificador de imagenes.

La innovacion de esta version concreta es el proceso de conversion de fastforks. Primero se fusionan 65 capas BatchNorm en la convolucion o capa lineal previa en float32, con la formula w' = w * gamma / sqrt(var + eps) y b' = (b - mean) * gamma / sqrt(var + eps) + beta, y se eliminan los tensores de BatchNorm del fichero, dejando su lista en los metadatos fastforks_folded_bn. Despues se convierte a float16 solo una parte de los tensores: quedan en float32 las estadisticas de normalizacion, los embeddings de posicion y de tokens, los tensores de dimension 0 y 1, cualquier matriz que float16 alteraria de forma notable (|x| > 65504 o error relativo > 1e-3) y los tensores bajo determinadas rutas de stages.0, stages.1, stages.2 y stages.3 que el runner de fastforks calcula en float32. El resultado es un fichero de 240,0 MB frente a los 329,5 MB del original y a los 261,9 MB que tendria una copia float16 sin fusionar.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k a resolucion 224x224.
- Extraccion de caracteristicas visuales intermedias a traves de las distintas etapas del modelo.
- Inferencia en float16 sobre CUDA con el runner de fastforks, con resultados identicos byte a byte a los del original en modo portable y kernels.
- Carga como safetensors estandar sin fastforks, aplicando la sustitucion de las BatchNorm fusionadas por torch.nn.Identity() antes de load_state_dict.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni procesamiento de lenguaje natural.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad multimodal mas alla de la clasificacion.

## Casos de uso

- Etiquetado automatico de catalogos de imagenes: el modelo asigna una de las 1.000 clases de ImageNet a cada imagen, util para preclasificar grandes volumenes de fotos antes de una revision humana o de un modelo mas especializado.
- Filtrado y moderacion de contenido visual: como clasificador rapido, permite descartar o marcar categorias concretas en pipelines de subida de imagenes, con la ventaja de que el fichero de 240,0 MB cabe en memoria de GPU de gama media.
- Extraccion de caracteristicas para busqueda visual: las activaciones intermedias sirven como embeddings para indexar imagenes y construir un motor de similitud visual, reutilizando el modelo como backbone congelado.
- Prototipado de modelos de vision en entornos con poca VRAM: la version float16 reduce el peso en memoria y permite iterar en una RTX 5060 Ti u otras GPU consumer, como se uso en la verificacion del propio autor.
- Despliegue en servicios de inferencia por lotes: al ser un safetensors estandar, se integra en servidores de clasificacion con carga directa del state dict y sustitucion de las BatchNorm fusionadas por Identity.
- Baseline para comparativas de eficiencia: sirve como referencia de precision y coste frente a otros clasificadores de timm al evaluar tecnicas de cuantizacion o de fusion de capas, dado que la conversion esta documentada y verificada.
- Preetiquetado en proyectos de anotacion: genera etiquetas iniciales sobre ImageNet-1k para acelerar el trabajo de anotadores humanos en datasets de vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye la verificacion de equivalencia numerica frente al original, que se reproduce a continuacion.

| Modo | Este fichero: error medio / maximo | Original: error medio / maximo | Salida de este fichero frente al original | Resultado |
|---|---|---|---|---|
| portable | logits: 0,001518 / 0,005157 (limite 0,0046 / 0,019) | logits: 0,001518 / 0,005157 (limite 0,0046 / 0,019) | identica | PASS |
| kernels | logits: 0,002407 / 0,008597 (limite 0,0046 / 0,019) | logits: 0,002407 / 0,008597 (limite 0,0046 / 0,019) | identica | PASS |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 240,0 MB, por lo que la carga de pesos requiere algo menos de 0,25 GB; con activaciones y buffers de inferencia en float16, el consumo total se mantiene por debajo de 1 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU NVIDIA con soporte de float16, desde una RTX 5060 Ti (usada en la verificacion del autor con torch 2.14.1+cu130) hasta A100 o H100 para despliegues de alto throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: el runner de fastforks en modo portable o kernels; tambien carga como safetensors estandar con PyTorch si se sustituyen las BatchNorm fusionadas por torch.nn.Identity() antes de load_state_dict. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| efficientformer-l7-snap-dist-in1k-fp16 (este) | no disponible (240,0 MB en float16 mixto) | 224x224 | Apache-2.0 | safetensors float16 mixto | BatchNorm fusionadas, verificacion byte a byte |
| timm/efficientformer_l7.snap_dist_in1k (original) | no disponible (329,5 MB en float32) | 224x224 | Apache-2.0 | safetensors float32 | Referencia sin cuantizar del mismo modelo |
| Copia float16 sin fusionar (mencionada en la model card) | no disponible (261,9 MB) | 224x224 | Apache-2.0 | safetensors float16 | Conversion float16 sin fusion de BatchNorm |

No se dispone de datos de benchmarks que permitan comparar la precision de estos modelos frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo clasifica imagenes en las 1.000 clases de ImageNet-1k; no genera texto, no razona y no admite instrucciones.
- No es un modelo de lenguaje: no tiene contexto, tool calling ni capacidades de agente.
- La conversion a float16 es mixta y depende de las rutas de tensores que el runner de fastforks calcula en float32; un uso fuera de ese runner requiere sustituir las BatchNorm fusionadas por torch.nn.Identity() antes de cargar el state dict.
- Una BatchNorm inicializada por defecto no equivale a la identidad (divide por sqrt(1 + eps)), de modo que omitir la sustitucion produce resultados incorrectos.
- Los sesgos del modelo son los del checkpoint original de timm entrenado sobre ImageNet-1k; no se documentan analisis de sesgo especificos en la informacion proporcionada.
- Riesgo de alucinacion en el sentido generativo no aplica; el riesgo real es la clasificacion erronea en clases visualmente ambiguas o fuera de la distribucion de ImageNet.
- Licencia Apache-2.0, que permite uso comercial manteniendo el aviso de copyright y el NOTICE; los derechos de autor del modelo original siguen siendo de sus autores.
- fastforks no esta afiliado a los autores originales; la calidad de la conversion recae en los mantenedores de fastforks.
- El repositorio tiene 30 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/efficientformer-l7-snap-dist-in1k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/efficientformer_l7.snap_dist_in1k/tree/f9689bcd000eaeaf0d80ce3c5c353494af2d661a
- Repositorio de fastforks: https://github.com/kleinicke/fastforks
- Script de conversion fp16: https://github.com/kleinicke/fastforks/blob/2d336cac46fc4adf2f242c197ff615e1a09e6a71/tools/fp16_autokeep.py
- Referencia de licencia en el re-host de timm: https://huggingface.co/timm/efficientformer_l1.snap_dist_in1k
