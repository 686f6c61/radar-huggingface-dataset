# fovi-pytorch/fovi-dinov3-splus_a-2.78_res-64_in1k

## Resumen

fovi-dinov3-splus_a-2.78_res-64_in1k es un modelo de extraccion de caracteristicas visuales desarrollado por fovi-pytorch (proyecto FOVI, liderado por Nicholas M. Blauch) que adapta el backbone DINOv3 ViT-S/16+ de Meta para aceptar entradas foveadas. La idea central es reproducir el muestreo no uniforme de la retina humana: un sensor de baja resolucion (res=64) combinado con una funcion de magnificacion cortical parametrizada por a=2.78 extrae informacion densa en la region central del campo visual y cada vez mas dispersa en la periferia, manteniendo un coste computacional reducido.

El modelo parte de facebook/dinov3-vits16plus-pretrain-lvd1689m y se ha entrenado o adaptado sobre ImageNet-1k (ILSVRC/imagenet-1k) para la tarea de image-feature-extraction. Su relevancia actual es metodologica: ofrece una alternativa de bajo coste y biologicamente inspirada para tareas de vision por computador en las que procesar la imagen completa a alta resolucion no es viable, permitiendo alimentar las caracteristicas extraidas a clasificadores, sistemas de recuperacion o pipelines de deteccion.

Es un modelo muy especializado y de nicho (27 descargas en Hugging Face, 0 likes en el momento de la consulta), orientado a investigadores en vision computacional y neurociencia computacional mas que a aplicaciones generalistas. El tamano del repositorio es de unos 0,1 GB y se distribuye a traves de la libreria propia `fovi` en lugar de transformers o timm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-S/16+ (Vision Transformer small, patch 16) adaptado para entradas foveadas |
| Parametros totales | no disponible (variante ViT-S/16+, cifra exacta no publicada en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de sensor 64) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades de texto o idioma) |
| Licencia | dinov3-license (pesos derivados de DINOv3); codigo de FOVI bajo MIT |
| Formato de pesos | no disponible en la informacion proporcionada (repositorio ~0,1 GB, proceso de carga via libreria fovi) |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone DINOv3 ViT-S/16+ de Meta (facebook/dinov3-vits16plus-pretrain-lvd1689m), un Vision Transformer de tipo small con patch de 16 pixeles. Sobre esa base, el proyecto FOVI introduce una interfaz de vision foveada biologicamente inspirada: un sensor de resolucion 64 y una funcion de magnificacion cortical con hiperparametro a=2.78 determinan como se muestrea la imagen, concentrando la resolucion espacial en el centro del campo visual y reduciendola de forma gradual hacia la periferia. Este esquema reduce drasticamente el numero de tokens de entrada frente a una imagen de alta resolucion procesada de forma uniforme.

En cuanto a datos, se indica ImageNet-1k (ILSVRC/imagenet-1k) como dataset asociado, y el modelo se presenta como adaptado o entrenado sobre esa base a partir del DINOv3 pretrain-lvd1689m. No se publican en la model card detalles sobre numero de tokens de entrenamiento, composicion exacta del dataset, ni si hubo ajuste con RLHF/DPO (no aplica en un modelo de vision). La innovacion tecnica destacable es precisamente la interfaz foveada y su integracion en un backbone DINOv3 reutilizable.

## Capacidades

- Extraccion de caracteristicas de imagenes (pipeline image-feature-extraction).
- Procesamiento de entradas foveadas mediante sensor de resolucion 64 y magnificacion cortical a=2.78.
- Aprendizaje auto-supervisado heredado de DINOv3 (caracteristicas utiles para clasificacion, recuperacion y transferencia).
- Integracion como backbone para tareas descendentes (clasificacion, deteccion, segmentacion) mediante cabezas externas.
- Uso como base para experimentos de vision biologicamente inspirada o eficiencia en el muestreo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No tiene capacidades multilingues ni de generacion de texto.

## Casos de uso

- Investigacion en vision foveada y neurociencia computacional: el modelo permite comparar el rendimiento de representaciones foveadas frente a representaciones uniformes sobre DINOv3, reutilizando la libreria `fovi` y el backbone ViT-S/16+.
- Clasificacion de imagenes con coste reducido: al procesar entradas de baja resolucion (sensor 64) se disminuye el numero de tokens y el coste de inferencia, lo que resulta adecuado para entornos con GPU limitada.
- Recuperacion de imagenes (image retrieval): las caracteristicas extraidas del modelo pueden indexarse para busca por similitud, aprovechando que el foco central preserva detalle en el objeto principal.
- Prototipado academico y reproduccion de resultados: la carga via `get_model_from_base_fn` o `get_trainer_from_base_fn` facilita integrar el modelo en scripts de entrenamiento existentes.
- Sistemas con restricciones de sensores de bajo coste: escenarios donde el sensor de captura ya es de baja resolucion y no tiene sentido reescalar la imagen completa.
- Benchmarking de arquitecturas hibridas fovea/global: usar este checkpoint como linea base en experimentos que comparen distintas funciones de magnificacion cortical (a) o resoluciones de sensor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Por la variante ViT-S/16+ (repo ~0,1 GB) la inferencia a `res=64` deberia ser muy ligera y cabe sin problemas en GPUs de consumo; no se dan cifras concretas.
- GPU recomendadas: no disponibles en la model card; por tamano del backbone, cualquier GPU con unos pocos GB de VRAM resulta suficiente.
- Cabe en consumer GPU: si, previsiblemente en GPUs de gama media y baja con varios GB de VRAM, aunque no hay cifras publicadas.
- Opciones de despliegue: la libreria `fovi` (pip install desde GitHub `nblauch/fovi`), con carga automatica desde Hugging Face Hub via `get_model_from_base_fn` y uso en entrenamiento via `get_trainer_from_base_fn`. No se documentan otros runtimes (vLLM, llama.cpp, Ollama, TGI no aplican a un modelo de vision).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Resolucion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fovi-dinov3-splus_a-2.78_res-64_in1k | ViT-S/16+ (cifra no disponible) | Sensor 64, entrada foveada (a=2.78) | Image feature extraction | dinov3-license | Hugging Face + libreria fovi |
| facebook/dinov3-vits16plus-pretrain-lvd1689m | ViT-S/16+ | Entrada uniforme estandar | Image feature extraction | DINOv3 license | Hugging Face |
| Otros backbones DINOv3 foveados del proyecto FOVI | Variantes (no especificadas) | Distintas a y resoluciones | Image feature extraction | dinov3-license | Hugging Face (fovi-pytorch) |

La diferencia principal frente al DINOv3 ViT-S/16+ original es la interfaz de entrada foveada y la resolucion de sensor reducida (64), no el backbone subyacente. No se dispone de comparativas cuantitativas de rendimiento publicadas.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre ImageNet-1k hereda los sesgos de ese dataset; no se documentan analisis de sesgo.
- Riesgo de alucinacion: no aplica en sentido estricto (es un extractor de caracteristicas, no genera texto); si se usa como base para tareas generativas debe anadirse una cabeza adecuada.
- Limitaciones de contexto o idioma: al ser un modelo de vision no tiene idiomas ni contexto textual; la resolucion de entrada es baja (sensor 64), lo que puede penalizar tareas que requieran detalle fino fuera del foco.
- Restricciones de licencia: los pesos derivan de DINOv3 y se distribuyen bajo la `dinov3-license` (no es una licencia permisiva tipo MIT); hay que revisar el archivo LICENSE.md antes de uso comercial. El codigo de la libreria FOVI si es MIT.
- Caveats para produccion: la carga depende de la libreria `fovi` instalada desde GitHub (no de un paquete estable en PyPI), el modelo tiene una adopcion muy baja (27 descargas) y no se publican metricas de rendimiento ni guias de despliegue escalable.
- Dependencia del backbone base: cualquier limitacion del DINOv3 ViT-S/16+ se traslada a este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fovi-pytorch/fovi-dinov3-splus_a-2.78_res-64_in1k
- Repositorio FOVI (GitHub): https://github.com/nblauch/fovi
- Licencia de la libreria FOVI (MIT): https://github.com/nblauch/fovi/blob/main/LICENSE
- Modelo base DINOv3 ViT-S/16+: https://huggingface.co/facebook/dinov3-vits16plus-pretrain-lvd1689m
- Cita (paper FOVI, arXiv 2026): Blauch, N. M., Alvarez, G. A. y Konkle, T., "FOVI: A biologically-inspired foveated interface for deep vision models" (referencia arXiv; enlace directo no disponible en la informacion proporcionada)
