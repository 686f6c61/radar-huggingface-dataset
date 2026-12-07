# fastforks/tiny-vit-21m-384-dist-in22k-ft-in1k-fp16

## Resumen

El modelo `fastforks/tiny-vit-21m-384-dist-in22k-ft-in1k-fp16` es una conversion a float16 del checkpoint TinyViT de timm `tiny_vit_21m_384.dist_in22k_ft_in1k`, un clasificador de imagenes basado en la arquitectura TinyViT (vision transformer hibrido con convoluciones locales). Lo publica el proyecto fastforks, un runner independiente que reempaqueta pesos de modelos existentes para su ejecucion en precision reducida, sin reentrenamiento ni cambios en la topologia. No esta afiliado a los autores originales del modelo.

La relevancia de esta publicacion es practica: reduce el peso del checkpoint de 85,0 MB a 46,0 MB manteniendo una equivalencia numerica estricta con el original en CUDA. La conversion es selectiva, no indiscriminada: solo 50 de los 269 tensores en coma flotante se almacenan en float16, mientras que estadisticas de normalizacion, embeddings de posicion y token, tensores 0-d/1-d y las convoluciones locales se mantienen en float32 para evitar degradacion de pesos.

Se trata, por tanto, de un artefacto de inferencia para clasificacion de imagenes a 384x384, no de un modelo de lenguaje. No genera texto ni soporta instrucciones; su unica funcion es asignar una etiqueta de clase ImageNet a una imagen de entrada. La licencia Apache-2.0 del checkpoint original se preserva en esta redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyViT (vision transformer hibrido con atencion y convoluciones locales) |
| Parametros totales | no disponible (checkpoint de 46,0 MB en fp16; el original float32 ocupa 85,0 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 384x384) |
| Tipos de cuantizacion | float16 mixto (50 de 269 tensores fp16; resto en float32) |
| Idiomas soportados | no aplica (clasificacion de imagenes, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float16 mixto) |

## Arquitectura y entrenamiento

TinyViT es un vision transformer hibrido que combina atencion por ventanas con convoluciones locales (depthwise) en cada bloque y modulos de downsample entre etapas. El checkpoint base `tiny_vit_21m_384.dist_in22k_ft_in1k` se entreno originalmente en dos fases: preentrenamiento con destilacion sobre ImageNet-22k y ajuste fino posterior sobre ImageNet-1k, con resolucion de entrada de 384x384. El sufijo `dist` indica el uso de destilacion de un profesor, y `ft_in1k` el ajuste final sobre las 1.000 clases de ImageNet-1k.

Esta version no reentrena ni modifica la arquitectura. La unica intervencion es la conversion de precision: cada valor float16 es el redondeo del float32 original, y el script `convert_fp16.py` del repositorio fastforks (commit `858bf2383`) aplica una lista de exclusiones (`--keep`) para conservar en float32 los tensores sensibles: `head.`, `patch_embed.`, `stages.0.`, las convoluciones locales de las etapas 1 a 3 y los bloques de downsample de esas etapas. Los nombres de claves, las formas y los tensores enteros no cambian. La verificacion reportada por el autor indica que, cargado en CUDA, el fichero produce tensores byte a byte identicos a los del original tras el cast, tanto en modo portable como en modo kernels, con un test golden superado (error medio de logits 0,002298 y maximo 0,00775 frente a cotas de 0,0095 y 0,031).

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k a resolucion 384x384.
- Extraccion de caracteristicas visuales intermedias (el checkpoint conserva las etapas del backbone, aunque la cabeza esta orientada a clasificacion).
- Inferencia en float16 mixto sobre CUDA con equivalencia numerica verificada respecto al checkpoint float32.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision-lenguaje.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa lenguaje).
- No incluye modo thinking, audio ni ninguna capacidad multimodal mas alla de la imagen.

## Casos de uso

- Clasificacion de imagenes en produccion con restricciones de memoria: el checkpoint de 46,0 MB permite desplegar un clasificador ImageNet en GPUs de gama baja o incluso en CPU, con una precision numerica equivalente al original float32.
- Etiquetado automatico de catalogos de imagenes: util para preclasificar grandes lotes de fotos en categorias genericas antes de un revisor humano, aprovechando las 1.000 clases de ImageNet-1k.
- Filtrado y moderacion de contenido visual: deteccion de categorias de objeto en pipelines de subida de imagenes para descartar contenido no deseado segun las clases disponibles.
- Extraccion de caracteristicas para busqueda visual: usar las activaciones del backbone como embedding previo a un indice vectorial, con el ahorro de memoria que supone el formato fp16.
- Prototipado rapido en investigacion: punto de partida ligero para experimentos de vision en entornos con una sola GPU consumer, sin necesidad de descargar el checkpoint float32 completo.
- Benchmarking de pipelines de cuantizacion: caso de referencia para validar que una conversion fp16 selectiva no altera las salidas, comparando contra el original con el script de verificacion incluido.
- Inferencia en dispositivos edge: el tamano reducido facilita el despliegue en hardware con memoria limitada cuando la tarea encaja en las clases de ImageNet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la verificacion de equivalencia numerica de la conversion, no metricas de precision (top-1, top-5) sobre ImageNet ni latencias:

| Modo | Error medio / maximo de logits (este fichero) | Error medio / maximo (original) | Salida frente al original | Resultado |
|---|---|---|---|---|
| portable | 0,002298 / 0,00775 (cotas 0,0095 / 0,031) | 0,002298 / 0,00775 (cotas 0,0095 / 0,031) | identica | PASS |
| kernels | 0,002295 / 0,007866 (cotas 0,0095 / 0,031) | 0,002295 / 0,007866 (cotas 0,0095 / 0,031) | identica | PASS |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia; el checkpoint ocupa 46,0 MB y las activaciones a 384x384 son moderadas.
- GPU recomendadas: cualquier GPU CUDA con soporte float16; el autor verifico en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130.
- Cabe en cualquier GPU consumer moderna (RTX 30xx, 40xx, 50xx) e incluso en GPUs de gama de entrada; tambien puede ejecutarse en CPU, aunque el runner fastforks esta orientado a CUDA.
- Opciones de despliegue: el runner fastforks (modos portable y kernels); como safetensors estandar puede cargarse con `load_state_dict` en PyTorch, que convierte los tensores float16 al dtype del modelo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de vision.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/tiny-vit-21m-384-dist-in22k-ft-in1k-fp16 | no disponible (46,0 MB fp16) | imagen 384x384 | safetensors fp16 mixto | Apache-2.0 | Hugging Face (fastforks) |
| timm/tiny_vit_21m_384.dist_in22k_ft_in1k | no disponible (85,0 MB fp32) | imagen 384x384 | safetensors fp32 | Apache-2.0 | Hugging Face (timm) |
| Otros clasificadores ImageNet de timm (p. ej. variantes ViT o ConvNeXt de tamano similar) | no disponible | imagen 224x224 o 384x384 | safetensors | variable por checkpoint | Hugging Face (timm) |

La comparativa se limita al checkpoint original de timm, del que esta version es una conversion directa con equivalencia numerica verificada. No se dispone de datos de rendimiento para comparar con otras familias de clasificadores.

## Limitaciones y advertencias

- Modelo exclusivamente de vision y clasificacion: no genera texto ni responde a instrucciones; no debe evaluarse como un modelo de lenguaje.
- La cabeza esta limitada a las 1.000 clases de ImageNet-1k; no reconoce categorias fuera de ese vocabulario sin reentrenamiento.
- La conversion no ha sido validada por los autores originales del checkpoint; la verificacion la realiza el publicador fastforks.
- La equivalencia numerica se comprobo en CUDA con una RTX 5060 Ti y torch 2.14.1+cu130; en otros backends o versiones de PyTorch el comportamiento puede variar.
- Riesgo de sesgos heredado del dataset de entrenamiento (ImageNet-22k e ImageNet-1k), con posibles desequilibrios por clase y sesgos culturales o geograficos en las etiquetas.
- Riesgo de alucinacion en sentido estricto no aplica, pero el modelo puede asignar etiquetas con alta confianza a imagenes ambiguas o fuera de distribucion.
- La licencia Apache-2.0 permite uso comercial, pero los derechos de autor del modelo original permanecen con sus autores; el fichero `NOTICE` del repositorio describe el cambio realizado.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado es 0,0 GB pese a que el fichero pesa 46,0 MB; conviene verificar la integridad mediante el SHA-256 indicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/tiny-vit-21m-384-dist-in22k-ft-in1k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/tiny_vit_21m_384.dist_in22k_ft_in1k/tree/6f3a59b706039335753f2277300be9f7d376fb11
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Referencia de licencia en timm: https://huggingface.co/timm/tiny_vit_11m_224.dist_in22k_ft_in1k
