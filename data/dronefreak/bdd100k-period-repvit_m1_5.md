# dronefreak/bdd100k-period-repvit_m1_5

## Resumen

RepViT-M1.5 finetuneado para clasificación del periodo del día (time-of-day) en escenas de conducción del dataset BDD100K. Lo desarrolla el usuario dronefreak como parte de BDD100K-Toolkit, un conjunto de utilidades para preparar BDD100K, entrenar modelos sobre él y evaluarlos con las mismas métricas y particiones. Resuelve una tarea auxiliar de percepción: asignar a cada imagen de cámara frontal una de cuatro clases (daytime, night, dawn or dusk, unknown) a partir del campo `attributes.timeofday` de BDD100K.

El modelo es un clasificador de imágenes puro, no un modelo generativo: parte de RepViT-M1.5, una arquitectura CNN híbrida con bloques de atención inspirada en ViT, preentrenada en ImageNet-1k y ajustada sobre la partición de entrenamiento de BDD100K. Con 13,7 millones de parámetros y un repo de 0,1 GB, está pensado para integrarse en pipelines de conducción autónoma como etapa de enrutamiento o como señal auxiliar para modelos mayores (detectores, segmentadores o sistemas de decisión).

Su relevancia práctica es doble: por un lado, ofrece un clasificador ligero y desplegable en hardware modesto con métricas reportadas sobre 10.000 imágenes de test; por otro, forma parte de un model zoo comparativo que permite elegir arquitectura (TinyViT, EfficientViT, ConvNeXt, YOLO, MobileNetV4) según el compromiso precisión/coste. La tarea es no oficial y sigue la convención del dataset de Kaggle del mismo nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RepViT-M1.5 (CNN con bloques de atención tipo ViT, familia RepViT) |
| Parametros totales | 13.726.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imágenes; entrada según `pretrained_cfg`, típicamente 224x224) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original; cuantización no documentada) |
| Idiomas soportados | no aplica (modelo de visión; etiquetas en inglés: daytime, night, dawn or dusk, unknown) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (más checkpoint original `best.pt` con pesos EMA) |

## Arquitectura y entrenamiento

RepViT (Revisiting Mobile CNN From ViT Perspective) es una familia de CNN móviles que reestructura bloques de MobileNetV3 incorporando ideas de diseño de Vision Transformers, como la separación de atención por canales y la agregación de tokens en etapas. El modelo base `timm/repvit_m1_5.dist_300e_in1k` fue preentrenado en ImageNet-1k durante 300 épocas con destilación. Sobre esa base, este checkpoint se ajusta como clasificador de 4 clases sobre la partición de entrenamiento de BDD100K Period Classification.

El fine-tuning se realizó dentro de BDD100K-Toolkit, que estandariza la preparación del dataset y la evaluación sobre la misma partición de test (10.000 imágenes). La model card no detalla hiperparámetros de entrenamiento (learning rate, épocas, aumentos de datos, función de pérdida), y el checkpoint `best.pt` conserva pesos EMA y metadatos de entrenamiento. No se documenta RLHF, DPO ni técnicas de decodificación, al no ser un modelo generativo.

## Capacidades

- Clasificación de imágenes en 4 clases de periodo del día: daytime, night, dawn or dusk y unknown.
- Salida de probabilidades por clase vía `softmax`, con etiquetas accesibles desde `pretrained_cfg["label_names"]`.
- Integración directa con `timm` mediante `timm.create_model("hf-hub:dronefreak/bdd100k-period-repvit_m1_5", pretrained=True)`.
- Preprocesado estandarizado: tamaño de entrada, media y desviación típica se leen de `config.json`.
- Uso como etapa auxiliar en pipelines de conducción autónoma (enrutamiento, selección de modelos, análisis de escenas).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador de visión.
- Capacidades multilingües: no aplica.

## Casos de uso

- Enrutamiento de modelos en percepción autónoma: clasificar cada fotograma como día, noche o crepúsculo y activar detectores o ajustes de exposición específicos para condiciones nocturnas, donde los modelos generales rinden peor.
- Preprocesado de datasets de conducción: etiquetar automáticamente imágenes de BDD100K u otros datasets con el periodo del día para filtrar, balancear o estratificar particiones de entrenamiento.
- Análisis de cobertura de datos: detectar sesgos de distribución en datasets propios (por ejemplo, exceso de escenas diurnas) antes de entrenar modelos de detección.
- Señal auxiliar en sistemas de decisión: aportar contexto temporal a planificadores o módulos de seguridad que ajustan umbrales según la iluminación de la escena.
- Monitorización de flotas y cámaras: clasificar en tiempo real secuencias de vídeo de vehículos para generar informes de operación por franja horaria.
- Prototipado rápido con `timm`: sustituir el clasificador por otras cabezas o comparar arquitecturas del model zoo con el mismo pipeline de evaluación, gracias a la API estándar de `timm`.
- Investigación en eficiencia: servir como baseline ligero (13,7 M de parámetros) para estudiar el compromiso precisión/coste frente a TinyViT o EfficientViT en tareas de clasificación de escenas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre la partición de test (10.000 imágenes) del dataset BDD100K Period Classification. No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| Top-1 accuracy | 93,33 % |
| Macro F1 | 81,97 % |
| Balanced accuracy | 78,35 % |
| Macro precision | 86,95 % |
| Macro recall | 78,35 % |

Desglose por clase:

| Clase | Precision | Recall | F1 | Imagenes de test |
|---|---|---|---|---|
| dawn or dusk | 64,45 % | 53,60 % | 58,53 % | 778 |
| daytime | 93,46 % | 95,38 % | 94,41 % | 5258 |
| night | 97,88 % | 98,70 % | 98,29 % | 3929 |
| unknown | 92,00 % | 65,71 % | 76,67 % | 35 (pocas) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (13,7 M de parámetros, aproximadamente 55 MB de pesos) más memoria de activaciones, muy reducida para entradas de 224x224.
- GPU recomendadas: cualquier GPU moderna, incluidas GTX 1650, RTX 3060, RTX 4090, A100 o H100; el modelo no requiere GPU de datacenter.
- Cabe holgadamente en GPU de consumo e incluso en CPU para lotes pequeños; también es viable en dispositivos embebidos tipo Jetson.
- Opciones de despliegue: `timm` con PyTorch (vía `hf-hub`), exportación a ONNX o TorchScript, y motores de inferencia como TensorRT u ONNX Runtime. No se documenta soporte nativo en llama.cpp, Ollama o TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

Comparativa dentro del model zoo del propio autor, evaluada sobre la misma partición de test de BDD100K Period Classification.

| Modelo | Top-1 | Macro F1 | Balanced acc | Macro precision |
|---|---|---|---|---|
| TinyViT-21M | 94,01 % | 83,19 % | 79,63 % | 87,95 % |
| EfficientViT-L1 | 93,98 % | 82,68 % | 78,45 % | 88,75 % |
| RepViT-M1.5 (este modelo) | 93,33 % | 81,97 % | 78,35 % | 86,95 % |
| RepViT-M2.3 | 93,89 % | 82,35 % | 78,49 % | 87,72 % |
| YOLO11n | 93,79 % | 80,13 % | 75,19 % | 88,20 % |
| MobileNetV4-Conv-Small | 93,57 % | 80,22 % | 76,22 % | 86,06 % |

RepViT-M1.5 queda por debajo de TinyViT-21M y EfficientViT-L1 en Top-1 y Macro F1, y ligeramente por debajo de RepViT-M2.3 (más parámetros) en todas las métricas principales. Su ventaja es el tamaño reducido (13,7 M de parámetros) y la licencia Apache-2.0, compartida por el resto de la familia. No se dispone de comparativas con modelos externos al zoo del autor.

## Limitaciones y advertencias

- Clase minoritaria problemática: "dawn or dusk" obtiene F1 de 58,53 % con recall de 53,60 %, lo que indica confusión frecuente con daytime o night en condiciones de iluminación ambigua.
- La clase "unknown" tiene solo 35 imágenes de test, por lo que sus métricas (F1 76,67 %) tienen alta varianza y no son fiables.
- Tarea no oficial: deriva del campo `attributes.timeofday` de BDD100K y sigue la convención de un dataset de Kaggle, no una taxonomía publicada por el equipo de BDD100K.
- Métricas declaradas por el autor y no verificadas de forma independiente (`verified: false` en el model-index).
- Sesgos de dominio: entrenado exclusivamente con BDD100K (escenas urbanas y de autopista de EE. UU. y otras regiones), puede degradarse en condiciones de iluminación, clima o geografía distintas.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en imágenes ambiguas o de baja calidad.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar los términos de BDD100K para el uso de los datos subyacentes.
- No es un modelo generativo ni soporta texto, tool calling ni agentes; no debe emplearse fuera de tareas de clasificación de imágenes.
- El checkpoint `best.pt` incluye pesos EMA y metadatos de entrenamiento; para producción se recomienda usar los safetensors publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-period-repvit_m1_5
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Dataset de clasificación: https://huggingface.co/datasets/dronefreak/BDD100K-Period-Classification
- Modelo base en timm: https://huggingface.co/timm/repvit_m1_5.dist_300e_in1k
- Paper de RepViT: https://arxiv.org/abs/2307.09283
- Paper de BDD100K: https://arxiv.org/abs/1805.04687
