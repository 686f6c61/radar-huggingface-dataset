# Kosmo-Research/Kosmo-GFM

## Resumen

Kosmo-GFM es un modelo fundacional de geometría (geometry foundation model) desarrollado por Kosmo Research, orientado a la reconstrucción 3D multi-vista, la estimación de poses de cámara, el tracking de puntos y el scene flow a partir de imágenes y vídeos. Se distribuye como un conjunto de cuatro checkpoints PyTorch que comparten un backbone ViT-g (Vision Transformer gigante) y añaden cabezas específicas de tarea para profundidad, cámaras, correspondencias entre vistas y movimiento 3D dinámico.

El modelo resuelve el problema de obtener geometría y movimiento coherentes desde entradas visuales sin calibrar, algo crítico en pipelines de fotogrametría, robótica, realidad aumentada y generación de assets 3D. Su diseño modular permite elegir la configuración de inferencia según la tarea: GFM base (profundidad, cámaras y nubes de puntos), Camera Condition GFM (reconstrucción con poses conocidas), GFM 4D (geometría y movimiento entre frames) y GFM + MVLoMA (matching de imágenes mediante una cabeza adicional de 75,9 M de parámetros).

Con alrededor de 1,65 a 1,77 mil millones de parámetros según la configuración, licencia Apache 2.0 y un repositorio de 20,6 GB con los pesos, Kosmo-GFM se posiciona como una alternativa abierta y "production-ready" a los modelos propietarios de reconstrucción 3D, aunque su adopción actual es todavía limitada (156 descargas y 2 likes en Hugging Face en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-g) con codificador multi-vista compartido y decodificadores específicos por tarea |
| Parametros totales | 1,66B (GFM), 1,77B (Camera Condition GFM), 1,65B (GFM 4D), 1,73B (GFM + MVLoMA, incluye cabeza de matching de 75,9M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo opera sobre conjuntos de imágenes o frames; no se especifica un límite numérico de vistas) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precisión original; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | en (etiqueta de idioma de la model card; el modelo es de visión, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pth` (`gfm_3d.pth`, `gfm_3d_camera_cond.pth`, `gfm_4d.pth`, `mvloma.pth`); exportación opcional a PLY/GLB |

## Arquitectura y entrenamiento

Kosmo-GFM se basa en un backbone ViT-g compartido entre todas las variantes, sobre el que se montan decodificadores especializados: uno de profundidad, uno de estimación de parámetros de cámara, uno de correspondencias entre vistas y uno de movimiento 3D dinámico. La variante Camera Condition GFM acepta extrínsecos e intrínsecos de cámara como entrada (en convención OpenCV world-to-camera, o c2w mediante flag) para reconstrucción a escala de pose. La variante GFM 4D añade predicción de movimiento entre frames para evaluación de Dynamic Points y Scene Flow, y MVLoMA incorpora una cabeza de matching de 75,9 M de parámetros que reutiliza el codificador de GFM.

La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineamiento como RLHF o DPO (poco habituales en modelos de visión geométrica). Tampoco se documentan innovaciones como decodificación especulativa o attention lineal. El informe técnico está referenciado en arXiv (2611.16840), pero su contenido no forma parte de la información proporcionada. El repositorio incluye scripts de inferencia independientes (`tools/infer_3d.py`, `tools/infer_3d_camera_cond.py`, `tools/infer_4d.py`, `tools/infer_3d_with_mvloma.py`), pero no los pipelines completos de PoseEngine ni Gaussian Splatting descritos en el informe.

## Capacidades

- Predicción de mapas de profundidad con confianza asociada a partir de una o varias imágenes.
- Estimación de parámetros de cámara (extrínsecos e intrínsecos) sin calibración previa.
- Reconstrucción de nubes de puntos 3D y exportación a formatos PLY y GLB.
- Reconstrucción condicionada por poses conocidas (Camera Condition GFM) a escala de pose.
- Predicción de movimiento 3D dinámico y scene flow entre frames (GFM 4D).
- Correspondencias entre vistas y matching de imágenes mediante la cabeza MVLoMA.
- Procesamiento de imágenes sueltas y de secuencias de vídeo (frames).
- Control de memoria en decodificación de queries mediante `--chunk-size` en la variante 4D.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, tool calling ni agentes; es un modelo puramente visual-geométrico.

## Casos de uso

- Fotogrametría automatizada: a partir de un conjunto de fotos de un objeto o escena, GFM estima cámaras, profundidad y nube de puntos sin necesidad de calibración manual, sustituyendo parte del pipeline clásico de Structure-from-Motion.
- Digitalización de interiores para arquitectura: el modelo reconstruye geometría multi-vista y exporta a PLY/GLB, lo que permite integrar los resultados directamente en herramientas de modelado o visores 3D.
- Robótica móvil y navegación: la estimación de poses de cámara y profundidad por frame alimenta módulos de odometría visual y mapeo, con la ventaja de funcionar sobre imágenes sin calibrar.
- Realidad aumentada: la reconstrucción condicionada por poses (Camera Condition GFM) permite anclar objetos virtuales de forma coherente cuando se dispone de la pose del dispositivo.
- Análisis de movimiento en vídeo: GFM 4D predice scene flow y puntos dinámicos, útil para seguimiento de objetos, análisis deportivo o vigilancia con reconstrucción 3D del movimiento.
- Matching de imágenes para pipelines de registro: la cabeza MVLoMA permite emparejar imágenes entre vistas para tareas de registro, búsqueda visual o verificación de solapamiento en datasets de captura.
- Generación de assets para motores 3D: la exportación a GLB facilita llevar reconstrucciones a motores de juego o entornos de simulación sin post-procesado adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,65-1,77B parámetros en precisión FP32 los pesos ocupan en torno a 6,6-7,1 GB, y en FP16 alrededor de 3,3-3,5 GB, a lo que hay que sumar memoria de activaciones para múltiples vistas.
- GPU recomendadas: no se especifican modelos concretos; la model card solo indica que se requiere una GPU CUDA.
- Cabe en GPU de consumo: previsiblemente sí en GPUs con 12-24 GB de VRAM (por ejemplo, RTX 3090/4090) en precisión reducida, aunque el número de vistas procesadas simultáneamente condiciona el consumo; no confirmado por el autor.
- Opciones de despliegue: scripts de inferencia PyTorch del repositorio oficial; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kosmo-GFM | 1,65-1,77B | conjuntos de imágenes o frames | profundidad, cámaras, nubes de puntos, 4D, matching | Apache 2.0 | Hugging Face y GitHub |
| DUSt3R | no disponible en la informacion | pares de imágenes | reconstrucción 3D densa, poses | no disponible en la informacion | no disponible en la informacion |
| VGGT | no disponible en la informacion | múltiples vistas | cámaras, profundidad, nubes de puntos | no disponible en la informacion | no disponible en la informacion |

No se dispone de datos verificados en la información proporcionada para establecer comparaciones cuantitativas con alternativas concretas; la tabla anterior solo recoge categorías generales y debe contrastarse con las fichas oficiales de cada modelo.

## Limitaciones y advertencias

- La model card solo declara soporte de inglés como idioma, si bien al ser un modelo visual el idioma afecta únicamente a la documentación y a posibles metadatos.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado con datos visuales no especificados, puede heredar sesgos de los datasets de captura (iluminación, geografía, tipos de escena).
- Riesgo de alucinación geométrica: en regiones con poca textura, oclusiones o reflexiones, la profundidad y las correspondencias pueden ser incorrectas; la confianza de profundidad debe usarse para filtrar.
- El modelo no incluye los pipelines completos de PoseEngine ni Gaussian Splatting del informe técnico, por lo que su uso en producción requiere implementar partes del sistema por cuenta propia.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (no documentados) ante posibles restricciones de redistribución.
- El número de descargas y likes es muy bajo, lo que sugiere poca validación comunitaria; conviene evaluar el modelo en el dominio propio antes de adoptarlo.
- Requiere GPU CUDA y Python 3.10+; no hay soporte documentado para CPU ni para cuantizaciones de bajo bit.
- El repositorio de 20,6 GB implica un coste de almacenamiento y descarga considerable.

## Enlaces

- Hugging Face: https://huggingface.co/Kosmo-Research/Kosmo-GFM
- Informe técnico (arXiv): https://arxiv.org/abs/2611.16840
- Página del proyecto: https://kosmoresearch.github.io/Kosmo-GFM/
- Código: https://github.com/KosmoResearch/Kosmo-GFM
- Checkpoints: https://huggingface.co/KosmoResearch/Kosmo-GFM/tree/main
- Guía de descarga de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/download
