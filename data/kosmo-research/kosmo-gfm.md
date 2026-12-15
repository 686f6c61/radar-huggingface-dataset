# Kosmo-Research/Kosmo-GFM

## Resumen

Kosmo-GFM es un modelo fundacional de geometría (geometry foundation model) desarrollado por Kosmo Research, orientado a reconstrucción multi-vista, estimación de pose de cámara, profundidad, correspondencias entre vistas y seguimiento de puntos 3D dinámicos a partir de imágenes y vídeos. A diferencia de los modelos de lenguaje, su pipeline es `image-to-3d` y su propósito es extraer estructura geométrica y movimiento de escenas reales.

La familia se compone de cuatro configuraciones de inferencia construidas sobre un backbone ViT-g compartido: GFM (1,66B parámetros, profundidad, cámaras y nubes de puntos), Camera Condition GFM (1,77B, versión con escala de pose de cámara que acepta extrínsecos e intrínsecos), GFM 4D (1,65B, geometría y movimiento entre fotogramas) y GFM + MVLoMA (1,73B, añade una cabeza de matching de 75,9M parámetros). El repositorio ocupa 20,6 GB y se distribuye como checkpoints PyTorch (`.pth`), no como pesos safetensors ni GGUF.

Es relevante porque unifica en un único encoder multi-vista tareas que tradicionalmente se resuelven con modelos separados (depth, pose, matching, scene flow), y porque su orientación "production-ready" apunta a pipelines de captura 3D, datos sintéticos para simulación y reconstrucción de escenas dinámicas. La licencia CC BY-NC 4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT-g (encoder multi-vista compartido con decodificadores específicos de tarea) |
| Parametros totales | 1,66B (GFM) / 1,77B (Camera Condition GFM) / 1,65B (GFM 4D) / 1,73B (GFM + MVLoMA, incluye cabeza de matching de 75,9M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imágenes/fotogramas, no texto) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precisión completa; no se documentan versiones cuantizadas) |
| Idiomas soportados | en (etiqueta de idioma del repositorio; el modelo no procesa texto) |
| Licencia | CC BY-NC 4.0 (uso no comercial) |
| Formato de pesos | PyTorch `.pth` (`gfm_3d.pth`, `gfm_3d_camera_cond.pth`, `gfm_4d.pth`, `mvloma.pth`); manifiesto `config.json` propio, no compatible con `AutoModel` de Transformers |

## Arquitectura y entrenamiento

Kosmo-GFM se basa en un encoder ViT-g multi-vista compartido que produce representaciones geométricas a partir de un conjunto de imágenes o fotogramas de vídeo. Sobre ese encoder se acoplan decodificadores específicos: uno de profundidad y cámaras (GFM), uno que acepta condicionamiento de cámara con extrínsecos e intrínsecos (Camera Condition GFM, versión "Camera-pose scale"), uno de movimiento entre fotogramas (GFM 4D) y una cabeza de matching de 75,9M parámetros (MVLoMA) que reutiliza el encoder de GFM. El modelo predice parámetros de cámara, profundidad, correspondencias entre vistas y puntos 3D dinámicos.

No se han publicado en la información disponible detalles sobre el número de tokens o imágenes de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO (no aplicables en un modelo de visión). El informe técnico está referenciado como arXiv:2611.16840, pero su contenido no está incluido en la información proporcionada. Tampoco se documentan innovaciones concretas como decodificación especulativa o atención lineal. Sí se indica que los pipelines completos PoseEngine y Gaussian Splatting descritos en el informe técnico no están incluidos en el repositorio de código.

## Capacidades

- Estimación de profundidad a partir de imágenes o fotogramas.
- Estimación de parámetros de cámara (pose) en configuraciones sin condicionamiento y con condicionamiento de cámara (extrínsecos e intrínsecos).
- Reconstrucción multi-vista y generación de nubes de puntos 3D.
- Correspondencias entre vistas y matching de imágenes mediante la cabeza MVLoMA.
- Predicción de movimiento 4D (puntos dinámicos y scene flow) con GFM 4D.
- Exportación de resultados a `.npz`, con exportación opcional a PLY/GLB mediante dependencias adicionales.
- Procesamiento de vídeo por fotogramas con control de memoria mediante `--chunk-size`.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo puramente geométrico/visual.

## Casos de uso

- Reconstrucción 3D de escenas estáticas: a partir de un conjunto de imágenes de un espacio, GFM estima cámaras, profundidad y nubes de puntos, adecuado para digitalización de interiores, patrimonio o inventario de espacios.
- Generación de datos 3D para simulación: el pipeline produce geometría y pose listas para exportar a PLY/GLB, útil para crear entornos "sim-ready" en robótica o conducción autónoma.
- Reconstrucción con poses conocidas: Camera Condition GFM acepta extrínsecos e intrínsecos, por lo que se puede integrar en flujos donde la calibración de cámara ya existe (por ejemplo, capturas con rigs calibrados) para obtener profundidad y nubes de puntos consistentes.
- Análisis de escenas dinámicas: GFM 4D predice movimiento entre fotogramas, aplicable a seguimiento de objetos en vídeo, análisis de flujo de escena o captura de movimiento de personas y vehículos.
- Matching de imágenes y registro entre vistas: la cabeza MVLoMA permite emparejar puntos entre imágenes, útil para alineación de capturas, búsqueda visual o registro de nubes de puntos.
- Preprocesado para pipelines de Gaussian Splatting: aunque el pipeline completo no se incluye, las poses y profundidades estimadas pueden alimentar herramientas externas de reconstrucción radiativa.
- Evaluación de investigación en geometría: el modelo sirve como baseline para tareas de depth, pose, matching y scene flow en entornos académicos (uso no comercial).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Requiere Python 3.10+ y una GPU CUDA; el repositorio no documenta ejecución en CPU.
- VRAM estimada: no disponible de forma explícita. Con checkpoints de ~1,65-1,77B parámetros en precisión completa (FP32), el peso ronda los 6,6-7 GB por checkpoint; en FP16/BF16 sería aproximadamente la mitad. La memoria real de inferencia depende del número de vistas y de la resolución, y puede reducirse con `--chunk-size` en GFM 4D.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño de modelo, cabría esperar funcionamiento en GPUs de consumo de gama alta (por ejemplo, RTX 4090 con 24 GB) y en GPUs de datacenter (A100, H100), pero no hay confirmación oficial.
- Opciones de despliegue: scripts de inferencia propios del repositorio (`tools/infer_3d.py`, `tools/infer_3d_camera_cond.py`, `tools/infer_4d.py`, `tools/infer_3d_with_mvloma.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de la misma categoría (geometry foundation models multi-vista). No disponible.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohíbe el uso comercial de los checkpoints publicados; cualquier despliegue en producción comercial requeriría una licencia adicional de Kosmo Research.
- El repositorio no incluye los pipelines completos PoseEngine y Gaussian Splatting descritos en el informe técnico; solo se ofrece inferencia standalone de GFM, Camera Condition GFM, GFM 4D y MVLoMA.
- Los checkpoints son archivos PyTorch `.pth` cargados por scripts propios; `config.json` es un manifiesto de checkpoints y no es compatible con `AutoModel` de Transformers, lo que limita la integración con ecosistemas estándar.
- El modelo está etiquetado únicamente para inglés y no procesa texto; no debe esperarse soporte multilingüe ni capacidades de lenguaje.
- No se documentan sesgos, tasas de alucinación geométrica ni límites de resolución o número de vistas en la información disponible.
- Requiere GPU CUDA; no se documenta soporte para CPU ni para aceleradores alternativos.
- El tamaño del repositorio (20,6 GB) implica una descarga considerable si se quieren todos los checkpoints; es posible descargar subconjuntos mediante `selected_models`.

## Enlaces

- Hugging Face: https://huggingface.co/Kosmo-Research/Kosmo-GFM
- Informe técnico: https://arxiv.org/abs/2611.16840
- Página del proyecto: https://kosmoresearch.github.io/Kosmo-GFM/
- Código: https://github.com/KosmoResearch/Kosmo-GFM
- Checkpoints: https://huggingface.co/KosmoResearch/Kosmo-GFM/tree/main
- Guía de descarga de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/download
- Sitio de Kosmo (3D World Data Engine): https://www.kosmoai.com/
