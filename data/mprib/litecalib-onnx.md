# mprib/litecalib-onnx

## Resumen

LiteCalib (exportaciones ONNX) es un repositorio que contiene únicamente conversiones al formato ONNX de los pesos oficiales del modelo LiteCalib, un sistema de calibración de cámara de vista única (single-view camera calibration) desarrollado por Viktor Kocur, Lukáš Bujňák, Lukáš Gajdošech, Torsten Sattler y Zuzana Kukelova (Universidad Comenius de Bratislava y CTU de Praga). El modelo estima el campo de visión (FoV) de una imagen y permite ajustar modelos de cámara radialmente simétricos para recuperar la distancia focal y la distorsión de la lente.

El repositorio lo publica el usuario mprib porque el proyecto original distribuye checkpoints en PyTorch (`.safetensors`) y no grafos ONNX. El objetivo es permitir la inferencia con `onnxruntime` sin dependencia de PyTorch, integrándose en la herramienta Caliscope. Se ofrecen dos variantes: una con backbone DINOv2 ViT-S/14 (27 M de parámetros) y otra con DINOv2 ViT-B/14 (106 M).

No es un modelo de lenguaje ni un modelo generativo de propósito general: es un modelo de visión por computador especializado en calibración de cámara, con entradas de imagen dinámicas y una salida de 50 valores que codifican ángulos de rayos en una rejilla 5×5. Su relevancia radica en que permite calibración rápida y agnóstica al modelo de cámara en CPU, con latencias de 160 a 518 ms por fotograma según variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DINOv2 (ViT-S/14 o ViT-B/14) + decodificador de consultas dispersas (sparse query decoder) |
| Parametros totales | 27 M (variante ViT-S) / 106 M (variante ViT-B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen dinámica con H/14 y W/14 en [8, 64]) |
| Tipos de cuantizacion | Solo fp32 en este repositorio (no se distribuyen versiones cuantizadas) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32, autocontenido, `external_data=False`) |

## Arquitectura y entrenamiento

El modelo combina un backbone DINOv2 (ViT-S/14 de 27 M o ViT-B/14 de 106 M de parámetros) con un decodificador de consultas dispersas que predice un campo de visión: 25 ángulos en X seguidos de 25 ángulos en Y, en radianes, sobre una rejilla 5×5. La salida `theta` de forma `(B, 50)` se convierte en rayos unitarios `(B, 25, 3)` en float64 y se ajusta a cualquier modelo de cámara radialmente simétrico (`pinhole`, `radial:1`, `radial:2`, `kb:4`, `division:1`, `ucm`). El modelo es agnóstico al modelo de cámara y funciona con cualquier relación de aspecto u orientación gracias a las formas dinámicas del grafo ONNX.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada; la model card remite al paper original (arXiv:2611.36291) y al repositorio oficial. La innovación técnica destacable de esta exportación es la sustitución de `interpolate_pos_encoding` de DINOv2 (que usa `scale_factor` con un ajuste de redondeo de coma flotante) por `F.interpolate` con `size=(w0, h0)` para mantener H y W dinámicos en el `Resize` de ONNX. La normalización ImageNet está incorporada en el grafo.

## Capacidades

- Estimación del campo de visión (FoV) a partir de una sola imagen RGB.
- Calibración de cámara de vista única: recuperación de distancia focal y distorsión de lente mediante ajuste posterior con numpy/scipy.
- Soporte de múltiples modelos de cámara radialmente simétricos: `pinhole`, `radial:1`, `radial:2`, `kb:4`, `division:1`, `ucm`.
- Entrada de imagen dinámica en lote (B), altura (H) y anchura (W), con H y W múltiplos de 14 y H/14, W/14 en [8, 64].
- Funcionamiento con cualquier relación de aspecto y orientación (horizontal, vertical, cuadrada) con un único grafo por variante.
- Inferencia sin PyTorch, solo con `onnxruntime`.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Calibración de cámaras en pipelines de visión por computador: el modelo estima el FoV de una imagen y, tras el ajuste radial, proporciona distancia focal y distorsión para tareas de reconstrucción 3D o SLAM.
- Integración en Caliscope: el repositorio se exportó específicamente para esta herramienta de calibración, permitiendo ejecutar LiteCalib con `onnxruntime` sin instalar PyTorch.
- Procesamiento por lotes en CPU: con 160 ms/fotograma (ViT-S) y 518 ms/fotograma (ViT-B) en 2 hilos de CPU, es adecuado para servidores sin GPU.
- Calibración de vídeo de laboratorio: el benchmark end-to-end con 10 fotogramas de 1920×1200 reducidos a 406×252 muestra diferencias de 0,03°–0,08° en ángulo de rayo y 0,20%–0,47% en focal frente a PyTorch.
- Despliegue en dispositivos edge: el tamaño de 103,6 MiB (ViT-S) permite incluirlo en aplicaciones con recursos limitados.
- Preprocesado en sistemas de captura multi-cámara: estimación rápida de parámetros intrínsecos para inicializar calibraciones más costosas.
- Sustitución de dependencias pesadas: entornos de producción que solo admiten ONNX Runtime pueden usar el modelo sin la cadena de PyTorch.

## Benchmarks y rendimiento

| Metrica | litecalib_vits | litecalib_vitb |
|---|---|---|
| Diferencia maxima ONNXRuntime vs PyTorch envuelto (rad) | 1,5e-7 – 2,4e-7 | 1,5e-7 – 2,4e-7 |
| Diferencia media de angulo de rayo vs PyTorch original | 0,003° – 0,022° | 0,003° – 0,022° |
| Benchmark de video de laboratorio (10 fotogramas) | 0,03° – 0,07° dif. media de rayo; 0,20% – 0,47% dif. focal | 0,07° – 0,08° dif. media de rayo; 0,30% – 0,42% dif. focal |
| Latencia (2 hilos de CPU) | 160 ms/fotograma ONNX vs 176 ms/fotograma PyTorch | 518 ms/fotograma ONNX vs 558 ms/fotograma PyTorch |
| Error mediano de referencia del paper LiteCalib | 1,50° – 1,75° | 1,50° – 1,75° |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no aplica para CPU; en GPU, el modelo ViT-S ocupa 103,6 MiB y el ViT-B 404,0 MiB en fp32, por lo que cabe en cualquier GPU consumer con más de 1 GB de memoria.
- GPU recomendadas: cualquier GPU moderna (RTX 4090, A100, H100) para maximizar throughput; el modelo es lo bastante pequeño para GPUs de gama baja.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales.
- Opciones de despliegue: `onnxruntime` (CPU o GPU); no se distribuyen versiones para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 160 ms/fotograma (ViT-S) y 518 ms/fotograma (ViT-B) con 2 hilos de CPU; en GPU se espera una latencia menor, aunque no se proporcionan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiteCalib ONNX (este repo) | 27 M / 106 M | Imagen dinámica (H/14, W/14 en [8, 64]) | ONNX fp32 | Apache 2.0 | Hugging Face (mprib/litecalib-onnx) |
| LiteCalib original | 27 M / 106 M | Imagen dinámica | PyTorch safetensors | Apache 2.0 | Hugging Face (LiteCalib) |
| AnyCalib | No disponible | No disponible | No disponible | Apache 2.0 | GitHub (javrtg/AnyCalib) |
| DINOv2 (backbone) | 21 M – 1,1 B | Imagen | PyTorch | Apache 2.0 | GitHub (facebookresearch/dinov2) |

No se dispone de datos de rendimiento comparativo con otros calibradores de vista única en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de visión especializado; no genera texto ni mantiene conversaciones.
- Solo se distribuyen pesos en fp32; no hay versiones cuantizadas en este repositorio.
- La entrada debe cumplir restricciones estrictas: H y W múltiplos de 14, con H/14 y W/14 en [8, 64]; fuera de ese rango el grafo puede fallar.
- El preprocesado debe replicar el de LiteCalib (recorte de relación de aspecto a [0,5, 2,0], objetivo de ~102.400 píxeles redondeado a múltiplos de 14, recorte central y redimensionado bicúbico con antialiasing) para obtener resultados óptimos.
- La salida requiere un ajuste posterior con numpy/scipy para obtener parámetros de cámara; el modelo no devuelve directamente focal ni distorsión.
- Diferencia frente a PyTorch original de hasta 0,022° de media en ángulo de rayo, atribuible a la sustitución de `interpolate_pos_encoding`; es dos órdenes de magnitud inferior al error mediano del benchmark (1,50°–1,75°).
- Licencia Apache 2.0 permite uso comercial, pero se debe mantener la atribución a los autores originales de LiteCalib, AnyCalib y DINOv2, y citar el paper.
- No se dispone de información sobre sesgos del modelo ni sobre su comportamiento en dominios de imagen distintos a los del entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es una conversión de formato no oficial, sin mantenimiento garantizado por los autores originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mprib/litecalib-onnx
- Paper original: https://arxiv.org/abs/2611.36291
- Página del proyecto: https://kocurvik.github.io/litecalib/
- Código oficial: https://github.com/kocurvik/litecalib
- Pesos oficiales ViT-S: https://huggingface.co/LiteCalib/litecalib-vits
- Pesos oficiales ViT-B: https://huggingface.co/LiteCalib/litecalib-vitb
- Caliscope: https://github.com/mprib/caliscope
- AnyCalib: https://github.com/javrtg/AnyCalib
- DINOv2: https://github.com/facebookresearch/dinov2
