# fastforks/hat

## Resumen

HAT (Hybrid Attention Transformer) es un modelo de superresolución de imagen presentado en CVPR 2023 por Chen et al. (XPixelGroup). Este repositorio, `fastforks/hat`, no contiene pesos: es una model card que documenta cómo el framework fastforks descarga los pesos originales de los autores y los verifica mediante SHA-256. Resuelve el problema de restaurar y ampliar imágenes (x4) combinando atención por ventanas de 16 x 16 con una rama convolucional de atención por canales y un bloque de atención cruzada con solapamiento por grupo residual.

El repositorio ofrece tres variantes: `hat-s-x4` (modelo pequeño de 144 canales), `hat-x4` (modelo clásico preentrenado en ImageNet y ajustado en DF2K) y `real-hat-gan-x4` (modelo GAN para degradaciones del mundo real, estilo Real-ESRGAN). Está orientado a pipelines de restauración de imagen en PyTorch/CUDA, con backends `portable` y `kernels`, y soporte de tiles para imágenes grandes. Su relevancia actual radica en que estandariza la descarga y verificación de pesos de un modelo académico de referencia en superresolución, con benchmarks reproducibles de latencia y memoria en GPU consumer.

La licencia del código y de los pesos es Apache-2.0, lo que permite uso comercial, aunque la model card advierte de que el paquete original es de uso de investigación y debe revisarse antes de otros usos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid Attention Transformer (grupos residuales con bloques de atención híbrida: window attention 16x16 + rama convolucional de channel attention, más un bloque de overlapping cross-attention por grupo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); entrada H x W >= 32, múltiplo de 32 |
| Tipos de cuantizacion | fp16 (portable y kernels); fp32 en el código original; TensorRT fp16 |
| Idiomas soportados | no aplica (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | `.pth` (PyTorch, descargados desde enlaces de los autores, no alojados en el repo) |

## Arquitectura y entrenamiento

HAT es un transformer de superresolución que organiza la red en grupos residuales. Cada grupo combina bloques de atención híbrida (atención por ventanas de 16 x 16 junto con una rama convolucional con atención por canales) y un bloque de atención cruzada con solapamiento que intercambia información entre ventanas vecinas, mitigando la falta de contexto global de la atención local. La variante `hat-s-x4` reduce el ancho a 144 canales.

El entrenamiento sigue dos fases: preentrenamiento en ImageNet-1k (ILSVRC 2012, clasificación) y ajuste fino en DF2K (DIV2K, 1000 imágenes 2K de NTIRE 2017, más Flickr2K, 2650 imágenes 2K de EDSR), con degradación bicúbica. La variante `real-hat-gan-x4` se entrena con degradaciones de Real-ESRGAN y objetivo GAN para escenarios reales. No se dispone de datos sobre número de tokens, composición exacta del dataset ni uso de RLHF/DPO (no aplica a un modelo de imagen).

## Capacidades

- Superresolución de imagen x4 (escala fija del modelo) con salida RGB en [0, 1].
- Restauración de imagen: eliminación de artefactos y recuperación de detalle en imágenes degradadas (variante `real-hat-gan-x4`).
- Procesamiento de imágenes grandes mediante tiles solapados (`tile=`), al estilo de ComfyUI.
- Entrada de cualquier tamaño H x W >= 32, con padding a múltiplo de 32.
- Backends `portable` y `kernels` (kernels CUDA optimizados publicados en `fastforks/kernels`).
- Compatible con `torch.compile` y exportación a ONNX/TensorRT para aceleración.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Restauración de fotografías antiguas o de baja resolución: `real-hat-gan-x4` está entrenado con degradaciones realistas (Real-ESRGAN), por lo que recupera detalle y reduce artefactos en imágenes escaneadas o comprimidas.
- Ampliación de material gráfico para impresión: `hat-x4` ofrece PSNR/SSIM altos en benchmarks bicúbicos, adecuado para escalar ilustraciones y capturas hasta x4 antes de maquetación.
- Preprocesado en pipelines de visión por computador: aumentar la resolución de imágenes de entrada (por ejemplo, para detección de objetos o segmentación) usando tiles para lotes de imágenes grandes.
- Restauración por lotes en servidores con GPU consumer: con `hat-s-x4` en fp16 cabe en una RTX 5060 Ti de 16 GB a 1024x1024 (7,5 GiB pico), lo que permite procesar colas de imágenes en estaciones de trabajo modestas.
- Integración en flujos de edición tipo ComfyUI: el modo `tile=` replica el comportamiento de ComfyUI para imágenes de alta resolución sin agotar VRAM.
- Despliegue acelerado en producción con TensorRT: a 512x512, `hat-s-x4` baja de 1072 ms (portable) a 604 ms con TensorRT fp16, útil para servicios de upscaling con latencia controlada.
- Evaluación e investigación en superresolución: los benchmarks reproducibles de latencia y memoria permiten comparar implementaciones y precisión frente al código original.

## Benchmarks y rendimiento

Rendimiento de restauración sintética a 512x512 (RTX 5060 Ti 16 GB, sm_120; tiempos en ms y memoria pico en MiB asignada/reservada):

| Modelo | Original | Portable | Kernels | Aceleración kernels vs original | Memoria portable | Memoria kernels |
|---|---|---|---|---|---|---|
| `hat-s-x4` | 2402 | 1072 | 956 | 2,5x | 1984 / 2148 | 1856 / 1888 |
| `hat-x4` | 3038 | 1596 | 1427 | 2,1x | 2426 / 2590 | 2298 / 2470 |
| `real-hat-gan-x4` | 3038 | 1428 | 1234 | 2,5x | 1430 / 2070 | 1312 / 1510 |

Aceleración adicional con `torch.compile` y TensorRT (512x512):

| Modelo | Portable | Compile | TensorRT fp16 | Kernels |
|---|---|---|---|---|
| `hat-s-x4` | 1072 ms | 750 ms | 604 ms | 956 ms |
| `hat-x4` | 1596 ms | 1185 ms | 962 ms | 1427 ms |
| `real-hat-gan-x4` | 1428 ms | 1185 ms | 961 ms | 1234 ms |

Carga y primera llamada: `hat-s-x4` carga en 0,35 s (portable) frente a 3,14 s (original), con primera llamada de 1,27 s (portable) y 1,07 s (kernels). Los resultados de precisión (PSNR/SSIM en DIV2K) aparecen truncados en la información disponible; no se han publicado cifras completas de benchmarks en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: `hat-s-x4` a 1024x1024 requiere 7,5 GiB pico asignada (11,1 GiB reservada) en fp16 portable; `hat-x4` y `real-hat-gan-x4` requieren 9,4 GiB pico (14,7 GiB reservada).
- A 512x512, el consumo baja a ~2 GiB (portable) y ~1,3-1,9 GiB (kernels).
- GPU recomendadas: RTX 5060 Ti 16 GB es el hardware de referencia probado; cualquier GPU con >= 8 GB para 512x512 y >= 16 GB para 1024x1024 sin tiles.
- Cabe en GPU consumer: sí, con 16 GB para 1024x1024; con 8 GB conviene usar `hat-s-x4` o tiles.
- Despliegue: backends `portable` y `kernels` del framework fastforks, `torch.compile`, exportación ONNX + TensorRT; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen).
- Latencia: 604-962 ms por imagen 512x512 con TensorRT fp16; throughput no publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Escala | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HAT (`fastforks/hat`) | no disponible | x4 | H x W >= 32, múltiplo de 32 | Apache-2.0 | Pesos vía enlaces de autores, verificados por SHA-256 |
| Real-ESRGAN | no disponible | x4 | imágenes arbitrarias | BSD-3-Clause (código) | Pesos públicos |
| SwinIR | no disponible | x2/x3/x4 | imágenes arbitrarias | Apache-2.0 | Pesos públicos |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; las cifras de PSNR/SSIM de HAT frente a alternativas no están completas en la model card.

## Limitaciones y advertencias

- Este repositorio no aloja pesos: requiere descargarlos desde enlaces de Google Drive de los autores y verificar el SHA-256; si los enlaces caen, el modelo no es utilizable desde aquí.
- Escala fija x4: no admite otros factores de ampliación sin reentrenamiento.
- Entrada mínima de 32x32 y padding obligatorio a múltiplos de 32; imágenes muy pequeñas o de tamaño no múltiplo requieren preprocesado.
- En imágenes grandes, el consumo de memoria crece con el área; sin tiles, 1024x1024 ya reserva hasta 14,7 GiB.
- Riesgo de artefactos y alucinación de detalle en la variante GAN (`real-hat-gan-x4`), que puede inventar texturas plausibles pero no fieles.
- Sesgos de los datasets de entrenamiento (ImageNet, DIV2K, Flickr2K): dominio fotográfico general, posible peor rendimiento en dominios especializados (médico, satelital, documentos).
- La model card advierte de que el paquete original es de uso de investigación y que deben revisarse las cadenas de licencia antes de otros usos, pese a la licencia Apache-2.0 declarada.
- Sin capacidades de lenguaje, tool calling ni agentes; no es adecuado para tareas de texto.
- Tier experimental: la integración en fastforks puede cambiar y los benchmarks se limitan a una única GPU (RTX 5060 Ti).

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/hat
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernels
- Código original HAT: https://github.com/XPixelGroup/HAT (commit `1638a9a82258`)
- Licencia original: https://github.com/XPixelGroup/HAT/blob/1638a9a822581657811867bf670717f8371fc3e5/LICENSE
- README original: https://github.com/XPixelGroup/HAT/blob/1638a9a822581657811867bf670717f8371fc3e5/README.md
- Pesos originales (Google Drive): https://drive.google.com/drive/folders/1HpmReFfoUqUbnAOQ7rvOeNU3uf_m69w0
- Benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- card.toml: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/restoration/models/hat/card.toml
