# fastforks/c-foundationstereo

## Resumen

C-FoundationStereo es una familia de modelos de estereoscopia (stereo matching) desarrollada por NVIDIA dentro de su ecosistema TAO (Train, Adapt, Optimize) y publicada con fines comerciales. El modelo resuelve el problema de estimar un mapa de disparidad a partir de un par de imagenes rectificadas (izquierda y derecha), lo que constituye el paso fundamental para la reconstruccion 3D y la estimacion de profundidad en vision por computador. La arquitectura combina caracteristicas extraidas por un backbone ViT (DepthAnything-ViT-S) o EdgeNeXt con un filtrado de volumen de coste 3D mediante un transformer de disparidad y un ConvGRU que refina iterativamente el mapa.

La familia incluye tres variantes: C-FoundationStereo-S (la version de mayor calidad, con backbone ViT-S y 22 iteraciones de refinamiento), C-Fast-FoundationStereo (version destilada con backbone EdgeNeXt y 8 iteraciones, optimizada para velocidad) y Fast-FoundationStereo (el checkpoint de investigacion original, el mas preciso pero con licencia no comercial). Este repositorio concreto de fastforks no aloja pesos: es una model card que actua como envoltorio de descarga verificada por SHA-256 de los pesos originales de NVIDIA, y proporciona implementaciones portables y con kernels CUDA optimizados.

La relevancia actual radica en que ofrece una via practica para usar modelos de estereoscopia de NVIDIA en produccion con licencia comercial (variantes `c-*`), con aceleraciones de hasta 3,9x sobre la implementacion original y reducciones de memoria significativas, lo que los hace viables en GPUs de consumo como la RTX 5060 Ti de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de disparidad sobre volumen de coste 3D + ConvGRU iterativo; backbones DepthAnything-ViT-S (C-FoundationStereo-S) o EdgeNeXt (C-Fast-FoundationStereo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp32 (original), fp16 (portable y kernels) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Mixta: LicenseRef-NVIDIA-Open-Model-Agreement (c-fast-foundationstereo), LicenseRef-NVIDIA-Open-Model-License (c-foundationstereo-s), LicenseRef-NVIDIA-Source-Code-License-NC (fast-foundationstereo, no comercial) |
| Formato de pesos | `.pth` (PyTorch serializado) |
| Tarea | Stereo matching (estimacion de disparidad) |
| Entrada | Par de imagenes rectificadas izquierda/derecha, cualquier H x W >= 32, con padding a multiplo de 32 |
| Salida | Mapa de disparidad (pixeles, vista izquierda) |
| Backends | `portable` (PyTorch) y `kernels` (CUDA optimizado) |
| Iteraciones de refinamiento | 22 (C-FoundationStereo-S), 8 (C-Fast-FoundationStereo y Fast-FoundationStereo) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de FoundationStereo: extraccion de caracteristicas por un backbone (DepthAnything-ViT-S en la variante S, EdgeNeXt en la variante destilada), construccion de un volumen de coste 3D a partir de las caracteristicas izquierda y derecha, y filtrado de dicho volumen mediante un transformer de disparidad. Posteriormente, un ConvGRU refina iterativamente el mapa de disparidad durante 8 o 22 iteraciones segun la variante. La variante C-Fast-FoundationStereo es un modelo destilado del checkpoint de investigacion, lo que reduce el coste computacional a cambio de cierta precision.

El entrenamiento se realizo sobre el Foundation Stereo Dataset (FSD, sintetico de NVIDIA) y el dataset sintetico CREStereo de Megvii, con preentrenamiento en FSD y CREStereo y ajuste fino en FSD y TartanAir. La innovacion tecnica principal del envoltorio fastforks es la implementacion de kernels CUDA que aceleran la inferencia hasta 3,9x respecto a la implementacion original en fp32 y 2,4x respecto al backend portable, con reducciones de memoria de hasta el 60 % (de 2892 MiB a 1196 MiB en el caso de C-Fast-FoundationStereo). No se dispone de informacion sobre el numero exacto de tokens o imagenes de entrenamiento ni sobre el uso de RLHF/DPO, que no aplica a este tipo de modelo.

## Capacidades

- Estimacion de disparidad estereoscopica a partir de pares de imagenes rectificadas.
- Generacion de mapas de profundidad (al convertir la disparidad mediante la focal y la linea base de la camara).
- Procesamiento de imagenes de alta resolucion: probado hasta 1988x2880 en C-Fast-FoundationStereo y Fast-FoundationStereo, y 1024x2048 en C-FoundationStereo-S.
- Inferencia en fp16 con backend portable y kernels CUDA optimizados.
- Verificacion de integridad de pesos mediante SHA-256.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- **Reconstruccion 3D en robotica movil**: el modelo genera mapas de disparidad densos por par de imagenes estereo, que alimentan pipelines de nube de puntos y SLAM. La variante C-Fast-FoundationStereo, con 135 ms por par a 994x1482 en backend kernels, permite operacion casi en tiempo real en plataformas embebidas con GPU.

- **Inspeccion industrial y metrologia**: pares estereo de alta resolucion (hasta 1988x2880) permiten medir profundidad de componentes con precision subpixel; C-FoundationStereo-S ofrece la mayor calidad para inspeccion offline donde la latencia no es critica.

- **Vehiculos autonomos y ADAS**: la estimacion de profundidad estereo complementa a LiDAR en entornos donde este es costoso; la variante destilada con 8 iteraciones y 1196 MiB de pico en kernels es adecuada para GPUs de a bordo.

- **Captura volumetrica y realidad aumentada**: la generacion de mapas de disparidad a partir de camaras estereo de consumo permite reconstruir escenas para aplicaciones de AR; la licencia comercial de las variantes `c-*` habilita su uso en productos.

- **Drones y navegacion autonoma**: el bajo consumo de memoria (1120 MiB en el caso sintetico con kernels) y la latencia de 135 ms permiten integrar el modelo en sistemas de evasion de obstaculos basados en vision estereo.

- **Investigacion en vision estereo**: el checkpoint Fast-FoundationStereo (no comercial) sirve como referencia de maxima precision para comparar nuevos metodos, mientras que las variantes comerciales permiten validar pipelines de produccion.

- **Digitalizacion de patrimonio y agricultura de precision**: la reconstruccion densa de superficies a partir de pares estereo de alta resolucion es aplicable a la documentacion de objetos y al analisis de cultivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (como Middlebury o ETH3D) en la informacion disponible. Si se proporcionan datos de latencia y memoria medidos por el autor del envoltorio:

| Modelo | Resolucion | Backend | Tiempo (ms) | Memoria pico (MiB) |
|---|---|---|---|---|
| c-fast-foundationstereo | 994x1482 | original fp32 | 741 | 2892 / 2996 |
| c-fast-foundationstereo | 994x1482 | portable | 527 | 2109 / 2336 |
| c-fast-foundationstereo | 994x1482 | kernels | 135 | 1196 / 1516 |
| c-foundationstereo-s | 994x1482 | original fp32 | OOM | 8338 / 12870 |
| c-foundationstereo-s | 994x1482 | portable | 3628 | 3857 / 4152 |
| c-foundationstereo-s | 994x1482 | kernels | 1366 | 3058 / 4408 |
| fast-foundationstereo | 994x1482 | portable | 330 | 2109 / 2256 |
| fast-foundationstereo | 994x1482 | kernels | 135 | 1196 / 1576 |

| Modelo | Carga (s) original | Carga (s) portable | Carga (s) kernels | Primera llamada (s) original | Primera llamada (s) portable | Primera llamada (s) kernels |
|---|---|---|---|---|---|---|
| c-fast-foundationstereo | 0.17 | 0.24 | 0.72 | 0.17 | 0.33 | 0.55 |
| c-foundationstereo-s | 1.67 | 0.96 | 0.81 | 2.73 | 2.09 | 1.38 |
| fast-foundationstereo | 0.16 | 0.25 | 0.60 | 0.14 | no disponible | no disponible |

## Requisitos de hardware

- **VRAM estimada**: C-Fast-FoundationStereo requiere aproximadamente 2,1 GiB en portable y 1,2 GiB en kernels a 994x1482; a resolucion maxima (1988x2880) alcanza 9,3 GiB asignados y 12,3 GiB reservados en portable fp16. C-FoundationStereo-S requiere 3,9 GiB en portable y 3,1 GiB en kernels a 994x1482; a 1024x2048 alcanza 8,3 GiB asignados y 11,1 GiB reservados.
- **GPU recomendadas**: para produccion de alta resolucion, A100 o H100 con 40-80 GB; para resoluciones medias, RTX 4090 (24 GB) o RTX 5060 Ti (16 GB, probada por el autor).
- **Cabe en GPU de consumo**: si, la RTX 5060 Ti de 16 GB ejecuta las tres variantes a resoluciones de hasta 1988x2880 en fp16 portable (probado por el autor).
- **Opciones de despliegue**: el paquete `fastforks` con backends `portable` (PyTorch) y `kernels` (CUDA optimizado); los pesos originales son compatibles con el codigo TAO de NVIDIA (`tao_pytorch_backend`).
- **Latencia y throughput**: 135 ms por par a 994x1482 con kernels para c-fast-foundationstereo (7,4 fps); 1366 ms para c-foundationstereo-s con kernels (0,73 fps); 3628 ms en portable para c-foundationstereo-s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| c-fast-foundationstereo | no disponible | no aplica | no disponible (destilado de fast-foundationstereo) | NVIDIA Open Model Agreement (comercial) | Hugging Face (nvidia/c-fast-foundationstereo) |
| c-foundationstereo-s | no disponible | no aplica | no disponible (mayor calidad de la familia) | NVIDIA Open Model License (comercial) | Hugging Face (nvidia/c-foundationstereo-s) |
| fast-foundationstereo | no disponible | no aplica | no disponible (checkpoint de investigacion mas preciso) | NVIDIA Source Code License NC (no comercial) | Google Drive (enlace del autor) |

No se dispone de datos de benchmarks de precision que permitan comparar cuantitativamente con alternativas como CREStereo, RAFT-Stereo o IGEV-Stereo en la informacion proporcionada.

## Limitaciones y advertencias

- **Licencia mixta y contradictoria**: la model card de c-fast-foundationstereo indica "for research and evaluation purposes only" mientras que el NVIDIA Open Model Agreement permite uso comercial; el autor del envoltorio sigue los terminos del acuerdo, pero conviene verificar antes de produccion.
- **Datos de entrenamiento con terminos inciertos**: el dataset FSD de NVIDIA no aclara los terminos para uso comercial de modelos entrenados; el estado no depende de los datos de entrenamiento segun el autor.
- **Fast-FoundationStereo no es comercial**: su licencia Source Code License NC prohibe el uso comercial; para produccion deben usarse las variantes `c-*`.
- **Sin benchmarks de precision publicados**: no hay datos de MMLU, HumanEval ni metricas estereo (EPE, bad-pixel) en la informacion disponible, por lo que la calidad relativa entre variantes solo puede inferirse de la descripcion del autor.
- **Requiere imagenes rectificadas**: el modelo no realiza rectificacion; la entrada debe ser un par estereo ya rectificado.
- **Resolucion minima y padding**: H y W deben ser >= 32 y multiplos de 32 tras el padding; resoluciones no multiplas pueden degradar el resultado.
- **Riesgo de alucinacion geometrica**: en regiones oclusivas o sin textura, el mapa de disparidad puede contener artefactos; no se documentan estrategias de mitigacion.
- **Sin soporte linguistico ni de agentes**: no es aplicable a tareas de texto, tool calling ni razonamiento multi-paso.
- **Dependencia de kernels CUDA**: el backend `kernels` requiere GPU NVIDIA; el backend portable es mas lento (hasta 2,4x) pero funciona en cualquier hardware con PyTorch.

## Enlaces

- Repositorio Hugging Face: <https://huggingface.co/fastforks/c-foundationstereo>
- Codigo del envoltorio fastforks: <https://github.com/kleinicke/fastforks>
- Kernels del backend: <https://huggingface.co/fastforks/kernels>
- Codigo original TAO de NVIDIA: <https://github.com/NVIDIA/tao_pytorch_backend> (commit `77fb1a4bca02`)
- Pesos c-fast-foundationstereo: <https://huggingface.co/nvidia/c-fast-foundationstereo>
- Pesos c-foundationstereo-s: <https://huggingface.co/nvidia/c-foundationstereo-s>
- Model card de c-foundationstereo-s (evidencia de licencia): <https://huggingface.co/nvidia/c-foundationstereo-s/blob/d776ba855977e99cc9f16246f911d701da0bbc7a/README.md>
- Pesos fast-foundationstereo (Google Drive): <https://drive.usercontent.google.com/download?export=download&confirm=t&id=1W1V1H64l9bAi97boEQQ2ueNzzGmSMz-E>
- Hashes completos de pesos: <https://github.com/kleinicke/fastforks/blob/main/src/fastforks/stereo/models/c_foundationstereo/card.toml>
