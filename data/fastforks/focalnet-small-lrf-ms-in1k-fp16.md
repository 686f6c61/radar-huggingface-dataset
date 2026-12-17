# fastforks/focalnet-small-lrf-ms-in1k-fp16

## Resumen

focalnet-small-lrf-ms-in1k-fp16 es una conversión a precisión mixta (FP16) del checkpoint timm/focalnet_small_lrf.ms_in1k, un modelo de visión por computador de la familia FocalNet desarrollada por Microsoft Research. El modelo original está pensado para tareas de clasificación de imágenes y fue entrenado sobre ImageNet-1k (el sufijo "ms_in1k" indica precisamente esto: entrenamiento en ImageNet-1k con receta de Microsoft). La conversión la ha realizado el usuario fastforks sin reentrenamiento, manteniendo en FP32 los vectores y ciertos tensores sensibles a la precisión.

El interés de esta ficha radica en que reduce el tamaño del repositorio de 201,42 MB a 100,98 MB, lo que facilita la descarga y el almacenamiento en entornos de inferencia CUDA FP16. No es un modelo de lenguaje ni un modelo generativo: es un backbone de visión puro, por lo que sus capacidades se limitan a extracción de características y clasificación de imágenes.

La arquitectura FocalNet sustituye la auto-atención clásica de los Vision Transformer por un mecanismo de modulación focal ("focal modulation") que reduce el coste computacional manteniendo la capacidad de modelar interacciones de largo alcance en la imagen. El modelo es pequeño (variante "small"), con licencia MIT, y su uso principal es como backbone en pipelines de visión o como punto de partida para fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FocalNet (vision transformer con modulación focal en lugar de auto-atención) |
| Parametros totales | no disponible (variante "small" de FocalNet; el tamaño del checkpoint FP16 es de 100,98 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen, no secuencia de texto) |
| Tipos de cuantizacion | FP16 con tensores sensibles mantenidos en FP32; el checkpoint original está en precisión completa |
| Idiomas soportados | no aplica (modelo de visión; sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

FocalNet es una arquitectura de visión jerárquica que reemplaza la auto-atención de los Vision Transformer por modulación focal: en lugar de calcular una matriz de atención completa entre todos los tokens, agrega el contexto mediante un mecanismo de modulación con ventanas focales de distintos niveles. Esto reduce la complejidad computacional y mejora la eficiencia en imágenes de alta resolución. La variante "small" con "lrf" (local region focal, según la nomenclatura de timm) es una configuración concreta de profundidad y anchura intermedia dentro de la familia FocalNet.

El modelo base timm/focalnet_small_lrf.ms_in1k fue entrenado por Microsoft sobre ImageNet-1k (1,28 millones de imágenes, 1000 clases). No se dispone en la información proporcionada del número exacto de tokens de entrenamiento (no aplica, al ser visión), de la composición detallada del dataset más allá de ImageNet-1k, ni de si se aplicó RLHF/DPO (no aplica en visión). La conversión a FP16 realizada por fastforks no implicó reentrenamiento: se mantuvieron en FP32 los vectores y tensores sensibles a la precisión, y se validó que el checkpoint convertido produce tensores y salidas idénticas al original en modo CUDA FP16 sobre una RTX 5060 Ti (428 tensores en modo portable con 1 llamada golden, y 606 tensores en modo kernels con 2 llamadas golden).

## Capacidades

- Clasificación de imágenes en 1000 clases (ImageNet-1k).
- Extracción de características visuales como backbone para tareas downstream (detección, segmentación, clasificación fine-tuned).
- Procesamiento de imágenes en resolución estándar de ImageNet (224x224 en la receta original de timm, aunque la arquitectura jerárquica admite otras resoluciones).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la entrada de imagen.

## Casos de uso

- Clasificación de imágenes en producción: el modelo puede etiquetar imágenes en 1000 categorías de ImageNet directamente, o fine-tunearse sobre un dataset propio para clasificación de dominio específico (por ejemplo, control de calidad industrial o clasificación de productos).
- Backbone para detección de objetos: al ser una arquitectura jerárquica con mapas de características multiescala, se puede integrar como columna vertebral en frameworks como Detectron2 o MMDetection para tareas de detección y segmentación.
- Extracción de embeddings visuales para búsqueda por similitud: las características de la penúltima capa sirven para indexar imágenes y recuperar vecinos cercanos en sistemas de búsqueda visual.
- Fine-tuning con recursos limitados: al ser la variante "small" y estar en FP16 (100,98 MB), es adecuado para ajuste fino en GPUs de consumo con poca VRAM, por ejemplo para clasificación de imágenes médicas o satelitales con datasets pequeños.
- Preprocesado en pipelines de visión en el borde: el tamaño reducido del checkpoint facilita su despliegue en dispositivos con almacenamiento y ancho de banda limitados para inferencia CUDA FP16.
- Validación de conversiones de precisión: el propio modelo sirve como caso de referencia para verificar que una conversión FP16 reproduce las salidas del checkpoint original, tal como documenta la model card con las llamadas golden.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la validación de equivalencia entre el checkpoint original y la conversión FP16 (tensores y salidas golden idénticas en RTX 5060 Ti), sin métricas de precisión como top-1 o top-5 en ImageNet.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP16 ocupa 100,98 MB en disco; en memoria, la inferencia de un modelo de este tamaño requiere del orden de unos pocos cientos de MB de VRAM, aunque no se proporciona una cifra exacta en la información disponible.
- GPU recomendadas: la model card valida la conversión en una RTX 5060 Ti en modo CUDA FP16; por el tamaño del modelo, cabe holgadamente en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: sí, en cualquier GPU con soporte CUDA FP16 y al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: al ser un modelo timm, se carga con la librería timm de PyTorch; la model card menciona la librería fastforks para selección automática del checkpoint FP16 en nuevas descargas; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| focalnet-small-lrf-ms-in1k-fp16 | no disponible (variante small; checkpoint 100,98 MB) | no aplica (visión) | no disponible | MIT | Hugging Face (fastforks) |
| timm/focalnet_small_lrf.ms_in1k | no disponible (checkpoint 201,42 MB en precisión completa) | no aplica (visión) | no disponible | MIT | Hugging Face (timm) |
| Otras variantes FocalNet (tiny, base, large) | no disponible | no aplica (visión) | no disponible | MIT | Hugging Face (timm) |

No se dispone en la información proporcionada de datos de rendimiento ni de parámetros exactos para establecer una comparativa cuantitativa con alternativas como Swin Transformer o ConvNeXt; la única comparación documentada es la equivalencia funcional entre este checkpoint FP16 y el original de timm.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado sobre ImageNet-1k, hereda los sesgos de ese dataset en cuanto a representación de clases y dominios visuales; no se documentan análisis específicos de sesgo en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificaciones erróneas en imágenes fuera de la distribución de ImageNet-1k.
- Limitaciones de contexto o idioma: no aplica (modelo de visión sin capacidades lingüísticas); la resolución de entrada está condicionada por la receta de entrenamiento en ImageNet.
- Restricciones de licencia para uso comercial: la licencia MIT permite uso comercial, modificación y redistribución, siempre que se incluya el aviso de copyright original (la model card indica que se incluye el aviso de Microsoft en el archivo LICENSE).
- Caveats para producción: la conversión FP16 mantiene en FP32 los tensores sensibles a la precisión, por lo que no es una cuantización agresiva; para precisión completa debe usarse el checkpoint original. La validación de equivalencia se realizó en una RTX 5060 Ti con modos portable y kernels, pero no se documentan pruebas en otras GPUs ni en otros modos de inferencia. El modelo no incluye cabecera de clasificación fine-tuned para dominios distintos de ImageNet-1k.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/fastforks/focalnet-small-lrf-ms-in1k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/focalnet_small_lrf.ms_in1k
- README del modelo base: https://huggingface.co/timm/focalnet_small_lrf.ms_in1k/blob/a9af55956d663231100b8c94f706bc4aff5cc6a6/README.md
- Checkpoint original: https://huggingface.co/timm/focalnet_small_lrf.ms_in1k/resolve/a9af55956d663231100b8c94f706bc4aff5cc6a6/model.safetensors
- Aviso de copyright de Microsoft (FocalNet): https://raw.githubusercontent.com/microsoft/FocalNet/e8514bdcfe1eb6e7e110403e9f2972c67dfed1c3/LICENSE
- Herramientas de conversión FastForks: https://github.com/kleinicke/fastforks/tree/270dd2f67a985fb11bb6f6a06f825529b64bab80/tools
