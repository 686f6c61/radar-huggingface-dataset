# lambdaz2404/aerial-tree-detection-and-counting-deepforest

## Resumen

Este repositorio contiene una copia espejo de los pesos del modelo de detección de copas de árboles de DeepForest, empaquetados para su uso con la librería DeepForest y consumidos por el plugin de detección y conteo de árboles de la Aerial Analytics Platform. No se trata de un modelo de lenguaje, sino de un detector de objetos de una sola clase (`Tree`) basado en RetinaNet con backbone ResNet-50 FPN, entrenado para localizar copas individuales en imágenes aéreas RGB de dron.

El modelo original es obra del laboratorio Weecology de la Universidad de Florida, publicado como `weecology/deepforest-tree` bajo licencia MIT. Este repositorio de `lambdaz2404` no modifica los pesos: los replica junto con el backbone ImageNet de torchvision y un fichero de sumas SHA-256, de modo que la aplicación descarga todo desde un único origen y ejecuta la inferencia en local sin conexión.

Su relevancia es práctica: permite inventariar arbolado urbano o forestal a partir de ortomosaicos y vuelos de dron, con un modelo ligero (32,25 M de parámetros, ~129 MB en safetensors) que cabe en GPUs de consumo. Al estar construido sobre DeepForest, hereda su API de predicción y su formato de cajas delimitadoras, lo que simplifica la integración en pipelines geoespaciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetinaNet con backbone ResNet-50 FPN (torchvision) |
| Parametros totales | 32.254.189 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible; pesos en safetensors de precisión nativa (sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no aplica (modelo de visión); etiquetas de clase en inglés (`Tree`) |
| Licencia | MIT (pesos DeepForest); backbone torchvision BSD-3-Clause |
| Formato de pesos | safetensors (`model.safetensors`, 129 MB) + `resnet50-0676ba61.pth` (103 MB) + `config.json` |

## Arquitectura y entrenamiento

El detector es un RetinaNet estándar de torchvision con backbone ResNet-50 y cuello FPN, configurado para una única clase (`Tree`). RetinaNet emplea una red piramidal de características para detectar objetos a varias escalas y una función de pérdida focal que mitiga el desequilibrio entre anclas positivas y negativas, algo crítico en imágenes aéreas donde las copas ocupan una fracción pequeña del píxel total. El backbone se inicializa con los pesos ImageNet `ResNet50_Weights.IMAGENET1K_V1`, que se distribuyen aparte porque torchvision los carga al construir el modelo.

Los detalles concretos del entrenamiento (número de imágenes, composición del dataset, aumentos de datos, número de épocas, resolución de entrada) no están disponibles en la información proporcionada. La model card únicamente remite a la publicación de DeepForest (Weinstein et al., 2020), donde se describe el pipeline de anotación y entrenamiento sobre imágenes RGB de dosel forestal. No se menciona RLHF, DPO ni ninguna técnica de alineación, algo esperable en un modelo de visión supervisado.

## Capacidades

- Detección de copas de árboles individuales en imágenes RGB aéreas (drones, ortomosaicos).
- Conteo automático de árboles a partir de las cajas detectadas.
- Salida de cajas delimitadoras en coordenadas de imagen, convertibles a WGS84 mediante el plugin de la plataforma.
- Funciona con la API de DeepForest (`main.deepforest`, `predict_image`).
- Inferencia offline una vez descargados los pesos.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de visión general: está especializado en una única clase.
- No dispone de modo thinking ni de salidas estructuradas más allá de las cajas y sus puntuaciones.

## Casos de uso

- Inventario de arbolado urbano: procesar vuelos de dron sobre parques y calles para contar ejemplares y generar un censo georreferenciado con las coordenadas WGS84 que produce el plugin.
- Monitorización forestal: comparar ortomosaicos de distintas fechas para estimar pérdida o ganancia de cobertura arbórea a partir del conteo de copas.
- Planificación de poda y mantenimiento: localizar árboles cercanos a infraestructuras (tendidos, aceras) para priorizar inspecciones sobre el terreno.
- Estimación de biomasa y carbono a escala de parcela: usar el número de copas detectadas como variable auxiliar en modelos de inventario.
- Seguimiento de reforestación: verificar la supervivencia de plantaciones jóvenes contando copas en vuelos periódicos de bajo coste.
- Investigación ecológica: obtener conteos reproducibles en estudios de dinámica de dosel sin anotación manual, aprovechando que el modelo se ejecuta en local y es determinista.
- Integración en aplicaciones SIG: consumir el detector desde la Aerial Analytics Platform o desde scripts propios de DeepForest para alimentar visores y bases de datos geoespaciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en FP32 para el modelo completo; menos de 1 GB si se procesa por teselas pequeñas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para lotes grandes, A100 o H100 no aportan ventaja significativa dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna con 4 GB o más (GTX 1650, RTX 3050, RTX 4090, etc.). También puede ejecutarse en CPU, con mayor latencia.
- Opciones de despliegue: librería DeepForest sobre PyTorch/torchvision; no hay variantes para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen de la resolución de la imagen y del hardware.
- Requisito adicional: definir `TORCH_HOME` apuntando a una carpeta con `hub/checkpoints/resnet50-0676ba61.pth` para evitar la descarga del backbone en tiempo de ejecución.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (DeepForest tree) | RetinaNet ResNet-50 FPN | 32,25 M | 1 (`Tree`) | MIT | Hugging Face (espejo) |
| `weecology/deepforest-tree` | RetinaNet ResNet-50 FPN | 32,25 M | 1 (`Tree`) | MIT | Hugging Face (original) |
| DeepForest (modelo general) | RetinaNet ResNet-50 FPN | no disponible | varias (árboles, aves, etc.) | MIT | PyPI / Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; los tres comparten la misma arquitectura base y este repositorio es una copia sin modificar del modelo de Weecology.

## Limitaciones y advertencias

- Es un espejo, no un modelo nuevo: cualquier mejora o corrección debe buscarse en el repositorio original `weecology/deepforest-tree`.
- Entrenado para imágenes RGB aéreas; el rendimiento puede degradarse con sensores multiespectrales, imágenes satelitales de baja resolución o fotografías oblicuas.
- Una sola clase (`Tree`): no distingue especies, estado sanitario ni tamaño del ejemplar.
- Riesgo de falsos positivos y negativos en doseles densos, árboles solapados o copas parcialmente ocluidas; el conteo debe validarse en campo.
- No hay información publicada sobre sesgos del dataset de entrenamiento (sesgo geográfico o de especie), por lo que la generalización a nuevas regiones no está garantizada.
- Licencia MIT permite uso comercial, pero se debe citar a DeepForest (Weinstein et al., 2020) y respetar la licencia BSD-3-Clause del backbone torchvision.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de mantenimiento ni de validación independiente.
- Requiere gestionar manualmente la caché del backbone (`TORCH_HOME`) para la ejecución offline; sin ella, torchvision intentará descargarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lambdaz2404/aerial-tree-detection-and-counting-deepforest
- Modelo original: https://huggingface.co/weecology/deepforest-tree
- Plataforma que lo consume: https://github.com/Lambdasz/Aerial-Analytics-Platform
- Paper de DeepForest: https://doi.org/10.1111/2041-210X.13472
- Pesos del backbone torchvision: https://download.pytorch.org/models/resnet50-0676ba61.pth
