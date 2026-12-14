# fastforks/swinir

## Resumen

SwinIR (fastforks) es una implementación del modelo SwinIR de restauración de imágenes (Liang et al., ICCVW 2021) empaquetada para la librería fastforks. SwinIR combina grupos residuales de capas Swin Transformer (atención por ventanas de 8 x 8, desplazadas en capas alternas) entre un stem convolucional y un upsampler, y resuelve tareas de superresolución y restauración de imagen. El repositorio es únicamente una model card: no aloja pesos, sino que descarga los pesos originales de los autores y los verifica mediante SHA-256.

El paquete expone cuatro variantes: `swinir-m-x2` y `swinir-m-x4` (modelos clásicos entrenados con degradación bicúbica y objetivo PSNR sobre DF2K) y `swinir-m-x4-real` y `swinir-l-x4-real` (modelos GAN de superresolución x4 en condiciones reales, con degradaciones BSRGAN; la variante L tiene 9 grupos y 240 canales). La tarea declarada es restauración, el pipeline es image-to-image y el estado es experimental.

Su relevancia práctica está en el rendimiento de inferencia: sobre una RTX 5060 Ti de 16 GB, la implementación con kernels propios reduce el tiempo de restauración de 512x512 de 3709 ms (código original) a 896 ms en `swinir-l-x4-real`, es decir, una aceleración de 4,1x, y de 3497 ms a 576 ms en `swinir-m-x4` (6,1x). El modelo acepta entradas de cualquier tamaño H x W >= 32 (padded a múltiplo de 32) y soporta procesado por teselas para imágenes grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SwinIR: grupos residuales de capas Swin Transformer (atención por ventanas 8x8, desplazadas cada dos capas) entre stem convolucional y upsampler |
| Parametros totales | no disponible (variante M y variante L; la L usa 9 grupos y 240 canales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); entrada de cualquier H x W >= 32, padded a múltiplo de 32 |
| Tipos de cuantizacion | fp16 (portable y kernels); fp32 en el código original; TensorRT en fp16 |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | Apache-2.0 (código y pesos de las cuatro variantes; uso comercial permitido) |
| Formato de pesos | `.pth` (PyTorch), descargados desde los enlaces de los autores y verificados por SHA-256 |

## Arquitectura y entrenamiento

SwinIR es un transformer de imagen con atención local por ventanas: cada bloque aplica self-attention dentro de ventanas de 8 x 8 píxeles y, en capas alternas, desplaza la ventana para permitir interacción entre regiones vecinas. Los bloques se agrupan en grupos residuales con conexiones skip, situados entre un stem convolucional y un módulo de upsampling. Las variantes M y L se diferencian en profundidad y anchura (la L usa 9 grupos y 240 canales).

Los modelos clásicos (`swinir-m-x2`, `swinir-m-x4`) se entrenaron sobre imágenes de alta resolución de DF2K (DIV2K, 1000 imágenes 2K del NTIRE 2017, más Flickr2K, 2650 imágenes 2K de Flickr) con degradación bicúbica y objetivo PSNR. Las variantes reales (`swinir-m-x4-real`, `swinir-l-x4-real`) se entrenaron con degradaciones BSRGAN y objetivo GAN para superresolución x4 en condiciones reales. No se detalla en la información disponible el número de tokens ni la composición exacta del dataset más allá de DF2K.

## Capacidades

- Superresolución de imagen x2 y x4 según la variante.
- Restauración de imagen en condiciones reales (variantes `-real`, entrenadas con degradaciones BSRGAN).
- Entrada de una imagen RGB y salida de la imagen restaurada a `model.scale` veces el tamaño de entrada, en RGB [0, 1].
- Procesado por teselas solapadas (`tile=`) para imágenes grandes, con el mismo enfoque que ComfyUI.
- Entrada de cualquier tamaño H x W >= 32, con padding a múltiplo de 32.
- Backends `portable` y `kernels` (kernels propios publicados en `fastforks/kernels`).
- Compatibilidad con `torch.compile`, exportación ONNX y TensorRT (fp16).
- No soporta texto, tool calling, agentes ni capacidades multilingües: es un modelo puramente image-to-image.

## Casos de uso

- Restauración de fotografías antiguas o de baja calidad: las variantes `-real` están entrenadas con degradaciones BSRGAN, por lo que son adecuadas para imágenes con ruido, desenfoque y compresión reales, no solo para degradación bicúbica.
- Superresolución de material de archivo x2 o x4: `swinir-m-x2` y `swinir-m-x4` ofrecen el modo clásico PSNR, útil cuando la degradación es conocida y bicúbica.
- Mejora de miniaturas y assets web: el procesado por teselas permite escalar imágenes grandes con memoria acotada, y la inferencia en 512x512 en 553-896 ms con kernels hace viable el procesado por lotes.
- Preprocesado en pipelines de visión por computador: restaurar imágenes antes de tareas de detección o segmentación para mejorar la calidad de entrada.
- Integración en aplicaciones de escritorio o servidores con GPU de consumo: los picos de memoria medidos (1,3-2,4 GiB asignados en 512x512 con kernels) caben en GPUs de 8 GB o más.
- Despliegue con aceleración TensorRT: la ruta ONNX + engine permite reducir el tiempo de 512x512 a 719-1118 ms según variante, a costa de 5-9 GiB de memoria pico durante la preparación.
- Restauración por lotes en producción con `torch.compile`: útil cuando se prioriza simplicidad de despliegue sobre latencia mínima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (PSNR, SSIM) en la información disponible. Sí se incluyen mediciones de velocidad y memoria sobre RTX 5060 Ti 16 GB (sm_120), restauración sintética 512x512:

| Modelo | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico kernels (MiB, asignada/reservada) |
|---|---|---|---|---|---|
| `swinir-l-x4-real` | 3709 | 1218 | 896 | 4,1x | 1600 / 1794 |
| `swinir-m-x2` | 3252 | 739 | 553 | 5,9x | 1353 / 1454 |
| `swinir-m-x4` | 3497 | 767 | 576 | 6,1x | 1354 / 1456 |
| `swinir-m-x4-real` | 2462 | 1242 | 584 | 4,2x | 1353 / 1814 |

Tiempos de carga y primera llamada (segundos):

| Modelo | Carga original | Carga portable | Carga kernels | Primera llamada original | Primera llamada portable | Primera llamada kernels |
|---|---|---|---|---|---|---|
| `swinir-l-x4-real` | 2,15 | 0,70 | 1,46 | 5,95 | 2,19 | 1,10 |
| `swinir-m-x2` | 2,95 | 0,67 | 0,43 | 4,49 | 0,85 | 0,63 |
| `swinir-m-x4` | 2,07 | 0,44 | 1,28 | 3,27 | 1,36 | 0,65 |
| `swinir-m-x4-real` | 2,06 | 0,40 | 1,31 | 3,33 | 1,39 | 0,70 |

Con `torch.compile` y TensorRT (512x512): portable 739-1242 ms, compile 781-1426 ms, TensorRT fp16 719-1118 ms, kernels 553-896 ms. La preparación de TensorRT (ONNX + build del engine) tarda 102-193 s y consume 5,1-9,3 GiB de memoria pico.

## Requisitos de hardware

- VRAM estimada: 1,3-2,4 GiB asignados en 512x512 con kernels según variante; hasta 11,0 GiB asignados y 14,4 GiB reservados en 1024x1024 con `swinir-m-x4` en modo portable.
- GPUs probadas: RTX 5060 Ti 16 GB (sm_120). No se documentan otras GPU en la información disponible.
- Cabe en GPU de consumo: sí, con 8 GB o más para 512x512; se recomienda 16 GB para entradas de 1024x1024.
- Despliegue: backend portable (PyTorch), backend kernels, `torch.compile`, ONNX Runtime y TensorRT fp16.
- Latencia: 553-896 ms por imagen 512x512 con kernels; throughput no documentado.
- Memoria en TensorRT: el engine más torch ocupa 5,1-9,3 GiB pico, muy superior al backend nativo.

## Comparativa con modelos similares

| Modelo | Tipo | Escala | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SwinIR (fastforks) | Swin Transformer | x2, x4 | Apache-2.0 | Pesos en enlaces de los autores, verificados por SHA-256 | Backends portable y kernels, TensorRT, teselas |
| SwinIR original (JingyunLiang) | Swin Transformer | x2, x4 | Apache-2.0 (según evidencia de licencia) | GitHub releases | Código de referencia sin optimizaciones de inferencia |
| Otros modelos de restauración | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El repositorio no aloja pesos: la descarga depende de los enlaces de los autores y de la verificación SHA-256; si esos enlaces cambian, el flujo se rompe.
- El estado es experimental y la librería fastforks es específica del ecosistema; no hay integración documentada con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de imagen).
- No hay datos de calidad (PSNR/SSIM) publicados en la información disponible; no se puede evaluar la fidelidad de la restauración sin ejecutar el modelo.
- Las variantes `-real` están entrenadas con degradaciones BSRGAN y pueden introducir artefactos o texturas sintéticas en imágenes con degradaciones distintas.
- La superresolución x4 amplifica artefactos de la entrada; no recupera información inexistente y puede alucinar detalles finos.
- La licencia Apache-2.0 cubre código y pesos según la model card, pero esta advierte de que el paquete original es de uso de investigación y recomienda revisar las cadenas de licencia antes de otros usos.
- Los benchmarks de velocidad se midieron únicamente en una RTX 5060 Ti 16 GB; el rendimiento en otras GPU puede diferir.
- No soporta texto, idiomas ni razonamiento: cualquier caso de uso lingüístico está fuera de su alcance.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/swinir
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original de SwinIR: https://github.com/JingyunLiang/SwinIR
- Licencia del código original: https://github.com/JingyunLiang/SwinIR/blob/6545850fbf8df298df73d81f3e8cba638787c8bd/LICENSE
- Releases de pesos originales: https://github.com/JingyunLiang/SwinIR/releases/tag/v0.0
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/restoration/models/swinir/card.toml
