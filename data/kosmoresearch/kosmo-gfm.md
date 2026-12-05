# KosmoResearch/Kosmo-GFM

## Resumen

Kosmo-GFM es un modelo fundacional de geometría (geometry foundation model) desarrollado por Kosmo Research, orientado a tareas de visión por computador 3D: reconstrucción multi-vista, estimación de pose de cámara, seguimiento de puntos, scene flow y emparejamiento de imágenes. A diferencia de los modelos de lenguaje, su entrada son imágenes o fotogramas de vídeo y su salida son parámetros de cámara, mapas de profundidad, correspondencias entre vistas y nubes de puntos 3D.

El modelo se construye sobre un backbone ViT-g compartido (aproximadamente 1.66B de parámetros en la configuración base) del que cuelgan decodificadores específicos por tarea para geometría, movimiento y matching. La familia incluye cuatro configuraciones de inferencia: GFM (profundidad, cámaras y nubes de puntos), Camera Condition GFM (reconstrucción con poses conocidas), GFM 4D (geometría y movimiento entre fotogramas) y GFM + MVLoMA (emparejamiento de imágenes mediante una cabeza adicional de 75.9M de parámetros).

Es relevante porque empaqueta en un único backbone varias capacidades que tradicionalmente requerían pipelines separados (SfM, MVS, optical flow, image matching), con licencia Apache 2.0 y checkpoints públicos en formato PyTorch. El repositorio pesa 20.6 GB e incluye los cuatro checkpoints, aunque los pipelines completos de PoseEngine y Gaussian Splatting descritos en el informe técnico no se distribuyen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer ViT-g con codificador multi-vista compartido y decodificadores específicos por tarea |
| Parámetros totales | 1.66B (GFM), 1.77B (Camera Condition GFM), 1.65B (GFM 4D), 1.73B (GFM + MVLoMA) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; no aplica ventana de tokens de texto) |
| Tipos de cuantización | no disponible (checkpoints PyTorch en precisión original) |
| Idiomas soportados | en (etiqueta de idioma de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pth): gfm_3d.pth, gfm_3d_camera_cond.pth, gfm_4d.pth, mvloma.pth |

## Arquitectura y entrenamiento

Kosmo-GFM emplea un backbone Vision Transformer de escala ViT-g como codificador multi-vista compartido. Sobre esa representación común se montan decodificadores especializados: uno de geometría (profundidad, parámetros de cámara y nubes de puntos), uno de movimiento 4D (puntos dinámicos y scene flow entre fotogramas) y una cabeza de emparejamiento MVLoMA de 75.9M de parámetros que reutiliza el codificador de GFM. La variante Camera Condition GFM acepta extrínsecos e intrínsecos de cámara como entrada, lo que permite reconstruir a escala de pose cuando se dispone de calibración.

La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o preferencias (no aplicables en un modelo de geometría). Tampoco se especifican innovaciones como decodificación especulativa o atención lineal. El informe técnico (arXiv:2611.16840) es la referencia indicada para los detalles de entrenamiento, pero su contenido no está incluido en la información disponible.

## Capacidades

- Estimación de profundidad por imagen y multi-vista.
- Estimación de parámetros de cámara (pose e intrínsecos) a partir de imágenes.
- Reconstrucción de nubes de puntos 3D y exportación a NPZ, PLY y GLB (estas dos últimas con dependencias opcionales).
- Reconstrucción con poses conocidas mediante Camera Condition GFM (extrínsecos en convención OpenCV world-to-camera o c2w, intrínsecos a resolución original).
- Movimiento 4D: puntos dinámicos y scene flow entre fotogramas con GFM 4D.
- Emparejamiento de imágenes denso mediante la cabeza MVLoMA.
- Seguimiento de puntos y correspondencias entre vistas.
- Procesamiento por fragmentos (chunk-size) para controlar el uso de memoria en la decodificación de consultas.
- No dispone de tool calling, razonamiento multi-paso en lenguaje natural ni capacidades de texto; es un modelo puramente visual-geométrico.

## Casos de uso

- Reconstrucción 3D de escenas estáticas a partir de conjuntos de fotos: ejecutando `tools/infer_3d.py` sobre un directorio de imágenes se obtienen profundidad, cámaras y nube de puntos en `predictions.npz`, útil para fotogrametría ligera sin pipeline SfM completo.
- Digitalización de interiores y arquitectura: la estimación conjunta de pose y profundidad multi-vista permite generar mallas o nubes exportables a PLY/GLB para visores y motores 3D.
- Reconstrucción con calibración conocida: en robótica o captura con rigs calibrados, Camera Condition GFM aprovecha extrínsecos e intrínsecos para reconstruir a escala de pose, reduciendo ambigüedad métrica.
- Análisis de movimiento en vídeo: GFM 4D predice scene flow y puntos dinámicos entre fotogramas, aplicable a seguimiento de objetos en secuencias y análisis de escenas con movimiento.
- Emparejamiento de imágenes para localización visual: la cabeza MVLoMA permite correspondencias densas entre pares de imágenes, base para relocalización, SLAM visual o verificación de pares.
- Generación de datos sintéticos y aumento de dataset: las nubes de puntos y profundidades estimadas pueden alimentar pipelines de Gaussian Splatting o entrenamiento de otros modelos geométricos.
- Preprocesado para pipelines de NeRF/Gaussian Splatting: las poses y profundidades de GFM sirven como inicialización para optimización posterior, aunque el pipeline completo de Splatting no se incluye en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con checkpoints de ~1.65-1.77B parámetros en precisión original, se requiere una GPU con memoria suficiente para cargar el backbone ViT-g y los decodificadores. El repositorio completo ocupa 20.6 GB, pero el peso por checkpoint individual es menor.
- GPU recomendadas: el repositorio exige una GPU CUDA; por el tamaño del backbone, se espera que funcione en GPUs de gama alta (A100, H100) y probablemente en RTX 4090 con margen, aunque no se confirma en la información disponible.
- ¿Cabe en GPU de consumo? No confirmado; la model card solo indica "CUDA GPU" sin especificar VRAM mínima.
- Opciones de despliegue: scripts de inferencia propios del repositorio (`tools/infer_3d.py`, `tools/infer_3d_camera_cond.py`, `tools/infer_4d.py`, `tools/infer_3d_with_mvloma.py`) con PyTorch 3.10+ y torchvision. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de geometría (por ejemplo, DUSt3R, MASt3R, VGGT u otros), ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo visual, puede heredar sesgos de los datasets de entrenamiento (no especificados).
- Riesgo de alucinación geométrica: como todo modelo de reconstrucción, puede producir profundidades o poses plausibles pero incorrectas en regiones con poca textura, oclusiones o iluminación adversa.
- El idioma declarado es únicamente inglés; no se documenta soporte multilingüe (poco relevante en un modelo sin capacidades de texto).
- Los pipelines completos de PoseEngine y Gaussian Splatting descritos en el informe técnico no están incluidos en el repositorio; solo se distribuye inferencia standalone.
- `config.json` es un manifiesto de checkpoints, no una configuración de Transformers `AutoModel`; no es compatible con el ecosistema Transformers estándar.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las dependencias opcionales (PLY/GLB) y los términos de los datasets de entrenamiento, no detallados.
- Requiere GPU CUDA y Python 3.10+; no se documenta soporte CPU.
- El número de descargas (156) y likes (2) es bajo, lo que sugiere poca validación comunitaria hasta la fecha.

## Enlaces

- Hugging Face: https://huggingface.co/KosmoResearch/Kosmo-GFM
- Informe técnico: https://arxiv.org/abs/2611.16840
- Proyecto: https://kosmoresearch.github.io/Kosmo-GFM/
- Código: https://github.com/KosmoResearch/Kosmo-GFM
- Checkpoints: https://huggingface.co/KosmoResearch/Kosmo-GFM/tree/main
- Guía de descarga de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/download
