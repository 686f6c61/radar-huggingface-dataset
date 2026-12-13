# fastforks/depthsplat

## Resumen

DepthSplat es un modelo de reconstrucción 3D feed-forward desarrollado por Xu et al. (2025) y empaquetado para su uso por el proyecto fastforks. Toma varias imágenes de una misma escena, con o sin poses de cámara conocidas, y predice mapas de profundidad por vista junto con una representación de Gaussian splatting 3D de la escena completa. Combina un volumen de coste multi-vista basado en un transformer UniMatch con una rama monocular DINOv2 ViT-S, y añade una cabeza gaussiana que emite una gaussiana por píxel (opacidad, escala, rotación y armónicos esféricos de grado 2) en el sistema de coordenadas del mundo.

El repositorio de Hugging Face es solo una model card: no aloja pesos. fastforks descarga los pesos de los autores desde sus repositorios originales y los verifica contra el SHA-256 registrado. La única variante empaquetada es `depthsplat-small-re10k`, entrenada sobre RealEstate10K, con licencia MIT tanto en código como en pesos, lo que permite uso comercial. Las variantes Base y Large no se ofrecen porque dependen de Depth Anything V2 Base/Large, con licencia CC-BY-NC-4.0.

La relevancia actual del modelo reside en su planteamiento feed-forward: no requiere optimización por escena ni renderizador en el forward pass, y puede ejecutarse en una GPU de consumo (RTX 5060 Ti de 16 GB) incluso con entradas de hasta 3000x4000 píxeles. Está marcado como experimental y orientado a investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: volumen de coste multi-vista (UniMatch, 2D U-Net) + rama monocular DINOv2 ViT-S + upsampler DPT + cabeza gaussiana |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión multi-vista; acepta cualquier H x W >= 1) |
| Tipos de cuantizacion | fp32, fp16; soporte de torch.compile y TensorRT (fp16) |
| Idiomas soportados | no aplica (modelo de imagen a 3D) |
| Licencia | MIT (código y pesos de la variante Small); datos de entrenamiento RealEstate10K con uso de investigación |
| Formato de pesos | `.pth` (PyTorch); salida de escena en `.ply` |

## Arquitectura y entrenamiento

DepthSplat sigue un diseño feed-forward para estereoscopía multi-vista. Un transformer UniMatch construye un volumen de coste a partir de las vistas de entrada, que se fusiona con características monocolulares extraídas por un ViT-S de DINOv2. Un upsampler DPT refina las características a resolución completa y una cabeza gaussiana predice, por cada píxel, una gaussiana 3D con opacidad, escala, rotación y coeficientes de armónicos esféricos de grado 2. El modelo no incluye renderizador en el forward pass: emite directamente `depth`, `confidence` y `gaussians`, y permite guardar la escena como `scene.ply`.

La variante empaquetada se entrena sobre RealEstate10K (trayectorias de cámara de vídeos inmobiliarios de YouTube, con poses obtenidas mediante ORB-SLAM) y parte de una inicialización de la rama monocular con Depth Anything V2 Small (Apache-2.0). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. La innovación principal es la predicción conjunta de profundidad y gaussianas 3D en un único paso, con soporte para cámaras calibradas y no calibradas.

## Capacidades

- Reconstrucción 3D multi-vista feed-forward a partir de varias imágenes de una misma escena.
- Predicción de mapas de profundidad por vista, con mapa de confianza asociado.
- Estimación de poses de cámara cuando las imágenes no vienen calibradas.
- Generación de representaciones Gaussian splatting 3D (una gaussiana por píxel) exportables a `.ply`.
- Predicción de nubes de puntos 3D en el sistema de coordenadas del mundo.
- Funcionamiento con entradas de tamaño arbitrario (cualquier H x W >= 1), redimensionadas o rellenadas internamente.
- Ejecución en backend `portable` y backend `kernels` (kernels CUDA optimizados).
- Soporte de `torch.compile` y exportación a TensorRT para acelerar la inferencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de texto o audio: es un modelo puramente viso-espacial.

## Casos de uso

- Reconstrucción 3D de interiores a partir de vídeo inmobiliario: dado un conjunto de fotogramas de una vivienda, el modelo genera mapas de profundidad y una escena gaussiana exportable a `.ply` para visualización o medición aproximada, aprovechando su entrenamiento específico sobre RealEstate10K.
- Digitalización de objetos para impresión 3D o catalogación: con varias fotografías de un objeto desde ángulos distintos, se obtiene una nube de puntos y una representación gaussiana que puede procesarse en herramientas de malla.
- Generación de activos para motores gráficos: la salida de Gaussian splatting permite poblar escenas de realidad virtual o videojuegos con representaciones volumétricas ligeras, sin necesidad de un renderizador adicional en el pipeline del modelo.
- Aumento de datos sintéticos para percepción: al predecir profundidad y cámaras sobre imágenes no calibradas, puede usarse para anotar automáticamente datasets de robótica o conducción en entornos controlados.
- Inspección y metrología aproximada en interiores: con cámaras calibradas, el modelo reporta error en milímetros (MAE de 65,34 mm en DTU con el backend `kernels`), útil para estimaciones de distancias en escenas de interior.
- Prototipado rápido de pipelines de fotogrametría: al ser feed-forward y caber en una GPU de consumo, permite iterar sobre capturas sin la optimización por escena que exigen métodos como NeRF o Gaussian splatting clásico.
- Preprocesado para modelos de renderizado o edición 3D: la profundidad y las gaussianas predichas pueden alimentar etapas posteriores de reconstrucción densa, segmentación 3D o edición de escenas.

## Benchmarks y rendimiento

Precisión en el dataset público DTU (recortes 640x512, 7 vistas fuente, AbsRel / delta1 % / MAE mm):

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `depthsplat-small-re10k` | 0,0992 / 98,72 / 66,52 | 0,0974 / 98,69 / 65,37 | 0,0974 / 98,70 / 65,36 | 0,0992 / 98,72 / 66,52 | 0,0974 / 98,69 / 65,34 |

Velocidad y memoria en entrada sintética 336x518 (RTX 5060 Ti 16 GB):

| Variante | Original fp32 | Original | Portable | Kernels | Aceleración kernels vs original | Aceleración kernels vs portable | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|---|---|
| `depthsplat-small-re10k` | – | 126 ms | 122 ms | 91,4 ms | 1,4x | 1,3x | 764 / 854 | 766 / 844 |

Arranque y primera llamada (336x518):

| Variante | Carga original | Carga portable | Carga kernels | Primera llamada original | Primera llamada portable | Primera llamada kernels |
|---|---|---|---|---|---|---|
| `depthsplat-small-re10k` | 1,83 s | 0,22 s | 1,47 s | 2,97 s | 0,97 s | 0,71 s |

Aceleración con `torch.compile` y TensorRT (336x518):

| Variante | Portable | torch.compile | TensorRT fp16 | Kernels | Preparación compile | Construcción ONNX + engine |
|---|---|---|---|---|---|---|
| `depthsplat-small-re10k` | 122 ms | 82,2 ms | 86,4 ms | 91,4 ms | 80,0 s | 224 s |

## Requisitos de hardware

- VRAM estimada: 764 MiB asignados (854 reservados) con el backend portable a 336x518 en fp16; hasta 7,4 GiB asignados (8,6 reservados) con entradas de 3000x4000.
- GPU recomendadas: RTX 5060 Ti 16 GB (plataforma de referencia de los benchmarks), A100, H100 para cargas por lotes o resoluciones muy altas.
- Cabe en GPU de consumo: sí, verificado en RTX 5060 Ti 16 GB con entradas de hasta 3000x4000 en fp16.
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels` (kernels CUDA propios), `torch.compile` y TensorRT. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia: 91,4 ms con kernels y 122 ms con portable a 336x518; 82,2 ms con `torch.compile`.
- Throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Licencia | Pesos disponibles | Uso comercial |
|---|---|---|---|---|---|
| DepthSplat (Small, fastforks) | Feed-forward multi-vista + Gaussian splatting | Volumen de coste UniMatch + monocular DINOv2 + cabeza gaussiana | MIT | Sí (vía autores) | Sí |
| DepthSplat Base / Large | Feed-forward multi-vista + Gaussian splatting | Igual, con Depth Anything V2 Base/Large | CC-BY-NC-4.0 (rama monocular) | Sí (autores) | No |
| PatchMatchNet | MVS clásico | PatchMatch iterativo | no disponible | no disponible | no disponible |
| MVSAnywhere | MVS feed-forward | no disponible | no disponible | no disponible | no disponible |

Los benchmarks de DTU de la model card incluyen referencias a PatchMatchNet y MVSAnywhere como métodos de comparación, pero no se aportan sus cifras en la información disponible.

## Limitaciones y advertencias

- Modelo marcado como experimental y orientado a investigación; no se recomienda para producción crítica sin validación adicional.
- Solo se ofrece la variante Small entrenada en RealEstate10K; las variantes Base y Large no están disponibles por sus licencias CC-BY-NC-4.0.
- Los datos de entrenamiento (RealEstate10K) tienen uso de investigación según su release original; conviene revisar los términos antes de usos distintos.
- No incluye renderizador: la salida es profundidad, confianza y gaussianas, no imágenes renderizadas.
- No soporta texto, tool calling ni agentes; cualquier uso conversacional o de razonamiento queda fuera de su alcance.
- Riesgo de alucinación geométrica en escenas con poca textura, superficies reflectantes o iluminación no vista en entrenamiento; no se documentan sesgos específicos más allá de los derivados del dataset.
- La precisión en DTU (MAE de ~65 mm con cámaras calibradas) limita su uso en metrología de precisión.
- El backend `kernels` requiere compilación y hardware CUDA compatible (sm_120 en los benchmarks); el backend `portable` es más lento pero más portable.
- No se han publicado en la información disponible datos sobre sesgos demográficos, geográficos o culturales.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/depthsplat
- Pesos de los autores: https://huggingface.co/haofeixu/depthsplat
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de DepthSplat: https://github.com/cvg/depthsplat (commit `2dad25a`)
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Definición de variantes: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/multiview/models/depthsplat/card.toml
- Licencia del código original: https://github.com/cvg/depthsplat/blob/2dad25a7b9ba7c5537aba08463ef88d8511a06be/LICENSE
- Model zoo original: https://github.com/cvg/depthsplat/blob/2dad25a7b9ba7c5537aba08463ef88d8511a06be/MODEL_ZOO.md
