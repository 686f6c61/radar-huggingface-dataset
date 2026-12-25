# mikelmh025/ChainGAN

## Resumen

ChainGAN es una reconstruccion compacta en PyTorch de la arquitectura propuesta en el articulo "Low-light Image Enhancement Using Chain-consistent Adversarial Networks" (Liu, Luo, Zhang, Liu y Davis, ICPR 2022). El modelo resuelve la mejora de imagenes con poca luz mediante una red generativa adversaria que estima de forma encadenada dos exposiciones sucesivas: una intermedia y otra mas brillante. Lo publica el usuario de Hugging Face mikelmh025 como reproduccion independiente, ya que el script de entrenamiento original de 2022, la particion completa de datos y los pesos originales no estan disponibles.

Es relevante ahora porque ofrece pesos en formato SafeTensors listos para inferencia local sin cargador pickle, con solo 302.470 parametros en su variante de dos etapas (151.235 en la de una etapa), lo que permite ejecutarlo en CPU, Apple MPS o CUDA con latencias de decenas de milisegundos por imagen a 720p. La tarea es de imagen a imagen (image-to-image) y esta orientada a investigacion y mejora fotografica, no a generacion de texto ni a tareas de lenguaje.

La licencia MIT cubre el codigo y los cuatro checkpoints reconstruidos, aunque excluye el manuscrito del autor y sus figuras. El repositorio ocupa 0,0 GB y no declara idiomas soportados por tratarse de un modelo de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GAN de dos etapas encadenadas (Chain-consistent Adversarial Network) con generadores feed-forward; configuracion de skip incluida en metadatos ChainGAN |
| Parametros totales | 302.470 (dos etapas); 151.235 (una etapa) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen a imagen, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos en precision nativa SafeTensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT (codigo y checkpoints; excluye manuscrito y figuras) |
| Formato de pesos | SafeTensors (model.safetensors, unpaired.safetensors, single-base.safetensors, single-refined.safetensors) |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema ChainGAN de Liu et al. (ICPR 2022): una cadena de generadores que produce una exposicion intermedia y luego una mas brillante, entrenada de forma adversaria con consistencia entre eslabones. Esta reconstruccion incluye cuatro checkpoints: dos de dos etapas (model.safetensors con fine-tuning de restauracion adicional y unpaired.safetensors con la receta de entrenamiento no emparejado reconstruida) y dos de una etapa (single-base.safetensors como control de arquitectura y single-refined.safetensors como control afinado). Cada archivo SafeTensors guarda en sus metadatos el numero de etapas y la configuracion de skip.

El preentrenamiento usa imagenes muestreadas de forma independiente de los dos dominios de LOL-v1 our485. El fine-tuning anade degradaciones sinteticas de exposicion y ruido a recortes brillantes y penaliza las desviaciones respecto al modelo base en imagenes oscuras reales, manteniendo fija la arquitectura. La seleccion de checkpoints base se hizo con LOL-v1 eval15, y para el fine-tuning se uso un subconjunto de las carpetas de entrenamiento de LOL-v2 (32 pares reales y 32 sinteticos), reservando otros 26 pares por fuente para la comparacion de etapas. Estas particiones personalizadas se cribaron para eliminar imagenes muy similares y no coinciden con los splits de test oficiales. Los experimentos emplean ajustes de una configuracion archivada de abril de 2020 y las suposiciones documentadas en el repositorio de investigacion.

## Capacidades

- Mejora de imagenes con poca luz mediante estimacion encadenada de dos exposiciones.
- Restauracion fotografica general en tareas de imagen a imagen a resolucion nativa.
- Reduccion opcional de ruido tras la mejora (flag `--denoise`), basada en estadisticas locales de luma y croma y con los mismos pesos.
- Procesado por lotes de un directorio de fotos ademas de imagen individual.
- Seleccion automatica de dispositivo: CUDA, Apple MPS o CPU.
- Redimensionado opcional a 512 x 512 con `--size 512`.
- Salida en PNG RGB de 8 bits redondeada; la entrada se decodifica como RGB y se mapea a [-1, 1].
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto ni capacidades multilingues por ser un modelo puramente visual.

## Casos de uso

- Mejora de fotografias nocturnas de aficionados: el modelo estima dos exposiciones sucesivas para aclarar escenas oscuras manteniendo la estructura, con latencias de ~20-40 ms a 720p en una RTX 6000 Ada, lo que permite procesar lotes grandes en local.
- Restauracion de archivos fotograficos antiguos mal expuestos: al ejecutarse en CPU o MPS sin necesidad de GPU dedicada, puede integrarse en scripts de digitalizacion domestica para mejorar imagenes una a una o por directorios completos.
- Preprocesado en pipelines de vision por computador: como paso previo a deteccion, segmentacion o reconocimiento, la mejora de iluminacion normaliza la entrada antes de alimentar otro modelo.
- Investigacion en restauracion de imagenes: los cuatro checkpoints (dos y una etapa, base y afinado) permiten reproducir comparativas de ablacion sobre el efecto de la cadena de exposiciones y del fine-tuning sintetico.
- Evaluacion de tecnicas adversarias en imagen: al ser una GAN compacta de ~300 k parametros, sirve como banco de pruebas ligero para estudiar perdidas adversarias y consistencia entre etapas sin grandes requisitos de computo.
- Prototipado de filtros fotograficos en aplicaciones de escritorio: la inferencia local con SafeTensors y sin dependencias de pickle facilita empaquetar el modelo en herramientas de edicion con requisitos de seguridad de carga de pesos.
- Docencia y demos interactivas: su tamano minimo permite desplegarlo en notebooks o entornos con recursos limitados para ilustrar arquitecturas GAN encadenadas.

## Benchmarks y rendimiento

| Modelo afinado | PSNR real | SSIM real | PSNR sintetico | SSIM sintetico | Latencia 720p |
|---|---:|---:|---:|---:|---:|
| Una etapa | 16,55 | 0,3879 | 15,87 | 0,7135 | 19,69 ms |
| Dos etapas | 16,30 | 0,3963 | 16,02 | 0,7038 | 39,49 ms |

Datos adicionales reportados en la model card:

- Con `--denoise`, sobre 26 pares reales de holdout, SSIM sube de 0,3963 a 0,5539 y LPIPS baja de 0,6841 a 0,5037; en 26 pares sinteticos LPIPS sube ligeramente de 0,3587 a 0,3590.
- Las latencias son medianas de 50 pasadas sincronizadas con batch uno tras 10 calentamientos, medidas en una unica RTX 6000 Ada y cubriendo solo llamadas al modelo.
- Las puntuaciones son PSNR (dB) y SSIM en RGB8 a resolucion nativa, promediadas por imagen; tambien se reporta LPIPS-Alex v0.1 (menor es mejor).
- En las comparaciones emparejadas se incluye un espejo real de LOL-v2 donde 91 de 100 pares de test tienen al menos una imagen identica a los datos de entrenamiento de LOL-v1, por lo que ese split no es adecuado para estimar generalizacion.
- El fine-tuning mejoro las puntuaciones medias emparejadas del modelo de dos etapas, pero la media de BRISQUE empeoro en cinco colecciones no emparejadas.
- La comparacion de etapas no mostro una mejora consistente de calidad en estos conjuntos pequenos: el modelo de una etapa usa la mitad de parametros y fue mas rapido.

## Requisitos de hardware

- Al contener 302.470 parametros, los pesos ocupan una fraccion minima de VRAM (del orden de kilobytes/megabytes), por lo que cualquier GPU consumer puede ejecutarlo sin restricciones de memoria.
- GPU recomendadas: cualquier NVIDIA con CUDA, incluida una RTX 4090; el autor midio latencias en una RTX 6000 Ada (19,69 ms por imagen a 720p con una etapa y 39,49 ms con dos, en batch uno).
- Cabe en GPU consumer de gama baja, en Apple Silicon via MPS y en CPU; el runner selecciona CUDA, MPS o CPU automaticamente.
- Opciones de despliegue: el script `inference.py` incluido en el repositorio (con `requirements.txt` y Python 3.10+); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: latencias medianas de las llamadas al modelo; tambien hay tiempos de adaptador 600 x 400 que incluyen transferencias y conversion a RGB.

## Comparativa con modelos similares

No se han publicado resultados de benchmarks de terceros ni comparativas detalladas en la informacion disponible. La model card menciona que metodos externos aparecen solo en las puntuaciones, sin incluir sus pesos, por lo que no hay datos suficientes para una tabla comparativa fiable. Como referencia interna, la propia reconstruccion compara sus variantes:

| Variante | Parametros | Etapas | PSNR real | SSIM real | Latencia 720p |
|---|---:|---:|---:|---:|---:|
| Single stage (afinado) | 151.235 | 1 | 16,55 | 0,3879 | 19,69 ms |
| Two stages (afinado) | 302.470 | 2 | 16,30 | 0,3963 | 39,49 ms |

## Limitaciones y advertencias

- Disenado para investigacion y mejora fotografica; la exposicion, la textura y el color pueden cambiar, por lo que conviene comparar con la entrada cuando la fidelidad importe.
- El runner espera fotos RGB renderizadas y no conserva valores RAW del sensor, EXIF ni transparencia.
- El modelo de una etapa y el de dos etapas no mostraron diferencias consistentes de calidad en los conjuntos pequenos evaluados; el de dos etapas empeoro la media de BRISQUE en cinco colecciones no emparejadas.
- Los subconjuntos de validacion y holdout son personalizados, pequenos y cribados para evitar imagenes muy similares; difieren de los splits oficiales de LOL-v1 y LOL-v2.
- Riesgo de sobreajuste o de generalizacion limitada: el espejo real de LOL-v2 presenta un solapamiento elevado con los datos de entrenamiento (91 de 100 pares), lo que invalida ese split como medida de generalizacion.
- El script de entrenamiento original de 2022, la particion completa de datos y los pesos originales no estan disponibles; esta es una reconstruccion independiente.
- La licencia MIT cubre el codigo y los checkpoints, pero excluye el manuscrito del autor y sus figuras; los datasets y modelos de terceros mantienen sus propios terminos.
- La opcion `--denoise` puede suavizar textura y su fuerza se eligio en validacion; los datos de cantidades concretas de sesgo no estan disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/mikelmh025/ChainGAN
- Repositorio de investigacion (codigo y benchmarks): https://github.com/mikelmh025/ICPR22_ChianGAN
- arXiv: https://arxiv.org/abs/2612.36108
- Hugging Face Papers: https://huggingface.co/papers/2612.36108
- Articulo original (DOI ICPR 2022): https://doi.org/10.1109/ICPR56361.2022.9956704
- Figura 2 interactiva: https://mikelmh025.github.io/Minghao-web-page/labs/chaingan/
- Manuscrito en PDF: ChainGAN-ICPR2022.pdf (incluido en el repositorio del modelo)
