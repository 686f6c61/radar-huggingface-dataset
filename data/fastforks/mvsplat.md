# fastforks/mvsplat

## Resumen

MVSplat es un modelo de reconstrucción 3D feed-forward desarrollado originalmente por Chen et al. (2024) que, a partir de varias imágenes calibradas y con pose conocida de una misma escena, predice mapas de profundidad y un conjunto de Gaussianas 3D en un único paso hacia delante. Combina una CNN UniMatch y un transformer swin multi-vista que alimentan un volumen de coste por barrido de planos, refinado mediante U-Nets 2D con atención cruzada entre vistas; una cabeza gaussiana genera una Gaussiana por píxel (opacidad, escala, rotación y armónicos esféricos de grado 4) en el sistema de coordenadas del mundo.

El repositorio `fastforks/mvsplat` no contiene pesos: es una model card que documenta la integración del modelo en el framework fastforks, que descarga los pesos originales de los autores y los verifica mediante SHA-256. El checkpoint incluido es `mvsplat-re10k@1`, entrenado sobre RealEstate10K y con licencia MIT, lo que permite uso comercial.

La relevancia actual radica en su enfoque puramente feed-forward (sin optimización por escena ni renderizador incluido), lo que lo hace adecuado para pipelines de reconstrucción 3D en producción con latencias del orden de 145-182 ms por inferencia en GPUs de consumo. Está marcado como tier experimental dentro de fastforks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN UniMatch + transformer swin multi-vista + volumen de coste por barrido de planos + U-Nets 2D con atención cruzada + cabeza gaussiana |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión multi-vista; entrada de cualquier H x W >= 1) |
| Tipos de cuantizacion | fp16 y fp32 (soportados en los backends portable, kernels y TensorRT) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT (código y pesos del checkpoint re10k) |
| Formato de pesos | checkpoint original de los autores (`.ckpt`), descargado y verificado por SHA-256; no se alojan pesos en el repo |
| Pipeline | image-to-3d |
| Salidas | depth, confidence, gaussians |
| Backends | portable, kernels |
| Variantes | `mvsplat-re10k@1` (única publicada) |

## Arquitectura y entrenamiento

MVSplat es un modelo puramente feed-forward para reconstrucción 3D multi-vista. La entrada son varias imágenes de una misma escena con pose y calibración conocidas (o sin pose en cuyo caso el modelo puede predecir cámaras y puntos 3D). Un extractor UniMatch basado en CNN y un transformer swin multi-vista construyen un volumen de coste por barrido de planos a partir de todas las vistas restantes; ese volumen se refina por vista mediante U-Nets 2D con atención cruzada entre vistas para producir mapas de profundidad. Finalmente, una cabeza gaussiana predice una Gaussiana 3D por píxel con opacidad, escala, rotación y armónicos esféricos de grado 4 en el sistema de coordenadas del mundo, exportable como `scene.ply` mediante `result.gaussians.save(...)`.

El checkpoint publicado (`mvsplat-re10k@1`) se entrenó sobre RealEstate10K, un conjunto de trayectorias de cámara extraídas de vídeos de inmuebles de YouTube con poses estimadas mediante ORB-SLAM. El backbone se inicializa desde UniMatch (GMDepth, ScanNet). No se detalla en la información disponible el número de tokens de entrenamiento ni si se aplicaron etapas de RLHF/DPO (no aplicables en un modelo de reconstrucción 3D). El modelo es solo de inferencia: no incluye renderizador. Existe un checkpoint ACID con la misma arquitectura que no se distribuye en este repositorio.

## Capacidades

- Reconstrucción 3D feed-forward de escenas a partir de múltiples imágenes calibradas y con pose.
- Predicción de mapas de profundidad por vista (`depth`) con medida de confianza (`confidence`).
- Predicción de Gaussianas 3D por píxel con opacidad, escala, rotación y armónicos esféricos de grado 4, exportables a `.ply`.
- Estimación de pose de cámara y puntos 3D cuando las imágenes no están posed.
- Entrada de tamaño arbitrario: cualquier H x W >= 1, redimensionado o rellenado internamente.
- Soporte de dos backends de ejecución: `portable` y `kernels` (kernels CUDA optimizados).
- Compatibilidad con `torch.compile` y exportación a TensorRT (fp16).
- No incluye renderizador: la renderización de las Gaussianas debe hacerse con herramientas externas como gsplat.
- No soporta tool calling ni razonamiento multi-paso en el sentido de los LLM; es un modelo puramente perceptivo.

## Casos de uso

- Reconstrucción 3D de inmuebles a partir de vídeo: dado que el checkpoint está entrenado sobre RealEstate10K, es directamente aplicable a recorridos de viviendas para generar nubes de Gaussianas 3D y mapas de profundidad por fotograma, útiles en tours virtuales y gemelos digitales.
- Digitalización de producto con fotogrametría multi-vista: con varias fotos calibradas de un objeto o escena, el modelo produce una representación gaussiana 3D exportable a `.ply` para su visualización en visores web o motores 3D.
- Generación de depth maps para pipelines de novela view synthesis: los mapas de profundidad y la confianza asociada alimentan etapas posteriores de renderizado o de fusión de profundidad en sistemas de reconstrucción densa.
- Preprocesado para robótica y navegación: la estimación de pose de cámara y puntos 3D a partir de imágenes no posed permite inicializar mapas locales en pipelines de SLAM visual o planificación de trayectorias.
- Prototipado rápido en investigación de Gaussian Splatting: al ser feed-forward y no requerir optimización por escena, permite iterar sobre datasets y protocolos de evaluación con latencias de 145-182 ms por inferencia.
- Servicio de reconstrucción bajo demanda en GPU de consumo: con 1.134 MiB de memoria pico en el backend portable a 336x518 y soporte para entradas de hasta 3000x4000 (3,2 GiB pico), cabe en una RTX 5060 Ti de 16 GB y permite desplegar un endpoint de image-to-3d sin infraestructura de datacenter.
- Evaluación comparativa de métodos MVS: la integración en fastforks con backends portable, kernels y TensorRT facilita benchmarks reproducibles frente a PatchMatchNet o MVSAnywhere sobre DTU.

## Benchmarks y rendimiento

Resultados de precisión sobre DTU (recortes 640x512, 7 vistas fuente más co-visibles, 8 vistas calibradas de entrada a 336x518):

| Variante | Dataset / métrica | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels | TensorRT |
|---|---|---|---|---|---|---|---|
| `mvsplat-re10k` | DTU scans 1, 9, 24, 33, 75, vista 24 + 7 fuentes, AbsRel / delta1 % / MAE mm | 0,0438 / 97,31 / 31,17 | 0,0439 / 97,30 / 31,21 | 0,0438 / 97,30 / 31,20 | 0,0438 / 97,31 / 31,17 | 0,0438 / 97,30 / 31,20 | no disponible |
| `mvsplat-re10k` | DTU scans 1, 9, 24, 33, 75, vista 13 retenida, RGB PSNR | no disponible | no disponible | 10,971 | no disponible | no disponible | 10,992 |

Rendimiento y memoria (RTX 5060 Ti 16 GB, sm_120, entrada 336x518):

| Modelo | Tiempo original fp32 | Original | Portable | Kernels | Aceleración kernels vs original | vs portable | Memoria pico (MiB, alloc/reserved) original | Portable | Kernels |
|---|---|---|---|---|---|---|---|---|---|
| `mvsplat-re10k` | no disponible | 279 ms | 182 ms | 145 ms | 1,9x | 1,3x | 2889 / 4160 | 1134 / 1212 | 1134 / 1212 |

Arranque y primera llamada (336x518):

| Modelo | Carga (s) original | Portable | Kernels | Primera llamada (s) original | Portable | Kernels |
|---|---|---|---|---|---|---|
| `mvsplat-re10k` | 1,37 | 0,15 | 1,27 | 2,82 | 1,02 | 0,69 |

`torch.compile` y TensorRT (336x518):

| Modelo | Portable | compile | TensorRT fp16 | Kernels | Preparación compile (primera llamada en frío) | ONNX + build engine | Memoria pico (MiB) portable | compile | kernels | TensorRT |
|---|---|---|---|---|---|---|---|---|---|---|
| `mvsplat-re10k` | 182 ms | 115 ms | 106 ms | 145 ms | 102 s | 241 s | 1134 / 1212 | 2762 / 2810 | 1134 / 1212 | 4953 / 4972 |

## Requisitos de hardware

- VRAM estimada: 1.134 MiB asignados (1.212 reservados) en backend portable/kernels a 336x518 en fp16; 2.889 MiB asignados (4.160 reservados) en la implementación original a la misma resolución.
- Entradas grandes: hasta 3000x4000 probado en portable fp16 con 3,2 GiB pico asignados y 4,4 GiB reservados en una RTX 5060 Ti de 16 GB.
- GPU recomendadas: RTX 5060 Ti 16 GB (probada, sm_120); cualquier GPU NVIDIA con al menos 4-6 GB de VRAM para resoluciones moderadas. No se han publicado mediciones en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, con 8 GB o más para resoluciones típicas; 16 GB recomendables para entradas de alta resolución.
- Opciones de despliegue: fastforks con backends `portable` y `kernels`; `torch.compile`; exportación a ONNX y TensorRT (fp16). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión).
- Latencia: 145-182 ms por inferencia a 336x518 según backend; 106 ms con TensorRT fp16. Primera llamada en frío entre 0,69 s (kernels) y 2,82 s (original). Compilación con `torch.compile` requiere unos 102 s y el build de TensorRT unos 241 s.
- Memoria adicional: `torch.compile` eleva el pico a 2.762 MiB; TensorRT a 4.953 MiB (engine + torch).

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Licencia | Pesos incluidos | Contexto / entrada | Rendimiento |
|---|---|---|---|---|---|---|
| MVSplat (`mvsplat-re10k`) | Reconstrucción 3D multi-vista | Feed-forward, Gaussianas 3D por píxel | MIT | No (descarga externa verificada) | Cualquier H x W >= 1 | AbsRel 0,0438 en DTU; 145-182 ms a 336x518 |
| PatchMatchNet | MVS clásico | Optimización iterativa por parche | no disponible en la información | no disponible | Requiere rango de profundidad (425-935 mm en el protocolo) | no disponible en la información |
| MVSAnywhere | MVS | no disponible en la información | no disponible | no disponible | Rango de profundidad propio según líneas base | no disponible en la información |

No se dispone de datos comparativos de parámetros totales ni de PSNR de PatchMatchNet y MVSAnywhere en la información proporcionada; solo se mencionan como referencias del protocolo de evaluación en DTU.

## Limitaciones y advertencias

- Modelo de tier experimental dentro de fastforks: no debe asumirse estabilidad de API ni de resultados en producción sin validación previa.
- No incluye renderizador: las Gaussianas 3D deben renderizarse con herramientas externas (por ejemplo, gsplat); el PSNR RGB reportado (10,97-10,99) es bajo en términos absolutos y debe interpretarse en el contexto del protocolo DTU.
- Entrenado exclusivamente sobre RealEstate10K (vídeos de inmuebles de YouTube con poses de ORB-SLAM): puede generalizar mal a escenas con geometría, iluminación o dominios muy distintos (interiores no residenciales, exteriores naturales, objetos aislados).
- Los datos de entrenamiento provienen de YouTube y están sujetos a las condiciones de uso de RealEstate10K (uso de investigación según su release); verificar antes de usos distintos.
- El checkpoint ACID, con la misma arquitectura, no se distribuye en este repositorio; solo está disponible `mvsplat-re10k`.
- Los pesos no se alojan en el repositorio: la integridad depende de la verificación SHA-256 contra los enlaces de los autores; si esos enlaces cambian o desaparecen, la reproducibilidad se rompe.
- Rendimiento medido únicamente en RTX 5060 Ti (sm_120) con torch 2.14.1+cu130; el comportamiento en otras arquitecturas (A100, H100, sm_80/sm_90) no está documentado.
- El modelo no procesa lenguaje ni tiene capacidades de tool calling o razonamiento simbólico; no es adecuado para tareas de NLP.
- Riesgo de alucinación geométrica: en regiones con poca co-visibilidad entre vistas, la profundidad y las Gaussianas predichas pueden ser inconsistentes; se recomienda usar el mapa de `confidence` para filtrar.
- La licencia MIT aplica al código y a los pesos del checkpoint re10k según la evidencia recogida, pero la model card original advierte que es un paquete de uso de investigación y recomienda revisar las cadenas de licencia antes de cualquier otro uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/mvsplat
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de MVSplat (commit 01f9a28): https://github.com/donydchen/mvsplat
- Licencia del código original: https://github.com/donydchen/mvsplat/blob/01f9a28edb5eb68416e7e63b01f8d90c3bdfbf01/LICENSE
- README original: https://github.com/donydchen/mvsplat/blob/01f9a28edb5eb68416e7e63b01f8d90c3bdfbf01/README.md
- Pesos del checkpoint re10k (Google Drive): https://drive.google.com/drive/folders/14_E_5R6ojOWnLSrSVLVEMHnTiKsfddjU
- Descarga directa del checkpoint re10k: https://drive.usercontent.google.com/download?id=1Y5OAJN9AX5yMjkbyxag5OnwacdjPnl-N&export=download&confirm=t
- Fichero `card.toml` con hashes SHA-256 completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/multiview/models/mvsplat/card.toml
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
