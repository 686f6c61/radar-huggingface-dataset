# dronefreak/bdd100k-period-efficientvit_b0

## Resumen

El modelo `dronefreak/bdd100k-period-efficientvit_b0` es un clasificador de imágenes especializado en determinar el momento del día (periodo) de escenas de conducción, desarrollado por el usuario dronefreak como parte del proyecto BDD100K-Toolkit. Se trata de un fine-tuning del EfficientViT-B0 preentrenado en ImageNet-1k (`timm/efficientvit_b0.r224_in1k`), adaptado a una tarea de clasificación de 4 clases (daytime, night, dawn or dusk y unknown) derivada del campo `attributes.timeofday` del dataset BDD100K.

El modelo resuelve un problema concreto y recurrente en pipelines de percepción para conducción autónoma: la necesidad de conocer las condiciones de iluminación de cada fotograma para activar o desactivar módulos posteriores (detección con faros, ajuste de exposición, selección de modelos nocturnos). Con solo 2,14 millones de parámetros, es extremadamente ligero y está pensado para ejecutarse en tiempo real en hardware embebido o en CPU, no para razonamiento general.

Su relevancia actual radica en que forma parte de un zoo de modelos comparados bajo la misma partición de test y las mismas métricas, lo que permite elegir el clasificador de periodo con criterio cuantitativo. El modelo se distribuye bajo licencia Apache-2.0, en formato safetensors y con integración nativa en la librería `timm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT (vision transformer eficiente con atención lineal y convoluciones locales), variante B0 |
| Parametros totales | 2.139.492 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224 píxeles según `pretrained_cfg`) |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones específicas; al ser un modelo de 2,1 M de parámetros es viable en FP32, FP16 e INT8) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin procesamiento de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pesos principales); `best.pt` (checkpoint de entrenamiento con pesos EMA) disponible vía `hf_hub_download` |

## Arquitectura y entrenamiento

La arquitectura base es EfficientViT-B0, un transformer de visión diseñado para eficiencia computacional que combina atención con sesgo local (local attention) y bloques convolucionales para reducir el coste cuadrático de la atención global. El modelo original fue preentrenado en ImageNet-1k a resolución 224x224 y posteriormente ajustado (fine-tuning) sobre el dataset `dronefreak/BDD100K-Period-Classification`, una tarea no oficial de 4 clases construida a partir de las anotaciones de atributos de BDD100K.

El autor no detalla en la model card el número de épocas, la composición exacta del split de entrenamiento, la resolución de entrada usada en el fine-tuning ni si se aplicaron técnicas de aumento de datos o balanceo de clases. Sí se indica que el checkpoint `best.pt` conserva los pesos EMA (media móvil exponencial) y metadatos de entrenamiento, y que la evaluación se realizó sobre la partición `test` de 10.000 imágenes. No se menciona el uso de RLHF, DPO ni decodificación especulativa, algo esperable en un modelo de clasificación visual.

## Capacidades

- Clasificación de imágenes en 4 clases de periodo del día: daytime, night, dawn or dusk y unknown.
- Inferencia de imagen única con salida de probabilidades por clase (softmax sobre 4 logits).
- Integración directa con `timm.create_model("hf-hub:...")`, incluyendo `pretrained_cfg` con tamaño de entrada, media, desviación típica y nombres de etiquetas.
- Ejecución en CPU y GPU sin dependencias pesadas más allá de PyTorch y torchvision.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de visión-lenguaje; es un clasificador puro de visión.
- No dispone de modo thinking ni de salidas estructuradas más allá del vector de 4 probabilidades.

## Casos de uso

- Preprocesado en pipelines de conducción autónoma: clasificar cada fotograma como día, noche o crepúsculo antes de pasarlo a detectores específicos, de modo que se active el modelo nocturno o se ajuste el umbral de confianza según la iluminación.
- Gestión automática de exposición y balance de blancos en cámaras de vehículos: usar la predicción de periodo para conmutar perfiles de procesado de imagen en tiempo real con un coste de 2,1 M de parámetros.
- Filtrado y curación de datasets de conducción: etiquetar automáticamente grandes volúmenes de imágenes BDD100K o de cámaras propias para construir subconjuntos equilibrados por condición de luz.
- Telemetría y analítica de flotas: agregar la distribución de periodos en grabaciones de dashcam para informes de operación (porcentaje de conducción nocturna, incidencias en crepúsculo).
- Validación de robustez de otros modelos: usar este clasificador como oráculo barato de condición de iluminación al evaluar detectores o segmentadores bajo distintas condiciones.
- Despliegue en dispositivos embebidos: al ser un modelo de 2,1 M de parámetros, cabe en placas tipo Raspberry Pi, Jetson Nano o incluso en CPU de un vehículo, permitiendo clasificación de periodo a alta frecuencia sin GPU dedicada.
- Enriquecimiento de metadatos en plataformas de datos de conducción: añadir la etiqueta de periodo a cada clip o imagen antes de indexarlo para búsquedas y filtrados posteriores.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre la partición `test` (10.000 imágenes) del dataset `dronefreak/BDD100K-Period-Classification`. No están verificados de forma independiente (`verified: false` en el model-index).

| Metrica | Valor |
|---|---|
| Top-1 accuracy | 93,71 % |
| Macro F1 | 80,98 % |
| Balanced accuracy | 77,14 % |
| Macro precision | 86,44 % |
| Macro recall | 77,14 % |

Desglose por clase:

| Clase | Precision | Recall | F1 | Imagenes de test |
|---|---|---|---|---|
| dawn or dusk | 70,13 % | 50,39 % | 58,64 % | 778 |
| daytime | 93,11 % | 96,58 % | 94,81 % | 5258 |
| night | 97,93 % | 98,73 % | 98,33 % | 3929 |
| unknown | 84,62 % | 62,86 % | 72,13 % | 35 (pocas) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (2,1 M de parámetros más activaciones de una imagen 224x224); en FP16 o INT8, por debajo de 500 MB.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo no requiere A100 ni H100. Una RTX 4090, RTX 3090, T4 o incluso una GTX 1650 lo ejecutan con holgura.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU moderna; también es viable en CPU.
- Opciones de despliegue: `timm` con PyTorch (vía recomendada por el autor), exportación a TorchScript u ONNX para inferencia en producción, y ejecución en CPU con PyTorch estándar. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma oficial. Por el tamaño (2,1 M de parámetros) se espera un throughput de miles de imágenes por segundo en GPU moderna y de cientos en CPU, pero el autor no publica mediciones.

## Comparativa con modelos similares

Comparativa dentro del mismo zoo del autor, todos evaluados sobre la misma partición `test` y con las mismas métricas:

| Modelo | Top-1 | Macro F1 | Balanced acc | Macro precision |
|---|---|---|---|---|
| TinyViT-21M | 94,01 % | 83,19 % | 79,63 % | 87,95 % |
| EfficientViT-L1 | 93,98 % | 82,68 % | 78,45 % | 88,75 % |
| ConvNeXt-Atto | 93,95 % | 80,75 % | 76,82 % | 86,39 % |
| EfficientViT-B2 | 93,92 % | 82,53 % | 78,88 % | 87,49 % |
| RepViT-M2.3 | 93,89 % | 82,35 % | 78,49 % | 87,72 % |
| YOLO11n | 93,79 % | 80,13 % | 75,19 % | 88,20 % |
| EfficientViT-B1 | 93,77 % | 82,63 % | 78,93 % | 88,38 % |
| EfficientViT-B3 | 93,77 % | 81,04 % | 76,29 % | 88,43 % |
| YOLO11s | 93,73 % | 81,22 % | 77,49 % | 86,42 % |
| **EfficientViT-B0** | **93,71 %** | **80,98 %** | **77,14 %** | **86,44 %** |
| YOLO26n | 93,61 % | 80,41 % | 77,72 % | 83,88 % |
| MobileNetV4-Conv-Small | 93,57 % | 80,22 % | 76,22 % | 86,06 % |
| YOLOv8n | 93,56 % | 80,85 % | 76,26 % | 87,87 % |
| MobileNetV4-Conv-Large | 93,46 % | 80,21 % | 74,88 % | no disponible |

El EfficientViT-B0 se sitúa en la parte media-baja del zoo en Top-1 y Macro F1, pero con el menor número de parámetros del conjunto (2,1 M). La diferencia con el mejor modelo (TinyViT-21M, 94,01 % Top-1) es de solo 0,30 puntos porcentuales, a costa de un modelo mucho mayor. La licencia es Apache-2.0 en todos los casos del zoo, según los tags del repositorio.

## Limitaciones y advertencias

- La clase `dawn or dusk` es claramente la más débil: recall del 50,39 % y F1 del 58,64 %, lo que implica que la mitad de las imágenes de crepúsculo se clasifican mal. No es fiable para decisiones críticas en esa franja horaria.
- La clase `unknown` tiene solo 35 imágenes de test, por lo que sus métricas (F1 72,13 %) son estadísticamente poco robustas y no deben extrapolarse.
- El modelo está entrenado exclusivamente sobre BDD100K, con la distribución geográfica y de sensores de ese dataset (mayoritariamente California y otras regiones de EE. UU.). El rendimiento puede degradarse en otras cámaras, resoluciones o condiciones meteorológicas.
- Riesgo de alucinación en sentido amplio: al ser un clasificador, puede asignar con alta confianza una clase incorrecta en escenas ambiguas (túneles, atardeceres con nubes densas, iluminación artificial nocturna).
- No hay información sobre sesgos demográficos ni geográficos más allá de lo anterior; el autor no publica análisis de equidad.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base EfficientViT-B0 y el dataset BDD100K tienen sus propias condiciones; conviene revisar la licencia de BDD100K para uso comercial de los datos, aunque los pesos derivados se distribuyen como Apache-2.0.
- Los resultados de benchmarks están declarados por el autor y no verificados de forma independiente (`verified: false`); deben tomarse como indicativos.
- No se documentan cuantizaciones oficiales ni pruebas de robustez ante corrupción de imagen, por lo que en producción conviene validar el modelo con datos propios antes de desplegarlo.
- El repositorio tiene un tamaño de 0,0 GB y solo 34 descargas, lo que sugiere poca validación comunitaria; no hay issues ni discusiones públicas documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-period-efficientvit_b0
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Dataset de la tarea: https://huggingface.co/datasets/dronefreak/BDD100K-Period-Classification
- Modelo base en timm: https://huggingface.co/timm/efficientvit_b0.r224_in1k
- Paper de EfficientViT: https://arxiv.org/abs/2205.14756
- Paper de BDD100K: https://arxiv.org/abs/1805.04687
