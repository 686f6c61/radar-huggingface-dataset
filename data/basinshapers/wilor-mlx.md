# BasinShapers/wilor-mlx

## Resumen

WiLoR-MLX es un port a MLX del modelo WiLoR-mini para estimación de pose de mano en 3D, ejecutable de forma nativa en Apple Silicon. Lo publica el usuario BasinShapers y deriva del modelo base warmshao/WiLoR-mini, desarrollado por Rolandos Alexandros Zhan y colaboradores (WiLoR, 2024). Resuelve la localización y reconstrucción end-to-end de manos en imágenes "in-the-wild", devolviendo 21 keypoints 3D y 778 vértices de malla sobre el modelo de mano MANO.

La relevancia actual radica en que permite inferencia local en Macs con chip Apple (M-series) sin depender de CUDA ni de PyTorch en tiempo de ejecución, con una latencia de 36-37 ms por imagen de 256×256 en un M4 Max (unos 28 FPS) y una mejora de 1,3-1,4× frente a PyTorch MPS. El pipeline completo incluye backbone ViT-H/16, el modelo de mano MANO y una red de refinamiento RefineNet, con aproximadamente 610 millones de parámetros totales. Se distribuyen dos variantes de pesos: float32 (2,4 GB) e int4 (490 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-H/16 (1280 dim de embedding, 32 capas, 16 cabezas, 210 tokens) + modelo de mano MANO + RefineNet (deconvolución multiescala y muestreo bilineal) |
| Parametros totales | ~610 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión por imagen, entrada de 256×256×3) |
| Tipos de cuantizacion | float32 (referencia), float16 e int4 (4 bits) |
| Idiomas soportados | No disponible (tarea de visión, sin componente de lenguaje) |
| Licencia | MIT para código y pesos; el modelo MANO tiene licencia separada del Max Planck Institute |
| Formato de pesos | safetensors (MLX): `wilor-mlx.safetensors` (float32, 2,4 GB) y `wilor-mlx-int4.safetensors` (490 MB) |

## Arquitectura y entrenamiento

El modelo emplea un backbone ViT-H/16 con dimensión de embedding de 1280, 32 capas y 16 cabezas de atención, procesando 210 tokens (192 parches de imagen de 16×16 más 18 tokens aprendibles). Sobre esa representación actúa una RefineNet que combina deconvolución multiescala con muestreo de rejilla bilineal para refinar los parámetros de la mano, y un modelo de mano paramétrico MANO con 778 vértices y 16 articulaciones mediante Linear Blend Skinning con cadena cinemática. El pipeline es end-to-end: dado un recorte de mano de 256×256×3, devuelve keypoints 3D (1×21×3) y vértices (1×778×3).

Los pesos distribuidos en este repositorio contienen únicamente el backbone ViT, la RefineNet y los parámetros de embedding aprendidos; no incluyen ni redistribuyen datos MANO. La librería `WiLoR.from_pretrained()` descarga los assets de WiLoR-mini y convierte MANO localmente en la primera ejecución, tras lo cual PyTorch deja de ser necesario. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; se indica únicamente la etiqueta de dataset `hand-pose` y que el modelo proviene de un ajuste fino sobre warmshao/WiLoR-mini.

## Capacidades

- Estimación de pose de mano en 3D end-to-end a partir de una imagen de 256×256: 21 keypoints 3D y 778 vértices de malla MANO.
- Reconstrucción de malla de mano mediante el modelo paramétrico MANO con 16 articulaciones y Linear Blend Skinning.
- Refinamiento de parámetros de mano mediante RefineNet con deconvolución multiescala y muestreo bilineal.
- Inferencia nativa en Apple Silicon mediante MLX, sin CUDA.
- Ejecución con precisión float32, float16 o int4, con precisión numérica casi idéntica a PyTorch en float32 (diferencia máxima de 0,006, sub-milímetro) y de 0,044 (<2 mm) en int4.
- Sin soporte de tool calling, agentes, generación de texto, visión genérica ni multilingüismo: es un modelo especializado exclusivamente en pose de mano.

## Casos de uso

- Seguimiento de manos en tiempo real en aplicaciones de escritorio para macOS: con 36-37 ms de latencia por frame en un M4 Max (28 FPS), el modelo es adecuado para prototipos de interfaz gestual ejecutados localmente en equipos Apple Silicon.
- Interacción gestual en prototipos de UI: el modelo ofrece una ruta completa de 48,8 ms p50 en el harness de frames guardados del gesto, lo que permite alimentar lógica de reconocimiento de gestos con keypoints 3D estables.
- Captura de movimiento de manos para animación y VFX en flujos de trabajo sin GPU NVIDIA: la salida de 778 vértices MANO puede volcarse directamente a rigs de mano en herramientas 3D.
- Teleoperación y robótica de bajo coste: la reconstrucción de pose 3D de manos desde cámara monocular, ejecutándose en un Mac Mini o MacBook, permite transmitir la pose de la mano a un manipulador sin infraestructura de servidor.
- Investigación en visión por computador en entornos Apple: el port MLX facilita reproducir y extender el pipeline WiLoR-mini en laboratorios que trabajan exclusivamente con hardware Apple Silicon.
- Evaluación de modelos de pose en dispositivos de borde: la variante int4 (490 MB) permite distribuir el modelo con la misma velocidad que float32 (37 ms frente a 36 ms) y una precisión sub-2 mm, útil para aplicaciones empotradas en Mac.

## Benchmarks y rendimiento

Los datos publicados corresponden a latencia en Apple M4 Max con entrada única de 1×256×256×3:

| Backend / variante | p50 | p90 | FPS | Notas |
|---|---|---|---|---|
| MLX float32 (modelo aislado) | 36 ms | 36 ms | 28 | Referencia; 100 iteraciones tras 30 de warmup |
| PyTorch MPS 2.5.0 (modelo aislado) | 50 ms | 51 ms | 20 | 1,4× más lento que MLX |
| MLX float16 (modelo aislado) | 36 ms | 36 ms | 28 | Igual rendimiento que float32 |
| MLX int4 (modelo aislado) | 37 ms | 37 ms | 27 | Sobrecarga de dequantización compensa el ahorro de ancho de banda |
| MLX float32 (ruta completa, harness gestual) | 48,8 ms | 49,5 ms (p95), 49,6 ms (p99) | — | 40 frames activos recientes de 160×120 |
| PyTorch MPS (ruta completa, harness gestual) | 60,1 ms | 60,8 ms (p90), 61,1 ms (p95), 62,1 ms (p99) | — | — |

En el harness de frames guardados del gesto, MLX es aproximadamente 1,3× más rápido en la etapa del modelo y 1,2× más rápido en la ruta completa. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas de precisión de pose frente a otros modelos de estimación de mano (como MPJPE o PA-MPJPE).

Tabla de precisión numérica frente a PyTorch WiLoR-mini sobre entradas float32 idénticas:

| Variante | pred_vertices diff máxima | pred_keypoints_3d diff máxima |
|---|---|---|
| float32 | 0,006 (sub-milímetro) | 0,006 (sub-milímetro) |
| int4 | 0,044 (< 2 mm) | 0,044 (< 2 mm) |

## Requisitos de hardware

- VRAM/unified memory estimada: ~2,4 GB para la variante float32 completa; ~490 MB para int4. No requiere VRAM dedicada: MLX usa la memoria unificada del chip Apple.
- GPU recomendadas: Apple Silicon (M-series); los benchmarks se midieron en un M4 Max. No hay soporte anunciado para GPU NVIDIA, AMD o Intel.
- Cabe en consumer GPU: no aplica a GPUs de consumo tradicionales; cabe holgadamente en cualquier Mac con Apple Silicon reciente, dado el tamaño de 2,4 GB en float32.
- Opciones de despliegue: librería `wilor-mlx` sobre MLX (`WiLoR.from_pretrained()`), con descarga y caché automáticas; requiere PyTorch solo en la primera ejecución para la conversión local de MANO.
- Latencia y throughput estimados: 36-37 ms por imagen (28 FPS) en M4 Max para el modelo aislado; 48,8 ms p50 en la ruta completa del harness gestual. float16 e int4 no mejoran la latencia porque el modelo está limitado por sobrecarga de cómputo (210 tokens × 1280 dim), no por ancho de banda.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en M4 Max | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WiLoR-MLX (este) | ~610 M | 256×256×3 | 36 ms p50, 28 FPS (MLX) | MIT (pesos y código); MANO aparte | Hugging Face BasinShapers/wilor-mlx |
| WiLoR-mini (PyTorch, base) | ~610 M | 256×256×3 | 50 ms p50, 20 FPS (MPS) | Según repositorio upstream | warmshao/WiLoR-mini |
| Otros modelos de pose de mano (p. ej. HaMeR, FrankMocap) | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación cuantitativa disponible en la información es frente al propio WiLoR-mini en PyTorch MPS, donde el port MLX es 1,3-1,4× más rápido con precisión numérica equivalente. No hay datos publicados de comparación frente a otros modelos de estimación de pose de mano.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado en la información disponible; el modelo base está entrenado con datos "in-the-wild" cuya composición no se detalla.
- Riesgo de alucinación / error de pose: la variante int4 introduce hasta 2 mm de desviación en vértices y keypoints frente a float32; en oclusiones o manos fuera de distribución se espera degradación, aunque no se cuantifica en la información disponible.
- Limitaciones de entrada: el modelo consume recortes de 256×256×3; no se describe detección previa de la mano dentro del pipeline, por lo que el recorte debe proporcionarse correctamente.
- Restricción de licencia en producción: el código y estos pesos son MIT, pero el modelo MANO está licenciado por separado por el Max Planck Institute con sus propios términos (habitualmente no comercial); debe verificarse la licencia de MANO antes de uso comercial. Los pesos no redistribuyen datos MANO, que se descargan y convierten localmente.
- Dependencia inicial de PyTorch: la primera ejecución requiere PyTorch para convertir MANO localmente; después no es necesario.
- Plataforma: solo Apple Silicon mediante MLX; no hay soporte CUDA ni de otras plataformas.
- Popularidad y soporte: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el mantenimiento y la comunidad son limitados.
- Sin datos de benchmarks estándar ni de idiomas; no es un modelo de lenguaje y no debe usarse para tareas de texto, código o razonamiento.

## Enlaces

- Página del modelo: https://huggingface.co/BasinShapers/wilor-mlx
- Modelo base en Hugging Face: https://huggingface.co/warmshao/WiLoR-mini
- Repositorio de código: https://github.com/lyonsno/wilor-mlx
- Repositorio upstream WiLoR-mini: https://github.com/warmshao/WiLoR-mini
- Modelo MANO (Max Planck Institute): https://mano.is.tue.mpg.de/
- Cita del paper: Zhan, Rolandos Alexandros et al., "WiLoR: End-to-end 3D Hand Localization and Reconstruction in-the-wild", 2024 (sin enlace directo en la información disponible)
