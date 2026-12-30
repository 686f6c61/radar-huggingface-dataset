# fastforks/span

## Resumen

SPAN (fastforks) es un modelo de super-resolución bicúbica de imagen a imagen que implementa la arquitectura SPAN presentada por Wan et al. en CVPRW 2024, ganadora de la NTIRE 2024 en super-resolución eficiente. El modelo es una red pequeña de aproximadamente 0,4 M de parámetros en inferencia, formada por seis bloques de atención sin parámetros con convoluciones 3 x 3 re-parametrizadas y un módulo de pixel-shuffle para el aumento de escala, entrenada para optimizar PSNR.

El repositorio Hugging Face de `fastforks/span` actúa únicamente como model card y no aloja pesos: el código de fastforks descarga los checkpoints originales de los autores y los verifica mediante SHA-256. Se distribuyen dos variantes, `span-x2@1` y `span-x4@1`, con 48 canales, ambos bajo licencia Apache-2.0 y con uso comercial permitido.

Su relevancia radica en la eficiencia: con un modelo de menos de medio millón de parámetros ofrece latencias de 5,2-5,6 ms por imagen de 512x512 mediante el backend de kernels en una RTX 5060 Ti, lo que lo hace adecuado para pipelines de restauración y escalado de imagen en producción donde el coste computacional y la memoria son críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SPAN: red de super-resolución con seis bloques de atención sin parámetros, convoluciones 3 x 3 re-parametrizadas y upsampler pixel-shuffle |
| Parametros totales | Aproximadamente 0,4 M en inferencia |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen); entrada de cualquier alto x ancho >= 4, redimensionada o con padding interno |
| Tipos de cuantizacion | fp16 y fp32 (según la información disponible) |
| Idiomas soportados | No aplica (modelo de imagen) |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoints `.pth` originales de los autores (no alojados en este repositorio); el repositorio es solo model card |

## Arquitectura y entrenamiento

SPAN se basa en una red feed-forward para super-resolución bicúbica compuesta por seis bloques de atención sin parámetros. Cada bloque emplea convoluciones 3 x 3 re-parametrizadas y una atención definida como `sigmoid(features) - 0.5`, seguida de un upsampler de pixel-shuffle que produce la imagen de salida ampliada por un factor de escala (x2 o x4). Las variantes publicadas utilizan 48 canales y se entrenaron con el objetivo de PSNR.

El entrenamiento emplea DF2K, la combinación de DIV2K (1000 imágenes 2K del NTIRE 2017 de super-resolución) y Flickr2K (2650 imágenes 2K de Flickr usadas en EDSR), con imágenes HR reducidas bicúbicamente para generar los pares de entrenamiento. No se menciona en la información disponible el uso de RLHF, DPO ni etapas de ajuste por preferencias humanas.

## Capacidades

- Super-resolución de imagen bicúbica con factores de escala x2 y x4 (`span-x2` y `span-x4`).
- Restauración y escalado de imágenes RGB: entrada de una imagen RGB, salida de tamaño `model.scale` x la entrada, con valores RGB en [0, 1].
- Procesamiento de imágenes grandes mediante teselado con solapamiento (`tile=`), análogo a ComfyUI.
- Entradas de cualquier tamaño H x W >= 4, con redimensionado o padding interno.
- Dos backends de ejecución: `portable` (PyTorch estándar) y `kernels` (kernel optimizado), además de compatibilidad con `torch.compile` y TensorRT.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling ni agentes: es exclusivamente un modelo image-to-image.

## Casos de uso

- Mejora de miniaturas y fotografías en plataformas de contenido: aplicar `span-x2` o `span-x4` a imágenes subidas por usuarios para generar versiones de mayor resolución con más de 30 dB de PSNR en x4 sobre DIV2K, adecuado porque el modelo ocupa pocos recursos y puede ejecutarse en GPU consumer.
- Restauración de imágenes históricas o de baja resolución en archivos digitales: el modelo escala imágenes bicúbicamente degradadas hasta 1988x2880 mediante teselado, manteniendo detalles fieles en escenarios de preservación donde no se desea síntesis generativa.
- Upescalado en pipelines de e-commerce: ampliar imágenes de producto antes de su publicación con latencias de 10-11 ms por lote de 480x640 en backend `kernels`, integrable en procesos de carga de catálogo.
- Preprocesado para modelos de visión por computador: aumentar la resolución de entradas en pipelines de detección o segmentación para mejorar la precisión en objetos pequeños, con memoria pico moderada (alrededor de 173-316 MiB para 512x512 y 480x640).
- Integración en herramientas de edición como ComfyUI: el soporte de procesamiento por tiles con solapamiento permite encadenar el modelo como nodo de upscaling en flujos de trabajo de restauración de imagen.
- Escalado en aplicaciones móviles o de borde con GPU: el modelo de aproximadamente 0,4 M de parámetros puede desplegarse como ONNX o TensorRT (por ejemplo, 7,98 ms en 512x512 en la configuración medida), lo que lo hace viable para entornos con recursos limitados.
- Producción de fondos y texturas a partir de recursos de baja resolución: generar versiones 12 MP (3000x4000) o superiores mediante teselado, aunque con requerimientos de memoria a considerar (la prueba de 1988x2880 alcanzó 12,9 GiB pico en la RTX 5060 Ti 16 GB).

## Benchmarks y rendimiento

### Precisión en DIV2K validation (PSNR / SSIM Y, imágenes redondeadas a uint8, recorte de borde de `scale` px)

| Variante | Conjunto | Original fp32 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `span-x4` | DIV2K validation (100 imágenes), bicubic x4 LR -> HR | 30,47 / 0,8382 | 30,47 / 0,8382 | 30,47 / 0,8382 | 30,47 / 0,8382 |
| `span-x2` | DIV2K validation (100 imágenes), bicubic x2 LR -> HR | 36,20 / 0,9460 | 36,20 / 0,9460 | 36,20 / 0,9460 | 36,20 / 0,9460 |

### Velocidad y memoria (512x512, RTX 5060 Ti 16 GB, sm_120)

| Variante | Original | Portable | Kernels | Speed-up kernels vs original | Speed-up kernels vs portable | Memoria pico (MiB, allocated/reserved): original | portable | kernels |
|---|---|---|---|---|---|---|---|---|
| `span-x2` | 24,6 ms | 17,0 ms | 5,24 ms | 4,7x | 3,2x | 611 / 648 | 487 / 522 | 173 / 182 |
| `span-x4` | 26,9 ms | 17,6 ms | 5,61 ms | 4,8x | 3,1x | 611 / 648 | 487 / 522 | 173 / 182 |

### `torch.compile` y TensorRT (512x512)

| Variante | Portable | Compile | TensorRT (fp16) | Kernels | Preparación compile (primera llamada en frío) | ONNX + build de engine | Memoria pico (MiB, alloc/reserved): TensorRT (engine + torch) |
|---|---|---|---|---|---|---|---|
| `span-x2` | 17,0 ms | 13,2 ms | 7,98 ms | 5,24 ms | 7,26 s | 9,60 s | 243 / 266 |
| `span-x4` | 17,6 ms | 13,2 ms | 8,28 ms | 5,61 ms | 4,57 s | 9,80 s | 319 / 346 |

### Velocidad y memoria pico en tamaños fijos

| Variante | Modo | 480x640 | 1080x1920 |
|---|---|---|---|
| `span-x2` | portable | 20,4 ms / 570 / 676 MiB | 146,9 ms / 3849 / 4254 MiB |
| `span-x2` | kernels | 10,1 ms / 273 / 306 MiB | 66,3 ms / 1843 / 1880 MiB |
| `span-x4` | portable | 21,5 ms / 570 / 676 MiB | 153,3 ms / 3849 / 4254 MiB |
| `span-x4` | kernels | 11,0 ms / 316 / 346 MiB | 72,2 ms / 2127 / 2164 MiB |

Formato de las celdas de tamaño fijo: tiempo (ms) / memoria pico allocated / memoria pico reserved (MiB).

### Arranque y primera llamada

| Variante | Carga (s): original | portable | kernels | Primera llamada (s): original | portable | kernels |
|---|---|---|---|---|---|---|
| `span-x2` | 0,23 | 0,15 | 0,18 | 0,32 | 0,13 | 0,04 |
| `span-x4` | 0,45 | 0,24 | 0,27 | 0,58 | 0,07 | 0,07 |

Máximo probado (portable, fp16, RTX 5060 Ti 16 GB): `span-x2` y `span-x4` con entrada 1988x2880, 12,9 GiB pico allocated y 14,0 GiB reserved.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - 512x512: alrededor de 173-182 MiB (kernels), 204-222 MiB (compile) y 243-346 MiB (TensorRT).
  - 480x640: 273-316 MiB (kernels) y 570-676 MiB (portable).
  - 1080x1920: 1843-2127 MiB (kernels) y 3849-4254 MiB (portable).
  - Imágenes muy grandes (1988x2880): 12,9 GiB pico allocated, 14,0 GiB reserved en portable fp16.
- GPU recomendadas: la información disponible solo documenta pruebas en NVIDIA GeForce RTX 5060 Ti 16 GB (sm_120). No se especifican recomendaciones para A100, H100 u otras GPUs.
- Cabe en GPU consumer: sí; con el backend `kernels` y resolución 512x512 se requieren menos de 200 MiB de memoria pico, muy por debajo de la VRAM de GPUs consumer actuales. Para imágenes de alta resolución (12 MP o más) se recomienda una GPU de 16 GB o superior.
- Opciones de despliegue: backends `portable` (PyTorch) y `kernels` de fastforks, `torch.compile` y TensorRT (con exportación ONNX). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de imagen de este tipo.
- Latencia y throughput estimados (RTX 5060 Ti 16 GB, sm_120): 5,24 ms (`span-x2`) y 5,61 ms (`span-x4`) por imagen de 512x512 con `kernels`; 10,1-11,0 ms para 480x640; 66,3-72,2 ms para 1080x1920. El modelo está pensado para inferencia individual, no se publican cifras de throughput en batching.

## Comparativa con modelos similares

La información disponible no proporciona comparaciones de benchmark con otros modelos de super-resolución, salvo la mención a Real-ESRGAN, cuyo PSNR no es comparable al estar entrenado para degradaciones del mundo real en lugar de bicúbicas.

| Modelo | Escalas | Parámetros | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| `span-x2` / `span-x4` (este modelo) | x2, x4 | Aproximadamente 0,4 M | Super-resolución bicúbica con atención sin parámetros | Apache-2.0 | Optimizado para PSNR; ganador NTIRE 2024 super-resolution eficiente |
| Real-ESRGAN | x1, x2, x3, x4 | No disponible | Restauración de degradaciones reales | No disponible en la información | PSNR no comparable por entrenamiento con degradaciones reales |
| Modelos SPAN originales | x2, x4 | Aproximadamente 0,4 M | Misma arquitectura, código de referencia de los autores | Apache-2.0 | Mismo checkpoint, protocolo y resultados que la implementación fastforks |

## Limitaciones y advertencias

- El modelo está entrenado para super-resolución bicúbica; no está diseñado para degradaciones del mundo real (ruido, compresión JPEG, desenfoque), a diferencia de modelos como Real-ESRGAN.
- No se han documentado sesgos específicos ni evaluación de calidad perceptual (LPIPS, NIQE) más allá de PSNR y SSIM.
- Riesgo de artefactos en imágenes con estructuras finas o contenido fuera del dominio de DIV2K/Flickr2K (fotografía natural de escenas).
- Uso comercial permitido por la licencia Apache-2.0 de los pesos y del código, según la tabla de variantes de la model card; se recomienda revisar las cadenas de licencia del código original antes de otros usos, tal y como advierte el autor.
- Este repositorio no contiene los pesos: la obtención de los checkpoints depende de enlaces externos (Google Drive) y de sus hashes SHA-256 completos disponibles en `card.toml`.
- El tamaño máximo probado de imagen (1988x2880) requiere aproximadamente 12,9 GiB de memoria pico allocated con el backend portable; para entradas mayores conviene usar teselado (`tile=`) o el backend de kernels para reducir el consumo hasta aproximadamente 2 GiB en 1080x1920.
- No se proporcionan idiomas ni capacidades multimodales: el modelo no admite texto ni otras modalidades más allá de la imagen de entrada y salida.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/span
- Repositorio de código fastforks: https://github.com/kleinicke/fastforks
- Definición de la variante y hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/restoration/models/span/card.toml
- Documentación de benchmarks de fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código original de SPAN: https://github.com/hongyuanyu/SPAN
- Licencia del código original: https://github.com/hongyuanyu/SPAN/blob/c77a5917759f09e66fbc7124220c5afc5ee221e5/LICENSE.txt
- README del código original: https://github.com/hongyuanyu/SPAN/blob/c77a5917759f09e66fbc7124220c5afc5ee221e5/README.md
- Pesos `span-x2` (autor): https://drive.usercontent.google.com/download?export=download&confirm=t&id=1iYUA2TzKuxI0vzmA-UXr_nB43XgPOXUg
- Pesos `span-x4` (autor): https://drive.usercontent.google.com/download?export=download&confirm=t&id=1iYUA2TzKuxI0vzmA-UXr_nB43XgPOXUg
