# dronefreak/clearview-derain-resnet50-unet

## Resumen

ClearView es un modelo de restauración de imagen especializado en eliminación de lluvia (image deraining) sobre imágenes individuales. Lo desarrolla el usuario dronefreak y se publica bajo licencia Apache 2.0. Su función es tomar una fotografía con lluvia visible y devolver una versión limpia de la escena, lo que resulta directamente aplicable a conducción autónoma, vigilancia con cámaras exteriores y preprocesado de pipelines de visión por computador. Con 73.398.281 parámetros, es la variante más grande de las tres que componen la familia ClearView con backbone ResNet.

La arquitectura combina un encoder ResNet-50 preentrenado en ImageNet con un decoder U-Net, entrenado de extremo a extremo. La decisión de diseño más destacable es que no se optimiza contra un único benchmark: el autor mezcla cinco fuentes de datos (sintéticas y reales) y selecciona el checkpoint contra una validación mixta, priorizando robustez entre dominios frente a maximizar la puntuación de un dataset concreto. Esto se traduce en métricas sólidas tanto en lluvia sintética como en lluvia real.

Es relevante ahora porque la mayoría de los modelos de deraining publicados se sobreajustan a un dominio sintético y degradan su comportamiento en imágenes reales. ClearView documenta explícitamente su comportamiento en diez conjuntos de evaluación, incluyendo un test cruzado de estrés, lo que facilita al desarrollador anticipar el rendimiento en producción. El repo ocupa 0,6 GB y los pesos se distribuyen en formato safetensors y PyTorch.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net con encoder ResNet-50 (ImageNet-pretrained, fine-tuning end to end) |
| Parámetros totales | 73.398.281 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (etiqueta declarada; la tarea es de imagen, no lingüística) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch (.pth) |

## Arquitectura y entrenamiento

El modelo es una red image-to-image totalmente convolucional: un encoder ResNet-50 inicializado con pesos de ImageNet y afinado de extremo a extremo, conectado mediante skip connections a un decoder U-Net que reconstruye la imagen limpia. No emplea mecanismos de atención ni arquitecturas híbridas; es una CNN clásica de restauración, lo que simplifica el despliegue y mantiene un coste computacional predecible.

El entrenamiento combina cinco fuentes mediante la receta `--mix-config` de la librería ClearView, con sobremuestreo 2x de las fuentes reales: Rain13K (13.711 pares sintéticos), DDN-Data/Rain1400 (12.600 sintéticos), SPA-Data (6.385 reales), RealRain-1k-H (784 reales) y RealRain-1k-L (784 reales). En peso efectivo de muestreo la proporción queda en torno a 62% sintético y 38% real (77%/23% por recuento bruto de pares). La selección de checkpoint no se hace contra un único test set, sino contra un conjunto de validación mixto: SPA-Data val limitado a 150 de 1.000 pares, RealRain-1k-H/L con 112 pares cada uno y Rain100L con 100 pares como ancla sintética. La model card no documenta uso de RLHF, DPO ni técnicas de decodificación especulativa, algo esperable en un modelo de restauración de imagen.

## Capacidades

- Eliminación de lluvia en imágenes individuales, tanto en escenarios sintéticos como reales.
- Restauración de detalle y color tras la eliminación de gotas y trazas de lluvia.
- Funcionamiento en dominio mixto: un único checkpoint cubre lluvia sintética y real sin necesidad de seleccionar variante por dominio.
- Procesamiento image-to-image de una sola pasada, sin etapas auxiliares de detección de lluvia.
- Integración mediante la librería ClearView con una API de dos líneas (`DerainingModel.from_pretrained` y `model.process`).
- Métricas de evaluación publicadas por el autor: PSNR, SSIM, MAE, MSE, Rain Removal Rate y NIQE.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Conducción autónoma en condiciones de lluvia: preprocesar fotogramas de cámaras exteriores antes de pasarlos a los módulos de detección de objetos y segmentación, reduciendo falsos negativos causados por gotas y reflejos. El modelo está etiquetado explícitamente para este dominio y su rendimiento en RealRain-1k (PSNR 34,94 en H y 36,52 en L) lo respalda.
- Vigilancia con cámaras IP en exterior: limpiar imágenes de cámaras de seguridad antes del reconocimiento facial o de matrículas, donde la lluvia degrada la nitidez de los rasgos. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.
- Preprocesado en pipelines de visión por computador: insertar el modelo como etapa previa a clasificadores o detectores entrenados con imágenes limpias, evitando el domain shift que introduce la lluvia. Su naturaleza CNN y sus 73M de parámetros permiten ejecutarlo en GPU de gama media.
- Restauración de imágenes para drones y fotografía aérea: la fuente SPA-Data es precisamente de pares reales a nivel de píxel, y el modelo alcanza PSNR 37,07 y SSIM 0,973 en ese conjunto, lo que lo hace adecuado para limpiar capturas aéreas con lluvia.
- Mejora de material audiovisual en postproducción: limpiar planos rodados bajo lluvia para su uso en montaje o como material de archivo, con la ventaja de disponer de un único checkpoint que cubre tanto lluvia simulada como real.
- Generación de datasets sintéticos de contraste: usar el modelo para crear pares lluvia/limpio a partir de imágenes existentes y ampliar corpus de entrenamiento para otras tareas de restauración, dado que su salida es determinista y reproducible.
- Investigación en restauración de imagen: servir como baseline de dominio mixto frente al que comparar nuevos métodos, con métricas ya publicadas en diez conjuntos de evaluación distintos y recetas de mezcla de datos abiertas en el repositorio.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), calculados sobre el split de test/evaluación propio de cada conjunto:

| Test set | Dominio | PSNR | SSIM | MAE | MSE | Rain Removal Rate | NIQE |
|---|---|---|---|---|---|---|---|
| Rain100L | Sintético | 29,79 | 0,906 | 0,0218 | 0,00128 | 0,045 | 10,66 |
| Rain100H | Sintético | 25,37 | 0,794 | 0,0398 | 0,00350 | 0,684 | 12,46 |
| Test100 | Sintético | 26,16 | 0,839 | 0,0408 | 0,00340 | 0,417 | 10,12 |
| Test1200 | Sintético | 28,44 | 0,856 | 0,0306 | 0,00221 | 0,318 | 7,77 |
| Test2800 | Sintético | 28,67 | 0,883 | 0,0269 | 0,00156 | 0,251 | 790,05 |
| DDN-Data | Sintético | 28,72 | 0,886 | 0,0268 | 0,00156 | 0,226 | 1033,27 |
| SPA-Data | Real | 37,07 | 0,973 | 0,0099 | 0,00040 | -0,476 | 6,45 |
| RealRain-1k-H | Real | 34,94 | 0,970 | 0,0135 | 0,00066 | 0,742 | 4,67 |
| RealRain-1k-L | Real | 36,52 | 0,978 | 0,0106 | 0,00042 | 0,671 | 4,80 |
| AllWeather (lluvia+niebla) | Cruzado (estrés) | 13,61 | 0,555 | 0,1875 | 0,05468 | 0,103 | 217,52 |

El modelo-index de la model card declara además PSNR 29,79 / SSIM 0,906 en Rain100L, PSNR 37,07 / SSIM 0,973 en SPA-Data y PSNR 34,94 / SSIM 0,97 en RealRain-1k-H, coherentes con la tabla anterior. No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño del modelo (73,4M de parámetros, unos 294 MB en FP32) la huella de pesos es reducida, pero el consumo real depende de la resolución de entrada y del tamaño de los mapas de activación de la U-Net.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU con al menos 4-6 GB de VRAM debería poder ejecutar el modelo a resoluciones habituales, aunque este dato no está confirmado en la documentación.
- Cabe en GPU de consumo: previsiblemente sí, dado el reducido número de parámetros, pero el autor no publica requisitos mínimos.
- Opciones de despliegue: la vía oficial es la librería ClearView (`pip install git+https://github.com/dronefreak/clearview.git`), con `DerainingModel.from_pretrained("resnet50_unet", weights=...)`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, herramientas orientadas a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PSNR Rain100L | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClearView-ResNet50-UNet | 73,4M | no aplica | 29,79 | Apache 2.0 | Hugging Face |
| Otras variantes ClearView con backbone ResNet | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face (misma familia) |
| Alternativas de deraining de terceros | no disponible | no aplica | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de modelos comparables de otros autores, por lo que no es posible establecer una comparativa cuantitativa fiable. Dentro de la propia familia ClearView, el autor indica que esta es la variante más grande de las tres con backbone ResNet, pero no detalla las especificaciones de las otras dos.

## Limitaciones y advertencias

- El valor negativo de Rain Removal Rate en SPA-Data (-0,476) indica que, pese a los buenos valores de PSNR y SSIM, el checkpoint añade ligeramente más error de alta frecuencia del que elimina en ese conjunto, probablemente por un sobreenfoque (over-sharpening) moderado.
- El rendimiento cae drásticamente en el test cruzado AllWeather con lluvia y niebla (PSNR 13,61, SSIM 0,555, NIQE 217,52): el modelo no está diseñado para eliminar niebla ni para condiciones meteorológicas mixtas.
- Los valores de NIQE en Test2800 (790,05) y DDN-Data (1033,27) son anómalamente altos frente al resto de conjuntos, lo que sugiere inestabilidad de la métrica o características particulares de esas imágenes; conviene tratarlos con cautela.
- Todos los benchmarks son declarados por el autor y están marcados como no verificados; no hay evaluación independiente publicada.
- El modelo solo declara el idioma inglés, aunque al operar sobre imágenes esta etiqueta tiene relevancia limitada.
- Riesgo de alucinación: como todo modelo generativo de restauración, puede inventar texturas o detalles que no estaban presentes en la escena original, especialmente en zonas muy degradadas por la lluvia.
- No se documentan sesgos demográficos ni geográficos, pero los datasets de entrenamiento (Rain13K, DDN-Data, SPA-Data, RealRain-1k) condicionan el dominio: escenas y condiciones no representadas pueden degradar el resultado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se distribuye tal cual.
- Dependencia de la librería ClearView, que debe instalarse desde el repositorio de GitHub y no desde PyPI, lo que añade un paso de instalación y un riesgo de reproducibilidad si el repositorio cambia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/clearview-derain-resnet50-unet
- Repositorio ClearView: https://github.com/dronefreak/clearview/
- Receta de mezcla de entrenamiento: https://github.com/dronefreak/clearview/blob/main/configs/mix/rain_mixed_synthetic_real.yaml
- Receta de validación mixta: https://github.com/dronefreak/clearview/blob/main/configs/mix/rain_mixed_val.yaml
- Paper U-Net (arXiv:1505.04597): https://arxiv.org/abs/1505.04597
- Paper ResNet (arXiv:1512.03385): https://arxiv.org/abs/1512.03385
- Paper referenciado en los tags (arXiv:2206.05514): https://arxiv.org/abs/2206.05514
- Dataset SPA-Data: https://huggingface.co/datasets/dronefreak/SPA-Data
- Dataset RealRain-1k: https://huggingface.co/datasets/dronefreak/RealRain-1k
- Dataset Rain13K: https://huggingface.co/datasets/dronefreak/Rain13K
- Dataset DDN-Data: https://huggingface.co/datasets/dronefreak/DDN-Data
