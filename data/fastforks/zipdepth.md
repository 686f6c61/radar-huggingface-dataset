# fastforks/zipdepth

## Resumen

ZipDepth es un modelo de estimación de profundidad monocular relativa, presentado por Tosi et al. en ECCV 2026. Se trata de una arquitectura ligera diseñada para inferencia zero-shot, es decir, sin necesidad de reentrenamiento sobre el dominio objetivo. El modelo combina un encoder RepVGG con strip-pooling y atención de contexto global, junto con un decoder FPN pequeño que incorpora un upsampler convexo x2. Los pesos se obtienen mediante destilación de Depth Anything V2 Large sobre aproximadamente 14,1 millones de imágenes de 17 dominios distintos.

El repositorio `fastforks/zipdepth` no aloja pesos: es únicamente una model card que describe cómo fastforks descarga los pesos originales de los autores y los verifica contra un hash SHA-256. Existen dos variantes: `zipdepth-base` y `zipdepth-base-npu`, esta última sustituye el upsampler basado en unfold por una mezcla sin unfold, pensada para despliegue en NPU. Ambas variantes comparten arquitectura y entrenamiento, diferenciándose solo en ese detalle de implementación del decoder.

La relevancia del modelo radica en su eficiencia: procesa imágenes de hasta 3000x4000 píxeles con un pico de memoria de 0,4 GiB en fp16 sobre una RTX 5060 Ti de 16 GB, y ofrece latencias de pocos milisegundos por imagen en resoluciones de aproximadamente 1 megapíxel. Está orientado a tareas de profundidad relativa (escala invariante), no métrica, y su licencia presenta matices importantes para uso comercial que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder RepVGG con strip-pooling y atención de contexto global; decoder FPN con upsampler convexo x2 (variante NPU: mezcla sin unfold) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de cualquier H x W >= 1, redimensionada o con padding interno) |
| Tipos de cuantizacion | no disponible (la model card menciona ejecución en fp16 y fp32; no se documentan cuantizaciones formales) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Código MIT; pesos sin declaración propia (asumidos MIT); pseudo-etiquetas de destilación procedentes de Depth Anything V2 Large, cuyos pesos son CC-BY-NC-4.0 |
| Formato de pesos | `.pth` (PyTorch), descargados desde el repositorio original de los autores |

## Arquitectura y entrenamiento

ZipDepth emplea un encoder RepVGG reforzado con strip-pooling y atención de contexto global, seguido de un decoder FPN de reducidas dimensiones que utiliza un upsampler convexo x2. La variante NPU reemplaza el upsampler basado en operaciones unfold por una mezcla sin unfold, lo que facilita el despliegue en aceleradores NPU. El modelo produce mapas de profundidad relativa con `kind` `scale_invariant` (escala desconocida, no metros), a diferencia de variantes métricas como `metric3d-vit-large` o `da3metric-large` que requieren la longitud focal como entrada.

El entrenamiento se basa en destilación de Depth Anything V2 Large sobre pseudo-profundidad generada para aproximadamente 14,1 millones de imágenes distribuidas en 17 dominios: ACDC, ADE20K, BDD100K, Cityscapes, COCO, DrivingStereo, Flickr1024, Gated2Depth, GoogleLandmarks, HRWSI, HoloPix50K, Mapillary, MegaDepth, Objects365, OpenImages v7, SA-1B y Trans10K. La model card cita además COCO 2017, Objects365, ADE20K y MegaDepth como conjuntos de datos de entrenamiento con sus respectivas anotaciones. No se documenta el uso de RLHF ni DPO, algo esperable en un modelo de visión sin componente generativo de lenguaje.

## Capacidades

- Estimación de profundidad monocular relativa zero-shot sobre una única imagen RGB de entrada.
- Salida de mapa de profundidad inversa (`inverse_depth`) con semántica de escala invariante.
- Procesamiento de imágenes de cualquier resolución H x W >= 1, con redimensionado o padding interno.
- Probado hasta 3000x4000 píxeles en fp16 sobre RTX 5060 Ti 16 GB con 0,4 GiB de pico de memoria.
- Dos backends de ejecución: `portable` y `kernels` (este último con kernels específicos publicados en `fastforks/kernels`).
- Soporte de `torch.compile` y TensorRT según la model card.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo thinking, visión general, audio ni otras capacidades más allá de la profundidad.

## Casos de uso

- Reconstrucción 3D y fotogrametría: el modelo genera mapas de profundidad relativa a partir de imágenes individuales, útiles como entrada para pipelines de estructura-from-motion o multi-view stereo donde la escala absoluta se recupera por otras vías.
- Realidad aumentada y efectos de desenfoque de fondo: la baja latencia (2,69 ms en 994x1482 con backend `kernels`) permite estimar profundidad por fotograma en aplicaciones interactivas o de posprocesado de vídeo.
- Automoción y robótica: al cubrir dominios como BDD100K, Cityscapes y DrivingStereo en el entrenamiento por destilación, el modelo es adecuado para estimación de profundidad en escenas de conducción, aunque solo en escala relativa.
- Procesamiento de imágenes de alta resolución: su capacidad de manejar entradas de hasta 3000x4000 con 0,4 GiB de pico lo hace apto para fotografía, teledetección o inspección industrial donde otros modelos requerirían troceado.
- Despliegue en dispositivos con NPU: la variante `zipdepth-base-npu` está específicamente adaptada para aceleradores NPU, lo que permite integrar estimación de profundidad en cámaras inteligentes o sistemas embebidos.
- Generación de datos sintéticos y aumentación: los mapas de profundidad pueden emplearse para componer escenas, generar pares imagen-profundidad para entrenar otros modelos o validar pipelines de visión.
- Preprocesado para modelos generativos: la profundidad relativa sirve como condicionamiento en modelos de difusión para control de estructura espacial (ControlNet y similares).

## Benchmarks y rendimiento

La model card no incluye métricas de calidad (AbsRel, RMSE, delta thresholds) sobre conjuntos de referencia como NYUv2 o KITTI. Sí aporta datos de latencia y memoria:

| Modelo | Entrada | Tiempo (ms) backend `kernels` | Memoria pico (MiB, alloc/reserved) |
|---|---|---|---|
| `zipdepth-base` | 994x1482 (sintético) | 2,69 | 93 / 114 |
| `zipdepth-base-npu` | 994x1482 (sintético) | 2,73 | 93 / 114 |
| `zipdepth-base` | 994x1482 (Middlebury 2014 half) | 2,99 (portable) | 98 / 120 (portable) |
| `zipdepth-base-npu` | 994x1482 (Middlebury 2014 half) | 3,01 (portable) | 98 / 120 (portable) |

| Modelo | Carga (s) portable | Primera llamada (s) portable | Compilación torch.compile (primera llamada en frío) |
|---|---|---|---|
| `zipdepth-base` | 0,27 | 0,03 | no disponible en el fragmento |
| `zipdepth-base-npu` | 0,06 | 0,00 | no disponible en el fragmento |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0,4 GiB de pico en fp16 para entradas de 3000x4000; 93-114 MiB para 994x1482 con backend `kernels`.
- GPU recomendadas: RTX 5060 Ti 16 GB es la referencia probada por el autor de la card; cualquier GPU con al menos 1-2 GB de VRAM libre debería ser suficiente para resoluciones habituales.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, etc. Incluso GPUs de gama baja con pocos GB pueden ejecutarlo a resoluciones moderadas.
- Opciones de despliegue: PyTorch nativo (backends `portable` y `kernels`), `torch.compile`, TensorRT (fp16), y exportación a ONNX según la model card.
- Latencia: 2,69-3,01 ms por imagen de 994x1482 en backend `kernels`; 7,32-7,35 ms en el original fp32 según la tabla de Middlebury; la primera llamada en portable es de 0,00-0,03 s.
- Throughput estimado: a ~3 ms por imagen, del orden de 330 imágenes por segundo en una RTX 5060 Ti para 994x1482, aunque la card no declara un throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Profundidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZipDepth (`zipdepth-base`) | no disponible | cualquier H x W >= 1 | relativa (escala invariante) | MIT código / pesos asumidos MIT, con caveat por pseudo-etiquetas CC-BY-NC | GitHub autores + card fastforks |
| Depth Anything V2 Large | no disponible en la información | no disponible | relativa y métrica según variante | CC-BY-NC-4.0 | Hugging Face |
| Metric3D ViT-Large | no disponible en la información | requiere intrínsecos | métrica (metros) | no disponible | Hugging Face |
| UniDepth v2 ViT-L/14 | no disponible en la información | estima cámara | métrica | no disponible | Hugging Face |

ZipDepth se posiciona como alternativa ligera y rápida frente a Depth Anything V2 Large (del que destila) y frente a modelos métricos como Metric3D o UniDepth, a costa de ofrecer solo profundidad relativa y de heredar incertidumbre licencial por las pseudo-etiquetas.

## Limitaciones y advertencias

- Solo produce profundidad relativa (escala invariante); no devuelve metros ni permite recuperar escala absoluta sin información externa.
- La licencia de los pesos no está declarada explícitamente por los autores: se asume MIT a partir de la licencia del código, pero las pseudo-etiquetas de destilación provienen de Depth Anything V2 Large, cuyos pesos son CC-BY-NC-4.0, lo que deja en el aire el uso comercial de los pesos destilados.
- La model card califica el modelo como de tier "experimental".
- No se han publicado métricas de calidad (AbsRel, RMSE, deltas) en la información disponible, lo que impide evaluar su precisión frente a alternativas.
- Riesgo de sesgo por dominio: aunque el entrenamiento cubre 17 dominios, no se documenta el rendimiento fuera de ellos.
- No dispone de capacidades de lenguaje, tool calling ni agentes; cualquier uso en pipelines debe combinarse con otros modelos.
- El repositorio `fastforks/zipdepth` no aloja pesos: depende de enlaces externos a GitHub y de la verificación SHA-256, lo que introduce un punto de fallo en la cadena de suministro.
- Para uso en producción conviene validar la calidad sobre el dominio concreto y revisar la licencia con el equipo legal antes de desplegar comercialmente.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/zipdepth
- Repositorio de código original (ZipDepth): https://github.com/fabiotosi92/ZipDepth
- Commit de referencia del código: https://github.com/fabiotosi92/ZipDepth/tree/91f3fd21e131641f51e8d35736d1958350180e3a
- Licencia del repositorio original: https://github.com/fabiotosi92/ZipDepth/blob/91f3fd21e131641f51e8d35736d1958350180e3a/LICENSE
- Pesos `zipdepth_base.pth`: https://raw.githubusercontent.com/fabiotosi92/ZipDepth/91f3fd21e131641f51e8d35736d1958350180e3a/checkpoints/zipdepth_base.pth
- Pesos `zipdepth_base_npu.pth`: https://raw.githubusercontent.com/fabiotosi92/ZipDepth/91f3fd21e131641f51e8d35736d1958350180e3a/checkpoints/zipdepth_base_npu.pth
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernels
- Ficha `card.toml` con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/depth/models/zipdepth/card.toml
- Paper: Tosi et al., "ZipDepth", ECCV 2026 (enlace directo no disponible en la información proporcionada)
