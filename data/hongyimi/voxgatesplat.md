# hongyimi/voxgatesplat

## Resumen

VoxGateSplat es un modelo de reconstruccion 3D a partir de imagenes (image-to-3D) desarrollado por el usuario hongyimi. Toma entre 2 y 32 imagenes RGB de entrada y produce una reconstruccion Gaussiana (Gaussian splatting), segmentacion semantica en ocho clases, camaras estimadas y una nube de puntos semantica. Se construye como un fine-tuning especializado sobre AnySplat (lhjiang/anysplat), al que anade un adaptador de color y tres cabezas semanticas que explotan las caracteristicas de un OneFormer congelado (shi-labs/oneformer_ade20k_swin_large).

Arquitectonicamente no es un modelo de lenguaje, sino un pipeline de vision por computador que combina Gaussian splatting para la representacion geometrica y un modulo de segmentacion semantica basado en consultas (query adapters) sobre caracteristicas de OneFormer. El paquete incluye el codigo de inferencia, scripts de preparacion de pesos base y utilidades de verificacion de integridad, con dependencias fijadas en `environment.json`.

Es relevante para tareas de reconstruccion y comprension semantica de escenas interiores (ScanNet), especialmente por su tamano reducido: el adaptador de color tiene 9.675 parametros y cada cabeza semantica 16.968, lo que lo hace muy ligero sobre los pesos base. El repositorio esta practicamente vacio en cuanto a descargas (0 descargas, 0 likes) y no declara licencia, lo que limita su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gaussian splatting (AnySplat) + adaptador de color + tres cabezas semanticas MLP sobre OneFormer congelado |
| Parametros totales | No disponible (adaptador de color: 9.675; cada cabeza semantica: 16.968; total anadido: 60.579) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de 2 a 32 imagenes RGB; resolucion 256 con rama geometrica a 448) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | zh, en (etiquetas de clase en ingles) |
| Licencia | No disponible |
| Formato de pesos | `.pt` (PyTorch checkpoints: `seed_2026_step_600.pt`, `seed_2026.pt`, `seed_2027.pt`, `seed_2028.pt`) |

## Arquitectura y entrenamiento

El modelo parte de AnySplat como base geometrica de Gaussian splatting y le incorpora un adaptador de color de 9.675 parametros que ajusta la salida cromatica. Sobre las caracteristicas de un OneFormer ADE20K Swin-L congelado se montan tres cabezas semanticas independientes, cada una un MLP de 256→64→8 con 16.968 parametros, entrenadas con tres semillas distintas (2026, 2027, 2028) que deben cargarse conjuntamente. La salida de cada cabeza lleva un escalado de 0,5 aplicado en la capa de salida.

La fusion semantica combina las tres cabezas con un mecanismo de visibilidad geometrica y un relleno 1NN (vecino mas cercano) para completar etiquetas, seguidas de un renderizado de etiquetas duras. El preprocesado recorta al centro a 256 px y la rama geometrica se reescala bilinealmente a 448. Las ocho clases de salida son Wall, Floor, Ceiling, Chair, Table, Bed, Sofa y Others, con ID 255 para desconocido. No se especifican en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset (mas alla de la referencia a ScanNet en las etiquetas) ni si se emplearon tecnicas de RLHF o DPO, algo por otra parte inaplicable a este tipo de modelo.

## Capacidades

- Reconstruccion 3D con Gaussian splatting a partir de 2 a 32 imagenes RGB.
- Estimacion de camaras y exportacion de parametros en `cameras.npz`.
- Segmentacion semantica densa en ocho clases de interior (pared, suelo, techo, silla, mesa, cama, sofa, otros).
- Generacion de nube de puntos semantica (`segmentation.ply`) y nube Gaussiana (`reconstruction.ply`).
- Exportacion opcional de video RGB, de profundidad y semantico.
- Etiquetado de las vistas de entrada con sus etiquetas y color.
- Soporte de multiples vistas con orden de imagenes configurable.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni procesamiento de audio o texto generativo.

## Casos de uso

- Digitalizacion de interiores: capturar con un movil entre 2 y 32 fotos de una habitacion y obtener una reconstruccion Gaussiana con etiquetas de suelo, paredes y mobiliario para visores 3D o gemelos digitales.
- Inventario de mobiliario asistido: la segmentacion en clases Chair, Table, Bed y Sofa permite extraer automaticamente la presencia y ubicacion de muebles en una escena, util para tasacion o gestion de activos.
- Robotica de interior: usar la nube de puntos semantica como mapa etiquetado para navegacion o planificacion en entornos domesticos, aprovechando la separacion suelo/pared/obstaculos.
- Preprocesado para realidad aumentada: generar mallas y camaras calibradas a partir de un conjunto corto de fotos para anclar contenido virtual sobre superficies etiquetadas (suelo, mesa).
- Analisis de escenas para arquitectura e interiorismo: reconstruir estancias y obtener metricas de superficies por clase (techo, pared, suelo) a partir de capturas rapidas.
- Investigacion en vision 3D: servir como baseline ligero para experimentar con adaptadores semanticos sobre modelos de Gaussian splatting, dado el reducido numero de parametros anadidos (60.579 en total) y la modularidad de las cabezas.
- Prototipado de pipelines image-to-3D en laboratorio: al incluir scripts de preparacion de pesos base con checksums, es adecuado para reproducir experimentos y validar integridad de dependencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ejecutar AnySplat y OneFormer Swin-L congelados, se requiere memoria suficiente para ambos modelos base, ademas de las imagenes de entrada (hasta 32 a 256/448 px). Se recomienda al menos una GPU con 16 GB para evitar problemas, aunque el dato no esta confirmado por el autor.
- GPU recomendadas: no especificadas; por el perfil de los modelos base (Swin-L y Gaussian splatting) son razonables GPUs de datacenter como A100 o H100, y tambien RTX 4090/A6000 para inferencia.
- Compatibilidad con GPU de consumo: probable en GPUs con suficiente VRAM (RTX 3090/4090), no confirmado.
- Despliegue: el paquete se ejecuta mediante `python -m voxgatesplat infer`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Entorno: Linux, Python 3.10 y CUDA; dependencias fijadas en `environment.json`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros anadidos | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VoxGateSplat | Gaussian splatting + segmentacion | 60.579 (adaptadores) | 2-32 imagenes RGB | Gaussians, semantica 8 clases, camaras | No disponible | Hugging Face (0 descargas) |
| AnySplat (lhjiang/anysplat) | Gaussian splatting | No aplica (modelo base) | Multiples imagenes | Gaussians, camaras | No disponible | Hugging Face |
| OneFormer ADE20K Swin-L (shi-labs) | Segmentacion semantica | No disponible | Imagen unica | Mascaras ADE20K (150 clases) | No disponible | Hugging Face |

La comparativa se limita a los modelos base citados en la model card, ya que no se han proporcionado datos de otros sistemas comparables en la informacion disponible.

## Limitaciones y advertencias

- Licencia no declarada: no se puede garantizar el uso comercial; es imprescindible contactar con el autor antes de desplegarlo en produccion.
- Modelo practicamente sin validacion publica: 0 descargas y 0 likes en Hugging Face, sin benchmarks publicados.
- Limitado a escenas de interior y a ocho clases de ScanNet/ADE20K; no cubre exteriores ni categorias fuera de Wall, Floor, Ceiling, Chair, Table, Bed, Sofa y Others.
- Requiere cargar las tres cabezas semanticas conjuntamente; omitir una de ellas invalida la salida.
- Depende de la descarga de pesos base (AnySplat y OneFormer) con versiones fijadas; cambios en esos repositorios pueden romper la reproducibilidad.
- Posibles sesgos derivados de los datasets de entrenamiento de AnySplat y OneFormer (ScanNet y ADE20K), con sobrerrepresentacion de escenas indoor occidentales.
- Riesgo de etiquetas erroneas en zonas ocluidas o con poca cobertura de vistas, mitigado solo parcialmente por el relleno 1NN y la fusion de visibilidad.
- Entrada acotada a 32 imagenes y resolucion de trabajo baja (256/448 px), lo que limita el detalle en escenas grandes.
- Idiomas declarados zh y en, aunque las etiquetas de clase y la documentacion tecnica estan en ingles y chino.

## Enlaces

- Hugging Face: https://huggingface.co/hongyimi/voxgatesplat
- Modelo base AnySplat: https://huggingface.co/lhjiang/anysplat
- Modelo base OneFormer ADE20K Swin-L: https://huggingface.co/shi-labs/oneformer_ade20k_swin_large
