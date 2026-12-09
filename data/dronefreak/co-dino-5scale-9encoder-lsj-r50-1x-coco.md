# dronefreak/co-dino-5scale-9encoder-lsj-r50-1x-coco

## Resumen

Co-DINO es un detector de objetos basado en la familia DETR que combina la arquitectura DINO (DETR with Improved DeNoising Anchor Boxes) con el esquema de entrenamiento Co-DETR (Collaborative Hybrid Assignments Training), presentado en ICCV 2023 por investigadores de SenseTime X-Lab. Este checkpoint concreto emplea un backbone ResNet-50, cinco escalas de feature maps y nueve capas de encoder, entrenado sobre COCO durante 12 epochs (protocolo 1x). El repositorio es un espejo no oficial publicado por el usuario dronefreak para facilitar descargas reproducibles, ya que los pesos originales no-ViT solo se distribuían por Google Drive.

El modelo resuelve la detección de objetos en imágenes mediante un transformer con atención deformable y asignación húngara uno-a-uno, complementada durante el entrenamiento con cabezas auxiliares de asignación uno-a-muchos (ATSS y RoI) que aceleran la convergencia y mejoran la calidad de las features del encoder. Es relevante para quienes necesitan un detector con un AP competitivo (52,6 en COCO val2017 según el autor) sin los requisitos de cómputo de los modelos basados en ViT-L.

Con 69,2 millones de parámetros en el checkpoint (el autor declara 52,8 M en inferencia, tras descartar las cabezas auxiliares) y un tamaño de repositorio de 1,1 GB, es un modelo de tamaño medio que requiere el stack OpenMMLab 1.x y código de proyecto específico, no siendo compatible con `transformers` de forma directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer DETR (DINO) con atención deformable, backbone ResNet-50, 5 escalas y 9 capas de encoder; esquema Co-DETR |
| Parametros totales | 69.177.663 (checkpoint); 52,8 M en inferencia según el autor |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Inglés (etiquetas de la model card; el modelo no procesa lenguaje) |
| Licencia | Desconocida (no determinada; el espejo no define licencia) |
| Formato de pesos | `.pth` (PyTorch); el repo incluye también `safetensors` según los tags de Hugging Face |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DINO: un backbone ResNet-50 extrae features multiescala (cinco niveles), que se procesan mediante un encoder de atención deformable de nueve capas y un decoder DETR con consultas aprendidas y matching húngaro uno-a-uno. Sobre esta base, Co-DETR añade durante el entrenamiento cabezas auxiliares con asignación uno-a-muchos (una cabeza ATSS y una cabeza RoI al estilo Faster R-CNN) cuyas propuestas positivas se inyectan como consultas adicionales en el decoder. Esto hace más discriminativas las features del encoder y acelera la convergencia; las cabezas auxiliares se descartan en inferencia, de ahí la diferencia entre parámetros del checkpoint y parámetros efectivos.

El entrenamiento se realizó sobre COCO con el schedule 1x (12 epochs) y técnicas de large-scale jittering (LSJ), según el nombre del checkpoint. No se dispone de información sobre el número exacto de tokens de imagen, la composición detallada del dataset ni si se aplicaron etapas de refinamiento posteriores; la model card solo indica el dataset COCO y el resultado declarado. No se documentan innovaciones adicionales como decodificación especulativa, al no tratarse de un modelo generativo de texto.

## Capacidades

- Detección de objetos en imágenes con cajas delimitadoras y etiquetas de clase sobre las 80 categorías de COCO.
- Procesamiento de imágenes individuales, carpetas de imágenes, vídeo y webcam mediante el script `tools/inference.py` del fork mantenido.
- Salida en formato JSON de detecciones (`--save-json`) para integración en pipelines.
- Backbone ResNet-50 con cinco escalas, adecuado para objetos de distintos tamaños.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente perceptivo.
- No tiene capacidades multilingües ni de generación de texto; las etiquetas de clase son las de COCO en inglés.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Detección en vídeo de tráfico o dashcam: el modelo procesa fotogramas de vídeo y produce cajas por frame, como muestra la demo del repositorio con clips de salpicadero; su backbone ResNet-50 permite inferencia en tiempo casi real en GPU de gama media.
- Anotación asistida de datasets: generar preanotaciones COCO en formato JSON con `--save-json` para revisión humana, reduciendo el coste de etiquetado en proyectos de visión.
- Moderación de contenido visual: detectar objetos y personas en imágenes subidas por usuarios antes de su publicación, usando las 80 clases de COCO como filtro inicial.
- Analítica de retail: conteo y localización de personas y objetos en imágenes de tienda para estudios de afluencia, aprovechando las cinco escalas para objetos de tamaño variable.
- Vigilancia y seguridad perimetral: detección de personas y vehículos en streams de cámara IP mediante la entrada de webcam o vídeo del script de inferencia.
- Baseline de investigación en detección: punto de partida reproducible con pesos versionados en el Hub para comparar nuevas técnicas de asignación o arquitecturas DETR.
- Preprocesado en pipelines de robótica o conducción autónoma: extracción de cajas de obstáculos por frame como entrada a módulos de planificación, con la ventaja de un checkpoint ligero (52,8 M parámetros en inferencia).

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| COCO 2017 val (val2017) | box AP | 52,6 |

No se han publicado en la información disponible otros resultados (AP50, AP75, AP small/medium/large, latencia o throughput) ni comparaciones oficiales con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del checkpoint (69,2 M parámetros, ~277 MB en fp32) y el backbone ResNet-50, se estima un consumo moderado, aunque no se documenta una cifra concreta.
- GPU recomendadas: no especificadas por el autor; el stack requiere PyTorch 1.11 y MMCV-full 1.5.0, compatibles con GPU NVIDIA de gama media y alta (por ejemplo, RTX 3090/4090, A100, H100), sin datos de rendimiento publicados.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de parámetros, pero no hay confirmación oficial ni cifras de VRAM.
- Opciones de despliegue: código del proyecto Co-DETR (fork `dronefreak/Co-DETR`) con MMDetection 2.25.3, MMCV-full 1.5.0 y PyTorch 1.11; no es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | COCO val box AP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Co-DINO R50 5scale 9enc (este) | 69,2 M (52,8 M inferencia) | Imagen, 5 escalas | 52,6 (declarado) | Desconocida | Hugging Face (espejo) |
| Co-DETR ViT-L (oficial) | No disponible | Imagen | No disponible en esta ficha | No disponible | Hugging Face (oficial) |
| DINO R50 (referencia de la familia) | No disponible | Imagen, multi-escala | No disponible en esta ficha | No disponible | Repos oficiales |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa rigurosa con alternativas; los valores de los modelos comparables no están documentados aquí.

## Limitaciones y advertencias

- Licencia no determinada: el uso comercial de los pesos no está claro y requiere contactar con los autores originales.
- Es un espejo no oficial: el mantenimiento, la integridad y la actualización dependen del usuario dronefreak, no de SenseTime.
- Solo detecta las 80 clases de COCO; no generaliza a categorías fuera de ese vocabulario sin reentrenamiento.
- Requiere el stack OpenMMLab 1.x y código de proyecto; no funciona con `transformers` ni con APIs estándar de inferencia.
- Riesgo de falsos positivos y negativos inherente a la detección, sin umbrales de confianza documentados en la model card.
- Posibles sesgos en los datos de entrenamiento de COCO (composición demográfica y geográfica del dataset), que pueden afectar al rendimiento en dominios distintos.
- El resultado de 52,6 AP está declarado por el autor y marcado como no verificado (`verified: false`).
- No apto para tareas de lenguaje, razonamiento o generación: cualquier uso en esos ámbitos es inadecuado.
- Sin garantías de soporte ni de corrección de errores por parte de los autores originales en esta distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/co-dino-5scale-9encoder-lsj-r50-1x-coco
- Paper Co-DETR (arXiv:2211.12860): https://arxiv.org/abs/2211.12860
- Paper COCO (arXiv:1405.0312): https://arxiv.org/abs/1405.0312
- Repositorio oficial Co-DETR: https://github.com/Sense-X/Co-DETR
- Fork mantenido por el autor del espejo: https://github.com/dronefreak/Co-DETR
- MMDetection 2.x: https://github.com/open-mmlab/mmdetection/tree/2.x
- Página de la tarea de detección de objetos en Hugging Face: https://huggingface.co/tasks/object-detection
