# fastforks/span

## Resumen

SPAN (Small Parameter-free Attention Network) es una red neuronal convolucional ligera para superresolución de imágenes bicúbica, presentada por Wan et al. en CVPRW 2024 y ganadora de la categoría eficiente del desafío NTIRE 2024. El modelo resuelve la tarea de restaurar imágenes de baja resolución a alta resolución, con variantes de factor x2 y x4, y destaca por su reducidísimo coste computacional: alrededor de 0,4 millones de parámetros en inferencia.

Esta ficha documenta el repositorio `fastforks/span`, que es únicamente una model card de integración: no aloja pesos, sino que describe cómo la librería fastforks descarga los pesos originales de los autores y los verifica mediante SHA-256. El modelo original está desarrollado por el equipo de Hongyuanyu y publicado bajo licencia Apache-2.0, lo que permite uso comercial.

Su relevancia actual radica en que ofrece una alternativa de muy baja latencia y bajo consumo de memoria para pipelines de upscaling en producción, con tiempos de inferencia de 14-15 ms por imagen de 512x512 en una GPU consumer (RTX 5060 Ti) y un pico de memoria de unos 487 MiB. No es un modelo generativo ni multimodal: es una red de restauración puramente convolucional orientada a PSNR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con seis bloques de atención sin parámetros (convoluciones 3x3 re-parametrizadas, atención = sigmoid(features) - 0.5) y upsampler pixel-shuffle |
| Parametros totales | Aproximadamente 0,4 M en inferencia (48 canales en las variantes publicadas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible (fp32 y fp16 documentados; no se listan cuantizaciones formales) |
| Idiomas soportados | No aplica (modelo de imagen) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | `.pth` (PyTorch); no se alojan en el repo, se descargan desde enlaces del autor |
| Escalas soportadas | x2 y x4 |
| Entrada | Una imagen RGB, cualquier H x W >= 4 |
| Salida | Imagen RGB restaurada en [0, 1], escala x2 o x4 |
| Backends | `portable` y `kernels` |
| Repositorio de pesos | Externo (Google Drive del autor), verificado por SHA-256 |

## Arquitectura y entrenamiento

SPAN es una red convolucional pura, sin componentes transformer ni mecanismos de atención con parámetros aprendidos. Consta de seis bloques de atención "parameter-free": las convoluciones 3x3 se re-parametrizan en inferencia y la atención se calcula como `sigmoid(features) - 0.5`, una operación sin pesos adicionales que modula las activaciones. El upsampling se realiza mediante pixel-shuffle, lo que permite factores x2 y x4 con un coste muy contenido. Las variantes publicadas usan 48 canales.

El entrenamiento se realizó sobre el dataset DF2K, compuesto por DIV2K (1000 imágenes 2K del desafío NTIRE 2017) y Flickr2K (2650 imágenes 2K de Flickr, del trabajo EDSR). Las imágenes de alta resolución se degradaron mediante downsampling bicúbico para generar los pares LR/HR. El objetivo de entrenamiento está orientado a PSNR, no a percepción visual, lo que explica su comportamiento conservador y su buena métrica objetiva pero su menor capacidad de generar detalle realista frente a modelos GAN como Real-ESRGAN. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de restauración.

## Capacidades

- Superresolución de imágenes con factores x2 y x4 sobre entradas bicúbicas.
- Restauración de imagen RGB a imagen RGB, con salida normalizada en [0, 1].
- Procesamiento de imágenes de cualquier tamaño H x W >= 4, con redimensionado o padding interno.
- Ejecución por teselas solapadas mediante el parámetro `tile=`, pensada para imágenes grandes (equivalente al comportamiento de ComfyUI).
- Inferencia en fp32 y fp16, con paridad numérica verificada frente al código original (max |diff| <= 1e-05 en CPU fp32; error absoluto medio <= 0.02 y p99 <= 0.25 en GPU fp16).
- Dos backends: `portable` (PyTorch) y `kernels` (kernels optimizados), con aceleración de hasta 1,8x frente al código original.
- Compatibilidad con `torch.compile` y TensorRT (exportación ONNX + construcción de engine).
- No soporta tool calling, agentes, texto, visión semántica, audio ni razonamiento multi-paso: es exclusivamente image-to-image.

## Casos de uso

- Restauración de imágenes en pipelines de preprocesado: el modelo puede ampliar capturas de baja resolución antes de pasarlas a un detector o clasificador, con 14-15 ms por imagen de 512x512 y solo 487 MiB de pico en el backend `kernels`, lo que permite procesar lotes grandes sin agotar VRAM.
- Upscaling en aplicaciones de edición fotográfica: integrado vía `tile=` para imágenes de hasta 1988x2880 (probado en RTX 5060 Ti con 12,9 GiB de pico), adecuado para revelado digital y exportación a resoluciones mayores.
- Mejora de miniaturas y assets web: al ser un modelo de 0,4 M de parámetros con tiempos de carga de 0,10 s en modo portable, puede desplegarse en servicios de generación de thumbnails sin coste apreciable de arranque.
- Restauración de capturas de pantalla y documentos escaneados: la naturaleza bicúbica y orientada a PSNR del modelo lo hace apropiado para texto e imágenes sintéticas donde se prioriza fidelidad métrica sobre realismo perceptual.
- Preprocesado para modelos generativos: usar SPAN como etapa previa de upscaling determinista antes de un modelo de difusión, reduciendo el coste de generación a alta resolución.
- Procesamiento por lotes en GPU consumer: con backend `kernels` y TensorRT (7,98-8,28 ms por 512x512), encaja en estaciones de trabajo con RTX 4090 o RTX 5060 Ti para tareas de restauración masiva.
- Integración en ComfyUI y flujos de nodos: el soporte de teselas imita el comportamiento de ComfyUI, facilitando su incorporación a grafos de restauración existentes.

## Benchmarks y rendimiento

Precisión sobre DIV2K validation (100 imágenes, LR bicúbico oficial, una pasada sin teselas, PSNR/SSIM en canal Y):

| Variante | Dataset | Original fp32 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `span-x4` | DIV2K val, bicubic x4 | 30,47 / 0,8382 | 30,47 / 0,8382 | 30,47 / 0,8382 | 30,47 / 0,8382 |
| `span-x2` | DIV2K val, bicubic x2 | 36,20 / 0,9460 | 36,20 / 0,9460 | 36,20 / 0,9460 | 36,20 / 0,9460 |

Rendimiento y memoria en restauración sintética 512x512 (RTX 5060 Ti 16 GB, sm_120):

| Modelo | Tiempo original | Portable | Kernels | Aceleración kernels vs original | Pico memoria portable (MiB) | Pico memoria kernels (MiB) |
|---|---|---|---|---|---|---|
| `span-x2` | 24,6 ms | 23,5 ms | 14,9 ms | 1,6x | 607 / 662 | 487 / 522 |
| `span-x4` | 26,9 ms | 24,2 ms | 14,6 ms | 1,8x | 607 / 662 | 487 / 522 |

`torch.compile` y TensorRT (512x512):

| Modelo | Portable | Compile | TensorRT fp16 | Kernels | Compile (cold) | ONNX + engine |
|---|---|---|---|---|---|---|
| `span-x2` | 23,5 ms | 13,2 ms | 7,98 ms | 14,9 ms | 7,26 s | 9,60 s |
| `span-x4` | 24,2 ms | 13,2 ms | 8,28 ms | 14,6 ms | 4,57 s | 9,80 s |

No se han publicado resultados de benchmarks frente a otros modelos de superresolución en la información disponible; los datos anteriores comparan los modos de ejecución de fastforks con el código original del autor.

## Requisitos de hardware

- VRAM estimada: unos 487 MiB de pico asignado (522 MiB reservado) en backend `kernels` para 512x512; unos 607 MiB en modo portable. Para imágenes de 1988x2880 se midieron 12,9 GiB de pico asignado y 14,0 GiB reservado en fp16.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; probado en RTX 5060 Ti 16 GB (sm_120). Para imágenes grandes se recomienda al menos 16 GB de VRAM o el modo teselado.
- Cabe en GPU consumer: sí, ampliamente; con 0,4 M de parámetros y ~500 MiB de pico para 512x512, funciona en GPUs de gama media e incluso en CPU en fp32 (con paridad numérica verificada).
- Opciones de despliegue: librería fastforks (backends `portable` y `kernels`), PyTorch nativo, `torch.compile`, TensorRT vía exportación ONNX, y ejecución por teselas para imágenes grandes.
- Latencia y throughput: 14,6-14,9 ms por imagen 512x512 en `kernels`; 7,98-8,28 ms con TensorRT fp16; 13,2 ms con `torch.compile`. Carga del modelo de 0,10 s en portable y primera llamada de 0,05-0,10 s en kernels.

## Comparativa con modelos similares

| Modelo | Parametros | Escalas | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPAN (fastforks) | ~0,4 M | x2, x4 | Bicúbico, orientado a PSNR | Apache-2.0 | Pesos externos vía fastforks |
| Real-ESRGAN | No disponible en la informacion | x2, x4 | Degradaciones reales, perceptual | No disponible en la informacion | Público |
| EDSR | No disponible en la informacion | Múltiples | Residual, orientado a PSNR | No disponible en la informacion | Público |

La model card señala explícitamente que Real-ESRGAN está entrenado para degradaciones del mundo real y no para bicúbico, por lo que su PSNR en DIV2K no es comparable directamente con la de SPAN. No se dispone de datos de benchmarks cruzados con EDSR ni con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio `fastforks/span` no contiene pesos: es solo una model card. La disponibilidad real depende de los enlaces externos del autor (Google Drive) y de la verificación SHA-256.
- El modelo está entrenado para degradaciones bicúbicas; su rendimiento en imágenes con ruido real, compresión JPEG o artefactos de sensor no está documentado y probablemente sea inferior al de modelos orientados a degradaciones reales.
- El objetivo es PSNR, no percepción visual: puede producir resultados suaves o con menor detalle textural que modelos GAN.
- No es un modelo generativo ni multimodal: no admite texto, audio, tool calling ni razonamiento. Su uso está acotado a image-to-image.
- Para imágenes grandes sin teselado se requieren ~13-14 GiB de VRAM; sin GPU adecuada debe usarse `tile=` o CPU.
- La licencia Apache-2.0 permite uso comercial según la evidencia enlazada, pero la model card advierte que el paquete original es de "research-use" y recomienda revisar las cadenas de licencia antes de otros usos.
- No se documentan sesgos (no aplica a un modelo de imagen) ni tasas de alucinación; el riesgo principal es la pérdida de detalle en dominios fuera de distribución.
- El backend `kernels` tiene un tiempo de carga mayor (1,11-2,88 s) que portable (0,10 s), lo que puede penalizar despliegues con arranques frecuentes.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/span
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels para backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de SPAN: https://github.com/hongyuanyu/SPAN (commit c77a5917759f)
- Licencia del código original: https://github.com/hongyuanyu/SPAN/blob/c77a5917759f09e66fbc7124220c5afc5ee221e5/LICENSE.txt
- README del código original: https://github.com/hongyuanyu/SPAN/blob/c77a5917759f09e66fbc7124220c5afc5ee221e5/README.md
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Pesos `span-x2`: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1iYUA2TzKuxI0vzmA-UXr_nB43XgPOXUg
- Pesos `span-x4`: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1iYUA2TzKuxI0vzmA-UXr_nB43XgPOXUg
