# gmougeot/lepinet-dinov3-convnextl

## Resumen

Lepinet DINOv3 ConvNeXt-L es un modelo de clasificación de imágenes especializado en la identificación de lepidópteros (mariposas y polillas) a partir de una fotografía. Lo desarrolla Guillaume Mougeot dentro del proyecto lepinet, y se apoya en el backbone DINOv3 ConvNeXt-L de Meta (variante `convnext_large.dinov3_lvd1689m` de timm), afinado de extremo a extremo y coronado por un clasificador coseno de 1536 dimensiones. Con 217 millones de parámetros, es la variante de tamaño medio de la familia lepinet, que también incluye un EfficientNetV2-S de 37 M y un BioCLIP-2 ViT-L/14 de 321 M.

El modelo resuelve un problema taxonómico concreto: dado un recorte de un único insecto, devuelve de forma simultánea y coherente la especie (12.041 clases), el género (4.333) y la familia (102), calculando los dos rangos superiores a partir de las probabilidades de especie. Está pensado para trampas de luz y cámaras trampa, donde el volumen de imágenes es alto y la precisión a nivel de especie es crítica. Su relevancia actual radica en que ofrece un equilibrio poco habitual: rinde a la altura de modelos tres veces mayores en imágenes de trampa de luz y se distribuye en ONNX, ejecutable con solo `onnxruntime`.

La entrada es una imagen RGB de 320×320 píxeles de un solo insecto. La salida incluye probabilidades por rango, logits de especie calibrados y un embedding de 1536 dimensiones reutilizable para búsqueda o agrupamiento. El repositorio ocupa 2,5 GB e incluye tres variantes de pesos (fp32, fp16 e int8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ConvNeXt-L (timm `convnext_large.dinov3_lvd1689m`) afinado end-to-end + clasificador coseno de 1536 d |
| Parametros totales | 217.126.600 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 320×320 RGB) |
| Tipos de cuantizacion | fp32 (869 MB), fp16 (476 MB), int8 (245 MB) |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas taxonómicas latinas) |
| Licencia | DINOv3 License, con petición de uso no comercial para los datos de entrenamiento |
| Formato de pesos | ONNX (`model.onnx`, `model_fp16.onnx`, `model_int8.onnx`); safetensors en el repo base |

## Arquitectura y entrenamiento

El backbone es un ConvNeXt-Large preentrenado con DINOv3 sobre el corpus LVD-1689M y después afinado de extremo a extremo para la tarea de clasificación jerárquica. Sobre las características globales se aplica un clasificador coseno que proyecta en 1536 dimensiones y produce logits de especie calibrados; las probabilidades de género y familia se derivan agregando las probabilidades de especie según la taxonomía de GBIF, lo que garantiza que las tres respuestas sean siempre coherentes entre sí. El modelo acepta lotes con eje dinámico y devuelve también el embedding de 1536 d como salida independiente.

La model card no detalla el volumen de tokens ni la composición exacta del conjunto de entrenamiento, más allá de que procede de datos taxonómicos de GBIF y de imágenes de trampas de luz y fotografía ordinaria. Sí se documenta el proceso de calibración de los logits de especie y el ajuste de umbrales de confianza sobre la mitad de las noches de trampa de luz retenidas, medidos sobre la otra mitad, con una política de back-off a género o familia al 95 % de precisión. No se menciona RLHF ni DPO, por tratarse de una tarea supervisada de clasificación.

## Capacidades

- Clasificación de especies de lepidópteros entre 12.041 clases, con género (4.333) y familia (102) derivados de forma coherente.
- Salida de logits de especie calibrados, aptos para umbrales de confianza y políticas de abstención.
- Embedding de 1536 dimensiones por imagen, útil para búsqueda por similitud, agrupamiento o aprendizaje transferido.
- Política de back-off integrada: el script `predict.py` aplica umbrales y responde "unknown" cuando la confianza es insuficiente.
- Inferencia por lotes con eje dinámico en la entrada.
- Ejecución con `onnxruntime` exclusivamente, sin dependencias de PyTorch.
- Interoperabilidad total con las otras dos variantes lepinet: comparten `taxonomy.json` y `names.json` idénticos.
- No soporta tool calling, agentes, texto, audio ni visión general más allá de la clasificación taxonómica.

## Casos de uso

- Monitorización de biodiversidad con trampas de luz: procesar lotes nocturnos de imágenes y obtener especie, género y familia con umbrales de confianza, aprovechando que el modelo nombra la especie en el 74,7 % de los casos a 95 % de precisión.
- Cámaras trampa en campo: desplegar la variante int8 (245 MB) en hardware de borde con CPU y clasificar capturas en tiempo casi real (103 ms por imagen en CPU para fp32).
- Curaduría de colecciones entomológicas: generar etiquetas candidatas para especímenes fotografiados y priorizar la revisión humana allí donde el modelo se abstiene.
- Investigación ecológica a gran escala: usar el embedding de 1536 d para agrupar morfotipos no descritos o detectar imágenes anómalas antes de la identificación supervisada.
- Aplicaciones ciudadanas de ciencia: integrar el modelo en una app móvil o servicio web que sugiera la especie de una foto y derive automáticamente género y familia.
- Pipelines de investigación con GPU: servir la variante fp16 con `onnxruntime-gpu` a 715 imágenes/s en lotes de 32, suficiente para volcar archivos fotográficos completos en minutos.
- Control de plagas agrícolas: identificar polillas de interés agronómico en trampas de feromona y activar alertas cuando la especie detectada supera un umbral de confianza.

## Benchmarks y rendimiento

Resultados publicados en la model card (macro-F1 de especie y precisión bajo back-off al 95 %):

| Metrica | lepinet-dinov3-convnextl | lepinet-bioclip2-vitl14 | lepinet-effnetv2s |
|---|---|---|---|
| Parametros | 217 M | 321 M | 37 M |
| Macro-F1 especie, trampa de luz | 0,777 | 0,783 | 0,765 |
| Macro-F1 especie, fotos ordinarias (GBIF) | 0,906 | 0,921 | 0,899 |
| Correcto a especie (back-off 95 %) | 74,7 % | 67,4 % | 72,9 % |
| Correcto a cualquier rango | 77,2 % | 86,4 % | 85,8 % |
| Sin respuesta | 19,0 % | 10,1 % | 10,0 % |

Rendimiento de inferencia por variante:

| Fichero | Tamaño | Lote de 32 | Una imagen |
|---|---|---|---|
| `model.onnx` (fp32) | 869 MB | CPU 8,4 img/s · GPU 378 img/s | CPU 103 ms · GPU 3,8 ms |
| `model_fp16.onnx` | 476 MB | GPU 715 img/s | GPU 2,9 ms |
| `model_int8.onnx` | 245 MB | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: menos de 1 GB para fp32, en torno a 0,5 GB para fp16 e inferior a 0,3 GB para int8; el modelo es pequeño para los estándares de visión.
- GPU recomendadas: cualquier NVIDIA con soporte de fp16 (RTX 3060 en adelante, A100, H100); la variante fp16 alcanza 715 img/s en lotes de 32.
- Cabe holgadamente en GPU de consumo: RTX 4090, RTX 3080, RTX 4060 Ti e incluso iGPU con soporte ONNX.
- En CPU funciona sin problema: 103 ms por imagen en fp32 y previsiblemente menos con int8, lo que lo hace apto para portátiles y dispositivos de borde.
- Opciones de despliegue: `onnxruntime` (CPU), `onnxruntime-gpu` (CUDA/TensorRT), integración en servicios Python con FastAPI o Triton Inference Server. No requiere vLLM, llama.cpp ni TGI, al no ser un modelo generativo.
- Latencia: 2,9 ms por imagen en GPU con fp16 y 103 ms en CPU con fp32; el throughput escala de forma casi lineal con el tamaño de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Macro-F1 luz | Macro-F1 GBIF | Licencia | Formato |
|---|---|---|---|---|---|---|
| lepinet-dinov3-convnextl | 217 M | ConvNeXt-L + DINOv3 | 0,777 | 0,906 | DINOv3 License | ONNX |
| lepinet-bioclip2-vitl14 | 321 M | ViT-L/14 + BioCLIP-2 | 0,783 | 0,921 | no disponible en la información | ONNX |
| lepinet-effnetv2s | 37 M | EfficientNetV2-S | 0,765 | 0,899 | no disponible en la información | ONNX |

Frente a las alternativas, el modelo DINOv3 es el que más veces acierta la especie bajo back-off estricto (74,7 %), a costa de abstenerse más (19,0 %). El BioCLIP-2 es más preciso en fotos ordinarias y ofrece más respuestas correctas a cualquier rango gracias a un back-off más agresivo. El EfficientNetV2-S, mucho menor, queda muy cerca en precisión y es el más adecuado para CPU. No se dispone de comparación con modelos externos a la familia lepinet en la información proporcionada.

## Limitaciones y advertencias

- Solo clasifica lepidópteros: no identifica otros órdenes de insectos ni objetos generales; una imagen de otro taxón producirá una predicción forzada entre las 12.041 especies.
- Requiere una imagen de un único insecto: recortes con varios individuos o especímenes parcialmente ocluidos degradan la precisión.
- El modelo se abstiene en el 19,0 % de las imágenes de trampa de luz bajo la política de back-off al 95 % de precisión; en producción hay que gestionar explícitamente la clase "unknown".
- La licencia DINOv3 impone condiciones propias y el autor añade una petición de uso no comercial para los datos de entrenamiento; conviene revisar `LICENSE.md` antes de un despliegue comercial.
- La calibración de logits se ajustó sobre datos de trampa de luz; en fotos ordinarias los umbrales pueden no ser óptimos.
- Diferencias de un punto en macro-F1 están dentro de la variación entre las dos mitades de las noches de trampa de luz, por lo que no deben interpretarse como ventajas significativas.
- No hay información publicada sobre sesgos geográficos o taxonómicos del conjunto de entrenamiento; es esperable un rendimiento inferior en regiones o grupos poco representados en GBIF.
- Al ser un clasificador cerrado, no puede descubrir especies nuevas ni señalar morfotipos no descritos; para eso habría que recurrir al embedding.
- No soporta texto, tool calling ni razonamiento multi-paso: no debe presentarse como un modelo multimodal general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gmougeot/lepinet-dinov3-convnextl
- Repositorio del proyecto lepinet: https://github.com/GuillaumeMougeot/lepinet
- Análisis de la comparación entre modelos: https://github.com/GuillaumeMougeot/lepinet/blob/main/journal/2026-10-02-is-the-deployment-gap-a-readout-artefact.md
- Colección lepinet en Hugging Face: https://huggingface.co/collections/gmougeot/lepinet-lepidoptera-identification-6abbc33d250430f8c67db428
- Variante pequeña: https://huggingface.co/gmougeot/lepinet-effnetv2s
- Variante BioCLIP-2: https://huggingface.co/gmougeot/lepinet-bioclip2-vitl14
- Repositorio DINOv3 de Meta: https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://huggingface.co/gmougeot/lepinet-dinov3-convnextl/blob/main/LICENSE.md
- Paper DINOv3 (arXiv:2508.10104): https://arxiv.org/abs/2508.10104
