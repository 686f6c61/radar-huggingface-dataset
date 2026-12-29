# inspatio/stages

## Resumen

STAGEs (Static-Temporal Adaptive Gaussian Estimation) es un modelo de reconstruccion 3D basado en Gaussian Splatting desarrollado por investigadores del equipo inspatio (Yinglong Li, Donghui Shen, Xiaoyu Zhang, Zhichao Ye, Hongyu Wu, Lili Wang, Aimin Hao, Guofeng Zhang y Haomin Liu). A partir de una sola imagen, varias fotografias, un video monoculo o videos sincronizados, reconstruye una escena en forma de gaussianas 3D, sin necesidad de estimar poses de camara ni de optimizacion por escena en tiempo de inferencia.

El modelo diferencia escenas estaticas y dinamicas: en el caso dinamico genera una capa estatica compartida y una secuencia de capas especificas por instante temporal, lo que permite sintetizar vistas novedosas de contenido en movimiento. El repositorio de Hugging Face contiene unicamente la cabeza de prediccion (`checkpoint.pt`, 0,8 GB en total), que depende de un backbone congelado distribuido aparte, VGGT-Omega 1B/512 de Meta (acceso restringido en `facebook/VGGT-Omega`).

Su relevancia radica en que elimina dos cuellos de botella clasicos del campo (calibracion de camaras y optimizacion por escena) y aplana a una sola pasada de inferencia tanto la reconstruccion multi-vista como la dinamica, con salida en formato PLY de gaussianas y manifest de escena. Es un modelo de investigacion recien publicado (arXiv 2612.42756, diciembre de 2026), con codigo y web viewer incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de prediccion de gaussianas 3D sobre backbone congelado VGGT-Omega 1B/512 (transformer de vision; detalles internos no disponibles) |
| Parametros totales | No disponible para la cabeza; el backbone VGGT-Omega 1B/512 tiene aproximadamente 1.000 millones de parametros segun su denominacion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada multimodal: imagen, conjunto de imagenes o video; el README usa `--frames 12` en el ejemplo de inferencia) |
| Tipos de cuantizacion | No disponible (pesos PyTorch en precision de entrenamiento, sin variantes GGUF/INT8 documentadas) |
| Idiomas soportados | No aplica (modelo de vision/reconstruccion 3D); no disponible |
| Licencia | Apache 2.0 (la cabeza STAGEs); el backbone VGGT-Omega tiene licencia propia y acceso restringido |
| Formato de pesos | PyTorch state dict (`checkpoint.pt`, cargado con `weights_only=True`), mas `config.json`; salida en Gaussians PLY |
| Tamano del repositorio | 0,8 GB |
| Pipeline HF | image-to-3d |
| Modalidades de entrada | Imagen unica, varias imagenes, video monoculo, videos sincronizados |

## Arquitectura y entrenamiento

STAGEs se compone de dos piezas: un backbone de vision congelado (VGGT-Omega 1B/512, de Meta) que extrae representaciones geometricas a partir de las entradas visuales, y una cabeza de prediccion especifica del modelo (`checkpoint.pt`) que estima los parametros de gaussianas 3D. El diseno es "adaptativo estatico-temporal": para escenas dinamicas predice una capa estatica comun y, ademas, capas especificas por instante temporal, lo que separa la geometria persistente del movimiento.

La inferencia es directa, sin optimizacion por escena ni poses de camara, y la salida se materializa como ficheros PLY de gaussianas junto a un manifest de escena. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF/DPO; al ser un modelo de vision 3D, cabe esperar supervisado con ground-truth multi-vista, pero el detalle no figura en la model card.

## Capacidades

- Reconstruccion 3D a partir de imagen unica: genera una escena de gaussianas 3D desde un solo fotograma, sin poses de camara ni optimizacion por escena.
- Reconstruccion desde multiples fotografias: fusiona varias vistas no calibradas en una representacion 3D coherente.
- Video-to-3D: procesa video monoculo y, con la opcion `--dynamic`, separa capa estatica y capas temporales especificas.
- Videos sincronizados: reconstruccion de escenas con varias camaras sincronizadas.
- Novel view synthesis: sintesis de vistas novedosas a partir del campo de gaussianas predicho.
- Salida exportable: Gaussians PLY y manifest de escena, consumibles por pipelines de renderizado 3DGS.
- Opciones de inferencia: `--no-sky` para omitir el cielo, `--frames N` para controlar el numero de fotogramas procesados, mascaras de movimiento opcionales e interpolacion temporal.
- Web viewer ("Scene Studio") integrado para reconstruir y explorar escenas en el navegador via `scripts/serve.py`.
- No se documentan capacidades de generacion de texto, tool calling, agentes ni multilingues: es un modelo estrictamente de reconstruccion 3D.

## Casos de uso

- Reconstruccion 3D desde una sola foto para catalogo de productos: a partir de una imagen de un objeto se obtiene una malla de gaussianas navegable en el navegador (Scene Studio), util para fichas de e-commerce y configuradores 3D sin sesion fotografica multiple.
- Digitalizacion de espacios con video movil: grabar un recorrido con el movil y usar `--dynamic --frames 12` para obtener una capa estatica del espacio mas capas temporales de objetos en movimiento; adecuado para levantamientos rapidos de interiores, obra o patrimonio.
- Captura de escenas con varias camaras sincronizadas: en estudios de volumetric capture con rigs multi-camara se pueden pasar los videos sincronizados y obtener una escena 3D conjunta sin pipeline de calibracion de poses.
- Efectos visuales y post-produccion: el modelo produce directamente Gaussians PLY y vista novel, lo que permite insertar actores o elementos reconvertidos en planos existentes o generar nuevos angulos de una toma.
- Investigacion en novel view synthesis: al ser codigo abierto (Apache 2.0), sirve como baseline reproducible frente a pipelines por escena (NeRF, 3DGS clasico) en comparativas academicas, con inferencia single-shot.
- Prototipado de experiencias AR/VR: el web viewer y la salida PLY permiten cargar escenas en visores 3D, utiles para pruebas de experiencia inmersiva por parte de equipos de desarrollo sin infraestructura propia de fotogrametria.
- Reconstruccion de objetos en pipelines de vision por computador: integrable en scripts Python (`scripts/infer.py`) para procesar lotes de imagenes o videos en un servidor con GPU y alimentar modelos posteriores (deteccion 3D, segmentacion volumetrica).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de metricas (PSNR, SSIM, LPIPS u otras) ni comparativas numericas con otros metodos de reconstruccion 3D o gaussian splatting.

## Requisitos de hardware

- El repositorio pesa 0,8 GB (cabeza `checkpoint.pt` + `config.json`); a ello se suma el backbone VGGT-Omega 1B/512, de aproximadamente 1.000 millones de parametros, que debe descargarse aparte (previa solicitud de acceso en `facebook/VGGT-Omega`).
- VRAM estimada: no disponible de forma explicita; por el tamano de un backbone de 1B y el procesamiento de hasta 12 fotogramas en el ejemplo de video, se requiere una GPU con varios GB de VRAM (orden de 16-24 GB como minimo prudente), pero es una estimacion, no un dato publicado.
- El comando de ejemplo usa `--device cuda:0`, por lo que el despliegue previsto es en GPU NVIDIA con CUDA.
- Opciones de despliegue documentadas: scripts locales `scripts/infer.py` (CLI) y `scripts/serve.py` (servidor web con Scene Studio, puerto 7860). No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision 3D).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Integridad verificable: el repo publica `SHA256SUMS` para validar los pesos descargados.

## Comparativa con modelos similares

| Modelo | Enfoque | Entrada | Necesita poses/optimizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STAGEs (inspatio) | Gaussian splatting adaptativo estatico-temporal sobre backbone congelado | Imagen, multi-imagen, video, videos sincronizados | No (inferencia directa) | Apache 2.0 (cabeza); backbone VGGT-Omega con licencia propia y acceso restringido | HF + GitHub + web viewer |
| VGGT-Omega (Meta) | Backbone de vision geometrica | Multi-imagen / video | No (es el backbone, no el reconstructor de gaussianas) | Licencia propia, acceso bajo solicitud | `facebook/VGGT-Omega` |
| Pipelines 3DGS / NeRF clasicos | Optimizacion por escena | Multi-vista con poses | Si (calibracion + optimizacion) | Variada | Variada |
| Fotogrametria clasica | MVS | Multi-vista con solape | Si (SfM + MVS) | Propietaria o abierta segun herramienta | Variada |

No hay datos comparativos de rendimiento (PSNR/SSIM/LPIPS) en la informacion disponible para establecer una comparativa numerica.

## Limitaciones y advertencias

- Modelo muy reciente (creado el 25 de diciembre de 2026, actualizado el 29 de diciembre de 2026) con 0 descargas y 0 likes: sin validacion comunitaria ni casos de produccion documentados.
- Dependencia critica de un backbone de terceros con acceso restringido: sin aprobacion en `facebook/VGGT-Omega` no se puede ejecutar la inferencia, y ese backbone retiene su propia licencia (la Apache 2.0 de STAGEs no lo cubre).
- No hay datos publicos de benchmarks ni de calidad de reconstruccion; en produccion conviene medir PSNR/SSIM/LPIPS en un conjunto propio antes de adoptarlo.
- Riesgo de artefactos y geometria incierta en regiones ocluidas o con poco solape visual, propio de la reconstruccion monocular; el `--no-sky` es una heuristica para simplificar el fondo.
- En escenas dinamicas, la separacion estatica/temporal puede fallar con movimientos no rigidos o rapidos; el README limita el ejemplo a `--frames 12`, lo que sugiere coste creciente con la longitud del video.
- El modelo no genera texto ni responde a instrucciones; no debe evaluarse como LLM ni esperar tool calling o agentes.
- La model card no detalla sesgos, idiomas ni composicion del dataset de entrenamiento; no disponible.
- Requiere CUDA (`--device cuda:0`) y un entorno PyTorch instalado segun las instrucciones del repositorio; no se documentan variantes CPU-only ni cuantizadas.

## Enlaces

- Hugging Face: https://huggingface.co/inspatio/stages
- Pagina del proyecto: https://inspatio.github.io/stages/
- Codigo fuente: https://github.com/inspatio/stages
- Paper (arXiv 2612.42756): https://arxiv.org/abs/2612.42756
- Backbone VGGT-Omega (acceso restringido): https://huggingface.co/facebook/VGGT-Omega
- Guia de inferencia: https://github.com/inspatio/stages#inference
- Guia del visor web: https://github.com/inspatio/stages#web-viewer
- Instalacion: https://github.com/inspatio/stages#installation
