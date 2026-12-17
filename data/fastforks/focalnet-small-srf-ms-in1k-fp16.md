# fastforks/focalnet-small-srf-ms-in1k-fp16

## Resumen

`fastforks/focalnet-small-srf-ms-in1k-fp16` es una conversion a precision mixta (FP16) del checkpoint `timm/focalnet_small_srf.ms_in1k`, un modelo de vision por computador de Microsoft basado en FocalNet (Focal Modulation Networks), entrenado sobre ImageNet-1k. El modelo original se distribuye a traves de la libreria `timm` y esta pensado para tareas de clasificacion de imagenes y extraccion de caracteristicas visuales.

Esta version, publicada por el usuario `fastforks`, no introduce reentrenamiento ni cambios arquitectonicos: se limita a convertir los pesos a FP16 manteniendo en FP32 los vectores y tensores sensibles a la precision. El resultado reduce el tamano del repositorio de 199,61 MB a 100,07 MB, lo que facilita la descarga y el almacenamiento para inferencia en CUDA con FP16.

Su relevancia es practica: permite desplegar el backbone FocalNet Small en entornos con memoria limitada o pipelines de inferencia en produccion que trabajan en media precision, con verificacion de equivalencia funcional frente al checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FocalNet (Focal Modulation Network), backbone de vision tipo transformer jerarquico |
| Parametros totales | no disponible (tamano del checkpoint FP16: 100,07 MB; FP32 original: 199,61 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de entrada definida por el pipeline de `timm`) |
| Tipos de cuantizacion | FP16 (precision mixta: pesos en FP16, vectores y tensores sensibles en FP32) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

FocalNet es una arquitectura de vision propuesta por Microsoft que sustituye la self-attention clasica por un mecanismo de "focal modulation": en lugar de calcular atencion densa entre todos los tokens, agrega contexto mediante modulacion focal jerarquica con ventanas locales y globales. La variante `small_srf` corresponde a un modelo de tamano small con configuracion de modulacion `srf` (spatial receptive field), entrenado sobre ImageNet-1k con la receta de `timm` (`ms_in1k`, es decir, preentrenamiento supervisado de Microsoft en ImageNet-1k).

El checkpoint base fue entrenado por Microsoft y distribuido bajo licencia MIT. La version `fastforks` es una conversion post-entrenamiento sin retraining: se aplico un script `convert_fp16.py` que transforma los tensores a FP16 y deja en FP32 los vectores y tensores seleccionados por su sensibilidad a la precision. No hay datos disponibles sobre numero de tokens de entrenamiento, composicion del dataset ni tecnicas de RLHF/DPO, ya que el modelo es puramente de vision supervisada.

## Capacidades

- Clasificacion de imagenes (ImageNet-1k, 1000 clases) como tarea principal del checkpoint `ms_in1k`.
- Extraccion de caracteristicas visuales para tareas downstream (deteccion, segmentacion, retrieval) mediante el backbone FocalNet.
- Inferencia en FP16 sobre CUDA con equivalencia funcional verificada frente al checkpoint original.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision generativa, audio ni otras modalidades.

## Casos de uso

- Clasificacion de imagenes en produccion: el modelo puede etiquetar imagenes en 1000 clases de ImageNet con inferencia FP16 en GPU, reduciendo el consumo de memoria y el tiempo de carga frente al checkpoint FP32.
- Extraccion de embeddings visuales: usar el backbone FocalNet Small como extractor de caracteristicas para sistemas de busqueda por similitud o recuperacion de imagenes, aprovechando el menor tamano del checkpoint.
- Fine-tuning ligero en entornos con VRAM limitada: al ocupar la mitad de memoria en disco y en GPU en FP16, es adecuado como punto de partida para ajuste en tareas de clasificacion especificas con recursos modestos.
- Prototipado rapido en notebooks y entornos de desarrollo: la descarga de 100 MB frente a 200 MB acelera la iteracion en experimentos de vision.
- Validacion de pipelines de inferencia CUDA FP16: el modelo sirve como caso de prueba para verificar que un runner de inferencia en media precision produce salidas equivalentes al checkpoint original.
- Despliegue en dispositivos edge con GPU: en tarjetas consumer como RTX 5060 Ti, el checkpoint FP16 cabe holgadamente y permite inferencia de baja latencia para tareas de vision en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una validacion de equivalencia funcional frente al checkpoint original en una RTX 5060 Ti:

| Modo | Tensores | Llamadas golden |
|---|---|---|
| portable | 404 | 1 |
| kernels | 558 | 2 |

En ambos modos, el checkpoint original cargado en CUDA FP16 y esta copia produjeron tensores de runner y salidas golden identicas. No se proporcionan metricas de accuracy, throughput ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un checkpoint de 100,07 MB en FP16, la huella en GPU es del orden de cientos de MB incluyendo activaciones, aunque no se especifica.
- GPU recomendadas: la model card cita una RTX 5060 Ti como plataforma de validacion; cualquier GPU CUDA con soporte FP16 es adecuada.
- Cabe en GPU consumer: si, incluida la RTX 5060 Ti citada y tarjetas de gama media con soporte FP16.
- Opciones de despliegue: inferencia via `timm` y PyTorch en CUDA; la model card menciona el uso de un runner de FastForks que selecciona automaticamente esta version para inferencia CUDA FP16. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/focalnet-small-srf-ms-in1k-fp16 | no disponible (checkpoint 100,07 MB FP16) | no disponible | equivalencia funcional con el original en FP16 | MIT | Hugging Face, libreria fastforks |
| timm/focalnet_small_srf.ms_in1k | no disponible (checkpoint 199,61 MB FP32) | no disponible | checkpoint de referencia | MIT | Hugging Face, libreria timm |
| Otras variantes FocalNet de timm (tiny, base, large) | no disponible | no disponible | no disponible | MIT | Hugging Face, libreria timm |

No se dispone de datos de benchmarks para comparar el rendimiento numerico frente a alternativas como ViT, Swin o ConvNeXt en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion de precision, no un modelo nuevo: no se ha reentrenado ni ajustado, por lo que hereda todas las limitaciones del checkpoint `timm/focalnet_small_srf.ms_in1k`.
- La inferencia en FP16 puede introducir diferencias numericas minimas frente a FP32; la model card recomienda usar el checkpoint original si se necesita precision completa.
- No es un modelo de lenguaje: no soporta texto, idiomas, tool calling ni agentes.
- No se documentan sesgos conocidos ni tasas de alucinacion (no aplica a un clasificador de vision), pero el modelo puede fallar en clases fuera de las 1000 de ImageNet-1k.
- Licencia MIT: permite uso comercial con atribucion; la model card incluye el aviso de copyright del publicador original y las herramientas de conversion estan bajo Apache-2.0.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026-12-17, por lo que no hay evidencia comunitaria de uso en produccion.
- La libreria `fastforks` es especifica del autor; para usar el modelo fuera de ese runner puede ser necesario cargar los pesos con `timm` o PyTorch directamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/focalnet-small-srf-ms-in1k-fp16
- Modelo base: https://huggingface.co/timm/focalnet_small_srf.ms_in1k
- README del modelo base: https://huggingface.co/timm/focalnet_small_srf.ms_in1k/blob/b28c810d193a2aabc3deeaa32a8376f2f407aed7/README.md
- Checkpoint original: https://huggingface.co/timm/focalnet_small_srf.ms_in1k/resolve/b28c810d193a2aabc3deeaa32a8376f2f407aed7/model.safetensors
- Aviso de copyright de Microsoft (FocalNet): https://raw.githubusercontent.com/microsoft/FocalNet/e8514bdcfe1eb6e7e110403e9f2972c67dfed1c3/LICENSE
- Herramientas de conversion FastForks: https://github.com/kleinicke/fastforks/tree/270dd2f67a985fb11bb6f6a06f825529b64bab80/tools
