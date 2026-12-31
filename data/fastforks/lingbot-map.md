# fastforks/lingbot-map

## Resumen

LingBot-Map es un modelo de reconstruccion 3D en streaming desarrollado por Robbyant (2026) y distribuido en Hugging Face bajo el ID `fastforks/lingbot-map`. Resuelve el problema de la reconstruccion multivista incremental: dado un conjunto de imagenes de una misma escena, produce mapas de profundidad, confianza, intrínsecos de camara y poses camara-mundo de forma causal, procesando las vistas en orden con una cache KV en lugar de requerir un grafo de atencion global sobre todas las vistas. Esto lo hace apto para flujos donde las imagenes llegan progresivamente.

Arquitectonicamente sigue el esquema VGGT: un agregador DINOv2 ViT-L para el patch embedding, 24 bloques de atencion global/frame con RoPE 3D, una cabeza de camara y una cabeza de profundidad DPT. El repositorio `fastforks/lingbot-map` es solo una model card sin pesos: actua como envoltorio que descarga los pesos del autor original (`robbyant/lingbot-map`) y los verifica por SHA-256.

Es relevante porque propone una alternativa de streaming a los agregadores VGGT completos, con soporte de backends de kernels optimizados, cuantizacion a fp16 y despliegue via TensorRT, y porque su licencia Apache-2.0 en pesos permite uso comercial, aunque el codigo original arrastra una licencia adicional `LicenseRef-VGGT` que hay que revisar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agregador VGGT-style: DINOv2 ViT-L patch embed + 24 bloques de atencion (frame/global) + RoPE 3D + cabeza de camara + cabeza DPT de profundidad |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | No es un modelo de texto; ventana efectiva de vistas gestionada por cache KV con frames de escala y ventana deslizante. Capacidad probada: hasta 96 fotos de una escena (11,1 s / 11,1 GB) |
| Tipos de cuantizacion | fp32 (original), fp16 (portable, kernels), TensorRT fp16 |
| Idiomas soportados | no aplica (modelo de vision 3D); no disponible como dato de la card |
| Licencia | Apache-2.0 en pesos; codigo: Apache-2.0 AND LicenseRef-VGGT |
| Formato de pesos | `.pt` (PyTorch); ONNX y engine TensorRT generables en local |

## Arquitectura y entrenamiento

LingBot-Map adopta la familia de agregadores tipo VGGT. El patch embedding usa un DINOv2 ViT-L; le siguen 24 bloques de atencion con atencion por frame y atencion global, codificacion posicional RoPE 3D y una cache KV que almacena frames de escala mas una ventana deslizante, de modo que el modelo puede procesar vistas de forma causal y en streaming. Las salidas se generan mediante dos cabezas: una de camara (intrínsecos y `cam_to_world`) y una DPT para profundidad, acompañadas de un mapa de confianza.

El entrenamiento se realizo en dos fases segun la model card: primero un checkpoint bidireccional estilo VGGT (stage 1) y despues entrenamiento en streaming. Los datasets concretos no estan listados en la informacion disponible. No se documentan detalles de RLHF, DPO ni ajuste por preferencias, lo cual es esperable en un modelo de vision 3D. Tampoco se especifica si hubo tecnicas de decodificacion especulativa; si se documentan optimizaciones de inferencia como `torch.compile`, kernels CUDA personalizados y exportacion a TensorRT, con aceleraciones de hasta 2,6x frente al codigo original fp32 y 1,9x frente al backend portable.

## Capacidades

- Reconstruccion 3D multivista: genera mapas de profundidad por vista, mapa de confianza, intrínsecos de camara y transformacion `cam_to_world`.
- Estimacion de poses de camara en modo no calibrado (unposed) y soporte de modo calibrado para MVS.
- Procesamiento en streaming causal de vistas con cache KV, escalable hasta 96 imagenes de una escena (tiempo y memoria medidos en la card).
- Salida `image-to-3d`: al ser un modelo de reconstruccion, puede alimentar pipelines de malla, nube de puntos y estereoscopia multi-vista.
- Entrada flexible: cualquier resolucion H x W >= 1 con redimensionado o padding interno; probado hasta 3000x4000 en fp16 con 5,5 GiB pico en una RTX 5060 Ti de 16 GB.
- Backends de ejecucion: `portable` (PyTorch) y `kernels` (kernels CUDA de fastforks), con soporte de `torch.compile` y TensorRT.
- No es un modelo de lenguaje: no tiene generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Reconstruccion 3D en streaming para captura movil: el modelo procesa vistas en el orden en que llegan desde la camara, manteniendo una cache KV acotada, lo que permite reconstruir escenas mientras se graba sin esperar a tener todas las fotos.
- Fotogrametria de bajo coste: con 8 a 96 imagenes de una escena (0,4 a 11,1 s y hasta 11,1 GB de memoria), se obtiene profundidad, intrínsecos y poses; es adecuado para pipelines donde no se dispone de un solver SfM completo como COLMAP.
- Integracion en sistemas de realidad aumentada: las poses `cam_to_world` y los mapas de profundidad alimentan localizacion y oclusion en tiempo real sobre GPU de consumo (RTX 5060 Ti 16 GB o superior).
- Preprocesado para generacion de mallas: las salidas de profundidad y confianza sirven como entrada a triangulacion, Poisson o Marching Cubes para obtener geometria 3D de productos o interiores.
- Robotica y navegacion: reconstruccion de escena a partir de imagenes de camaras monocular o estereo para planificacion y evitacion de obstaculos, aprovechando el modo unposed.
- Estereoscopia multi-vista en produccion de cine o VFX: reconstruccion de tomas con vistas calibradas (modo calibrated MVS) para generar profundidad de referencia y composicion.
- Evaluacion y sustitucion de agregadores VGGT: dado que la card documenta comparativas en el dataset DTU con PatchMatchNet, DepthSplat, MVSplat, ReSplat y MVSAnywhere, puede usarse como baseline de investigación en reconstruccion densa.

## Benchmarks y rendimiento

Rendimiento de inferencia y memoria (RTX 5060 Ti 16 GB, sm_120, segun la card del autor):

| Escenario | Original fp32 | Original fp16 | Portable | Kernels | Memoria pico (MiB, alloc/reserved) |
|---|---|---|---|---|---|
| 8x512x640 sintetico | 3299 ms | 1076 ms | 782 ms | 419 ms | 7043/7594 (orig), 3909/3990 (portable), 3477/3830 (kernels) |
| 480x640 | no disponible | no disponible | 725 ms | 386 ms | 3826/3948 (portable), 3393/3690 (kernels) |
| 480x640 con TensorRT fp16 | no disponible | no disponible | no disponible | no disponible | 6280/6338 (engine + torch) |

Arranque: carga en 74,27 s (original), 1,68 s (portable) y 1,92 s (kernels); primera llamada 6,47 s, 1,00 s y 0,54 s respectivamente.

Escalado de numero de fotos de una escena (tiempo / memoria pico reservada):

| 8 fotos | 24 fotos | 48 fotos | 96 fotos |
|---|---|---|---|
| 0,4 s / 4,7 GB | 1,4 s / 6,4 GB | 3,9 s / 8,7 GB | 11,1 s / 11,1 GB |

Compilacion y TensorRT: cold first call 71,0 s (`torch.compile`) y 181 s (ONNX + engine build); TensorRT fp16 mide 531 ms para 8x512x640 y 489 ms para 480x640.

Precision en el dataset DTU: la card describe el protocolo (recortes 640x512, 7 vistas fuente mas co-visible, escaneos 1, 9, 24, 33 y 75, metricas AbsRel / delta1 y AUC@t frente a COLMAP) y menciona comparacion con PatchMatchNet, DepthSplat, MVSplat, ReSplat y MVSAnywhere, pero los valores numericos de la tabla quedaron truncados en la informacion disponible. No se han publicado resultados numericos completos de benchmarks en la informacion disponible para este modelo y los comparados.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,5-3,8 GiB pico con backend `kernels` en 8x512x640; en torno a 3,9-4,0 GiB con backend `portable`; 11,1 GiB pico para 96 fotos de una escena. Para resoluciones muy altas (3000x4000) se han medido 5,5 GiB asignados y 6,8 GiB reservados en fp16.
- GPU recomendadas: RTX 5060 Ti 16 GB (referencia medida, sm_120), A100 / H100 para cargas por lotes y mayor resolucion; RTX 4090 24 GB es sobradamente suficiente para las configuraciones probadas.
- Cabe en GPU de consumo: si, en tarjetas con >=8 GB en el caso de 8x512x640. Por debajo de 8 GB (e.g. RTX 3060 12 GB si, RTX 3050 8 GB al limite) habria que reducir vistas o resolucion.
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels` (kernels CUDA de fastforks), `torch.compile` y exportacion a ONNX + motor TensorRT. No se documentan para este modelo integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de lenguaje).
- Latencia y throughput: 419 ms por llamada en 8x512x640 con kernels, 782 ms con portable, 3299 ms con original fp32; 96 fotos en 11,1 s; primera llamada 0,54 s con kernels. Preparacion (compilacion o exportacion) entre 56 y 181 s.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Modo streaming | Licencia | Contexto de vistas | Rendimiento (8x512x640) |
|---|---|---|---|---|---|---|
| LingBot-Map | Agregador VGGT + DPT | DINOv2 ViT-L, 24 bloques, RoPE 3D | Si (KV cache) | Apache-2.0 (pesos); codigo Apache-2.0 AND LicenseRef-VGGT | Hasta 96 fotos | 419 ms (kernels), 782 ms (portable) |
| VGGT (referencia) | Agregador VGGT | Transformer multivista, atencion global | No documentado | Segun proyecto original | No disponible en esta informacion | no disponible |
| PatchMatchNet | Red aprendida de MVS clasica | PatchMatch iterativo con cost volume | No | no disponible en esta informacion | No | no disponible |
| MVSplat / DepthSplat / ReSplat | Metodos feed-forward de coste volumetrico | Gaussianos o cost volumes | No | no disponible en esta informacion | No | no disponible |
| TripoSR | Reconstruccion mono-imagen | Imagen a malla | No | no disponible en esta informacion | 1 imagen | no disponible |

La comparacion de precision cuantitativa frente a PatchMatchNet, DepthSplat, MVSplat, ReSplat y MVSAnywhere estaba descrita en la card pero los valores numericos no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio `fastforks/lingbot-map` no contiene pesos: es un envoltorio que descarga los archivos del autor original desde `robbyant/lingbot-map` y verifica su SHA-256. Para uso en produccion hay que fijar la version del commit del peso (`e8984048...`) para evitar cambios silenciosos.
- Licencia con doble condicion: los pesos son Apache-2.0 (uso comercial permitido), pero el codigo original se distribuye como `Apache-2.0 AND LicenseRef-VGGT` y la card lo describe como paquete de uso en investigacion. Hay que revisar `LICENSE.txt` y `LICENSE-VGGT` antes de cualquier uso comercial del codigo.
- Tier experimental segun la propia card; no hay garantias de estabilidad de API ni de resultados fuera de las dimensiones probadas.
- Riesgo de alucinacion geometrica: en texturas repetitivas, superficies sin textura o movimientos no rigidos, los mapas de profundidad y poses pueden ser inconsistentes; se recomienda usar el mapa `confidence` como filtro.
- La escala absoluta no es recuperable en modo unposed salvo por la escala media de referencia; en modo calibrado las camaras se asumen conocidas.
- La salida de camaras puede faltar en algunos casos: la card indica "where the model predicts them".
- Datasets de entrenamiento no publicados: no se puede auditar la composicion de los datos ni riesgos de sesgo por dominio.
- No es un modelo de lenguaje: no ofrece generacion de texto, tool calling, agentes ni multilingue.
- Entorno hardware referido a sm_120 (RTX 5060 Ti 16 GB): los kernels personalizados pueden no funcionar en generaciones anteriores sin recompilar o sin volver al backend `portable`.

## Enlaces

- Hugging Face (este repo, solo model card): https://huggingface.co/fastforks/lingbot-map
- Pesos originales del autor: https://huggingface.co/robbyant/lingbot-map
- Repositorio del envoltorio fastforks: https://github.com/kleinicke/fastforks
- Kernels backend: https://huggingface.co/fastforks/kernel-libs
- Codigo original (commit b9dd1b1): https://github.com/Robbyant/lingbot-map
- Licencia del codigo original: https://github.com/Robbyant/lingbot-map/blob/b9dd1b1/LICENSE.txt
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Configuracion de variantes (hashes SHA-256 completos): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/multiview/models/lingbot_map/card.toml
