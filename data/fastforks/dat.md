# fastforks/dat

## Resumen

DAT (fastforks) es un paquete de inferencia para los modelos DAT (*Dual Aggregation Transformer*) de superresolución de imagen, presentados originalmente por Chen et al. en ICCV 2023. El repositorio `fastforks/dat` no aloja pesos propios: actúa como model card y mecanismo de descarga verificada de los checkpoints oficiales de los autores, comprobando su integridad mediante SHA-256. Está pensado para integrarse en el ecosistema fastforks, que ofrece backends `portable` (PyTorch) y `kernels` (CUDA optimizado).

El modelo resuelve la tarea de *image restoration* en su variante de superresolución x4: recibe una imagen RGB y devuelve una versión ampliada cuatro veces, con foco en degradaciones bicúbicas. Incluye tres variantes con distintos compromisos de calidad y coste computacional: `dat-x4` (modelo principal), `dat-2-x4` (con expansión 2x en la red feed-forward) y `dat-light-x4` (versión ligera de 60 canales con upsampler de un paso).

La relevancia actual del paquete radica en su enfoque de ingeniería: frente a la implementación original en fp32, el backend `kernels` logra aceleraciones de entre 4,7x y 9,6x en 512x512 sobre una RTX 5060 Ti, con reducción de memoria pico de aproximadamente 40 %. Todo el código y los pesos se distribuyen bajo licencia Apache-2.0, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con *residual groups* que alternan atención de ventana espacial (ventanas rectangulares 8x32) y atención de canal, cada una con rama convolucional e interacción adaptativa, más una red feed-forward con *spatial gate* |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); entrada de cualquier H x W >= 32, con padding a múltiplo de 32 |
| Tipos de cuantizacion | fp32 (original), fp16 (portable y kernels); TensorRT en fp16 |
| Idiomas soportados | no aplica (procesamiento de imagen) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | `.pth` (PyTorch); conversión a ONNX y TensorRT disponible en el pipeline de benchmarks |

## Arquitectura y entrenamiento

DAT se basa en un transformer con *residual groups* que combinan dos formas de atención: atención de ventana espacial con ventanas rectangulares de 8x32 píxeles y atención de canal. Cada bloque incluye además una rama convolucional y un mecanismo de interacción adaptativa entre ambas ramas, seguido de una red feed-forward con *spatial gate*. La variante `dat-2-x4` duplica la expansión de la red feed-forward; `dat-light-x4` reduce los canales a 60 y emplea un upsampler de un solo paso.

El entrenamiento se realizó sobre DF2K (DIV2K, 1000 imágenes 2K del NTIRE 2017, más Flickr2K, 2650 imágenes 2K de Flickr), con degradación bicúbica x4 y *fine-tuning* a partir del modelo x2. No se documenta en la información disponible el uso de RLHF, DPO ni otras etapas de alineación, algo esperable en un modelo de restauración de imagen. La innovación técnica destacable del paquete fastforks es la implementación de kernels CUDA propios que reducen drásticamente el coste frente a la implementación de referencia.

## Capacidades

- Superresolución de imagen x4: amplía una imagen RGB de entrada a cuatro veces su tamaño, con salida RGB en rango [0, 1].
- Restauración de imagen con degradaciones bicúbicas: el modelo está entrenado específicamente para este tipo de degradación.
- Procesamiento por tiles: el parámetro `tile=` permite procesar imágenes grandes en teselas solapadas, al estilo de ComfyUI, evitando desbordamientos de memoria.
- Entrada de tamaño arbitrario: acepta cualquier H x W >= 32, con padding interno a múltiplo de 32.
- Tres variantes con distinto equilibrio calidad/coste: `dat-x4`, `dat-2-x4` y `dat-light-x4`.
- Backends intercambiables: `portable` (PyTorch, fp16) y `kernels` (CUDA optimizado), con soporte de `torch.compile` y TensorRT.
- Verificación de integridad de pesos mediante SHA-256 frente a los checkpoints oficiales de los autores.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente image-to-image.

## Casos de uso

- Restauración de fotografías antiguas o de baja resolución: el modelo amplía x4 imágenes con degradación bicúbica, adecuado para digitalizaciones y archivos fotográficos donde se busca un aumento controlado sin artefactos agresivos.
- Escalado de imágenes para impresión: partiendo de una captura o render de baja resolución, `dat-x4` genera una versión 4x lista para impresión a mayor tamaño, con la ventaja de que el pipeline permite procesar por tiles imágenes de gran formato.
- Preprocesado en pipelines de visión por computador: aumentar la resolución de imágenes de entrada antes de tareas de detección o segmentación que se benefician de más detalle espacial, usando `dat-light-x4` cuando la latencia es crítica (234 ms en 512x512 con backend portable).
- Mejora de miniaturas y assets en aplicaciones web: integración del backend `kernels` en un servicio de imágenes para escalar thumbnails a resolución completa con latencia de ~230 ms por imagen de 512x512 en una GPU consumer.
- Restauración en flujos de edición tipo ComfyUI: el soporte de `tile=` y la compatibilidad con el ecosistema fastforks permiten insertar el modelo como nodo de upscaling en grafos de generación y postprocesado de imagen.
- Procesamiento por lotes en servidores con GPU modesta: `dat-light-x4` con backend `kernels` consume 521 MiB pico en 512x512, lo que permite ejecutar varios workers concurrentes en una sola GPU de 16 GB.
- Investigación en restauración de imagen: el paquete facilita reproducir los resultados del paper original con checkpoints verificados y comparar implementaciones (original, portable, kernels, TensorRT) bajo un protocolo de benchmark documentado.

## Benchmarks y rendimiento

Rendimiento en restauración sintética 512x512 sobre RTX 5060 Ti 16 GB (sm_120), tiempos en milisegundos y memoria pico en MiB (asignada / reservada):

| Modelo | Original | Portable | Kernels | Aceleración kernels vs original | Memoria portable | Memoria kernels |
|---|---|---|---|---|---|---|
| `dat-2-x4` | 4880 | 1156 | 1037 | 4,7x | 1420 / 2220 | 1399 / 2220 |
| `dat-light-x4` | 2204 | 234 | 230 | 9,6x | 521 / 532 | 521 / 532 |
| `dat-x4` | 9564 | 1386 | 1209 | 7,9x | 1427 / 2246 | 1406 / 2226 |

Con `torch.compile` y TensorRT (fp16) sobre 512x512:

| Modelo | Portable | Compile | TensorRT | Kernels |
|---|---|---|---|---|
| `dat-2-x4` | 1156 ms | 964 ms | 921 ms | 1037 ms |
| `dat-light-x4` | 234 ms | 158 ms | 136 ms | 230 ms |
| `dat-x4` | 1386 ms | 1063 ms | 1001 ms | 1209 ms |

Memoria máxima probada en 1024x1024 (portable, fp16): `dat-2-x4` 10,1 GiB asignados / 14,1 reservados; `dat-light-x4` 6,3 / 7,4 GiB; `dat-x4` 10,1 / 14,9 GiB.

La model card incluye una tabla de precisión (PSNR y SSIM sobre Y channel, DIV2K validation con LR bicúbicas oficiales) que aparece truncada en la información disponible; no se han podido extraer los valores numéricos de PSNR/SSIM para esta ficha.

## Requisitos de hardware

- VRAM estimada: `dat-light-x4` ~0,5 GiB pico en 512x512; `dat-x4` y `dat-2-x4` ~1,4 GiB pico en 512x512. En 1024x1024, entre 6,3 y 10,1 GiB asignados según variante.
- GPU recomendadas: RTX 5060 Ti 16 GB es la referencia de los benchmarks; cualquier GPU con >= 8 GB permite las variantes ligeras en resoluciones altas. Para 1024x1024 con `dat-x4` se recomienda >= 16 GB.
- Cabe en GPU consumer: sí, todas las variantes en 512x512 caben en GPUs de 4-6 GB; en 1024x1024 se requiere una GPU de 16 GB o el modo `tile=`.
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels` (CUDA), `torch.compile`, exportación a ONNX y TensorRT. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen).
- Latencia: 230-1209 ms por imagen 512x512 según variante y backend; 136 ms con `dat-light-x4` y TensorRT. La compilación inicial con `torch.compile` tarda 36-44 s y la construcción de motor TensorRT entre 75 y 206 s.
- Throughput: no se publica una cifra de imágenes por segundo; puede estimarse a partir de los tiempos por llamada.

## Comparativa con modelos similares

| Modelo | Tipo | Escala | Licencia | Pesos | Contexto de uso |
|---|---|---|---|---|---|
| DAT (fastforks) | Transformer con atención dual | x4 | Apache-2.0 | `.pth` verificados por SHA-256 | Superresolución bicúbica, backends portable/kernels/TensorRT |
| Real-ESRGAN | GAN | x4 | BSD-3 (código) / licencia propia en pesos | `.pth` | Restauración de degradaciones reales; PSNR bajo en bicúbico según la propia model card |
| SwinIR | Transformer con ventanas | x2/x4 | Apache-2.0 | `.pth` | Superresolución y restauración clásica |
| HAT | Transformer híbrido | x2/x4 | Apache-2.0 | `.pth` | Superresolución de alta calidad con mayor coste |

La model card advierte explícitamente que Real-ESRGAN está entrenado para degradaciones del mundo real y no para bicúbicas, por lo que su PSNR en este protocolo no es comparable directamente. No se dispone de cifras de benchmarks cruzadas entre DAT y SwinIR/HAT en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no aloja pesos: la descarga depende de enlaces de Google Drive de los autores, con el riesgo de disponibilidad que ello implica.
- Entrenado exclusivamente para degradación bicúbica x4; su rendimiento en degradaciones reales (ruido, compresión JPEG, desenfoque) no está garantizado y puede ser inferior al de modelos específicos como Real-ESRGAN.
- La model card califica el modelo como "experimental" (tier: experimental), lo que desaconseja su uso en producción sin validación previa.
- La tabla de precisión (PSNR/SSIM) aparece truncada en la información disponible; no se pueden verificar numéricamente las afirmaciones de calidad.
- El modelo no procesa texto ni lenguaje: no tiene capacidades multilingües, de razonamiento ni de tool calling.
- La licencia Apache-2.0 permite uso comercial, pero la model card indica que las cadenas de licencia del código original se registran "tal cual" y deben revisarse antes de cualquier otro uso.
- El rendimiento medido corresponde a una única GPU (RTX 5060 Ti, sm_120); en otras arquitecturas los kernels pueden no estar optimizados.
- La compilación con `torch.compile` y TensorRT añade latencia de arranque significativa (36-206 s) que debe tenerse en cuenta en despliegues con arranque en frío.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/dat
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original de DAT: https://github.com/zhengchen1999/DAT
- Commit de referencia del código original: https://github.com/zhengchen1999/DAT/tree/1645c64fad7c94d94abd090bd1319eec1f26f7cc
- Licencia del código original: https://github.com/zhengchen1999/DAT/blob/1645c64fad7c94d94abd090bd1319eec1f26f7cc/LICENSE
- Pesos preentrenados de los autores: https://drive.google.com/drive/folders/1iBdf_-LVZuz_PAbFtuxSKd_11RL1YKxM
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Fichero card.toml con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/restoration/models/dat/card.toml
