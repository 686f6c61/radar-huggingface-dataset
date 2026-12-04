# dronefreak/dehazeformer-w-reside-its

## Resumen

DehazeFormer-W es un modelo de eliminación de niebla en imágenes individuales (single image dehazing) basado en un transformer con arquitectura de tipo Swin en forma de U. Lo desarrolla el equipo de IDKiro y se publicó originalmente en el artículo "Vision Transformers for Single Image Dehazing" (IEEE TIP 2023). Esta ficha corresponde a un espejo no oficial en Hugging Face (dronefreak/dehazeformer-w-reside-its) que reproduce los pesos oficiales sin modificarlos, añadiendo un archivo safetensors, un config.json y una evaluación independiente.

La variante -W (wide) no está descrita en el paper: parte del layout de DehazeFormer-B pero duplica los anchos de canal, alcanzando 9,88 millones de parámetros. El modelo está entrenado sobre RESIDE-ITS, el subconjunto indoor de RESIDE-Standard con 13.990 pares de imágenes con y sin niebla procedentes de 1.399 escenas interiores, durante 300 épocas.

Es relevante para quienes necesitan un modelo ligero y de código abierto (licencia MIT) para tareas de restauración de imagen en pipelines de visión por computador, con un rendimiento medido de 39,19 dB de PSNR y 0,995 de SSIM en el conjunto de test SOTS indoor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DehazeFormer-W (transformer tipo Swin en U, variante wide) |
| Parametros totales | 9.883.332 (9,88 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en fp32) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | safetensors y .pth (PyTorch) |

## Arquitectura y entrenamiento

DehazeFormer es un transformer con estructura U de estilo Swin adaptado específicamente para dehazing. Introduce varias modificaciones respecto al Swin original: sustituye LayerNorm por RescaleNorm (RLN en el código), usa ReLU en lugar de GELU, añade una convolución en paralelo a la atención por ventanas y fusiona las conexiones skip mediante fusión de kernels selectivos (SK fusion). La red predice un mapa por píxel de K y B, y produce la salida como K * I - B + I, una forma aprendida del modelo de dispersión atmosférica.

El entrenamiento se realizó sobre RESIDE-ITS (13.990 pares con y sin niebla de 1.399 escenas interiores) durante 300 épocas. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en un modelo de restauración de imagen. La variante -W no aparece en el paper original, por lo que no existe una cifra publicada de referencia para comparar; la evaluación del espejo reproduce exactamente la métrica del test.py oficial (inferencia a resolución completa, PSNR sobre la salida recortada y SSIM con pytorch-msssim sobre imágenes con average pooling de round(min(H, W) / 256)).

## Capacidades

- Eliminación de niebla en imágenes individuales (single image dehazing) a cualquier resolución, ya que la red rellena internamente (padding).
- Restauración de imagen de tipo image-to-image con salida RGB en el rango [-1, 1] normalizado.
- Predicción implícita de mapas de transmisión y luz atmosférica mediante los parámetros K y B aprendidos.
- Funciona con imágenes de entrada de tamaño arbitrario sin necesidad de redimensionar.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (no es un modelo de lenguaje).
- No tiene capacidades multilingües ni de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la restauración de imagen.

## Casos de uso

- Restauración de imágenes de vigilancia: el modelo puede procesar fotogramas de cámaras exteriores con niebla para mejorar la visibilidad antes de pasarlos a un detector de objetos o a un sistema de reconocimiento, gracias a su bajo coste computacional (9,88 M de parámetros).
- Preprocesado en pipelines de conducción autónoma: eliminar la niebla de las imágenes de entrada antes de la etapa de percepción permite mejorar la detección de carriles y obstáculos en condiciones meteorológicas adversas.
- Fotografía computacional y edición: integración en herramientas de retoque para eliminar la neblina atmosférica de fotografías de paisaje, con salida a resolución completa y sin necesidad de reescalado.
- Procesamiento de imágenes de drones: el modelo es adecuado para aplicaciones aéreas donde la niebla reduce el contraste, y su tamaño reducido permite desplegarlo en hardware embebido.
- Investigación en restauración de imagen: sirve como baseline ligero para comparar con modelos de dehazing más pesados, dado que la licencia MIT facilita su uso y modificación.
- Generación de datasets sintéticos aumentados: aplicar el modelo a imágenes limpias con niebla sintética para evaluar la robustez de otros sistemas de visión.
- Monitorización medioambiental: mejorar la calidad de imágenes de satélite o de cámaras terrestres en zonas con alta contaminación atmosférica o niebla persistente.

## Benchmarks y rendimiento

Resultados medidos por el espejo sobre SOTS indoor (500 pares):

| Metrica | Valor |
|---|---|
| PSNR (dB) | 39,19 |
| SSIM | 0,995 |

El paper original no reporta cifras para la variante -W, por lo que no hay comparación publicada. En la tabla de espejos del autor se observan los siguientes resultados para el resto de variantes sobre RESIDE-ITS:

| Variante | Parametros | PSNR / SSIM |
|---|---|---|
| DehazeFormer-T | 0,69 M | 35,15 / 0,989 |
| DehazeFormer-S | 1,28 M | 36,79 / 0,992 |
| DehazeFormer-B | 2,52 M | 37,84 / 0,994 |
| DehazeFormer-M | 4,64 M | 38,46 / 0,994 |
| DehazeFormer-L | 25,45 M | 40,05 / 0,996 |
| DehazeFormer-W | 9,88 M | 39,19 / 0,995 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 9,88 M de parámetros en fp32, los pesos ocupan aproximadamente 40 MB; la VRAM real depende de la resolución de la imagen de entrada, pero en la práctica cabe en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU moderna es suficiente; para lotes grandes o resoluciones muy altas se recomienda una RTX 3060 o superior. Una A100 o H100 no aportan ventaja significativa por el reducido tamaño del modelo.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer con al menos 4 GB de VRAM, e incluso en CPU para imágenes de resolución moderada.
- Opciones de despliegue: el modelo se ejecuta con PyTorch puro usando el código oficial de DehazeFormer (un único archivo sin dependencias de framework). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera una latencia baja en GPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PSNR / SSIM (SOTS indoor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DehazeFormer-W (este) | 9,88 M | no aplica | 39,19 / 0,995 | MIT | Hugging Face (espejo) |
| DehazeFormer-L | 25,45 M | no aplica | 40,05 / 0,996 | MIT | Hugging Face (espejo) |
| DehazeFormer-M | 4,64 M | no aplica | 38,46 / 0,994 | MIT | Hugging Face (espejo) |
| DehazeFormer-B | 2,52 M | no aplica | 37,84 / 0,994 | MIT | Hugging Face (espejo) |

No se dispone de datos de otros modelos de dehazing comparables en la información proporcionada.

## Limitaciones y advertencias

- Los modelos entrenados con niebla sintética pueden no transferirse bien a fotografías reales con niebla; el propio autor lo advierte en su README.
- Riesgo de alucinación: como modelo generativo de imagen, puede producir artefactos o detalles inexistentes en zonas con niebla muy densa.
- La variante -W no está descrita en el paper original, por lo que carece de validación académica publicada más allá de la evaluación del espejo.
- El modelo está entrenado únicamente con escenas interiores (RESIDE-ITS); su rendimiento en escenas exteriores o con otro tipo de degradación no está garantizado.
- Licencia MIT: permite uso comercial, pero el espejo es no oficial y los pesos originales provienen del repositorio de IDKiro; conviene verificar la procedencia y el hash SHA-256 incluido en el config.json.
- No es un modelo de propósito general: no genera texto, no razona y no soporta instrucciones; su uso está limitado a la restauración de imagen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un espejo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/dehazeformer-w-reside-its
- Dataset RESIDE-ITS (espejo): https://huggingface.co/datasets/dronefreak/RESIDE-ITS
- Paper: https://doi.org/10.1109/TIP.2023.3256763
- Código oficial: https://github.com/IDKiro/DehazeFormer
- Espejo DehazeFormer-T: https://huggingface.co/dronefreak/dehazeformer-t-reside-its
- Espejo DehazeFormer-S: https://huggingface.co/dronefreak/dehazeformer-s-reside-its
- Espejo DehazeFormer-B: https://huggingface.co/dronefreak/dehazeformer-b-reside-its
- Espejo DehazeFormer-M: https://huggingface.co/dronefreak/dehazeformer-m-reside-its
- Espejo DehazeFormer-L: https://huggingface.co/dronefreak/dehazeformer-l-reside-its
- pytorch-msssim: https://github.com/VainF/pytorch-msssim
