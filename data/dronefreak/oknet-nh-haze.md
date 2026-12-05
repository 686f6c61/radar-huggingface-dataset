# dronefreak/oknet-nh-haze

## Resumen

OKNet es una red neuronal convolucional para restauración de imágenes, concretamente para la eliminación de niebla (dehazing) en una sola imagen. El modelo fue desarrollado por Yuning Cui y publicado en el paper "Omni-Kernel Network for Image Restoration" en AAAI 2024. Este repositorio concreto es un espejo no oficial de los pesos oficiales del modelo entrenados sobre el conjunto de datos NH-Haze del reto NTIRE 2020, un conjunto de 55 pares reales de imágenes con y sin niebla capturadas con una máquina de niebla.

La relevancia de este checkpoint es acotada pero clara: ofrece una implementación convolucional muy compacta (4,72 millones de parámetros) que alcanza un campo receptivo amplio gracias a su módulo omni-kernel en el cuello de botella, sin recurrir a transformers ni a mecanismos de atención costosos. Es útil como referencia para tareas de restauración de imágenes en entornos con recursos limitados y como punto de comparación frente a arquitecturas más grandes como ConvIR.

El repositorio añade al lanzamiento original un archivo `model.safetensors` con los pesos idénticos, un `config.json` con metadatos de procedencia y una evaluación independiente sobre las imágenes de test 51-55 de NH-Haze. No incluye el código del modelo, que debe obtenerse del repositorio oficial en GitHub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | OKNet (omni-kernel network), U-Net convolucional a tres escalas |
| Parámetros totales | 4.722.857 (4,72 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a imagen) |
| Tipos de cuantización | no disponible (pesos en precisión original, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors y pickle (`nhhaze.pkl`) |

## Arquitectura y entrenamiento

OKNet es una red convolucional con estructura de U-Net a tres escalas y estilo multi-entrada multi-salida: devuelve salidas a resolución 1/4, 1/2 y completa, siendo la última el resultado final. El cuello de botella, en la resolución más baja, aloja el módulo omni-kernel con tres ramas: una rama de kernels grandes con convoluciones depthwise de 63x63, 1x63 y 63x1; una rama global que repondera características en el dominio de la frecuencia mediante atención de canal basada en FFT y una etapa de compuerta frecuencial; y una rama local con convolución 1x1. Mantener los kernels grandes en el cuello de botella permite un campo receptivo amplio con solo 4,72 M de parámetros.

El entrenamiento se realizó sobre NH-Haze (NTIRE 2020), un conjunto de 55 pares reales de imágenes con y sin niebla generadas con una máquina de niebla, dejando las imágenes 51-55 como conjunto de test. No se dispone de información sobre el número de tokens, composición del dataset más allá de lo indicado, ni sobre si se aplicaron técnicas de RLHF o DPO (no aplicables a este tipo de modelo). La innovación técnica principal es el diseño del módulo omni-kernel, que combina kernels espaciales de gran tamaño con procesamiento frecuencial para capturar tanto estructura local como contexto global.

## Capacidades

- Eliminación de niebla en imágenes individuales (single image dehazing), devolviendo una imagen limpia a resolución completa.
- Restauración de imágenes en general, dado que la arquitectura OKNet está diseñada para tareas de restauración (el paper cubre dehazing, deraining, desnowing y desenfoque).
- Procesamiento de imágenes RGB a resolución arbitraria, con relleno reflectante a múltiplos de 4 en los lados.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la imagen a imagen.

## Casos de uso

- Restauración de imágenes aéreas o de drones capturadas con niebla: el modelo puede limpiar fotogramas individuales antes de pasarlos a un pipeline de detección o segmentación, aprovechando su bajo coste computacional (4,72 M de parámetros) para procesar secuencias en tiempo casi real en GPU de gama media.
- Preprocesado en sistemas de videovigilancia en exteriores: aplicar dehazing a cada fotograma antes de la detección de objetos mejora la visibilidad en condiciones de niebla densa, y el modelo cabe en GPUs de consumo como una RTX 3060.
- Mejora de imágenes para conducción autónoma en condiciones meteorológicas adversas: el modelo puede integrarse como etapa de preprocesado en el pipeline de percepción para aumentar el contraste y la nitidez de las cámaras del vehículo.
- Restauración de fotografías para aplicaciones de edición: usuarios que hayan capturado imágenes con niebla pueden aplicar el modelo como filtro de restauración en una app de escritorio o móvil, dado su reducido tamaño.
- Generación de datos sintéticos para entrenamiento: el modelo puede usarse para limpiar imágenes del conjunto NH-Haze y crear pares adicionales que aumenten la diversidad de datasets de restauración.
- Investigación y benchmarking en restauración de imágenes: sirve como línea base convolucional compacta frente a arquitecturas transformer o híbridas en experimentos académicos, con la ventaja de que los pesos están disponibles en safetensors y la licencia MIT permite uso libre.
- Procesado por lotes en servidores sin GPU dedicada: al ser un modelo pequeño, puede ejecutarse en CPU con tiempos de inferencia razonables para lotes moderados, lo que facilita su despliegue en entornos sin acelerador.

## Benchmarks y rendimiento

Resultados medidos por el autor del espejo sobre las imágenes 51-55 de NH-Haze (5 pares, resolución completa):

| Métrica | Valor |
|---|---|
| PSNR (dB) | 20,48 |
| SSIM | 0,804 |

El README oficial no lista resultados por dataset (están en el paper de AAAI, no transcritos en la model card). No se han publicado en la información disponible resultados de benchmarks adicionales como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB para una imagen de resolución típica (el modelo tiene 4,72 M de parámetros, aproximadamente 19 MB en fp32), aunque el consumo real depende de la resolución de la imagen de entrada y del tamaño de los mapas de características intermedios.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una NVIDIA GTX 1650, RTX 3050 o superior funciona sin problemas. Para procesamiento por lotes de imágenes de alta resolución se recomienda una RTX 3060 o superior.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: el modelo se ejecuta con PyTorch y el código oficial de OKNet (repositorio `c-yn/OKNet`). No hay soporte nativo para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje. Puede exportarse a TorchScript o ONNX para despliegue en producción.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el reducido número de parámetros, se espera una latencia de milisegundos por imagen en GPU moderna, pero no se han publicado mediciones concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | PSNR / SSIM en NH-Haze | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OKNet (este) | 4,72 M | no aplica | Dehazing | 20,48 / 0,804 | MIT | Hugging Face (espejo) |
| ConvIR-S (nh-haze) | 5,53 M | no aplica | Dehazing | 20,65 / 0,806 | no disponible en la información | Hugging Face (espejo) |
| ConvIR-S (RESIDE-ITS) | 5,53 M | no aplica | Dehazing | 41,53 / 0,996 (SOTS indoor) | no disponible en la información | Hugging Face (espejo) |

La comparación directa con ConvIR-S sobre NH-Haze muestra resultados muy próximos (20,65 frente a 20,48 dB de PSNR), con una diferencia de aproximadamente 0,17 dB a favor de ConvIR-S y un coste de parámetros ligeramente superior (5,53 M frente a 4,72 M). No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El conjunto NH-Haze contiene solo 55 pares de imágenes capturadas con una única configuración de máquina de niebla, por lo que se espera una generalización limitada a otros tipos de niebla (niebla natural, niebla nocturna, niebla con diferentes longitudes de onda).
- Riesgo de alucinación: como todo modelo de restauración, puede generar texturas o estructuras que no estaban presentes en la imagen original, especialmente en regiones con niebla muy densa donde la información es ambigua.
- No es un modelo de lenguaje ni multimodal: no procesa texto, no soporta tool calling ni agentes, y no tiene capacidades de razonamiento simbólico.
- Limitaciones de contexto o idioma: no aplica, al no procesar texto.
- Restricciones de licencia: la licencia MIT permite uso comercial y modificación, pero el espejo no incluye el código del modelo, que debe obtenerse del repositorio oficial; conviene verificar la licencia del código fuente original.
- Caveat para producción: el modelo requiere relleno reflectante a múltiplos de 4 en los lados y la salida debe recortarse a la resolución original; un mal manejo del padding puede degradar los resultados en los bordes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un espejo reciente y sin validación comunitaria amplia.
- No se han publicado resultados de benchmarks en la información disponible más allá de la evaluación del espejo sobre 5 imágenes, por lo que la robustez estadística de las métricas es baja.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/oknet-nh-haze
- Repositorio oficial de código: https://github.com/c-yn/OKNet
- Paper (AAAI 2024): https://ojs.aaai.org/index.php/AAAI/article/view/27907
- Dataset NH-Haze (espejo): https://huggingface.co/datasets/dronefreak/NTIRE-Haze
- Espejo ConvIR-S nh-haze: https://huggingface.co/dronefreak/convir-s-nh-haze
- Espejo ConvIR-S reside-its: https://huggingface.co/dronefreak/convir-s-reside-its
- Espejo ConvIR-S csd: https://huggingface.co/dronefreak/convir-s-csd
- Espejo ConvIR-S dense-haze: https://huggingface.co/dronefreak/convir-s-dense-haze
- Espejo ConvIR-S i-haze: https://huggingface.co/dronefreak/convir-s-i-haze
- Librería pytorch-msssim: https://github.com/VainF/pytorch-msssim
