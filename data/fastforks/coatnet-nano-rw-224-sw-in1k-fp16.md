# fastforks/coatnet-nano-rw-224-sw-in1k-fp16

## Resumen

coatnet-nano-rw-224-sw-in1k-fp16 es una version convertida a float16 del modelo de clasificacion de imagenes CoAtNet-nano publicado por timm (PyTorch Image Models) bajo el identificador `timm/coatnet_nano_rw_224.sw_in1k`. La conversion la realiza el proyecto fastforks, un conjunto de herramientas centrado en el reempaquetado y la ejecucion de pesos en precision reducida. No se trata de un modelo nuevo ni reentrenado: los pesos, las formas de los tensores y los nombres de las claves son identicos a los del checkpoint original en float32, y solo cambia el tipo de dato de un subconjunto de tensores.

El modelo subyacente es una red neuronal convolucional con atencion (arquitectura CoAtNet), preentrenada en ImageNet-1k y afinada para clasificacion de imagenes a 224x224 pixeles. CoAtNet combina bloques convolucionales y bloques de self-attention para capturar tanto patrones locales como dependencias globales en la imagen. La variante "nano" es la mas pequena de la familia y esta pensada para inferencia de bajo coste en entornos con recursos limitados.

La relevancia de esta ficha es doble: por un lado, documenta un checkpoint de clasificacion ligero y con licencia permisiva (Apache-2.0); por otro, ilustra un patron de publicacion creciente en Hugging Face, el de conversiones de precision reducida con verificacion numerica explicita, que permiten reducir el tamano del fichero de pesos aproximadamente a la mitad sin cambiar la salida del modelo de forma apreciable. El autor de la conversion no esta afiliado a los autores originales del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CoAtNet (convolucional + atencion), variante nano, resolucion 224 |
| Parametros totales | no disponible (el fichero float16 pesa 31,1 MB; el original float32, 60,6 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224x224) |
| Tipos de cuantizacion | float16 (62 de 273 tensores en float16; el resto permanece en float32) |
| Idiomas soportados | no aplica (clasificacion de imagenes; sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del fichero | 31.122.232 bytes (31,1 MB) |
| SHA-256 del fichero | 2e752130fec4d36a8949571202fa009f3d7c943db4955389326932469c118388 |
| Modelo base | timm/coatnet_nano_rw_224.sw_in1k (revision 89fb9cca) |
| Libreria | fastforks |
| Region | us |

## Arquitectura y entrenamiento

CoAtNet es una arquitectura hibrida que intercala bloques convolucionales y bloques de self-attention. La parte convolucional temprana extrae caracteristicas locales con un coste computacional bajo, mientras que las etapas posteriores aplican atencion para modelar relaciones globales entre regiones de la imagen. La variante nano reduce el numero de canales y de bloques para minimizar el coste. El checkpoint base fue preentrenado en ImageNet-1k y redistribuido por timm con pesos en float32; no se dispone en la informacion proporcionada del numero exacto de parametros, del volumen de datos de entrenamiento ni de si se aplicaron tecnicas de aumento o regularizacion especificas.

La conversion a float16 realizada por fastforks no implica reentrenamiento ni calibracion. Cada valor float16 es el redondeo del valor float32 original. Se conservan en float32 las estadisticas de normalizacion, los embeddings de posicion y de tokens, los tensores de dimension 0 y 1, cualquier matriz que float16 alteraria de forma notable (valores absolutos superiores a 65504 o error relativo mayor que 1e-3) y los tensores de las primeras convoluciones del stem y de los bloques de las etapas 0 y 1, que el runner de fastforks calcula en float32 porque se pliegan en una convolucion y se reempaquetan para un kernel. La verificacion publicada indica que la salida del fichero float16 es identica a la del original en modo portable y en modo kernels, con un error medio y maximo en logits de 0,001156 / 0,005534 y 0,001047 / 0,005901 respectivamente, dentro de las cotas del test golden.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k a resolucion 224x224.
- Extraccion de caracteristicas visuales (embeddings) para tareas posteriores de vision, como recuperacion o clasificacion con cabezas personalizadas.
- Inferencia en precision reducida en CUDA con la libreria fastforks, con pesos cargados en float16 alli donde es seguro.
- Carga como safetensors estandar mediante `load_state_dict`, que convierte los tensores float16 al dtype del modelo.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad multimodal mas alla de la clasificacion visual.

## Casos de uso

- Clasificacion de imagenes en produccion con recursos limitados: el modelo nano a 224x224 permite etiquetar imagenes en tiempo real en CPU o en GPUs de gama baja, con un fichero de pesos de solo 31,1 MB que cabe en memoria sin problemas.
- Filtrado y moderacion de contenido visual: clasificar imagenes entrantes en categorias de ImageNet para descartar contenido irrelevante antes de pasarlo a modelos mayores, reduciendo el coste del pipeline.
- Etiquetado automatico de catalogos de producto: usar las 1.000 clases de ImageNet como taxonomia aproximada o como base para un afinamiento ligero con una cabeza nueva sobre las caracteristicas extraidas.
- Prototipado rapido de pipelines de vision: al ser un checkpoint pequeno y con licencia Apache-2.0, sirve para validar infraestructura de inferencia (preprocesado, batching, servido) antes de invertir en modelos mayores.
- Extraccion de embeddings para busqueda visual: usar las activaciones intermedias como descriptores y combinarlas con un indice vectorial para recuperacion de imagenes similares.
- Despliegue en dispositivos de borde: el tamano reducido y la precision float16 facilitan la ejecucion en entornos con poca memoria, siempre que el runtime soporte el formato safetensors y la libreria fastforks o una carga estandar.
- Educacion y experimentacion: modelo de referencia para estudiar arquitecturas hibridas convolucion-atencion y el efecto de la cuantizacion float16 en la salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye la verificacion numerica de la conversion (error en logits frente a la referencia), no metricas de precision de clasificacion (top-1, top-5) del modelo base ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el modelo en float16 a 224x224 con un batch pequeno; el fichero de pesos ocupa 31,1 MB y las activaciones son reducidas.
- GPU recomendadas: cualquier GPU con soporte CUDA y suficiente memoria, incluidas GTX 1650, RTX 3050, RTX 4090, A100 o H100. La verificacion publicada se realizo en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna, y tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: la libreria fastforks (modo portable y modo kernels), o carga estandar de safetensors con PyTorch mediante `load_state_dict`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| coatnet-nano-rw-224-sw-in1k-fp16 (este) | no disponible (31,1 MB en float16) | 224x224 | Apache-2.0 | safetensors float16 | Conversion verificada numericamente por fastforks |
| timm/coatnet_nano_rw_224.sw_in1k | no disponible (60,6 MB en float32) | 224x224 | Apache-2.0 | safetensors float32 | Checkpoint original del que deriva este |
| Otras variantes CoAtNet de timm (p. ej. coatnet_0, coatnet_1) | mayores que la nano | 224x224 | Apache-2.0 | safetensors | Mas capacidad y coste; datos concretos no disponibles en esta busqueda |

No se dispone de datos de rendimiento comparado (top-1, top-5, latencia) en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de clasificacion de imagenes: no genera texto ni mantiene conversaciones; cualquier uso como modelo linguistico es inadecuado.
- Las 1.000 clases de ImageNet-1k son una taxonomia cerrada y sesgada hacia categorias genericas; el modelo puede fallar en dominios especializados (medicina, industria, satelite) sin afinamiento.
- Riesgo de clasificaciones erroneas y de confianza mal calibrada en imagenes fuera de distribucion; no debe usarse como unico criterio en decisiones de alto impacto.
- La conversion a float16 conserva en float32 los tensores sensibles, pero el resto de pesos pierde precision; la verificacion publicada cubre una unica GPU y una unica version de torch, por lo que conviene revalidar en otros entornos.
- La licencia Apache-2.0 permite uso comercial, pero los derechos de autor siguen siendo de los autores originales; la conversion es responsabilidad de los mantenedores de fastforks, no afiliados a timm.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el fichero no incluye una model card con metricas de precision; conviene contrastar con el checkpoint original de timm antes de usarlo en produccion.
- La fecha de creacion indicada (2026-12-07) es posterior a la de esta ficha; verificar la vigencia de los enlaces y del contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/coatnet-nano-rw-224-sw-in1k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/coatnet_nano_rw_224.sw_in1k/tree/89fb9ccadc876a973c6ff954b089eb6723174c7a
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversion: `tools/convert_fp16.py` del repositorio fastforks (commit 858bf2383)
- Script de verificacion: `tools/fp16_autokeep.py` del repositorio fastforks
