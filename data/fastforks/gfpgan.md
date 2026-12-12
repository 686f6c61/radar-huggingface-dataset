# fastforks/gfpgan

## Resumen

GFPGAN v1.4 es un modelo de restauración ciega de rostros (blind face restoration) publicado originalmente por Xiaoming Li y colaboradores de Tencent ARC en CVPR 2021. El modelo combina un encoder U-Net cuyas características modulan espacialmente un generador de rostros StyleGAN2 preentrenado, aprovechando el prior facial generativo aprendido para reconstruir detalles realistas en caras degradadas por desenfoque, submuestreo, ruido o compresión JPEG.

La entrada es un recorte facial alineado de 512 x 512 píxeles (alineación FFHQ); la detección, el alineamiento y el pegado del rostro de vuelta a la imagen original no forman parte del modelo y deben resolverse externamente. La salida es una imagen RGB restaurada y reescalada por un factor `model.scale` respecto a la entrada, en rango [0, 1]. El modelo está entrenado sobre FFHQ (70 000 rostros redimensionados a 512 x 512) con degradaciones sintéticas.

El repositorio `fastforks/gfpgan` no contiene pesos: es una model card que documenta la integración del modelo en la librería `fastforks`, la cual descarga los pesos originales de los enlaces del autor y los verifica mediante SHA-256. La licencia del código y de los pesos es Apache-2.0, lo que permite uso comercial. Es relevante ahora como referencia de empaquetado reproducible y de optimización de inferencia (kernels CUDA propios, `torch.compile`, TensorRT) sobre un modelo clásico de restauración facial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net encoder con modulación espacial sobre generador StyleGAN2 (GFPGAN v1.4) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | fp32, fp16 (portable y kernels); TensorRT fp16 |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | `.pth` (PyTorch, enlace del autor); descarga gestionada por `fastforks` con verificación SHA-256 |
| Tarea | Restauración de imagen (image-to-image) |
| Entrada | Recorte facial RGB alineado 512 x 512 (FFHQ); cualquier H x W >= 512 con padding a múltiplo de 32 |
| Salida | Imagen RGB restaurada, escala `model.scale` respecto a la entrada, float32 en [0, 1] |
| Backends | `portable`, `kernels` |
| Nivel | experimental |

## Arquitectura y entrenamiento

GFPGAN sigue un diseño de restauración facial ciega con prior generativo: un encoder U-Net procesa el recorte facial degradado y sus características se inyectan mediante transformación de características espaciales (spatial feature transform) en un generador StyleGAN2 de rostros preentrenado. Este prior facial generativo permite sintetizar texturas plausibles (poros, líneas de ojos, detalle de piel) que un modelo puramente regresivo no recuperaría.

El entrenamiento utiliza FFHQ (70 000 rostros redimensionados a 512 x 512) con degradaciones sintéticas que incluyen desenfoque, submuestreo, ruido y compresión JPEG. El prior StyleGAN2 también se entrena sobre FFHQ. El modelo card no documenta el número de tokens ni detalles de RLHF/DPO (no aplica a un modelo de imagen). La innovación destacable del empaquetado `fastforks` son los kernels CUDA propios (`cudnn_hacc`, `style_weights`) que aceleran la inferencia un 1,2x frente al código original y al backend portable.

## Capacidades

- Restauración de rostros degradados: recupera detalle facial a partir de recortes 512 x 512 con desenfoque, ruido, submuestreo o artefactos JPEG.
- Superresolución de caras: reescala la entrada por el factor `model.scale`, generando una salida de mayor resolución.
- Procesamiento por teselas: el parámetro `tile=` permite procesar imágenes grandes en teselas solapadas (equivalente a ComfyUI).
- Entrada de cualquier tamaño H x W >= 512 con padding automático a múltiplo de 32.
- No incluye detección ni alineamiento facial: requiere preprocesado externo (p. ej. detector de caras + alineación FFHQ).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo puramente de imagen a imagen.
- No tiene capacidades multilingües ni de texto.

## Casos de uso

- Restauración de fotografías antiguas o escaneadas: el modelo recupera detalle facial en retratos degradados por el tiempo, el escaneo o la compresión, siempre que se recorten y alineen previamente los rostros a 512 x 512.
- Mejora de fotogramas de vídeo de baja calidad: aplicando el modelo por fotograma sobre los recortes faciales detectados y alineados, se puede mejorar la nitidez de rostros en material de vigilancia o grabaciones antiguas.
- Preprocesado para pipelines de reconocimiento facial: la restauración previa puede mejorar la calidad de la entrada a sistemas de verificación de identidad en condiciones de baja resolución.
- Restauración en aplicaciones de edición fotográfica: integrable como paso de mejora facial en herramientas de retoque, con procesamiento por teselas para imágenes de alta resolución.
- Generación de datasets sintéticos de caras restauradas: útil para aumentar la calidad de conjuntos de entrenamiento de otros modelos de visión que requieran rostros nítidos.
- Restauración por lotes en servidores con GPU consumer: con 0,5 GiB de memoria pico en fp16 a 512 x 512, cabe holgadamente en GPUs de 8 GB y permite procesar lotes grandes con latencias de ~20 ms por imagen.
- Integración en pipelines de CI/CD de visión: la verificación SHA-256 de pesos y la paridad numérica con el código original (max |diff| <= 6,3e-06 en CPU fp32) facilitan tests de regresión reproducibles.

## Benchmarks y rendimiento

Precisión en el dataset público DAEFR CelebA-Test (3 000 caras alineadas 512 x 512, PSNR / SSIM en RGB):

| Variante | Original fp32 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|
| `gfpgan-v1.4` | 20,91 / 0,5855 | 20,90 / 0,5854 | 20,91 / 0,5855 | 20,90 / 0,5854 |

Rendimiento de inferencia (512 x 512, RTX 5060 Ti 16 GB, sm_120):

| Métrica | Original | Portable | Kernels |
|---|---|---|---|
| Tiempo (ms) | 21,9 | 21,2 | 18,0 |
| Memoria pico asignada / reservada (MiB) | 563 / 670 | 505 / 528 | 473 / 530 |
| Carga del modelo (s) | 0,86 | 1,04 | 0,78 |
| Primera llamada (s) | 0,33 | 0,25 | 0,07 |

Optimizaciones adicionales (512 x 512):

| Configuración | Tiempo | Memoria pico asignada / reservada (MiB) | Preparación |
|---|---|---|---|
| Portable | 21,2 ms | 505 / 528 | — |
| `torch.compile` | 12,5 ms | 360 / 428 | 27,3 s (primera llamada en frío) |
| TensorRT fp16 | 15,8 ms | 609 / 644 | 115 s (build ONNX + engine) |
| Kernels | 18,0 ms | 473 / 530 | — |

Paridad con el código original: CPU fp32 max |diff| <= 6,3e-06; GPU fp16 (portable y kernels) mean |diff| <= 0,00051 y p99 <= 0,0022.

## Requisitos de hardware

- VRAM estimada: ~0,5 GiB de memoria pico asignada en fp16 a 512 x 512 (505 MiB portable, 473 MiB kernels); ~0,6 GiB reservada. Con `torch.compile` baja a 360 MiB asignados.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA; probado en RTX 5060 Ti 16 GB (sm_120). Para lotes grandes o imágenes de mayor resolución conviene más VRAM.
- Cabe en GPU consumer: sí, holgadamente en cualquier GPU con 4 GB o más (RTX 3060, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: librería `fastforks` (`pip install fastforks`), backends `portable` (PyTorch) y `kernels` (kernels CUDA propios), `torch.compile` y TensorRT fp16. El modelo original también se puede ejecutar con el código de TencentARC.
- Latencia y throughput: ~18-22 ms por imagen 512 x 512 en RTX 5060 Ti; con `torch.compile` ~12,5 ms. El procesamiento por teselas permite imágenes mayores con coste proporcional al número de teselas.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GFPGAN v1.4 (fastforks) | Restauración facial con prior StyleGAN2 | 512 x 512 | Apache-2.0 | Hugging Face (card) + GitHub | Optimizado con kernels CUDA; ~18-22 ms por imagen |
| CodeFormer | Restauración facial con transformer + codebook | 512 x 512 | S-Lab License (restringida) | GitHub oficial | Alternativa frecuente; licencia menos permisiva |
| RestoreFormer | Restauración facial con transformer | 512 x 512 | Apache-2.0 | GitHub oficial | Enfoque transformer sobre prior aprendido |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo restaura recortes faciales alineados: no detecta, alinea ni pega rostros en la imagen original; requiere pipeline externo.
- Sesgos conocidos: al entrenarse sobre FFHQ, el prior facial puede favorecer rasgos demográficos sobrerrepresentados en ese dataset y producir rostros con apariencia homogénea o "idealizada".
- Riesgo de alucinación visual: el prior generativo puede inventar detalle facial plausible pero no fiel al sujeto original, especialmente con degradaciones severas.
- La comparación etiquetada solo reporta PSNR y SSIM sobre recortes CelebA-Test emparejados de 512 x 512; no hay evaluación en otros datasets en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero la model card advierte que el paquete es de uso de investigación y recomienda revisar las cadenas de licencia originales antes de cualquier otro uso.
- Nivel experimental: el empaquetado `fastforks` está marcado como experimental y la API puede cambiar.
- El backend `kernels` requiere un kernel precompilado para la arquitectura GPU concreta.
- No apto para texto, código, razonamiento ni tareas multimodales más allá de imagen a imagen.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/gfpgan
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original GFPGAN: https://github.com/TencentARC/GFPGAN (commit `7552a7791caa`)
- Pesos originales: https://github.com/TencentARC/GFPGAN/releases/download/v1.3.0/GFPGANv1.4.pth
- Licencia original: https://github.com/TencentARC/GFPGAN/blob/7552a7791caad982045a7bbe5634bbf1cd5c8679/LICENSE
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Paper (Wang et al., CVPR 2021): no disponible en la información proporcionada
