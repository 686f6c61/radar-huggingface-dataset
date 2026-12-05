# dronefreak/convir-s-i-haze

## Resumen

ConvIR-S es un modelo convolucional puro para restauración de imágenes, en este caso especializado en eliminación de niebla (dehazing) sobre imágenes individuales. Lo desarrolla Yuning Cui y su equipo, y este repositorio concreto es un espejo no oficial creado por el usuario dronefreak que preserva los pesos originales del checkpoint oficial de ConvIR-S entrenado sobre el conjunto I-Haze del NTIRE 2018. El modelo resuelve el problema de recuperar una escena limpia a partir de una única imagen con niebla real, capturada con una máquina de niebla, sin disponer de la imagen de referencia.

La arquitectura es un U-Net convolucional de tres escalas con entradas y salidas múltiples: la imagen entra a resolución completa, a 1/2 y a 1/4, y la red predice un residuo en cada escala, devolviendo tres salidas. Con solo 5,53 millones de parámetros, es un modelo muy ligero pensado para despliegue eficiente en producción, sin componentes de atención global ni mecanismos de lenguaje. La relevancia actual radica en que demuestra que una red puramente convolucional bien diseñada compite con arquitecturas transformer en tareas de restauración de imagen a un coste computacional mucho menor.

El checkpoint está entrenado sobre I-Haze, un conjunto muy reducido de 35 pares de imágenes reales con y sin niebla, de los cuales las imágenes 31 a 35 se reservan para evaluación. Esto implica una generalización limitada a otros tipos de niebla, pero el modelo resulta útil como referencia reproducible: el espejo incluye una evaluación independiente que reproduce exactamente las métricas publicadas por los autores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvIR-S (U-Net convolucional de tres escalas, multi-input multi-output) |
| Parametros totales | 5.533.097 (5,53 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en precisión original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (procesa imágenes RGB) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) y checkpoint original PyTorch (ihaze-small.pkl) |

## Arquitectura y entrenamiento

ConvIR-S es una red puramente convolucional con estructura de U-Net a tres escalas. La imagen de entrada se procesa simultáneamente a resolución completa, a 1/2 y a 1/4 de resolución, y la red predice un residuo en cada escala, generando tres salidas (la última es el resultado a resolución completa). El último bloque residual de cada etapa incorpora una capa de pooling profundo: las características se agrupan por factores de 8, 4 y 2 y pasan por kernels de formas múltiples (filtros cuadrados dependientes de la entrada, más atención en tiras horizontales y verticales) que separan contenido de baja y alta frecuencia. Las variantes small, base y large usan 4, 8 y 16 bloques residuales por etapa respectivamente; esta es la variante small.

El entrenamiento se realiza sobre I-Haze (NTIRE 2018), un conjunto de 35 pares reales de imagen con niebla e imagen limpia capturados con una máquina de niebla, con las imágenes 31 a 35 reservadas para test. No se documenta en la información disponible el número de tokens ni la composición detallada del dataset, ni si hubo etapas de refinamiento con RLHF o DPO (no aplica en un modelo de restauración de imagen). La innovación técnica principal es el diseño de pooling profundo con kernels multi-forma que captura contenido de baja y alta frecuencia sin recurrir a mecanismos de atención global, manteniendo un coste computacional bajo. El paper de referencia es "Revitalizing Convolutional Network for Image Restoration" (IEEE TPAMI 2024).

## Capacidades

- Restauración de imagen: eliminación de niebla (dehazing) en imágenes individuales, devolviendo una imagen limpia a partir de una entrada con niebla.
- Procesamiento a resolución completa: la salida final se genera a la resolución original de la entrada (con padding reflectante a múltiplos de 32 y recorte posterior).
- Salidas multiescala: el modelo devuelve tres salidas (1/4, 1/2 y resolución completa); la de resolución completa es la recomendada.
- Inferencia determinista y ligera: 5,53 M de parámetros, adecuada para entornos con recursos limitados.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (procesa imágenes, no texto).
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá del procesamiento de imagen RGB.

## Casos de uso

- Restauración de fotografías aéreas y de dron: el modelo elimina la niebla de imágenes capturadas en exteriores, mejorando la visibilidad en tareas de teledetección y cartografía; su ligereza (5,53 M de parámetros) permite ejecutarlo a bordo o en estaciones de trabajo modestas.
- Preprocesado en pipelines de visión por computador: se puede aplicar como paso previo a la detección de objetos o segmentación en escenas con niebla, ya que la salida limpia mejora la precisión de los modelos posteriores.
- Vigilancia y monitorización remota: en cámaras de tráfico o seguridad que operan con niebla, el modelo puede limpiar los fotogramas antes del análisis, reduciendo falsos negativos en la detección.
- Restauración de imágenes industriales o de inspección: en entornos con niebla o vapor controlado (similar a la máquina de niebla de I-Haze), el modelo puede recuperar detalles de la escena para inspección visual automatizada.
- Reproducción de investigación y evaluación de referencia: al ser un espejo con evaluación independiente, sirve para validar pipelines de restauración y comparar métricas (PSNR/SSIM) con los resultados publicados.
- Prototipado rápido en aplicaciones de edición fotográfica: integrable en herramientas de retoque que necesiten eliminar niebla de forma automática y con bajo coste computacional, gracias a su licencia MIT y su reducido tamaño.
- Despliegue en dispositivos con recursos limitados: su tamaño permite ejecución en CPU o GPU de gama baja para tareas de restauración en tiempo casi real, siempre que la escena se ajuste al tipo de niebla de I-Haze.

## Benchmarks y rendimiento

Resultados sobre las imágenes 31-35 de I-Haze (5 pares, resolución completa), según la model card:

| Métrica | Reportado en README oficial | Medido para este espejo |
|---|---|---|
| PSNR (dB) | 21,95 | 21,95 |
| SSIM | 0,888 | 0,888 |

La evaluación se realizó con el código oficial de los autores: padding reflectante a múltiplos de 32, salida a resolución completa recortada, PSNR calculado como `10 * log10(1 / MSE)` sobre la salida recortada y SSIM con pytorch-msssim sobre imágenes promediadas por `round(min(H, W) / 256)` del tamaño con padding. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,53 M de parámetros, el modelo ocupa aproximadamente 22 MB en FP32 y unos 11 MB en FP16, más el espacio para las activaciones intermedias (dependiente de la resolución de entrada).
- GPU recomendadas: cualquier GPU moderna es suficiente; se puede ejecutar en NVIDIA A100, H100, RTX 4090, RTX 3090, RTX 2080 o incluso GPUs de gama de entrada.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con al menos 2 GB de VRAM; también es viable en CPU para imágenes de resolución moderada.
- Opciones de despliegue: PyTorch nativo (código oficial de ConvIR), exportación a ONNX o TensorRT para producción; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de imagen).
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un modelo convolucional pequeño, se espera baja latencia en GPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PSNR / SSIM en I-Haze | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvIR-S (este repo) | 5,53 M | no aplica | 21,95 / 0,888 | MIT | Hugging Face (espejo) |
| ConvIR-S (RESIDE-ITS) | 5,53 M | no aplica | 41,53 / 0,996 (SOTS indoor) | MIT | Hugging Face (espejo) |
| ConvIR-S (O-Haze) | 5,53 M | no aplica | 25,25 / 0,937 (O-Haze) | MIT | Hugging Face (espejo) |
| ConvIR-S (NH-Haze) | 5,53 M | no aplica | 20,65 / 0,806 (NH-Haze) | MIT | Hugging Face (espejo) |

No se dispone en la información proporcionada de comparativas con otros modelos de dehazing (como DehazeFormer, FFA-Net o MAXIM) en el mismo conjunto de test, por lo que no se pueden aportar cifras comparativas adicionales.

## Limitaciones y advertencias

- Generalización limitada: I-Haze contiene solo 35 pares de imágenes de una única configuración de máquina de niebla; se espera un rendimiento pobre en otros tipos de niebla (niebla atmosférica densa, niebla nocturna, etc.).
- Riesgo de artefactos: al ser un modelo de restauración, puede introducir artefactos o alucinaciones visuales en regiones con poca información, especialmente fuera de la distribución de entrenamiento.
- Sin sesgos lingüísticos ni de texto (no es un modelo de lenguaje), pero puede heredar sesgos de color o de escena del conjunto de entrenamiento (escenas exteriores con iluminación concreta).
- Licencia MIT: permite uso comercial y modificación, pero el autor del espejo no ofrece garantías sobre el modelo; el usuario debe validar el rendimiento en su dominio.
- Restricciones de contexto: no aplica ventana de contexto de texto; la resolución de entrada debe ser múltiplo de 32 tras el padding reflectante, y resoluciones muy altas pueden aumentar el uso de memoria.
- Caveat para producción: el modelo está pensado para dehazing de imágenes individuales; no es un modelo generativo general ni un modelo multimodal, y no debe usarse para tareas de texto, código o razonamiento.
- El repositorio es un espejo no oficial; los pesos son idénticos a los originales, pero la responsabilidad de mantenimiento recae en el autor del espejo.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/convir-s-i-haze
- Dataset I-Haze (espejo): https://huggingface.co/datasets/dronefreak/NTIRE-Haze
- Código oficial: https://github.com/c-yn/ConvIR
- Paper: https://ieeexplore.ieee.org/abstract/document/10571568
- Espejo ConvIR-S RESIDE-ITS: https://huggingface.co/dronefreak/convir-s-reside-its
- Espejo ConvIR-S CSD: https://huggingface.co/dronefreak/convir-s-csd
- Espejo ConvIR-S Dense-Haze: https://huggingface.co/dronefreak/convir-s-dense-haze
- Espejo ConvIR-S NH-Haze: https://huggingface.co/dronefreak/convir-s-nh-haze
- Espejo ConvIR-S O-Haze: https://huggingface.co/dronefreak/convir-s-o-haze
- pytorch-msssim: https://github.com/VainF/pytorch-msssim
