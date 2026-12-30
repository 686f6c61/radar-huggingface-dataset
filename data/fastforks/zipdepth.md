# fastforks/zipdepth

## Resumen

ZipDepth es un modelo de estimación de profundidad monocular relativa y cero-shot, presentado por Tosi et al. en ECCV 2026 y empaquetado aquí por el proyecto fastforks bajo el identificador `fastforks/zipdepth`. Su objetivo es obtener mapas de profundidad o profundidad inversa a partir de una única imagen RGB con una arquitectura muy ligera, pensada para ejecutarse en GPU de consumo con latencias por debajo de los pocos milisegundos en resoluciones de trabajo habituales.

El modelo combina un codificador RepVGG con strip-pooling y atención de contexto global, junto con un decodificador FPN pequeño que incorpora un módulo de sobremuestreo convexo x2. Se destila a partir de Depth Anything V2 Large usando pseudo-etiquetas de profundidad sobre aproximadamente 14,1 millones de imágenes de 17 dominios distintos, lo que le permite generalizar sin ajuste fino a escenas muy variadas.

Este repositorio es únicamente una model card: no aloja pesos. fastforks descarga los checkpoints originales de los autores desde GitHub y los verifica mediante SHA-256. Existen dos variantes: `zipdepth-base@1` y `zipdepth-base-npu@1`, esta última con un sobremuestreador de tipo blend sin `unfold` para despliegue en NPU. La relevancia actual reside en su perfil extremo de eficiencia: menos de 1 ms en resolución 994x1482 y unos 100 MiB de memoria pico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador RepVGG con strip-pooling y atencion de contexto global; decodificador FPN con sobremuestreo convexo x2 (variante NPU: blend sin unfold) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de cualquier H x W >= 1, redimensionada o con padding interna) |
| Tipos de cuantizacion | no disponible (las pruebas documentadas usan fp16 y fp32) |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | Codigo MIT; checkpoints sin declaracion propia (asumida MIT); pseudo-etiquetas derivadas de Depth Anything V2 Large, con pesos CC-BY-NC-4.0 |
| Formato de pesos | `.pth` (PyTorch), descargados desde el repositorio de los autores y verificados con SHA-256 |
| Tarea | depth (monocular depth estimation) |
| Salida | `inverse_depth` (profundidad inversa relativa, `kind` no metrico) |
| Variantes | `zipdepth-base@1` (SHA-256 `a55910bb0b99`), `zipdepth-base-npu@1` (SHA-256 `627c04fda584`) |
| Backends | `portable`, `kernels` |
| Tier | experimental |
| Entrada | una imagen RGB |

## Arquitectura y entrenamiento

La arquitectura parte de un codificador RepVGG, una red reparametrizable sin ramas residuales en tiempo de inferencia, al que se añaden mecanismos de strip-pooling y atención de contexto global para capturar dependencias espaciales de largo alcance con un coste computacional reducido. La salida del codificador alimenta un decodificador FPN de tamaño reducido que integra un sobremuestreador convexo x2. En la variante `zipdepth-base-npu` este sobremuestreador se sustituye por una operación de blend sin `unfold`, lo que facilita la compilación para aceleradores NPU.

El entrenamiento se basa en destilación de Depth Anything V2 Large sobre pseudo-etiquetas de profundidad generadas para aproximadamente 14,1 millones de imágenes repartidas en 17 dominios: ACDC, ADE20K, BDD100K, Cityscapes, COCO, DrivingStereo, Flickr1024, Gated2Depth, GoogleLandmarks, HRWSI, HoloPix50K, Mapillary, MegaDepth, Objects365, OpenImages v7, SA-1B y Trans10K. Además, la model card cita como fuente de datos originales COCO 2017 (train, anotaciones de instancia), Objects365 (train, cajas), ADE20K (SceneParsing, 150 clases) y MegaDepth (colecciones de fotos de Internet con profundidad SfM/MVS), aunque no se detalla por parte de los autores qué parte corresponde a datos etiquetados frente a pseudo-etiquetados. No se documenta el número exacto de tokens o pasos de entrenamiento, ni si se aplicó RLHF o DPO (no tiene sentido en este tipo de modelo), ni se explicitan innovaciones de decodificación especulativa.

## Capacidades

- Estimación de profundidad monocular relativa a partir de una única imagen RGB.
- Salida en forma de mapa de profundidad o profundidad inversa (`inverse_depth`), con semántica relativa (escala y desplazamiento desconocidos; no en metros).
- Funcionamiento cero-shot sobre dominios no vistos, gracias a la diversidad del conjunto de destilación.
- Resolución de entrada flexible: cualquier H x W >= 1, con redimensionado o padding interno; probado hasta 3000x4000 en fp16 sobre RTX 5060 Ti 16 GB con 0,4 GiB de memoria pico.
- Dos variantes orientadas a plataformas distintas: GPU estándar (`zipdepth-base`) y NPU (`zipdepth-base-npu`).
- Backends `portable` y `kernels` para inferencia optimizada.
- No soporta tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni capacidades multilingües: es exclusivamente un modelo de profundidad.

## Casos de uso

- Reconstrucción 3D aproximada en pipelines de visión por computador: para obtener nubes de puntos con escala relativa antes de un ajuste de escala posterior con SfM o sensores auxiliares.
- Efecto bokeh y desenfoque sintético en aplicaciones de fotografía: la salida de profundidad inversa permite segmentar primer plano y fondo en tiempo real, incluso en GPUs de gama media, con menos de 1 ms por imagen a 994x1482.
- Realidad aumentada móvil o de consumo: la variante NPU está pensada para aceleradores dedicados, y el coste de memoria (por debajo de 100 MiB en la mayoría de configuraciones) facilita su integración en dispositivos con recursos limitados.
- Robots y vehículos autónomos con requisitos de baja latencia: obtener profundidad relativa a partir de una sola cámara RGB evita depender de LiDAR o de cámaras estéreo calibradas, y el modelo puede procesar frames consecutivos con latencias de milisegundo.
- Extracción de mapas de profundidad para generación de imagen: preprocesar entradas para modelos de difusión condicionados por profundidad (ControlNet y similares) en pipelines que requieran rapidez.
- Análisis de escenas para vídeo y streaming: la baja latencia permite ejecutar profundidad por frame sin cuellos de botella, por ejemplo para composición de vídeo o detección de obstáculos.
- Prototipado académico con presupuesto de cómputo escaso: el modelo cabe holgadamente en una RTX 5060 Ti 16 GB y en numerosas GPUs de consumo, y sus variantes `portable` y `kernels` permiten comparar rendimiento entre configuraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión estándar (abs rel, delta1, etc.) en la información disponible. La model card incluye únicamente medidas de latencia y memoria de inferencia, que se resumen a continuación:

| Modelo | Entrada | Backend | Tiempo (ms) | Memoria pico (MiB, alloc / reserved) |
|---|---|---|---|---|
| `zipdepth-base` | 994x1482 (Depth, sintético) | kernels | 0,902 | 104 / 154 |
| `zipdepth-base-npu` | 994x1482 (Depth, sintético) | kernels | 0,844 | 96 / 134 |
| `zipdepth-base` | 994x1482 (Middlebury 2014 half) | original fp32 | 4,44 | 136 / 174 |
| `zipdepth-base` | 994x1482 (Middlebury 2014 half) | original (fp16) | 7,35 | 97 / 112 |
| `zipdepth-base` | 994x1482 (Middlebury 2014 half) | portable | 3,07 | — |
| `zipdepth-base-npu` | 994x1482 (Middlebury 2014 half) | original fp32 | 4,37 | 137 / 178 |
| `zipdepth-base-npu` | 994x1482 (Middlebury 2014 half) | original | 7,32 | 97 / 112 |
| `zipdepth-base-npu` | 994x1482 (Middlebury 2014 half) | portable | 3,09 | — |

Tiempos de carga y primera llamada (518x770 para portable y kernels):

| Modelo | Load (s): original / portable / kernels | First call (s): original / portable / kernels |
|---|---|---|
| `zipdepth-base` | 0,15 / 0,16 / 0,28 | 0,55 / 0,39 / 0,12 |
| `zipdepth-base-npu` | 0,14 / 0,16 / 0,28 | 0,01 / 0,39 / 0,12 |

No se han proporcionado en la información disponible las métricas de precisión ni los resultados completos de torch.compile o TensorRT (tabla truncada en la model card).

## Requisitos de hardware

- VRAM muy reducida: aproximadamente 100-140 MiB de memoria pico en resolución 994x1482, y hasta 0,4 GiB en imágenes 3000x4000 en fp16.
- Cabe en GPUs de consumo: probado en RTX 5060 Ti 16 GB; por su tamaño también sería viable en GPUs con menos memoria, aunque no se han publicado pruebas específicas en otras tarjetas.
- GPU recomendadas: para producción y baja latencia, RTX 4060/4070/4090 y RTX 5060 Ti son suficientes; la variante NPU está orientada a aceleradores tipo NPU, no a GPU de servidor.
- Backends de despliegue: el ecosistema `fastforks` con backends `portable` y `kernels`; la model card no documenta integración directa con vLLM, llama.cpp, Ollama ni TGI (no son aplicables para un modelo de visión).
- Latencia: entre 0,84 y 0,90 ms (backend `kernels`) y 3,07-3,09 ms (`portable`) a 994x1482; alrededor de 4,4 ms en el código original en fp32. Throughput no reportado explícitamente, aunque latencias sub-milisegundo implican miles de inferencias por segundo en la variante `kernels`.
- Primera llamada: 0,39 s en `portable` y 0,12 s en `kernels` (518x770).

## Comparativa con modelos similares

No hay comparativas de precisión publicadas en la información disponible. A título orientativo, la model card cita Depth Anything V2 Large como fuente de las pseudo-etiquetas (profesor) y otras fuentes de baja latencia como `da3mono-large`, `unidepth-v2-vitl14`, `metric3d-vit-large`, `depth-pro` o MoGe. No se dispone en la información proporcionada de sus parámetros, contexto (no aplica) ni rendimiento comparativo, por lo que no se elabora una tabla comparativa con datos concretos.

| Modelo | Tipo | Profundidad | Licencia | Disponibilidad |
|---|---|---|---|---|
| ZipDepth (`zipdepth-base@1`) | Monocular relativa cero-shot, muy ligera | Inversa relativa | Código MIT, pesos sin declaración propia | Pesos en GitHub de los autores |
| ZipDepth NPU (`zipdepth-base-npu@1`) | Igual, con blend sin unfold | Inversa relativa | Código MIT, pesos sin declaración propia | Pesos en GitHub de los autores |
| Depth Anything V2 Large | Monocular relativa | Inversa relativa | CC-BY-NC-4.0 | Hugging Face |
| Modelos metricos citados (`metric3d-vit-large`, `da3metric-large`) | Monocular métrica | Metros (requieren intrínsecos) | No disponible | Fastforks |
| `unidepth-v2-vitl14`, `unik3d-vitl`, `depth-pro`, MoGe | Monocular (algunos con estimación de cámara) | Relativa o métrica, según el modelo | No disponible | Fastforks |

## Limitaciones y advertencias

- La salida es profundidad inversa relativa: no aporta valores en metros. Cualquier uso que requiera escala absoluta debe acompañarse de calibración o de un modelo métrico.
- La licencia de los pesos no está declarada explícitamente: los checkpoints están en un repositorio con licencia MIT para el código, y la model card asume MIT, pero las pseudo-etiquetas de entrenamiento provienen de Depth Anything V2 Large, cuyos pesos son CC-BY-NC-4.0. Los términos exactos de uso comercial de los pesos destilados no están claros.
- Al ser un modelo destilado de un profesor grande, puede arrastrar los sesgos y los errores de Depth Anything V2 Large, especialmente en escenas poco representadas o con objetos finos y superficies reflectantes.
- Riesgo de alucinación geométrica: en escenas no vistas o con texturas repetitivas la profundidad relativa puede resultar inconsistente; no se documentan métricas de error que permitan acotar este riesgo.
- Rendimiento no verificado en benchmarks públicos: la model card no publica abs rel, delta1 ni otras métricas de calidad.
- Es un modelo experimental (tier `experimental`): puede haber cambios en los backends o en los hashes de pesos.
- No proporciona información de idioma (no aplica), ni tool calling, ni razonamiento multi-paso; no debe emplearse para tareas fuera de la estimación de profundidad.
- El paquete `fastforks` descarga pesos externos al repositorio de Hugging Face; en entornos con acceso restringido habrá que permitir esa descarga desde GitHub.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/zipdepth
- Código fastforks: https://github.com/kleinicke/fastforks
- Card TOML con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/depth/models/zipdepth/card.toml
- Kernels para backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Repositorio original ZipDepth: https://github.com/fabiotosi92/ZipDepth (commit `91f3fd2`)
- Licencia del código original: https://github.com/fabiotosi92/ZipDepth/blob/91f3fd21e131641f51e8d35736d1958350180e3a/LICENSE
- Pesos `zipdepth-base`: https://raw.githubusercontent.com/fabiotosi92/ZipDepth/91f3fd21e131641f51e8d35736d1958350180e3a/checkpoints/zipdepth_base.pth
- Pesos `zipdepth-base-npu`: https://raw.githubusercontent.com/fabiotosi92/ZipDepth/91f3fd21e131641f51e8d35736d1958350180e3a/checkpoints/zipdepth_base_npu.pth
- Paper: Tosi et al., ECCV 2026 (referencia citada en la model card; no se proporciona enlace directo en la información disponible)
