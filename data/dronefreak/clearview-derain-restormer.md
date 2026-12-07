# dronefreak/clearview-derain-restormer

## Resumen

ClearView-Restormer es un modelo de restauración de imagen especializado en eliminación de lluvia (single-image deraining), desarrollado por el usuario dronefreak y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de una implementación de la arquitectura Restormer, un transformer con mecanismos de atención para restauración de imágenes de alta resolución, adaptada y reentrenada sobre una mezcla de dominios sintéticos y reales. El modelo resuelve el problema de eliminar artefactos de lluvia de fotografías y vídeos, una tarea crítica en pipelines de conducción autónoma, videovigilancia y drones.

Con 15,26 millones de parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto y desplegable en hardware modesto. La innovación principal no reside en la arquitectura (que sigue el diseño Restormer original) sino en la estrategia de entrenamiento: mezcla cinco fuentes de datos con sobremuestreo de las fuentes reales y selecciona el checkpoint mediante una métrica de validación combinada, buscando robustez entre dominios en lugar de maximizar el rendimiento en un único benchmark.

Es relevante ahora porque la mayoría de los modelos de deraining publicados se sobreajustan a un dataset concreto (típicamente Rain100L o Rain13K) y fallan al aplicarse a imágenes reales de lluvia. ClearView apuesta explícitamente por un compromiso entre dominios sintéticos y reales, con resultados declarados de 36,04 dB PSNR en Rain100L y 40,28 dB en RealRain-1k-H.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Restormer (transformer con attention para restauracion de imagen) |
| Parametros totales | 15.263.563 (15,26 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no aplica ventana de tokens) |
| Tipos de cuantizacion | no disponible (pesos en .pth, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | en (metadato de la model card; no aplica realmente a un modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | .pth (PyTorch); repositorio incluye safetensors como tag |
| Tamano del repositorio | 0,2 GB |
| Tarea | image-to-image (deraining) |
| Resolucion de entrada | no disponible |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Restormer, un transformer diseñado específicamente para restauración de imágenes de alta resolución que sustituye la self-attention estándar por un mecanismo de atención por canales y aplica un diseño de encoder-decoder multi-escala con bloques de refinamiento. Esta arquitectura reduce el coste computacional cuadrático de la atención tradicional y permite procesar imágenes de resolución completa sin parcheado agresivo. El modelo tiene 15,26 M de parámetros, lo que lo sitúa en la gama ligera de los modelos de restauración.

El entrenamiento combina cinco fuentes de datos mediante una receta de mezcla configurable: Rain13K (13.711 pares sintéticos), DDN-Data/Rain1400 (12.600 pares sintéticos), SPA-Data (6.385 pares reales), RealRain-1k-H (784 pares reales) y RealRain-1k-L (784 pares reales). Las fuentes reales se sobremuestrean con peso 2.0, resultando en una proporción efectiva de aproximadamente 62 % sintético y 38 % real. La selección del checkpoint no se hace sobre un único benchmark, sino sobre un conjunto de validación mezclado que incluye SPA-Data val (limitado a 150 de 1.000 pares), RealRain-1k-H/L val (112 pares cada uno) y Rain100L (100 pares) como ancla sintética. No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa, algo esperable en un modelo de visión.

## Capacidades

- Eliminación de lluvia en imágenes individuales (single-image deraining) con salida image-to-image.
- Restauración de detalle y color en escenas con lluvia sintética (Rain13K, DDN, Rain100L, Rain100H, Test100, Test1200, Test2800).
- Restauración en escenas con lluvia real (SPA-Data, RealRain-1k-H, RealRain-1k-L).
- Robustez entre dominios gracias al entrenamiento mixto sintético + real.
- Integración con la librería ClearView mediante la clase `DerainingModel` y el método `process()`.
- Procesamiento por lotes y pipeline image-to-image compatible con la infraestructura de Hugging Face.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión, no un LLM).

## Casos de uso

- Conducción autónoma: preprocesar fotogramas de cámaras de vehículo antes de pasarlos a módulos de detección de objetos o segmentación, eliminando gotas y trazas de lluvia que degradan la precisión de los detectores. El modelo es ligero (15,26 M de parámetros) y puede ejecutarse en tiempo real en GPUs de bordo.
- Videovigilancia urbana: limpiar secuencias de cámaras exteriores en condiciones de lluvia para mejorar la legibilidad de matrículas y rostros en sistemas de análisis forense o de control de accesos.
- Drones y fotografía aérea: restaurar imágenes capturadas por drones en vuelo bajo lluvia, donde las gotas sobre la lente y las trazas en el aire introducen artefactos difíciles de corregir con filtros clásicos.
- Preprocesado en pipelines de visión por computador: usar el modelo como etapa previa a tareas de detección, seguimiento o reconocimiento facial, ya que los resultados en SPA-Data (44,67 dB PSNR, 0,989 SSIM) indican una reconstrucción de alta fidelidad en lluvia real.
- Restauración de material audiovisual de archivo: limpiar grabaciones meteorológicas o reportajes con lluvia para su reutilización en documentales o divulgación, aprovechando el buen comportamiento en RealRain-1k-H (40,28 dB PSNR).
- Investigación en restauración de imagen: servir como baseline reproducible y como punto de partida para experimentos de mezcla de dominios, dado que la receta de mezcla y el conjunto de validación están documentados en el repositorio ClearView.
- Sistemas de ayuda a la conducción en vehículos comerciales: integrar el modelo en unidades con GPUs de gama media (por debajo de 1 GB de VRAM en FP32) para mejorar la visibilidad en pantallas de asistencia al conductor.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). Las métricas se calculan sobre el split de test/evaluación propio de cada dataset.

| Test set | Dominio | PSNR (dB) | SSIM | MAE | MSE | Rain removal rate | NIQE |
|---|---|---|---|---|---|---|---|
| Rain100L | Sintético | 36,04 | 0,969 | 0,0087 | 0,00038 | 0,562 | 9,76 |
| Rain100H | Sintético | 27,78 | 0,868 | 0,0287 | 0,00235 | 0,761 | 11,04 |
| Test100 | Sintético | 28,65 | 0,881 | 0,0331 | 0,00252 | 0,547 | 10,25 |
| Test1200 | Sintético | 31,91 | 0,906 | 0,0203 | 0,00092 | 0,508 | 7,49 |
| Test2800 | Sintético | 32,05 | 0,928 | 0,0185 | 0,00070 | 0,486 | 783,30 |
| DDN-Data | Sintético | 32,21 | 0,931 | 0,0183 | 0,00070 | 0,476 | 976,76 |
| SPA-Data | Real | 44,67 | 0,989 | 0,0035 | 0,00016 | 0,661 | 6,28 |
| RealRain-1k-H | Real | 40,28 | 0,985 | 0,0075 | 0,00029 | 0,818 | 4,43 |
| RealRain-1k-L | Real | 42,35 | 0,989 | 0,0059 | 0,00017 | 0,768 | 4,64 |
| AllWeather (lluvia + niebla) | Cross-domain (estrés) | 13,72 | 0,584 | 0,1866 | 0,05407 | 0,147 | 230,59 |

Los valores NIQE anómalamente altos en Test2800 y DDN-Data (783,30 y 976,76) sugieren un problema de cálculo o de normalización en esas evaluaciones; conviene tratarlos con cautela. El rendimiento cae drásticamente en AllWeather (13,72 dB PSNR), lo que indica que el modelo no generaliza a condiciones de niebla o lluvia intensa fuera de su distribución de entrenamiento.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para una imagen de resolución moderada, dado el tamaño de 15,26 M de parámetros (aproximadamente 61 MB de pesos en FP32). La memoria real depende de la resolución de entrada y del tamaño de los mapas de activación del transformer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente. Una NVIDIA RTX 3060, RTX 4060 o superior permite procesar imágenes de alta resolución con margen. Para lotes grandes o vídeo en tiempo real, se recomienda RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con 4 GB o más de VRAM, incluidas GTX 1650, RTX 3050 y superiores.
- Opciones de despliegue: la vía oficial es la librería ClearView (`pip install git+https://github.com/dronefreak/clearview.git`), que expone `DerainingModel.from_pretrained("restormer", weights=...)`. Al ser un modelo PyTorch puro, puede exportarse a TorchScript u ONNX para despliegue en producción, aunque no se proporcionan conversiones oficiales.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | PSNR Rain100L | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClearView-Restormer | 15,26 M | no disponible | 36,04 dB | Apache 2.0 | Hugging Face |
| Restormer (original, deraining) | ~26 M (variante deraining) | no disponible | ~36-37 dB (referencia habitual en la literatura) | MIT (repo oficial) | GitHub, pesos oficiales |
| MPRNet | ~20 M | no disponible | ~36 dB (referencia habitual) | Apache 2.0 | GitHub |
| NAFNet | ~17 M | no disponible | no disponible | MIT | GitHub |

Los valores de PSNR de los modelos comparables son referencias habituales de la literatura y no se han verificado en la información disponible; se incluyen solo como orientación. ClearView se distingue por su entrenamiento mixto y su licencia permisiva, pero su rendimiento en Rain100L es similar al de los modelos especializados en dominio sintético.

## Limitaciones y advertencias

- Sesgos de dominio: el modelo está entrenado mayoritariamente con datos sintéticos (62 % efectivo) y puede mostrar un comportamiento subóptimo en condiciones de lluvia muy intensa, niebla o escenas nocturnas no representadas en el conjunto de entrenamiento.
- Alucinación visual: como todo modelo generativo de restauración, puede inventar texturas o detalles que no existen en la escena original, especialmente en regiones con oclusión severa por lluvia.
- Caída drástica en dominios fuera de distribución: el PSNR cae a 13,72 dB en AllWeather (lluvia + niebla) y el SSIM a 0,584, lo que desaconseja su uso directo en condiciones meteorológicas mixtas.
- Métricas no verificadas: los resultados de benchmarks son declarados por el autor (`verified: false`); no hay evaluación independiente publicada.
- Anomalías en NIQE: los valores de Test2800 y DDN-Data (783,30 y 976,76) son inconsistentes con el resto y sugieren un error de cálculo; no deben usarse para comparar.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar los términos de los datasets de entrenamiento (Rain13K, DDN, SPA-Data, RealRain-1k) por si imponen restricciones adicionales.
- Dependencia de la librería ClearView: el quickstart oficial requiere instalar la librería desde GitHub, lo que añade una dependencia no versionada en PyPI y un riesgo de reproducibilidad.
- Sin soporte de cuantización oficial: no se publican versiones GGUF, ONNX ni cuantizadas, lo que limita el despliegue en entornos sin PyTorch.
- Idioma: el metadato `en` no es relevante para un modelo de visión; no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/clearview-derain-restormer
- Repositorio ClearView (GitHub): https://github.com/dronefreak/clearview/
- Receta de mezcla de entrenamiento: https://github.com/dronefreak/clearview/blob/main/configs/mix/rain_mixed_synthetic_real.yaml
- Receta de validación: https://github.com/dronefreak/clearview/blob/main/configs/mix/rain_mixed_val.yaml
- Dataset SPA-Data: https://huggingface.co/datasets/dronefreak/SPA-Data
- Dataset RealRain-1k: https://huggingface.co/datasets/dronefreak/RealRain-1k
- Dataset Rain13K: https://huggingface.co/datasets/dronefreak/Rain13K
- Dataset DDN-Data: https://huggingface.co/datasets/dronefreak/DDN-Data
- Paper Restormer (arXiv:2111.09881): https://arxiv.org/abs/2111.09881
- Paper MPRNet (arXiv:2206.05514): https://arxiv.org/abs/2206.05514
