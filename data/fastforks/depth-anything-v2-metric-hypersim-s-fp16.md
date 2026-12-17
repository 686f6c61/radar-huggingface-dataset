# fastforks/depth-anything-v2-metric-hypersim-s-fp16

## Resumen

`fastforks/depth-anything-v2-metric-hypersim-s-fp16` es una conversión a precisión mixta FP16/FP32 del modelo Depth Anything V2 en su variante Small con cabezal métrico entrenado sobre el dataset Hypersim, originalmente publicado por Lihe Yang et al. (Depth Anything). El modelo resuelve el problema de estimación de profundidad monocular métrica: dada una imagen RGB, predice un mapa de profundidad con distancias reales en metros, no solo orden relativo. La conversión la realiza el proyecto FastForks y no implica reentrenamiento alguno: los pesos son los del checkpoint original (`depth_anything_v2_metric_hypersim_vits.pth`) reformateados a safetensors con selección de capas en FP32.

La relevancia de esta copia es puramente operativa: reduce el tamaño del checkpoint de 99,22 MB a 68,49 MB (un 31 % menos) manteniendo salidas idénticas al original en las pruebas del autor, lo que facilita el almacenamiento y la transferencia de pesos en pipelines de visión por computador. La arquitectura subyacente es un backbone ViT-Small (Depth Anything V2 Small) con un cabezal de profundidad denso, y la licencia es Apache-2.0 tanto para los pesos como para las herramientas de conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT-Small (Depth Anything V2) con cabezal de profundidad denso |
| Parametros totales | no disponible (checkpoint original de 99,22 MB en FP32; 68,49 MB en esta copia mixta FP16/FP32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16 mixto con capas seleccionadas en FP32 (capa de salida y proyecciones de atención/MLP de los bloques del transformer) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP16/FP32 mixto) |

## Arquitectura y entrenamiento

El modelo base es Depth Anything V2 Metric Hypersim Small, un estimador de profundidad monocular de la familia Depth Anything V2. Utiliza un backbone de Vision Transformer de tamaño Small (ViT-S) y un cabezal de predicción de profundidad denso que produce un mapa métrico en metros. El entrenamiento original de Depth Anything V2 combina datos sintéticos de alta calidad (entre ellos Hypersim para la variante métrica) con pseudoetiquetado a gran escala sobre imágenes reales; en esta variante concreta, el ajuste métrico se realiza sobre Hypersim, de ahí el sufijo del nombre.

Esta copia de FastForks no modifica la arquitectura ni el entrenamiento: aplica una conversión de formato y precisión. El script `convert_fp16.py` pasa la mayoría de tensores a FP16 pero conserva en FP32 la capa de salida (`depth_head.scratch.output_conv2.2`) y las proyecciones `attn.proj` y `mlp.fc2` de los 12 bloques del transformer (`pretrained.blocks.0` a `pretrained.blocks.11`), 25 prefijos en total, para evitar degradación numérica en las capas más sensibles. Según el autor, la conversión preserva los 215 tensores del modo portable y los 264 del modo kernels, y produce tensores de salida, salidas golden y resultados DAVIS idénticos al checkpoint original cargado en CUDA FP16 sobre una RTX 5060 Ti. No se declara ninguna mejora de velocidad de inferencia.

## Capacidades

- Estimación de profundidad monocular métrica: predice distancias en metros a partir de una sola imagen RGB.
- Salida densa por píxel (mapa de profundidad), adecuada para reconstrucción 3D, navegación y análisis de escenas.
- Funciona con imágenes de escena interior y exterior gracias al entrenamiento sobre Hypersim y datos mixtos de Depth Anything V2.
- No incluye generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de visión.
- No dispone de modo thinking ni de procesamiento de audio.
- Compatible con el ecosistema FastForks para carga automática de esta copia en inferencia CUDA en media precisión.

## Casos de uso

- Reconstrucción 3D y nubes de puntos: a partir del mapa de profundidad métrico se pueden proyectar píxeles a coordenadas 3D reales usando la intrinsics de la cámara, útil en escaneo de interiores y modelado de espacios.
- Robótica móvil y navegación: un robot con una sola cámara RGB puede estimar distancias a obstáculos en metros para planificación de trayectorias y evitación de colisiones, sin necesidad de sensores LiDAR.
- Realidad aumentada: inserción de objetos virtuales con escala y oclusión correctas al conocer la profundidad métrica de la escena capturada por la cámara del dispositivo.
- Control de calidad industrial: medición aproximada de distancias y volúmenes en líneas de producción mediante cámaras monocolor, sustituyendo sistemas de visión estéreo más costosos.
- Generación de datos para entrenamiento: uso del modelo como profesor para pseudoetiquetar profundidad métrica en imágenes nuevas y ampliar datasets de otros modelos de percepción.
- Edición fotográfica y efectos de desenfoque: separación de primer plano y fondo basada en profundidad real para bokeh sintético y composición por capas.
- Análisis de escenas en video: procesamiento cuadro a cuadro para extraer mapas de profundidad consistentes en aplicaciones de vigilancia, conducción asistida o análisis de espacios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta validaciones de equivalencia numérica frente al checkpoint original (tensores, salidas golden y muestras DAVIS en RTX 5060 Ti), sin métricas de precisión como AbsRel, RMSE o delta thresholds.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 para el modelo en sí; el consumo real depende de la resolución de la imagen de entrada y del tamaño de los mapas de activación intermedios (habitualmente 1-4 GB en total con imágenes de alta resolución).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y al menos 4 GB de VRAM; el autor validó la conversión en una RTX 5060 Ti.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o RTX 5060 Ti, y también en GPUs de portátil con 4 GB o más.
- Opciones de despliegue: el modelo se distribuye en safetensors y está pensado para cargarse con las herramientas FastForks; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput estimados: no disponibles; el autor indica explícitamente que la conversión a FP16 no implica mejora de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo de profundidad | Licencia | Disponibilidad |
|---|---|---|---|---|
| fastforks/depth-anything-v2-metric-hypersim-s-fp16 | ViT-Small (checkpoint de 68,49 MB) | Métrica (metros) | Apache-2.0 | Hugging Face, formato safetensors FP16/FP32 |
| depth-anything/Depth-Anything-V2-Metric-Hypersim-Small | ViT-Small (checkpoint de 99,22 MB) | Métrica (metros) | Apache-2.0 | Hugging Face, checkpoint original `.pth` |
| Depth Anything V2 Relative (variantes Small/Base/Large) | ViT-S/B/L | Relativa (sin escala métrica) | Apache-2.0 (Small), otras según variante | Hugging Face |
| Depth Anything V1 | ViT-S/B/L | Relativa | Apache-2.0 (Small) | Hugging Face |

La diferencia clave frente al checkpoint original es el tamaño (68,49 MB frente a 99,22 MB) y el formato (safetensors frente a `.pth`), con salidas equivalentes según el autor. Frente a las variantes relativas de Depth Anything V2, esta copia aporta profundidad métrica en metros, lo que la hace adecuada para aplicaciones que requieren escala real.

## Limitaciones y advertencias

- Es una conversión de precisión, no un modelo nuevo: hereda todas las limitaciones del checkpoint original Depth Anything V2 Metric Hypersim Small.
- La precisión métrica está calibrada sobre el dominio de Hypersim (escenas interiores sintéticas); en escenas exteriores o dominios muy distintos puede degradarse la escala absoluta.
- El uso de FP16 en la mayoría de tensores puede introducir pequeñas diferencias numéricas en entradas extremas, aunque el autor reporta equivalencia en sus pruebas; para máxima fidelidad recomienda el checkpoint original en precisión completa.
- No es un modelo de lenguaje: no procesa texto, no tiene contexto conversacional ni soporta tool calling.
- La licencia Apache-2.0 permite uso comercial, pero conviene conservar los avisos de atribución del modelo base y de las herramientas de conversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la librería `fastforks` es específica del proyecto: la integración con frameworks estándar (PyTorch, transformers) no está documentada.
- La fecha de creación registrada (2026-12-17) es posterior a la mayoría de versiones estables de las dependencias citadas; verificar compatibilidad de torch, safetensors y NumPy antes de reproducir la conversión.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/depth-anything-v2-metric-hypersim-s-fp16
- Modelo base: https://huggingface.co/depth-anything/Depth-Anything-V2-Metric-Hypersim-Small
- Pesos originales: https://huggingface.co/depth-anything/Depth-Anything-V2-Metric-Hypersim-Small/resolve/3bc65d4e14a6786a61acec16453c50e12bf5f338/depth_anything_v2_metric_hypersim_vits.pth
- Herramientas de conversión FastForks: https://github.com/kleinicke/fastforks/tree/b8bd34908/tools
- Paper Depth Anything V2 (referencia del modelo base): no disponible en la informacion proporcionada
