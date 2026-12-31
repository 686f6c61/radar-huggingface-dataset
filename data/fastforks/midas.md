# fastforks/midas

## Resumen

MiDaS v3.1 es un modelo de estimacion de profundidad monocular (mono-depth) que predice un mapa de profundidad relativa a partir de una unica imagen RGB. Lo desarrolla el ISL (Intel/ETH) y esta version concreta, `fastforks/midas`, es un empaquetado de terceros publicado por el autor `fastforks` que no aloja los pesos: descarga los ficheros originales del repositorio `isl-org/MiDaS` y los verifica mediante SHA-256. La arquitectura combina un codificador BEiT-L/16 con un decodificador DPT y se entreno sobre una mezcla de 12 conjuntos de datos de profundidad.

El modelo resuelve el problema de obtener una estructura de escena tridimensional aproximada sin hardware estereo ni sensores dedicados, lo que lo hace util en pipelines de vision por computador donde solo se dispone de imagenes monoscopicas. Su salida es profundidad inversa de tipo relativo (escala no conocida), no metros absolutos, un detalle critico para cualquier integracion en produccion.

Es relevante ahora porque el empaquetado de fastforks reduce de forma sustancial el coste de inferencia respecto al codigo original: con el backend `kernels` sobre una RTX 5060 Ti de 16 GB pasa de 399 ms a 26,7 ms por imagen a 518x770, un factor de 12,0x, y reduce el pico de memoria de 2759 MiB a 903 MiB. Existen variantes de backend `portable` y `kernels`, lo que permite elegir entre portabilidad y rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con codificador BEiT-L/16 y decodificador DPT (mono-depth) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen; cualquier H x W >= 8, redimensionada o con padding interno) |
| Tipos de cuantizacion | fp16 (precisions de benchmark); no se detalla un catalogo de cuantizaciones |
| Idiomas soportados | no disponible (modelo de vision, no de lenguaje) |
| Licencia | Codigo MIT; licencia de pesos no declarada explicitamente por los autores (etiqueta `other`, `see-model-card`) |
| Formato de pesos | PyTorch `.pt` (fichero `dpt_beit_large_512.pt`, no alojado en este repo) |

## Arquitectura y entrenamiento

El modelo sigue el esquema MiDaS v3.1 descrito por Birkl et al. (2023): un codificador BEiT-L/16 extrae caracteristicas de la imagen y un decodificador DPT las ensambla en un mapa de profundidad denso. La tarea declarada es `depth` y la salida es `inverse_depth`. El campo `kind` de la tarjeta especifica la semantica de los numeros; en este caso la profundidad es relativa, con escala o desplazamiento desconocidos, no expresada en metros.

El entrenamiento utiliza 12 conjuntos de datos de profundidad segun el paper de MiDaS v3.1 (arXiv 2307.14460): ReDWeb, DIML, Movies, MegaDepth, WSVD, TartanAir, HRWSI, ApolloScape, BlendedMVS, IRS, KITTI y NYU Depth V2. La tarjeta menciona ademas KITTI stereo / optical flow 2012 / 2015, MegaDepth (colecciones de fotos de Internet con SfM/MVS) y TartanAir. No se reportan datos de RLHF ni DPO al tratarse de un modelo de vision no generativo en texto. La innovacion mas destacable del empaquetado fastforks no esta en la arquitectura sino en los backends de ejecucion optimizados (`portable` y `kernels`) y la verificacion de integridad por hash.

## Capacidades

- Estimacion de profundidad monocular a partir de una unica imagen RGB.
- Salida de profundidad inversa relativa (escala y desplazamiento no conocidos).
- Procesamiento de imagenes de cualquier resolucion H x W >= 8, con redimensionado o padding interno.
- Ejecucion en dos backends: `portable` y `kernels` (mayor rendimiento).
- Compatibilidad con `torch.compile` y exportacion a TensorRT/ONNX segun los benchmarks publicados.
- Verificacion de integridad de pesos mediante SHA-256 antes de la carga.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo exclusivamente de vision.

## Casos de uso

- Reconstruccion 3D aproximada: a partir de una foto se obtiene un mapa de profundidad relativa util como entrada para texturizado, mallas o fotorrealismo en pipelines de modelado.
- Segmentacion y desenfoque de fondo en edicion fotografica: la profundidad por pixel permite aislar sujeto y fondo para efectos bokeh o recortes en aplicaciones de retoque.
- Vision para robotica y navegacion: percepcion de obstaculos y distancias relativas en drones o robots de bajo coste que solo llevan una camara.
- Realidad aumentada: insercion de objetos virtuales con oclusion coherente usando el mapa de profundidad relativa de la escena.
- Automocion y analisis de escenas de trafico: estimacion de distancias relativas entre vehiculos y peatones en flujos de video, aunque sin valores metricos.
- Generacion de mapas de disparidad para relleno de oclusiones o fusion con otros sensores (LiDAR, estereo) como estimacion previa.
- Procesado por lotes en servidor: con el backend `kernels` y 12,0x de aceleracion sobre el original, es viable procesar grandes volumenes de imagenes con VRAM modesta (pico de 903 MiB a 518x770).

## Benchmarks y rendimiento

No se han publicado resultados de accuracy con numeros en el fragmento disponible: la seccion "On public datasets" de la tarjeta comienza pero no incluye la tabla de puntuaciones. Si se publican datos de velocidad y memoria detallados (protocolo: RTX 5060 Ti 16 GB, sm_120):

| Modelo | Entrada | Tiempo original fp32 | Original (portable precision) | Backend portable | Backend kernels | Speed-up vs original | Memoria pico original (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|---|---|
| midas-dpt-beit-large-512 | 518x770 | 399 ms | 320 ms | 60,7 ms | 26,7 ms | 12,0x | 2759 / 2858 | 903 / 998 |
| midas-dpt-beit-large-512 | 994x1482 (Middlebury) | 386 ms | 333 ms | 61,1 ms | 26,7 ms | 12,5x | 2759 / 2898 | 920 / 998 |

Tabla de resolucion fija (tiempo / memoria asignada / reservada en MiB):

| Resolucion | Portable | Kernels |
|---|---|---|
| 480x640 | 79,3 ms / 1729 / 1880 | 52,1 ms / 922 / 1048 |
| 720x1280 | 141,1 ms / 1870 / 2052 | 96,0 ms / 1012 / 1220 |
| 1080x1920 | 141,2 ms / 1883 / 2080 | 96,0 ms / 1025 / 1280 |
| 12 MP (3000x4000) | 81,6 ms / 1863 / 1990 | 53,1 ms / 1077 / 1178 |

Arranque: carga 5,16 s en el original frente a 0,40 s (portable) y 0,71 s (kernels); primera llamada 1,14 s frente a 0,17 s y 0,09 s. Con `torch.compile` a 994x1482 se midieron 58,8 ms (arsenal de compilacion 32,6 s) y con TensorRT fp16 52,2 ms (construccion del motor 53,5 s). El modelo redimensiona a su resolucion de trabajo, de modo que el tiempo depende sobre todo de la relacion de aspecto y no del numero de pixeles de entrada. Probado hasta 3000x4000 con 1,8 GiB de pico asignado.

## Requisitos de hardware

- VRAM estimada: 903 MiB de pico a 518x770 con backend `kernels`; 920 MiB a 994x1482; 1077 MiB a 12 MP. Con el codigo original el pico supera los 2,7 GiB.
- GPU recomendadas para produccion: cualquier GPU con >= 4 GB de VRAM para el backend `kernels`; RTX 5060 Ti 16 GB es la hardware de los benchmarks publicados. No hay datos medidos en A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe holgadamente en GPU de consumo: RTX 5060 Ti 16 GB como referencia; por el pico de memoria observado, deberia caber tambien en tarjetas de 8 GB, aunque no hay medicion publicada en esas tarjetas.
- Opciones de despliegue: libreria `fastforks` con backends `portable` y `kernels`; soporte de `torch.compile` y de exportacion ONNX + TensorRT segun los benchmarks; no se mencionan vLLM, llama.cpp ni Ollama (no aplicables a un modelo de vision de este tipo).
- Latencia: 26,7 ms a 518x770 y a 994x1482 con `kernels`; 52,1 a 96,0 ms en resoluciones de 480x640 a 1080x1920; 53,1 ms a 12 MP. Throughput no reportado de forma explicita.
- Almacenamiento: los pesos no se alojan en el repo de Hugging Face; se descargan del repositorio `isl-org/MiDaS` (tamano del fichero no disponible).

## Comparativa con modelos similares

No se han proporcionado datos de otros modelos de profundidad monocular en la informacion disponible, por lo que no es posible elaborar una comparativa con cifras. Como referencia cualitativa, la tarjeta de fastforks menciona otras variantes del mismo paquete (`metric3d-vit-large`, `da3metric-large`, `unidepth-v2-vitl14`, `unik3d-vitl`, `depth-pro`, `MoGe`, `zoedepth-nk`, `da3mono-large`), pero no aporta parametros, contexto ni rendimiento comparado de ellos. No disponible.

## Limitaciones y advertencias

- La salida es profundidad relativa (tipo `affine_invariant_inverse`): no son metros ni distancias absolutas. Cualquier uso que exija escala metrica requerira calibracion externa.
- Alucinacion: en regiones sin textura, oclusiones, superficies reflectantes o transparentes y escenas con iluminacion atipica, el mapa de profundidad puede ser incorrecto sin aviso.
- El modelo es de vision: no entiende lenguaje, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; su entrenamiento con 12 datasets (MegaDepth, Movies, KITTI, NYU Depth V2, etc.) implica sesgo hacia los dominios y tipos de escena de esos conjuntos.
- Licencia: el codigo es MIT, pero los autores no declaran una licencia separada para los pesos. La tarjeta recoge "MIT (asumido por el codigo)" y la evidencia apunta a que los pesos son assets del mismo repositorio; conviene revisar la licencia antes de cualquier uso comercial.
- El repositorio `fastforks/midas` no aloja pesos: no es autocontenido y depende de la descarga desde `github.com/isl-org/MiDaS`; si esa fuente cambia o desaparece, el paquete deja de funcionar. La verificacion SHA-256 mitiga el riesgo de manipulacion, no el de desaparicion.
- Se trata de un paquete etiquetado como "research-use package" por el autor; el tiron de descargas (36) y likes (0) indica una adopcion muy baja, con lo que el soporte de la comunidad es minimo.
- En produccion, el tiempo de preparacion de `torch.compile` (32,6 s) y de TensorRT (53,5 s) debe presupuestarse en el arranque en frio.
- La tarjeta no incluye tabla de accuracy en datasets publicos en el fragmento disponible; no hay cifras verificables de calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/midas
- Codigo del empaquetado fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Codigo original MiDaS (ISL): https://github.com/isl-org/MiDaS
- Commit de referencia del codigo original: https://github.com/isl-org/MiDaS/tree/454597711a62eabcbf7d1e89f3fb9f569051ac9b
- Licencia del repositorio original: https://github.com/isl-org/MiDaS/blob/454597711a62eabcbf7d1e89f3fb9f569051ac9b/LICENSE
- Pesos originales (release asset): https://github.com/isl-org/MiDaS/releases/download/v3_1/dpt_beit_large_512.pt
- Ficha de variantes y hashes SHA-256: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/depth/models/midas/card.toml
- Protocolo de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Paper de referencia MiDaS v3.1: arXiv 2307.14460
