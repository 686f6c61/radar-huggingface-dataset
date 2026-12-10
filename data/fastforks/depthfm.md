# fastforks/depthfm

## Resumen

DepthFM es un modelo de estimación de profundidad monocular desarrollado por Gui et al. (CompVis / LMU Munich) y publicado en 2024. Aborda la predicción de mapas de profundidad a partir de una única imagen RGB mediante flow matching, un paradigma generativo que transporta el latente de la imagen al latente de profundidad en pocos pasos de integración. La arquitectura reutiliza un UNet de Stable Diffusion 2.1 afinado para esta tarea, junto con el VAE de Stable Diffusion 1.5.

El repositorio `fastforks/depthfm` no aloja pesos: es una model card de integración que documenta cómo el framework fastforks descarga los pesos originales de los autores y los verifica mediante SHA-256. Está pensado para su uso dentro de dicho framework, con backends `portable` y `kernels`, y ofrece benchmarks de latencia y memoria en una RTX 5060 Ti de 16 GB.

Su relevancia radica en que combina un enfoque generativo (flow matching) con un modelo base ampliamente conocido (SD 2.1), lo que permite obtener profundidad afín-invariante de alta calidad con pocos pasos de muestreo y con soporte para resolución arbitraria de entrada. La licencia es OpenRAIL++-M heredada de SD 2.1, con restricciones de uso que deben propagarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de Stable Diffusion 2.1 adaptado a flow matching (imagen latente a profundidad latente); VAE de SD 1.5 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen arbitraria H x W >= 1) |
| Tipos de cuantizacion | fp16 (probado); fp32 en el código original; no se documentan GGUF ni int8 |
| Idiomas soportados | no disponible (modelo de visión, sin componente textual) |
| Licencia | Código MIT; pesos bajo CreativeML OpenRAIL++-M (UNet) y OpenRAIL-M (VAE); uso comercial permitido con restricciones heredadas |
| Formato de pesos | `.ckpt` (depthfm-v1) y `.safetensors` (VAE de SD 1.5) |
| Entrada | una imagen RGB |
| Salida | mapa de profundidad o profundidad inversa; `kind` = `affine_invariant` (escala y desplazamiento desconocidos, no metros) |
| Backends | `portable`, `kernels` |
| Nivel | experimental |

## Arquitectura y entrenamiento

DepthFM formula la estimación de profundidad como un problema de flow matching entre el espacio latente de la imagen y el espacio latente de la profundidad. El modelo parte de un UNet de Stable Diffusion 2.1 y lo afina para aprender el campo de flujo que transforma el latente de la imagen en el latente de profundidad, con un VAE de SD 1.5 para codificar y decodificar. La inferencia requiere pocos pasos de Euler y emplea un ensemble de muestras de ruido (variante v1) para estabilizar la predicción.

El entrenamiento se realizó, según el paper (arXiv 2403.13788), partiendo de Stable Diffusion 2.1 (subconjuntos de LAION-5B) y afinando sobre los datasets sintéticos Hypersim y Virtual KITTI 2. La salida es afín-invariante: la escala y el desplazamiento de la profundidad no son métricos, por lo que el modelo no produce distancias en metros sin calibración posterior. No se documentan en la información disponible detalles sobre RLHF/DPO ni sobre el número exacto de tokens o muestras de entrenamiento.

## Capacidades

- Estimación de profundidad monocular a partir de una única imagen RGB.
- Salida de profundidad afín-invariante (relativa, sin escala métrica) con `kind` = `affine_invariant`.
- Soporte de profundidad inversa y profundidad logarítmica según la variante de modelo (el repo documenta `affine_invariant_inverse` y `affine_invariant_log` para otros modelos del framework; para `depthfm-v1` la salida es afín-invariante).
- Entrada de resolución arbitraria (H x W >= 1), redimensionada o rellenada internamente.
- Muestreo con pocos pasos de Euler y ensemble de ruido.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo de visión.
- No soporta texto ni capacidades multilingües.
- No dispone de modo thinking ni de visión más allá de la tarea de profundidad.

## Casos de uso

- Reconstrucción 3D y fotogrametría: el mapa de profundidad afín-invariante sirve como entrada para pipelines de estructura-from-motion o para generar nubes de puntos tras un ajuste de escala con datos de calibración.
- Realidad aumentada y sustitución de fondo: la profundidad relativa permite segmentar primer plano y fondo en tiempo real en aplicaciones móviles o web, con la ventaja de que el modelo acepta resoluciones arbitrarias.
- Generación de contenido 3D y assets: la profundidad estimada alimenta técnicas de depth-to-image, inpainting condicionado y generación de escenas 3D a partir de una sola fotografía.
- Robótica y navegación asistida: como señal de profundidad relativa para evitar obstáculos en robots de bajo coste que no disponen de LiDAR, combinada con una calibración métrica posterior.
- Preprocesado para modelos de difusión: la profundidad de DepthFM puede usarse como ControlNet o como condición en pipelines de Stable Diffusion para generación de imágenes con estructura geométrica coherente.
- Automoción y análisis de escenas: dado que se afinó sobre Virtual KITTI 2, es adecuado para experimentos de percepción en entornos de conducción, siempre que se tenga en cuenta la naturaleza afín-invariante de la salida.
- Edición fotográfica y efectos de desenfoque: la profundidad permite aplicar desenfoque de profundidad de campo sintético o efectos de bokeh en postproducción.

## Benchmarks y rendimiento

Los datos disponibles son de latencia y memoria en una RTX 5060 Ti de 16 GB (sm_120), no de precisión en datasets públicos (la tabla de accuracy aparece truncada en la información proporcionada).

| Modelo | Entrada | Tiempo original fp32 | Portable | Kernels | Aceleración kernels vs portable | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|---|
| depthfm-v1 | 994x1482 | OOM | 4854 ms | 3555 ms | 1.4x | 5422 / 7404 | 3768 / 5942 |
| depthfm-v1 | 480x640 | no disponible | 907 ms | no disponible | no disponible | 4430 / 7296 | no disponible |

| Modelo | Carga (s) portable | Carga (s) kernels | Primera llamada (s) portable | Primera llamada (s) kernels |
|---|---|---|---|---|
| depthfm-v1 | 3.58 | 4.59 | 6.00 | 3.73 |

| Modelo | Entrada | Portable | torch.compile | TensorRT fp16 | Kernels |
|---|---|---|---|---|---|
| depthfm-v1 | 994x1482 | 4854 ms | 3947 ms | 2235 ms | 3555 ms |
| depthfm-v1 | 480x640 | 907 ms | no disponible | 353 ms | no disponible |

No se han publicado resultados de benchmarks de precisión (AbsRel, RMSE, delta) en la información disponible; la tabla de accuracy del repositorio aparece truncada.

## Requisitos de hardware

- VRAM estimada: con fp16 y 1024x1024, el modelo alcanza 9.8 GiB pico asignado y 15.0 GiB reservado en el backend portable; con kernels, 3768 MiB asignados y 5942 MiB reservados a 994x1482.
- GPU recomendadas: RTX 5060 Ti 16 GB (probada), RTX 4090, A100, H100; cualquier GPU con al menos 12-16 GB de VRAM para resoluciones altas.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más para resoluciones de hasta 1024x1024; a 480x640 requiere aproximadamente 4.4 GiB asignados.
- Opciones de despliegue: backends `portable` y `kernels` del framework fastforks; soporte de `torch.compile` y TensorRT (fp16) para aceleración. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput: 4854 ms (portable) y 3555 ms (kernels) a 994x1482; 907 ms a 480x640 en portable; 353 ms con TensorRT a 480x640. La compilación con torch.compile tarda 102 s en frío y la construcción de ONNX + engine TensorRT, 608 s.

## Comparativa con modelos similares

| Modelo | Enfoque | Salida | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DepthFM (depthfm-v1) | Flow matching sobre UNet de SD 2.1 | Profundidad afín-invariante | Arbitraria (probado 1024x1024) | OpenRAIL++-M / OpenRAIL-M | Pesos en ommer-lab.com; card en HF |
| Metric3D v2 (ViT-Large) | Regresión métrica con intrínsecos | Profundidad métrica (requiere K) | Fija | no disponible en esta información | HF |
| Depth Pro (Apple) | Modelo fundacional de profundidad | Profundidad métrica con estimación de cámara | Alta resolución | no disponible en esta información | HF |
| UniDepth v2 (ViT-L14) | Estimación conjunta de cámara y profundidad | Profundidad métrica | Fija | no disponible en esta información | HF |

La comparación se limita a los modelos mencionados en la model card del framework; no se dispone de datos de precisión comparativos en la información proporcionada.

## Limitaciones y advertencias

- La salida es afín-invariante: no produce distancias en metros sin calibración externa; no debe usarse directamente en aplicaciones que requieran escala métrica.
- Riesgo de alucinación geométrica en regiones oclusivas, texturas repetitivas o superficies reflectantes, inherente a los modelos generativos de profundidad.
- Licencia heredada de SD 2.1 (OpenRAIL++-M) y SD 1.5 VAE (OpenRAIL-M): el uso comercial está permitido pero con restricciones de uso que deben propagarse a los productos derivados; los términos de los datos de entrenamiento no se han verificado.
- El repositorio es solo una model card: no contiene pesos; requiere descargar los ficheros originales y verificar su SHA-256.
- Nivel "experimental" según el propio framework; no se garantiza estabilidad de API ni de resultados en producción.
- No soporta texto, tool calling ni agentes; su uso está acotado a la estimación de profundidad.
- No se documentan sesgos específicos del modelo más allá de los heredados de los datos de entrenamiento (LAION-5B, Hypersim, Virtual KITTI 2).
- El rendimiento medido corresponde a una única GPU (RTX 5060 Ti); la latencia en otros hardware puede variar.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/depthfm
- Repositorio del framework fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original de DepthFM (CompVis): https://github.com/CompVis/depth-fm
- Paper de DepthFM: https://arxiv.org/abs/2403.13788
- Pesos originales: https://ommer-lab.com/files/depthfm/depthfm-v1.ckpt
- VAE de Stable Diffusion 1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Licencia del modelo base SD 2.1: https://huggingface.co/sd2-community/stable-diffusion-2/blob/2511124fabf8bf30c0ca9dccd9729e7f0f2fa669/LICENSE-MODEL
- Licencia del VAE SD 1.5: https://github.com/CompVis/stable-diffusion/blob/21f890f9da3cfbeaba8e2ac3c425ee9e998d5229/LICENSE
- Benchmarks del framework: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
