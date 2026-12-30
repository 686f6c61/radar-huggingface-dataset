# fanmo2004222/PhysMat-SSS

## Resumen

PhysMat-SSS es un modelo compacto de *inverse rendering* (descomposición intrinsica guiada por una imagen) desarrollado por el autor de Hugging Face `fanmo2004222` dentro del proyecto PhysMat Lab. Su funcion es descomponer una fotografia RGB, tomada con una o varias fuentes de luz, en mapas PBR espacialmente variables: albedo, normales de superficie, rugosidad, oclusion ambiental (AO) y, como novedad diferencial, un mapa explicito de espesor optico o traslucidez *subsurface scattering* (`u`) en el rango [0, 1].

El interes tecnico reside en su tamano: 20,46 millones de parametros (40,98 MB en FP16), unos tres ordenes de magnitud menos que los enfoques generativos de relighting e intrinsic estimation actuales (que oscilan entre 400 M y 7 B de parametros). Ademas, la inferencia neuronal se realiza a 256x256 y el detalle se eleva a 1080p o 4K mediante un filtro guiado en forma cerrada de complejidad O(N), con un pico de VRAM inferior a 2,8 GB.

El modelo se distribuye como checkpoint PyTorch puro, sin extensiones CUDA personalizadas (no requiere `nvdiffrast` ni `apex`), y se integra en flujos de trabajo de artistas tecnicos mediante CLI, Python, Blender 4.x y un nodo de ComfyUI. La licencia es dual (`physmat-dual-license-v1`): gratuita para uso personal no comercial e investigacion academica sin animo de lucro, y prohibida para uso comercial o empresarial sin licencia escrita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PhysMat20MV3: ConvNeXt guiado por geometria con FPN multi-escala y fusion multi-vista por confianza; prior geometrico congelado MoGe-2 (Microsoft, MIT) opcional en tiempo de ejecucion |
| Parametros totales | 20,46 M (checkpoint FP16 de 40,98 MB: `weights/physmat_20m_v3_fp16.pt`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible; el release oficial es FP16 en formato `.pt` |
| Idiomas soportados | No disponibles (entrada y salida son imagenes) |
| Licencia | `physmat-dual-license-v1` (uso no comercial personal y academico gratuito; uso comercial sujeto a licencia escrita) |
| Formato de pesos | Checkpoint PyTorch (`.pt`, FP16); exportaciones en PNG (`albedo.png`, `normal_opengl.png`, `subsurface_u.png`, `roughness.png`, `ao.png`, `mask.png`), JSON y script `import_to_blender.py` |

## Arquitectura y entrenamiento

La red es un backbone tipo ConvNeXt guiado por geometria, acoplado a una FPN multi-escala con un modulo de fusion por confianza para admitir 1 a 4 vistas bajo iluminaciones distintas. La geometria se delega en MoGe-2 (86 millones de parametros, licencia MIT), congelado en inferencia y opcional en tiempo de ejecucion; de este modo la red de 20,46 M de parametros concentra su capacidad en desenredar la transferencia fisica de la luz: albedo, campo `u` de traslucidez, refinamiento acotado de normales, oclusion ambiental y rugosidad.

El entrenamiento se realizo de extremo a extremo con una supervision de simulacion propia de transferencia radiativa subsuperficial que conserva la energia, cubriendo dielectricos opacos y medios traslucidos bajo geometrias e iluminaciones variadas. El autor indica que el pipeline propietario de simulacion y su SDK de renderizado subsuperficial en tiempo real no forman parte del repositorio; el release incluye unicamente el estimador neuronal y las herramientas estandar de exportacion. No se documentan el numero de tokens o muestras de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO (no aplicables a un modelo de este tipo). El dataset de referencia asociado es `fanmo2004222/physmat-4dsss-4modality-physics-v1`, ademas del dataset de 50K y 4 modalidades distribuido en GitHub.

## Capacidades

- Descomposicion intrinsica de una o varias fotografias RGB en mapas PBR: albedo, normales (espacio OpenGL), rugosidad y oclusion ambiental.
- Prediccion explicita de un campo de traslucidez subsuperficial `u(x)` de 3 canales acotado en [0, 1], compatible con `Subsurface Weight` y `Subsurface Radius` del `Principled BSDF` de Blender 4.x y con Unreal Engine 5 Substrate.
- Discriminacion entre materiales traslucidos y opacos, orientada al analisis de materiales y a la relighting entre motores.
- Inferencia en una sola imagen y fusion multi-luz con 2 a 4 imagenes capturadas bajo direcciones de iluminacion distintas.
- Resolucion independiente hasta 4K UHD: inferencia neuronal a 256x256 y elevacion guiada (guided filtering O(N)) del detalle de alta frecuencia.
- Ejecucion en CPU sola (en torno a 150 ms) y en GPU consumer, sin compilacion de extensiones CUDA.
- Exportacion a mapas listos para motor y script de importacion directa a Blender; integracion via CLI, API de Python y nodo de ComfyUI.
- No dispone de generacion de texto, razonamiento simbolico, codigo ni capacidades de tool calling o agentes.

## Casos de uso

- **Escaneo de materiales para artistas tecnicos**: a partir de una o varias fotografias de un objeto real, el modelo exporta albedo, normal, rugosidad, AO y `u` en PNG junto con `pbr_metadata.json` y `import_to_blender.py`, lo que permite construir un material `Principled BSDF` listo para render sin fotogrametria completa.
- **Distinguir materiales traslucidos de opacos en activos 3D**: el canal `u` viene calibrado para separar dielectricos opacos de medios traslucidos; con dos luces el autor reporta un ROC-AUC de 1,0000 en discriminacion traslucido frente a opaco, lo que lo hace util para enrutar automaticamente activos hacia shaders subsuperficiales.
- **Relighting entre motores con calidad fisica**: en el subconjunto traslucido, la relighting frontal-trasera con `MoGe-2` end-to-end supera en +1,03 dB de PSNR-L al ablation de BRDF solo superficie (`u=0`) y reduce el error perceptivo LPIPS en un 32,6 % (0,1831 frente a 0,2715), por lo que sirve para ajustar apariencia de activos en Mitsuba 3.9.1 volpath o en sus motores de destino.
- **Pipelines de produccion por lotes en ComfyUI**: el pico de VRAM inferior a 2,8 GB y la ausencia de CUDA personalizada permiten procesar lotes de fotografias en un solo nodo de ComfyUI en una GPU de 16 GB, con un coste de 75,4 ms por imagen a 4K elevada.
- **Investigacion en vision por computador para materiales**: el checkpoint FP16 de 41 MB carga en Python con `torch`, `numpy` y `pillow`, y permite reproducir ablations de BRDF frente a BRDF más subsuperficie sobre el dataset `physmat-4dsss-4modality-physics-v1` sin infraestructura de difusion.
- **Preprocesado en CPU dentro de contenedores ligeros**: la inferencia en CPU en aproximadamente 150 ms habilita el procesado y la exportacion de mapas en entornos sin GPU, por ejemplo en validacion de subidas o en generacion de miniaturas de materiales.
- **Analisis forense de imagenes de materiales**: el campo `u` sirve como senal cuantitativa para detectar si un objeto fotografiado presenta comportamiento traslucido real, lo que es util en auditoria de datasets sinteticos frente a capturas reales.

## Benchmarks y rendimiento

Los resultados publicados por el autor fueron medidos en zero-shot (feed-forward, sin ajuste, extremo a extremo con `MoGe-2`) sobre una unica GPU consumer de 16 GB, con path tracing independiente en Mitsuba 3.9.1 (`volpath`), 2 mallas no vistas, 4 materiales y luces frontales y traseras.

| Escenario | Metrica | Resultado |
|---|---|---|
| Discriminacion traslucido/opaco, dos luces | ROC-AUC | 1,0000 |
| Discriminacion traslucido/opaco, imagen unica (16 casos) | ROC-AUC | 0,9062 |
| Discriminacion traslucido/opaco, imagen unica con contraluz | ROC-AUC | 0,8750 |
| Relighting frontal-trasera, subconjunto traslucido | PSNR-L frente a ablation `u=0` | +1,03 dB |
| Relighting frontal-trasera, subconjunto traslucido | LPIPS | 0,1831 frente a 0,2715 (-32,6 %) |
| Inferencia con elevacion a 4K | Latencia | 75,4 ms |
| Inferencia en CPU sola | Latencia | ~150 ms |
| Inferencia con elevacion a 4K | Peak VRAM | < 2,8 GB |

Referencia de huella publicada por el autor (cifras de las respectivas publicaciones externas):

| Metodo | Parametros | VRAM tipica | CUDA personalizada | Salida `u` |
|---|---|---|---|---|
| UniRelight (NeurIPS 2025) | ~7 B | 24-48 GB | Si | No |
| DiffusionRenderer (CVPR 2025) | ~1,1 B+ | 24 GB+ | Si | No |
| Marigold / RGB-X / IC-Light | 850 M - 2,5 B | 12-16 GB | Variable | No |
| RelitLRM (ICLR 2025) | ~400 M | clase A100 | Si | No |
| PhysMat-SSS v0.3.1 Tiny | 20,46 M (+86 M MoGe-2) | 1,3-2,7 GB | No | Si (3 canales) |

No se han publicado resultados de MMLU, HumanEval o GSM8K, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- **VRAM estimada**: 1,3 a 2,7 GB segun el autor para el flujo completo con `MoGe-2` y elevacion a 4K; el checkpoint FP16 ocupa 40,98 MB y el prior geometrico opcional anade 86 M de parametros.
- **GPU recomendadas**: cualquier GPU consumer de 4 GB o mas; el autor midio sobre una GPU consumer de 16 GB (clase RTX 4080/5070 Ti/4060 Ti de 16 GB). No se publican mediciones en A100, H100 ni RTX 4090.
- **Cabe en GPU consumer**: si, y con margen amplio; el pico documentado inferior a 2,8 GB cabe en tarjetas de 4 GB. Tambien funciona en CPU sola con aproximadamente 150 ms por imagen.
- **Opciones de despliegue**: PyTorch nativo (CLI y API de Python), Blender 4.x, nodo de ComfyUI y script `import_to_blender.py`. Dependencias minimas: `torch`, `numpy`, `pillow`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son runners de LLM y no aplican a este tipo de modelo).
- **Latencia y throughput**: 75,4 ms por imagen con elevacion a 4K en la GPU consumer de 16 GB citada; aproximadamente 150 ms en CPU. El throughput agregado en lotes no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | VRAM tipica | Contexto / entrada | Salida de traslucidez | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PhysMat-SSS v0.3.1 Tiny | 20,46 M (+86 M MoGe-2) | 1,3-2,7 GB | Resolucion de inferencia 256x256, salida hasta 4K; 1-4 vistas fotograficas | Si, campo `u` de 3 canales | Dual propietaria (`physmat-dual-license-v1`) | Checkpoint FP16 publico, sin CUDA personalizada |
| UniRelight (NeurIPS 2025) | ~7 B | 24-48 GB | Video 480x848 | No | No disponible | Publicacion y pesos de investigacion |
| DiffusionRenderer (CVPR 2025) | ~1,1 B+ | 24 GB+ | Video (inverse/forward rendering) | No | No disponible | Publicacion y pesos de investigacion |
| Marigold / RGB-X / IC-Light | 850 M - 2,5 B | 12-16 GB | Imagen | No | No disponible | Pesos publicos |
| RelitLRM (ICLR 2025) | ~400 M | Clase A100 | 4-8 vistas dispersas | No | No disponible | Publicacion y pesos de investigacion |

La diferencia frente a todos los comparables es de entre uno y tres ordenes de magnitud en numero de parametros y en VRAM, a cambio de una resolucion de inferencia fija de 256x256 con elevacion guiada y de una licencia no permisiva para uso comercial.

## Limitaciones y advertencias

- **Licencia restrictiva**: el uso comercial o empresarial, incluidos trabajos para clientes remunerados, alojamiento en SaaS o API y destilacion del modelo, esta estrictamente prohibido sin licencia comercial escrita. Cualquier integracion en producto debe revisarse contra `LICENSE` y `COMMERCIAL_LICENSE.md` antes de desplegar.
- **Repositorio sin contenido en el momento de la revision**: el tamano del repositorio en Hugging Face figura como 0,0 GB, con 0 descargas y 0 likes; los pesos citados (`weights/physmat_20m_v3_fp16.pt`) podrian no estar publicados aun y conviene verificar la disponibilidad antes de planificar una integracion.
- **Componente de geometria externo**: el prior geometrico MoGe-2 (86 M, licencia MIT) es opcional pero necesario para reproducir las cifras publicadas; su inclusion anade una dependencia con licencia distinta de la del propio modelo.
- **Resolucion de inferencia limitada**: la red procesa internamente 256x256 y el detalle fino depende de la elevacion guiada; el modelo no realimenta informacion de alta frecuencia a la red neuronal, por lo que estructuras muy finas podrian no quedar perfectamente alineadas con la fisica estimada.
- **Evaluacion reducida**: las metricas publicadas provienen de 2 mallas no vistas, 4 materiales y un conjunto de iluminacion acotado, todas en zero-shot sobre una sola GPU; no hay validacion en escenas naturales a gran escala, ni resultados por categoria de material.
- **Sesgos y alucinacion**: no hay analisis de sesgos documentado; como estimador feed-forward puede producir mapas de normales o albedo fisicamente inconsistentes en materiales fuera de la distribucion de entrenamiento, sin senal de confianza publicada.
- **Sin soporte de texto ni idiomas**: el modelo no procesa instrucciones de texto, por lo que no se le puede pedir un sesgo fisico por prompt mas alla del numero de imagenes y luces aportadas.
- **Pipeline de entrenamiento no reproducible**: la simulacion de transferencia radiativa subsuperficial y el SDK de renderizado son propietarios y no se publican, de modo que no puede verificarse ni replicarse el proceso de entrenamiento.
- **Sin versionado de cuantizacion**: no se ofrece GGUF ni cuantizaciones de menor precision, lo que limita el despliegue en hardware sin soporte de FP16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fanmo2004222/PhysMat-SSS
- Dataset de 4 modalidades y fisica: https://huggingface.co/datasets/fanmo2004222/physmat-4dsss-4modality-physics-v1
- Sitio oficial: https://physmatlab.com
- Repositorio GitHub y nodo ComfyUI: https://github.com/physmat-lab/PhysMat-SSS
- Dataset 50K de 4 modalidades (GitHub): https://github.com/physmat-lab/physmat-4modality-50k-dataset
- Prior geometrico MoGe-2: https://github.com/microsoft/MoGe
- Licencia y licencia comercial: `LICENSE` y `COMMERCIAL_LICENSE.md` dentro del repositorio de Hugging Face
- Paper, blog y demo: no disponibles
