# fastforks/prompt-depth-anything

## Resumen

Prompt Depth Anything es un modelo de estimación de profundidad monocular métrica desarrollado por el equipo de Depth Anything (Lin et al., presentado en CVPR 2025). Su propuesta consiste en combinar una imagen RGB con una "pista" de profundidad métrica de baja resolución (por ejemplo, un mapa LiDAR disperso) para producir un mapa de profundidad métrica denso y de alta calidad. La arquitectura se basa en un backbone DINOv2 ViT con una cabeza DPT que fusiona la pista en cada etapa de refinamiento.

El repositorio `fastforks/prompt-depth-anything` es una model card de terceros (fastforks) que no aloja los pesos, sino que descarga los checkpoints originales de los repositorios de los autores y los verifica mediante SHA-256. Ofrece dos variantes: `prompt-depth-anything-l` (ViT-Large) y `prompt-depth-anything-s` (ViT-Small), con licencias distintas (CC-BY-NC-4.0 para la grande y Apache-2.0 para la pequeña), lo que condiciona su uso comercial.

Es relevante porque aborda un problema práctico en robótica, conducción autónoma y AR: convertir sensores de profundidad de baja resolución (LiDAR de 64 haces, ToF) en mapas métricos densos, manteniendo la escala absoluta en metros, algo que los modelos de profundidad relativa no garantizan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2 ViT + cabeza DPT con fusión de pista en cada etapa de refinamiento |
| Parametros totales | no disponible (el repositorio no publica el recuento; depende de la variante L o S) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada RGB + pista de profundidad de cualquier H x W >= 1, redimensionada o con padding, patch ViT 14) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; la model card no declara idiomas) |
| Licencia | Mixta según variante: `prompt-depth-anything-l` CC-BY-NC-4.0 (uso comercial no permitido); `prompt-depth-anything-s` Apache-2.0 (uso comercial permitido). Código: Apache-2.0 |
| Formato de pesos | Checkpoints `.ckpt` originales de los autores (no alojados en este repositorio); descarga verificada por SHA-256 |

## Arquitectura y entrenamiento

El modelo sigue un esquema de estimación de profundidad guiada por pistas: recibe una imagen RGB y un mapa de profundidad métrica de baja resolución (por ejemplo, LiDAR), y los fusiona en una arquitectura de tipo transformer de visión. El backbone es un DINOv2 ViT y la cabeza es del tipo DPT (Dense Prediction Transformer), con la particularidad de que la pista de profundidad se inyecta en cada etapa de refinamiento, no solo al principio o al final. Según la información disponible, la tarea es `depth-estimation` y el tipo de salida (`kind`) es métrica, es decir, los valores representan metros.

Los datos de entrenamiento, según el artículo (arXiv 2412.14015), combinan datos RGB-D sintéticos y reales, incluyendo imágenes reales pseudo-etiquetadas. No se detalla en la model card el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (son modelos de visión, por lo que el RLHF no es habitual; no hay evidencia en la información disponible).

Como innovaciones técnicas destacables del entorno de ejecución fastforks: se ofrecen backends `portable` y `kernels` (con kernels CUDA propios), además de soporte para `torch.compile` y TensorRT en fp16. El repositorio reporta mejoras de velocidad de hasta 1,8x-2,0x del backend `kernels` frente al `portable`, y reducciones de memoria pico notables (por ejemplo, `prompt-depth-anything-l` pasa de 2544 MiB asignados en la implementación original a 976 MiB con `kernels` en una entrada de 994x1482).

## Capacidades

- Estimación de profundidad monocular métrica a partir de una imagen RGB y una pista de profundidad métrica de baja resolución (por ejemplo, LiDAR o ToF).
- Salida en metros cuando el modelo es métrico (variantes incluidas en el repositorio), a diferencia de modelos relativos de profundidad.
- Fusión de la pista en todas las etapas de refinamiento del decoder DPT.
- Procesamiento de entradas de cualquier resolución (H x W >= 1), redimensionadas o con padding interno (patch ViT 14).
- Ejecución acelerada mediante backends `portable` y `kernels`, con soporte de `torch.compile` y exportación a TensorRT fp16.
- Modo de inferencia con `intrinsics` (matriz K [3,3] en píxeles) para variantes que dependen de la focal, aunque esta familia concreta se describe como métrica basada en pista; consultar la documentación del repo para el detalle.
- No es un modelo de lenguaje: no dispone de generación de texto, tool calling, razonamiento simbólico ni capacidades multilingües.

## Casos de uso

- Robótica con LiDAR de baja resolución: el modelo convierte un mapa LiDAR disperso de 16 o 64 haces en un mapa de profundidad denso en metros, utilizable para planificación de trayectorias y evasión de obstáculos.
- Conducción autónoma y ADAS: combinando la imagen de cámara con una pista LiDAR o radar de baja resolución, se obtiene un mapa de profundidad denso que complementa la percepción 3D existente.
- Realidad aumentada y mixta: la profundidad métrica en metros permite colocar objetos virtuales a la distancia correcta respecto del entorno real, algo que los modelos relativos no garantizan.
- Fotogrametría y escaneo 3D: el modelo transforma una imagen RGB junto con una pista de profundidad de baja resolución en una malla o mapa de profundidad denso para reconstrucción de interiores o exteriores.
- Dispositivos con sensores ToF de baja resolución: smartphones o cámaras de profundidad con sensores ToF se benefician de un mapa denso upsampled guiado por la imagen RGB, mejorando aplicaciones de retoque de retrato o medición.
- Investigación en percepción 3D: como referencia y baseline en experimentos que evalúan la fusión de pistas de profundidad, con código y pesos reproducibles a través del repositorio de fastforks.
- Procesamiento en producción con TensorRT: la variante `kernels` o el motor TensorRT fp16 permiten integrar el modelo en pipelines de inferencia con latencias de ~60-75 ms por fotograma a resolución 994x1482 en la variante grande.

## Benchmarks y rendimiento

La model card no proporciona resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K no aplican; tampoco hay tablas de RMSE o delta de profundidad en la información disponible). Sin embargo, sí incluye datos detallados de velocidad y memoria, obtenidos en una RTX 5060 Ti de 16 GB con fp16:

| Modelo | Entrada | Tiempo portable | Tiempo kernels | Memoria pico portable / kernels |
|---|---|---|---|---|
| `prompt-depth-anything-l` | 994x1482 | 111 ms | 60,6 ms | 1082 / 976 MiB (asignada) |
| `prompt-depth-anything-s` | 994x1482 | 16,4 ms | 8,23 ms | 300 / 192 MiB (asignada) |

Con `torch.compile`, para `prompt-depth-anything-l` a 756x1008 se pasa de 126 ms (portable) a 117 ms (compile), y con TensorRT fp16 a 75,3 ms. Para `prompt-depth-anything-s` a 756x1008, de 18,7 ms (portable) a 16,3 ms (compile) y 10,5 ms (TensorRT). Los tiempos de arranque de `prompt-depth-anything-l`: 4,22 s (original), 0,39 s (portable) y 0,42 s (kernels). La primera llamada: 0,63 s (original), 0,31 s (portable) y 0,12 s (kernels). La compilación en frío de TensorRT para `prompt-depth-anything-l` tarda aproximadamente 52,5 s en construir el motor (ONNX + engine).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: `prompt-depth-anything-l` ~1,1 GiB asignados (1,7 GiB reservados) a 3000x4000; `prompt-depth-anything-s` ~0,6 GiB asignados (0,8 GiB reservados) a 3000x4000. Para 994x1482, la variante L consume ~1,1 GiB y la S ~0,3 GiB con el backend portable; con `kernels`, ~976 MiB y ~192 MiB respectivamente.
- GPU recomendadas: los datos de la model card se midieron en una RTX 5060 Ti de 16 GB. Dado el consumo de memoria, caben holgadamente en GPUs consumer con 8 GB o más (RTX 3060/3070/4060/4090); también es viable en A100, H100 o L4 para despliegues en servidor.
- Cabe en GPU consumer: sí, tanto `prompt-depth-anything-s` como `prompt-depth-anything-l`, según los picos reportados.
- Opciones de despliegue: librería fastforks (backends `portable` y `kernels`), `torch.compile`, exportación a ONNX y TensorRT fp16. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de profundidad).
- Latencia y throughput estimados: para `prompt-depth-anything-l` a 994x1482, 60,6 ms con `kernels` (~16 imágenes/s) y 75,3 ms con TensorRT fp16 (~13 imágenes/s) en la RTX 5060 Ti 16 GB. Para `prompt-depth-anything-s`, 8,23 ms con `kernels` (~121 imágenes/s) y 9,84 ms con TensorRT fp16 (~102 imágenes/s).

## Comparativa con modelos similares

| Modelo | Familia / tipo | Entrada | Licencia | Uso comercial | Contexto / resolución |
|---|---|---|---|---|---|
| `prompt-depth-anything-l` | DINOv2 ViT-L + DPT, profundidad métrica guiada por pista | RGB + pista de profundidad métrica | CC-BY-NC-4.0 | No | Cualquier H x W (patch 14); probado hasta 3000x4000 |
| `prompt-depth-anything-s` | DINOv2 ViT-S + DPT, profundidad métrica guiada por pista | RGB + pista de profundidad métrica | Apache-2.0 | Sí | Cualquier H x W (patch 14); probado hasta 3000x4000 |
| `metric3d-vit-large` (referenciado en el repo fastforks) | ViT-L, profundidad métrica con intrínsecos K | RGB + intrínsecos | no disponible | no disponible | no disponible |
| `da3metric-large` (Depth Anything 3) | ViT-L, profundidad métrica con focal | RGB + focal | no disponible | no disponible | no disponible |
| `unidepth-v2-vitl14` | ViT-L, estimación propia de cámara | RGB | no disponible | no disponible | no disponible |
| `depth-pro` | Modelo de profundidad con estimación propia de cámara | RGB | no disponible | no disponible | no disponible |

Las variantes de la familia `prompt-depth-anything` se distinguen por requerir una pista de profundidad métrica externa (LiDAR, ToF), a diferencia de `metric3d-vit-large`, `da3metric-large`, `unidepth-v2-vitl14` o `depth-pro`, que estiman la escala a partir de la imagen y (en algunos casos) de los intrínsecos o la focal. No se dispone en la información proporcionada de comparativas de precisión (RMSE, delta) frente a estos modelos.

## Limitaciones y advertencias

- Licencia restrictiva en la variante grande: `prompt-depth-anything-l` se distribuye bajo CC-BY-NC-4.0, por lo que su uso comercial está prohibido. Solo `prompt-depth-anything-s` (Apache-2.0) permite uso comercial.
- El repositorio `fastforks/prompt-depth-anything` no aloja los pesos: la descarga se realiza desde los repositorios de los autores y se verifica con SHA-256; hay que revisar las condiciones de los repositorios originales antes de redistribuir.
- Requiere una pista de profundidad métrica de entrada: no es un estimador de profundidad puramente monocular sin guía. Si la pista es errónea o de mala calidad, la salida heredará ese error.
- El modelo está marcado como "experimental" en la model card del repositorio fastforks.
- No es un modelo de lenguaje ni multimodal conversacional: no tiene capacidades de generación de texto, agentes, tool calling ni multilingüismo.
- Los resultados de rendimiento reportados se midieron en una RTX 5060 Ti de 16 GB con fp16; pueden variar en otras GPUs, drivers o versiones de CUDA.
- No se proporcionan en la información disponible datos sobre sesgos, tasas de alucinación (no aplica a un modelo de profundidad) ni evaluaciones de precisión métrica (RMSE, MAE) que permitan dimensionar la fiabilidad en producción.
- La exportación a TensorRT requiere un tiempo de compilación en frío de ~40-55 s, lo que puede ser relevante en despliegues con arranques frecuentes.
- El modelo base es `depth-anything/prompt-depth-anything-vitl` y `depth-anything/prompt-depth-anything-vits`; cualquier cambio de licencia en los repositorios originales afecta a la disponibilidad de los pesos.

## Enlaces

- Repositorio Hugging Face de la model card fastforks: https://huggingface.co/fastforks/prompt-depth-anything
- Repositorio de códigos de fastforks: https://github.com/kleinicke/fastforks
- Kernels de fastforks: https://huggingface.co/fastforks/kernel-libs
- Repositorio de código original PromptDA: https://github.com/DepthAnything/PromptDA (commit `9161547`)
- Pesos originales `prompt-depth-anything-vitl`: https://huggingface.co/depth-anything/prompt-depth-anything-vitl
- Pesos originales `prompt-depth-anything-vits`: https://huggingface.co/depth-anything/prompt-depth-anything-vits
- Artículo (arXiv 2412.14015): https://arxiv.org/abs/2412.14015
- Enlace de licencia citado en la model card: https://github.com/DepthAnything/PromptDA/blob/9161547ca7151e14fcc8f490ad3cc02fa9437483/README.md
- Documentación de benchmarks de fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchma (URL truncada en la model card original)
