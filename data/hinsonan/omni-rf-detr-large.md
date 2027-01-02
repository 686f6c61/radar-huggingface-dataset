# hinsonan/omni-rf-detr-large

## Resumen

Omni-RF-DETR large es un modelo de percepcion visual de proposito general desarrollado por el usuario de Hugging Face hinsonan. Se construye sobre una base congelada RF-DETR de variante `seg-large` a la que se le acoplan cabezales adicionales ("snap-on") para tareas de deteccion de objetos, segmentacion de instancias, estimacion de profundidad relativa y deteccion y segmentacion de vocabulario abierto (zero-shot) mediante indicaciones de texto. El modelo completo suma 43,98 millones de parametros: 35,87 M del backbone RF-DETR, 6,82 M del cabezal de profundidad y 1,29 M del cabezal de prompts, a los que se anaden 8.107.125 parametros de adaptadores.

El modelo resuelve el problema de unificar varias tareas de percepcion densa en un unico paquete portable que se distribuye tanto en formato PyTorch (`pytorch_models/omni_rfdetr.pt`) como en un grafo ONNX combinado (`onnx/omni_rfdetr.onnx`), con soporte de ejecucion mediante ONNX Runtime. La entrada es una imagen RGB de 504 x 504 y la salida varia segun el modo seleccionado (`det`, `seg`, `depth`, `prompt_det`, `prompt_seg`).

Es relevante porque demuestra un patron de extension modular sobre un detector congelado, evitando reentrenar la base y manteniendo un coste parametrico bajo (menos de 44 M en total) para cinco capacidades. La licencia Apache 2.0 facilita el uso comercial, aunque el repositorio es de aparicion muy reciente (creado el 1 de enero de 2027) y no registra descargas ni "likes" en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR `seg-large` congelado con cabezales acoplados (deteccion, segmentacion, profundidad y prompts) |
| Parametros totales | 43,98 M (base 35,87 M + profundidad 6,82 M + prompts 1,29 M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (es un modelo de vision; entrada 504 x 504 RGB, encoder de texto SigLIP 2 hasta 64 tokens) |
| Tipos de cuantizacion | No disponible (el paquete incluye PyTorch y ONNX; no se documentan cuantizaciones concretas) |
| Idiomas soportados | No disponible (el modelo es de vision; el encoder de texto SigLIP 2 recibe indicaciones de texto en minusculas, sin lista de idiomas publicada) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) y ONNX (`.onnx`); el repositorio pesa 0,6 GB |
| Variante base | RF-DETR `seg-large` |
| Resolucion de entrada | 504 x 504 RGB (tambien en los modos de prompt y profundidad) |
| Encoder de texto | `google/siglip2-base-patch16-224`, dimension 768, maximo 64 tokens, minusculas activadas; solo se usan prototipos de texto (sin torre de imagen) |
| Parametros de adaptadores | 8.107.125 |
| Preprocesado | Media `[0.485, 0.456, 0.406]`, desviacion `[0.229, 0.224, 0.225]`, redimensionado cuadrado a 504 x 504 |
| Calibracion de prompts | `logit_scale=3.345092535018921`, `logit_bias=-4.58950662612915` |

## Arquitectura y entrenamiento

El modelo parte de una base RF-DETR de la variante `seg-large`, que se mantiene congelada, y anade cabezales especificos de tarea: un cabezal de profundidad relativa de 6,82 M de parametros y un cabezal de prompts de 1,29 M que trabaja con prototipos de texto precalculados con el encoder SigLIP 2 `google/siglip2-base-patch16-224` (dimension 768, maximo 64 tokens, texto en minusculas). Toda la inferencia trabaja a 504 x 504 RGB, tanto para deteccion, segmentacion y profundidad como para los modos de vocabulario abierto.

Los detalles concretos del entrenamiento (numero de tokens, composicion exacta del dataset, uso de RLHF o DPO, esquema de ajuste fino de los cabezales) no se detallan en la informacion disponible. La model card cita como datasets asociados `hinsonan/omni-rfdetr-depth-images` y `hinsonan/omni-lvis-v1-ovd-benchmark`, y menciona adaptadores acoplados con 8.107.125 parametros, pero no describe hiperparametros ni regimenes de entrenamiento. Tampoco se documentan tecnicas como decodificacion especulativa o atencion lineal, al tratarse de un modelo de vision y no de un modelo de lenguaje.

## Capacidades

- Deteccion de objetos en modo `det`: cajas, etiquetas de clase y puntuaciones para las categorias conocidas por el detector congelado.
- Segmentacion de instancias en modo `seg`: ademas de las cajas, mascaras de instancia sobre las mismas categorias.
- Estimacion de profundidad relativa en modo `depth`: mapa de profundidad relativa a la resolucion de entrada.
- Deteccion de vocabulario abierto en modo `prompt_det`: cajas para las clases indicadas mediante prompts de texto.
- Segmentacion de vocabulario abierto en modo `prompt_seg`: mascaras de instancia para las clases indicadas por prompts de texto.
- Modo combinado (`all`) que ejecuta las tareas simultaneamente en una sola pasada del grafo.
- Precalculo de prototipos de texto una sola vez por lista de clases, reduciendo el coste de la ruta de prompts.
- Exportacion y ejecucion mediante ONNX Runtime, ademas de la implementacion nativa en PyTorch.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, audio ni tool calling.

## Casos de uso

- Inspeccion industrial en linea de produccion: el modo `det` con RF-DETR `seg-large` a 504 x 504 permite localizar y clasificar piezas y defectos en imagenes de camara industrial, y `seg` anade la mascara para medir area o forma del defecto sin cambiar de red.
- Robotica movil y navegacion: el modo `depth` de 6,82 M de parametros proporciona profundidad relativa a la misma resolucion que la deteccion, de modo que un robot puede combinar cajas de obstaculos y mapa de distancia en una unica pasada.
- Automatizacion de inventarios y deteccion de categorias no vistas: `prompt_det` y `prompt_seg` permiten consultar por listas de clases descritas por texto (prototipos SigLIP 2 de 768 dimensiones) y precalcular los prototipos una vez para servir multiples consultas sin reentrenar el modelo.
- Segmentacion asistida en edicion de imagen y video: el modo `seg` sobre `seg-large` genera mascaras de instancia listas para recorte o reenfoque, y el modo `all` entrega cajas, mascaras y profundidad en la misma pasada.
- Analisis de escena en dispositivos con recursos limitados: el paquete ONNX combinado permite desplegar un unico grafo en ONNX Runtime (CPU o GPU) con menos de 44 M de parametros, reduciendo la huella y evitando gestionar cinco modelos distintos.
- Evaluacion comparativa de deteccion zero-shot mediante el dataset `hinsonan/omni-lvis-v1-ovd-benchmark`, replicando el protocolo LVIS v1 de deteccion de vocabulario abierto para medir la calidad del cabezal de prompts.
- Prototipado de pipelines vision-lenguaje: el precalculo de prototipos de texto separa la codificacion de etiquetas de la inferencia visual, de modo que un servicio puede cambiar la lista de clases sin tocar la ruta de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion "Metrics", pero su contenido no se ha proporcionado y no se ha reproducido en esta ficha; no se citan valores de mAP, mAP de segmentacion ni metricas de profundidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 43,98 M de parametros en FP32 el peso ocupa aproximadamente 176 MB y en pesos reducidos o inferencia ONNX baja de forma proporcional, pero no se publican cifras oficiales.
- GPU recomendadas: no disponible; el repositorio indica requisitos de CUDA para la instalacion en GPU (entorno `environment.yml` con ruedas PyTorch para CUDA 13.2) y ofrece un entorno alternativo `environment-cpu.yml` para CPU.
- Encaje en GPU de consumo: los parametros totales (43,98 M) son compatibles con GPU de consumo; la model card no da cifras de memoria ni de latencia.
- Opciones de despliegue: PyTorch (paquete `omni-rfdetr`, carga con `load_model_bundle` o `load_omni_checkpoint`), ONNX Runtime (`onnx/omni_rfdetr.onnx`) y descarga desde Hugging Face con `hf download` o `snapshot_download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de vision de este tipo).
- Throughput y latencia: no disponibles; no se publican mediciones por imagen ni por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omni-RF-DETR large (este modelo) | 43,98 M (base 35,87 M + cabezales) | 504 x 504 RGB | Deteccion, segmentacion, profundidad relativa, zero-shot | Apache 2.0 | Hugging Face (`hinsonan/omni-rf-detr-large`), PyTorch y ONNX |
| RF-DETR `seg-large` | 35,87 M (segun la ficha) | No disponible en la informacion | Deteccion y segmentacion | No disponible en la informacion | No disponible en la informacion |
| Alternativas de deteccion zero-shot | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificados de otros modelos en la informacion proporcionada, por lo que la comparativa se limita a la variante base citada por la propia model card.

## Limitaciones y advertencias

- Repositorio muy reciente y sin traccion: creado y actualizado el 1 de enero de 2027, con 0 descargas y 0 "likes"; no existe validacion comunitaria del rendimiento real.
- Ausencia de metricas publicadas en esta ficha: no se han confirmado valores de precision o de error, por lo que la calidad de los cabezales de profundidad y de prompts no esta verificada con datos.
- Base congelada: el eje de deteccion y segmentacion no se reentrena; las categorias cerradas del detector heredan las limitaciones y sesgos de los datos con los que se entreno RF-DETR `seg-large`, no descritos.
- Vocabulario abierto de alcance limitado: los prompts se limitan a 64 tokens por clase en el encoder SigLIP 2 y solo se usan prototipos de texto (sin torre de imagen); la deteccion zero-shot dependeria fuertemente de la alineacion de esos prototipos y de la calibracion `logit_scale`/`logit_bias` fijada para el modelo.
- Resolucion fija de 504 x 504: objetos pequenos o imagenes de muy alta resolucion se reescalan, lo que puede degradar la deteccion de detalles finos.
- Profundidad relativa, no metrica: el cabezal `depth` estima profundidad relativa; no proporciona distancias absolutas calibradas en metros.
- Idiomas no documentados: no se publica lista de idiomas soportados para los prompts de texto.
- Licencia Apache 2.0: permisiva y compatible con uso comercial, pero el repositorio no documenta avisos adicionales sobre los datos asociados (`hinsonan/omni-rfdetr-depth-images`, `hinsonan/omni-lvis-v1-ovd-benchmark`) ni sobre las licencias de los entrenamientos subyacentes de RF-DETR y SigLIP 2.
- Dependencias de entorno: la instalacion requiere el codigo fuente `omni-rfdetr` y un entorno conda con CUDA 13.2 para GPU; no se documentan requisitos de driver detallados en la informacion disponible.
- No debe usarse en aplicaciones de seguridad critica sin validacion: no hay datos de sesgo, robustez ante dominios adversos ni comportamiento en condiciones de baja iluminacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hinsonan/omni-rf-detr-large
- Repositorio GitHub del proyecto: https://github.com/hinsonan/omni-rfdetr
- Dataset de imagenes de profundidad: https://huggingface.co/datasets/hinsonan/omni-rfdetr-depth-images
- Dataset de benchmark LVIS v1 de deteccion de vocabulario abierto: https://huggingface.co/datasets/hinsonan/omni-lvis-v1-ovd-benchmark
- Encoder de texto SigLIP 2: https://huggingface.co/google/siglip2-base-patch16-224
- ONNX Runtime: https://onnxruntime.ai/
- PyTorch: https://pytorch.org/
- Paper de RF-DETR y de LVIS: no disponibles en la informacion proporcionada.
