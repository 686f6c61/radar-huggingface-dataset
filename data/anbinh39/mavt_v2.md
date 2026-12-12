# anbinh39/MAVT_V2

## Resumen

MAVT v2 (Grain-Prior tokenizer) es un tokenizador de imágenes y vídeo de investigación desarrollado por el usuario anbinh39 dentro del proyecto Antokenizer del Computer-Vision-Lab-LinhDang. Su función es comprimir una imagen de 256×256 píxeles en un estado continuo de 11.300 números, empleando como extractor de características un DINOv3 ViT-L/16 congelado. No es un modelo generativo de texto ni un LLM: es un autoencoder orientado a la representación latente visual, concebido como pieza de un pipeline mayor de visión por computador.

El estado latente se descompone en cuatro partes: geometría de granos (16×16×4), contenido local por grano (16×16×32), una memoria gruesa de 4×4×128 y una cabecera de 36 escalares globales. La reconstrucción se realiza mediante un decodificador basado en Gaussian splatting con sesgo geométrico y un transformer de contexto sobre los granos.

Es relevante ahora porque explora una alternativa estructural a los latentes de parches convencionales (como el de AToken, de 12.288 números) con un número ligeramente inferior de valores, y porque publica checkpoints intermedios junto con ablaciones sistemáticas sobre la tasa de compresión. Se trata de checkpoints de investigación en progreso, no de un lanzamiento estable, y los propios autores advierten de que el trabajo sigue abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder con DINOv3 ViT-L/16 congelado como encoder; decodificador con transformer de contexto sobre granos, Gaussian splatting con conciencia de profundidad y cabeza RGB pointwise |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (tokenizador visual; entrada fija de 256×256 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo visual, sin procesamiento de lenguaje) |
| Licencia | other (los pesos de DINOv3 no se incluyen por licencia restringida) |
| Formato de pesos | checkpoints PyTorch (.pt) |
| Tamano del repo | 37,9 GB |
| Estado latente | 11.300 numeros (geometria 1.024 + contenido 8.192 + memoria gruesa 2.048 + cabecera 36) |
| Resolucion de entrada | 256×256, rango [-1, 1] |
| Rejilla de consulta del decodificador | 64×64 |
| Dimension de contenido (d_f) | 32 (ablaciones a 48 y 64) |

## Arquitectura y entrenamiento

La arquitectura parte de un ViT-L/16 de DINOv3 congelado que actúa como extractor de características. Sobre esa representación se construye un estado latente estructurado: cada una de las 256 celdas de una rejilla 16×16 almacena cuatro valores de geometría (posición en la celda, logaritmo de profundidad inversa y radio) y 32 valores de contenido local, sumando 8.192 números. A ello se añade una memoria gruesa de 4×4×128 que captura disposición, color y semántica de regiones de 64 píxeles, más 36 escalares de cabecera global. El decodificador usa un transformer de contexto con sesgo geométrico sobre granos y slots gruesos, átomos de frecuencia por grano, un splat gaussiano con conciencia de profundidad proyectado sobre una rejilla de consulta de 64×64 y una cabeza RGB pointwise con imagen de arranque gruesa. Para vídeo se añaden registros por fotograma (cámara, movimiento, slots de innovación) sobre el estado ancla.

El entrenamiento de la mejor versión de imagen (`bs_step38113`) se realizó solo con ImageNet-1k train, en 4 GPUs, batch 256, optimizadores Muon/AdamW, learning rate 2e-4, warmup de 1.000 pasos y schedule WSD con decaimiento en los últimos 4.000 de 40.000 pasos (detenido en el paso 38.113, a mitad del decaimiento), durante unas 11 horas. La función de pérdida combina L1, 0,1 de LPIPS, pérdida de características de DINOv3 y términos de inicialización y código. La etapa 2 incorpora OpenVid y clips de SSv2 (batch de 128 imágenes y 32 clips). Las ablaciones de tasa amplían `d_f` a 48 y 64, y las pruebas de capacidad del decodificador (más átomos de frecuencia, ResBlocks a 128/256, contexto ConvNeXt a 64) apenas aportan mejoras, lo que sugiere que el cuello de botella está en la información contenida en el estado, no en el decodificador.

## Capacidades

- Tokenización y reconstrucción de imágenes de 256×256 en un latente continuo de 11.300 números.
- Tokenización de vídeo mediante registros por fotograma sobre el estado ancla (cámara, movimiento, slots de innovación).
- Reconstrucción RGB con calidad medible en PSNR, SSIM, LPIPS y rFID.
- Generación de representaciones latentes estructuradas y desacopladas (geometría, contenido, memoria gruesa, cabecera), aptas para análisis por canales.
- Soporte de ablaciones de tasa mediante checkpoints con `d_f` de 48 y 64 (15.396 y 19.492 números respectivamente).
- No incluye generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Compresión visual para pipelines de difusión o generación de imagen: el latente de 11.300 números puede servir como espacio de representación compacto para modelos generativos que operen sobre el estado en lugar de sobre píxeles.
- Investigación en tokenizadores visuales: los checkpoints intermedios y las ablaciones de `d_f` permiten estudiar la relación entre tasa de compresión y calidad de reconstrucción de forma reproducible.
- Reconstrucción y restauración de imágenes de baja resolución: el modelo reconstruye imágenes de 256×256 con PSNR de 27,76 y SSIM de 0,790, útil como referencia en tareas de superresolución o denoising controlado.
- Análisis de representaciones latentes: la separación explícita entre geometría, contenido y memoria gruesa facilita estudios de interpretabilidad por canal (por ejemplo, sustituir `c_0` por su media degrada la reconstrucción a 15,0 dB).
- Prototipado de códecs neuronales de vídeo: la etapa 2 añade registros por fotograma que permiten explorar la codificación de movimiento y cámara sobre un estado ancla compartido.
- Evaluación comparativa de arquitecturas de decodificación: las pruebas con splatting gaussiano frente a alternativas de capacidad permiten medir dónde está el límite de información del latente.
- Base para experimentos de pérdidas perceptuales: los flags `w_edge` y `feat_sg_f` ya existen en el código y permiten entrenar variantes orientadas a LPIPS y rFID.

## Benchmarks y rendimiento

Resultados en ImageNet val, primeras 1.000 imágenes, 256², recorte central:

| Modelo | Numeros | PSNR ↑ | SSIM ↑ | LPIPS ↓ | rFID ↓ |
|---|---|---|---|---|---|
| `bs_step38113_ema` | 11.300 | 27,76 | 0,790 | 0,130 | 17,6 |
| `bs_step38113` (raw) | 11.300 | 27,69 | 0,788 | 0,131 | 17,1 |
| `s2` paso 3.500 (EMA, imagen tras añadir vídeo) | 11.300 | 27,58 | 0,784 | 0,136 | 18,0 |
| `df48_ema` | 15.396 | 28,16 | 0,804 | 0,121 | 16,3 |
| `df64_ema` | 19.492 | 28,43 | 0,813 | 0,114 | 15,5 |
| Referencia: AToken-So/c (paper) | 12.288 | 29,72 | 0,848 | 0,085 | 0,21 |

El propio autor advierte de que el rFID sobre 1.000 imágenes tiene alta varianza y no es comparable con rFID calculado sobre 50.000 imágenes; solo es válido para comparar filas de esta tabla. Las sondas de ablación de 3.000 pasos desde `bs_step38113` (lr 1e-4, mismo protocolo, PSNR EMA) muestran: control 27,74; más átomos de frecuencia por grano 27,67/27,65; átomos evaluados en píxeles 27,74; ResBlocks a 128/256 27,75; contexto ConvNeXt a 64 27,77; Open Images 50/50 durante 5.000 pasos 27,72; `d_f` 35/48/64 27,83/28,16/28,43.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 37,9 GB e incluye siete checkpoints, por lo que un único checkpoint es una fracción de ese tamaño. El encoder DINOv3 ViT-L/16 congelado debe cargarse aparte.
- GPU recomendadas: el entrenamiento se realizó en 4 GPUs con batch 256; para inferencia se requiere una GPU con suficiente memoria para el ViT-L/16 y el decodificador. Modelos como A100 o H100 son adecuados; no se especifican requisitos mínimos.
- Cabeza en GPU de consumo: no confirmado. Un ViT-L/16 suele requerir al menos 16-24 GB en precisión completa, por lo que tarjetas como RTX 4090 (24 GB) podrían ser viables, pero no hay dato oficial.
- Opciones de despliegue: el código de referencia es el paquete `mavt.grain_prior` del repositorio Antokenizer (rama `feat/grain-splat-decoder`, commit `a5ab394`), con carga mediante `load_grain_prior`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Numeros del latente | PSNR ↑ | SSIM ↑ | LPIPS ↓ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MAVT v2 `bs_step38113_ema` | 11.300 | 27,76 | 0,790 | 0,130 | other | Checkpoints públicos en HF |
| MAVT v2 `df64_ema` | 19.492 | 28,43 | 0,813 | 0,114 | other | Checkpoint público en HF |
| AToken-So/c (referencia del paper) | 12.288 | 29,72 | 0,848 | 0,085 | no disponible | Referencia bibliográfica |

No se dispone de información sobre otros tokenizadores visuales comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Checkpoints de investigación en progreso, no un lanzamiento estable; el autor lo indica explícitamente.
- Los pesos de DINOv3 no se incluyen por licencia restringida; es necesario aportar una copia propia y el loader omite las claves `stems.dino.model.*`.
- Licencia "other": no se detallan los términos de uso comercial, por lo que debe consultarse antes de cualquier despliegue en producción.
- El error residual se concentra en textura de alta frecuencia (pelaje, follaje, texto pequeño); el 94 % de la energía del error restante está por encima de 1/8 ciclo/píxel.
- Añadir vídeo en la etapa 2 degrada la reconstrucción de imagen en torno a 0,2 dB al principio, en parte por el reinicio del learning rate.
- El rFID sobre 1.000 imágenes es de alta varianza y no comparable con métricas calculadas sobre 50.000 imágenes.
- No hay datos publicados sobre sesgos, alucinación o cobertura idiomática porque el modelo no procesa lenguaje.
- No se documentan requisitos mínimos de hardware ni latencias, lo que dificulta planificar un despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/anbinh39/MAVT_V2
- Repositorio de código: https://github.com/Computer-Vision-Lab-LinhDang/Antokenizer
- Rama del código: `feat/grain-splat-decoder`, commit `a5ab394`
- Documentación de flags: `src/mavt/grain_prior/README.md` dentro del repositorio
- DINOv3 ViT-L/16 (pesos no incluidos): `facebook/dinov3-vitl16-pretrain-lvd1689m`
