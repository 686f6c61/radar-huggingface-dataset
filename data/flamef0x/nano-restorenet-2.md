# FlameF0X/Nano-RestoreNet-2

## Resumen

Nano-RestoreNet-2 es un modelo de restauración de imagen de tipo image-to-image desarrollado por el usuario FlameF0X y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de una red convolucional con atención (estilo Restormer) de pequeno tamano —10.858.435 parámetros, unos 0,2 GB en safetensors— que resuelve tres tareas de restauración con un único conjunto de pesos: eliminación de ruido (denoise), superresolución (upscale) y mejora general de imagen (enhance). La selección de tarea se realiza mediante un embedding de tarea aprendido que condiciona cada bloque del transformer vía modulación FiLM.

El modelo es relevante por su relacion rendimiento/tamano: con poco más de 10 millones de parámetros obtiene métricas de PSNR/SSIM notablemente superiores a la version anterior (Nano-RestoreNet) y a una linea base promedio en las tres tareas evaluadas, según la propia model card. Esto lo hace candidato para despliegues en GPU de consumo o incluso CPU, donde modelos de restauración más grandes resultan inviables.

La arquitectura sigue el esquema Restormer: un encoder-decoder en forma de U con etapas de atención multi-cabeza con sesgo convolucional (MDTA) y feed-forward con gating (GDFN), con downsampling mediante PixelUnshuffle. La entrada y la salida son imagenes RGB en el rango [0, 1], y el modelo predice un residuo sobre la entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con atención (estilo Restormer): encoder-decoder en U, bloques MDTA + GDFN, modulación FiLM por embedding de tarea, downsampling con PixelUnshuffle |
| Parametros totales | 10.858.435 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (no aplica; procesa imagenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) + config.json |

## Arquitectura y entrenamiento

La red es una variante compacta de Restormer con tres etapas de resolución. El stem es una convolución 3x3 que proyecta a `C=64` canales; el encoder aplica dos etapas de `Stage` con `blocks=(4, 6, 8)` bloques respectivamente, intercaladas con downsampling por `PixelUnshuffle(2)` + convolución 1x1. El bottleneck opera a 4C canales. El decoder reconstruye mediante `PixelShuffle` y concatenaciones con skip connections del encoder, simétrico al encoder. Cada `TBlock` combina un bloque de atención `MDTA` (atención multi-cabeza con proyecciones QKV convolucionales y profundidad separable) y un `GDFN` (feed-forward con gating y convolución depthwise), ambos modulados por un embedding de tarea proyectado linealmente a 4C parámetros (escala y sesgo para cada sub-bloque). La salida es un residuo: `x + out(d1)`.

Cada etapa de atención usa `heads = max(1, dim // 16)`, y la temperatura de atención es un parámetro aprendido por cabeza. El GDFN usa un multiplicador de expansión de 2,66. El embedding de tarea tiene dimensión 64 y se inicializa a cero en la proyección FiLM, de modo que al inicio del entrenamiento los bloques se comportan como una red sin condicionamiento.

No se dispone de información sobre el dataset de entrenamiento, el número de pasos, la composición de datos, ni si se emplearon técnicas de alineación (RLHF/DPO no aplican a imagen). Tampoco se detalla la estrategia de aumento de datos ni los hiperparámetros de optimización. La model card solo indica que el modelo se entrena con la definición de `RestoreNet` copiada del script de entrenamiento y que soporta tres tareas.

## Capacidades

- Eliminación de ruido (denoise): reconstrucción de imagenes RGB con ruido, con PSNR de 34,38 y SSIM de 0,8853 según la model card.
- Superresolución (upscale): aumento de resolución con PSNR de 43,26 y SSIM de 0,9816.
- Mejora general (enhance): realce de imagen con PSNR de 33,25 y SSIM de 0,9243.
- Selección de tarea mediante embedding: un único checkpoint sirve para las tres tareas, seleccionando el índice de tarea en la inferencia.
- Entrada/salida RGB normalizada en [0, 1]; procesa imagenes de cualquier resolución (la arquitectura es totalmente convolucional con atención sobre mapas espaciales).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.
- No dispone de modo thinking, visión semántica, audio ni generación de texto.

## Casos de uso

- Restauración de fotografías antiguas o escaneadas: aplicar la tarea `enhance` para mejorar contraste y nitidez, y `denoise` para eliminar grano de escaneos, aprovechando el bajo coste computacional del modelo (10,8 M de parámetros) para procesar lotes grandes.
- Superresolución en pipelines de preprocesado: usar `upscale` para aumentar la resolución de imagenes antes de pasarlas a un modelo de visión de mayor tamano (por ejemplo, un detector o un VLM), ya que la salida mantiene coherencia estructural (SSIM 0,9816) sin introducir artefactos severos.
- Limpieza de datasets de imagen: eliminar ruido de sensores o de compresión JPEG en corpus de entrenamiento mediante `denoise`, reduciendo la varianza de las entradas sin necesidad de un modelo grande.
- Restauración en dispositivos de borde: al ser un modelo de ~43 MB en fp32 y ~11 MB en fp16, puede ejecutarse en GPU de consumo, iGPU o CPU, adecuado para aplicaciones de fotografía en movil o embedded.
- Postprocesado en pipelines de generación de imagen: aplicar `enhance` o `denoise` a las salidas de modelos generativos para reducir artefactos de alta frecuencia, con un coste de inferencia muy bajo frente a un refinador grande.
- Restauración por lotes en servidores sin GPU dedicada: la arquitectura convolucional permite inferencia en CPU con throughput razonable para lotes moderados, útil en herramientas de archivo o digitalización.
- Prototipado e investigación: como baseline ligero de restauración multi-tarea con condicionamiento FiLM, sirve para experimentar con variantes de atención y embeddings de tarea sin requerir hardware de gama alta.

## Benchmarks y rendimiento

Resultados publicados en la model card (PSNR↑, SSIM↑, LPIPS↓):

| Tarea | Metodo | PSNR | SSIM | LPIPS |
|---|---|---|---|---|
| denoise | baseline (avg) | 20,80 | 0,3315 | 0,6248 |
| denoise | Nano-RestoreNet-2 | 34,38 | 0,8853 | 0,2058 |
| denoise | Nano-RestoreNet | 28,46 | 0,8144 | 0,1353 |
| upscale | baseline (avg) | 36,50 | 0,9207 | 0,1218 |
| upscale | Nano-RestoreNet-2 | 43,26 | 0,9816 | 0,0416 |
| upscale | Nano-RestoreNet | 27,77 | 0,8193 | 0,2270 |
| enhance | baseline (avg) | 29,95 | 0,8393 | 0,2387 |
| enhance | Nano-RestoreNet-2 | 33,25 | 0,9243 | 0,1360 |
| enhance | Nano-RestoreNet | 26,46 | 0,7821 | 0,3105 |

Observaciones: Nano-RestoreNet-2 mejora a la version anterior en PSNR, SSIM y LPIPS en las tres tareas, salvo en LPIPS de denoise, donde Nano-RestoreNet obtiene 0,1353 frente a 0,2058 (mejor perceptual en la version anterior). No se especifica qué constituye la "baseline (avg)" ni el conjunto de evaluacion, por lo que los numeros no son directamente comparables con literatura externa.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con 10,86 M de parámetros, los pesos ocupan ~43 MB en fp32 y ~22 MB en fp16. La memoria dominante es la de las activaciones, que escala con la resolución de la imagen de entrada; para imagenes de 1024x1024 en fp16 se estima un uso de VRAM en el rango de cientos de MB a ~1-2 GB, dependiendo del tamano de lote.
- GPU recomendadas: cualquier GPU moderna es suficiente. Funciona en RTX 3060/4060, RTX 4090, A100, H100 y tambien en iGPU o CPU. No requiere GPU de datacenter.
- Cabe en GPU de consumo: si, en cualquier GPU consumer con al menos ~2 GB de VRAM para resoluciones moderadas; en fp16 el modelo es trivial para GPUs integradas.
- Opciones de despliegue: al ser un modelo PyTorch personalizado (definicion de clases en la model card, no `transformers`), el despliegue requiere cargar el `state_dict` con `safetensors` y la definicion de `RestoreNet`. No hay soporte directo en vLLM, TGI, llama.cpp u Ollama (no son aplicables a este tipo de modelo). Se puede exportar a TorchScript u ONNX manualmente. El codigo de carga de la model card usa `snapshot_download` + `load_file`.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano, se espera inferencia en milisegundos por imagen en GPU moderna y decenas a cientos de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nano-RestoreNet-2 | 10,86 M | denoise, upscale, enhance (multi-tarea) | totalmente convolucional, cualquier resolucion | Apache 2.0 | Hugging Face |
| Nano-RestoreNet | no disponible | mismas tres tareas | no disponible | no disponible en la informacion | Hugging Face (referenciado en benchmarks) |
| Restormer (original) | no disponible en la informacion | restauracion de imagen (denoise, desblur, etc.) | no disponible | no disponible en la informacion | no disponible en la informacion |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas de la misma categoria (por ejemplo, SwinIR, NAFNet o Restormer completo) en parametros, contexto o rendimiento. La unica comparacion directa disponible es con Nano-RestoreNet, version anterior del mismo autor, donde Nano-RestoreNet-2 mejora PSNR y SSIM en las tres tareas.

## Limitaciones y advertencias

- Modelo de vision, no de lenguaje: no procesa texto ni soporta conversacion, tool calling ni agentes.
- Evaluacion limitada: los benchmarks provienen de la propia model card; no se especifica el conjunto de prueba ni la definicion de "baseline (avg)", lo que impide verificar la generalizacion a otros datasets.
- LPIPS de denoise peor que la version anterior (0,2058 frente a 0,1353): la mejora en PSNR/SSIM no se traduce necesariamente en mejor calidad perceptual en esa tarea.
- Sin informacion sobre sesgos: no se documenta la composicion del dataset de entrenamiento, por lo que pueden existir sesgos hacia ciertos dominios de imagen (por ejemplo, fotografia natural frente a imagenes medicas o satelitales).
- Riesgo de artefactos: como todo modelo de restauracion, puede alucinar texturas o detalles inexistentes, especialmente en `upscale` con factores altos o en zonas de bajo contraste.
- Resolucion de entrada: aunque la arquitectura es convolucional y admite cualquier tamano, no se documentan limites practicos ni comportamiento en resoluciones muy altas (coste cuadratico de la atencion espacial).
- Licencia Apache 2.0: permite uso comercial y modificacion, pero se recomienda conservar el aviso de licencia y citar al autor.
- Carga no estandar: no es compatible con `AutoModel` de transformers; requiere la definicion de clases incluida en la model card, lo que anade friccion de integracion y riesgo de desalineacion si cambia el codigo de entrenamiento.
- Idiomas: no aplica, pero conviene senalar que no hay soporte para metadatos o texto asociado a las imagenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FlameF0X/Nano-RestoreNet-2
- Version anterior (referenciada en benchmarks): https://huggingface.co/FlameF0X/Nano-RestoreNet
- Perfil del autor: https://huggingface.co/FlameF0X
- Paper de referencia de la arquitectura Restormer (no enlazado en la model card, citado por el estilo arquitectonico): no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
