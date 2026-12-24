# calebrob6/nerf-earth

## Resumen

NeRF Earth (NeRF Earth: Neural Radiance Field Earth) es una familia de codificadores de localizacion geoespacial desarrollada por el usuario calebrob6 (investigador vinculado al ecosistema NeuralFTW / Taylor Geospatial). El modelo mapea cualquier par `(latitud, longitud)` en la Tierra a un embedding de 1.023 dimensiones de norma unitaria, actuando como una representacion implicita de la superficie terrestre construida mediante hash-grids esfericos multirresolucion y capas SIREN. Se publica en el repositorio `calebrob6/nerf-earth` (9,8 GB en total) con variantes de 11 MB a 2,26 GB en fp16, capaces de procesar hasta 626.000 coordenadas por segundo en una sola GPU.

La relevancia del modelo reside en su enfoque: no es un LLM ni un modelo de vision al uso, sino un *location encoder* preentrenado que destila conocimiento geografico de tres modalidades globales (Overture Maps, Wikipedia multilingue y AlphaEarth Foundations) en un unico vector de 1.023 dimensiones por coordenada. Esto permite tareas de extraccion de caracteristicas geoespaciales y regresion/clasificacion de atributos por coordenada sin supervisión adicional, con el checkpoint `xl` (2,26 GB, fp16) como opcion por defecto.

La familia se complementa con `xl-minus-aef`, entrenada sin la supervision de AlphaEarth Foundations para priorizar geometria vectorial de mapas a escala fina (mayor rendimiento en atributos de mapas y edificios). Los pesos y el codigo se liberan bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Locacion encoder implicito: hash-grids esfericos multirresolucion + SIREN (red neuronal implicita piramidal con activaciones sinusoidales), destilada de tres professores de 2.770 M de parametros rotados en SO(3) |
| Parametros totales | No disponible como conteo de parametros estandar; el tamaño del checkpoint va de 11 MB (variante `s`, fp16) a 2,26 GB (`l`/`xl`, fp16). Los profesores son de 2.770 M de parametros |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica: la entrada es un par de coordenadas `(lat, lon)` de cualquier precision; sin ventana de contexto secuencial |
| Tipos de cuantizacion | fp16 (hash tables en memoria) + ejecucion en fp32 para interpolacion trilineal y SIREN; compatibilidad con bf16 en inferencia (throughput reportado en bf16 y fp32) |
| Idiomas soportados | No disponible (no es un modelo linguistico; la senal de Wikipedia multilingue cubre 320 idiomas en el entrenamiento) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (checkpoints `config.json` + `model.safetensors`); libreria `pytorch` |

Dimensiones del embedding: 1.023 (norma unitaria). Rangos de checkpoint: `s` 11 MB, `m` 143 MB, `l` 567 MB, `xl` 2,26 GB (fp16). Grids: `s` 16 × 2^16 × 4 + SIREN 4 × 512; `m` 16 × 2^19 × 8 + 4 × 1.024; `l` 16 × 2^21 × 8 + 4 × 2.048; `xl` y `xl-minus-aef` 16 × 2^23 × 8 + 4 × 4.096.

## Arquitectura y entrenamiento

Cada variante es una representacion neuronal implicita que combina una rejilla hash esferica multirresolucion (L niveles de resolucion, T entradas de tabla por nivel, F caracteristicas por entrada) con una red SIREN de 4 capas ocultas de 512 a 4.096 neuronas que atenua las activaciones sinusoidales. La entrada `(lat, lon)` en grados WGS84 se introduce como tensor `[N, 2]`; la salida es un vector de 1.023 dimensiones normalizado a norma unitaria. Las tablas hash se mantienen en float16 en memoria mientras la interpolacion trilineal y las capas SIREN operan en float32, con una similitud coseno superior a 0,999999 respecto a los checkpoints en float32 a mitad de huella de memoria.

El entrenamiento por destilacion parte de tres profesores de 2.770 M de parametros rotados en SO(3), alineados sin etiquetas mediante Orthogonal Procrustes y *scale-normalized Sobolev difference matching*. Las senales supervisories provienen de tres modalidades: Overture Maps (181 M de localizaciones de entrenamiento con 198 objetivos fisicos, de infraestructura y administrativos multiescala, del dataset `calebrob6/nerf-earth-overture`); Wikipedia multilingue (12,75 M de articulos geoetiquetados en 320 idiomas, alineados mediante InfoNCE multipositiva contra embeddings de Cohere `embed-multilingual-v3`); y AlphaEarth Foundations 2024 (embeddings continuos de superficie de satelite a 320 m, interpolacion bilineal, en 34.149 teselas terrestres globales). La variante `xl-minus-aef` emplea la misma receta `K=3` sobre Overture + Wikipedia sin supervision de AlphaEarth. Existen checkpoints heredados (`n10`, `smooth_global_seed65`, `hashgrid_depth4_seed54`) para compatibilidad hacia atras.

## Capacidades

- Generacion de embeddings geoespaciales de 1.023 dimensiones a partir de coordenadas `(lat, lon)`, con norma unitaria, para cualquier punto de la Tierra.
- Extraccion de caracteristicas por coordenada (`feature-extraction`): regresion y clasificacion de atributos fisicos, de infraestructura y administrativos mediante probes lineales (ridge, validacion cruzada anidada).
- Soporte de diferenciacion: la ruta PyTorch `encoder(coords)` admite gradientes en `coords` para optimizacion de coordenadas y fine-tuning LP-FT.
- Renderizado rapido de la representacion global: hasta 626.000 puntos/s en GPU H100 (variantes `s`/`m` en fp32), lo que permite muestrear millones de celdas de 5 km (5,82 M de celdas Equal-Earth) en tiempo razonable.
- Representacion implicita de alta resolucion espacial (el checkpoint `xl-minus-aef` prioriza la geometria de mapas a escala fina).
- Capacidades de generacion de texto, codigo, matematicas, vision o tool calling: no disponibles (el modelo no es un LLM).
- Capacidades de agentes y razonamiento multi-paso: no disponibles.

## Casos de uso

- Enriquecimiento de datasets tabulares geoespaciales: para cada fila con latitud y longitud se calcula un embedding de 1.023 dimensiones que se concatena como features a modelos aguas abajo (prediccion de uso de suelo, riesgo climatico, demanda de infraestructura). El modelo permite procesar millones de puntos por GPU con `s`/`m`/`l`.
- Feature store para modelos de ML geoespacial: mediante probes lineales ridge se obtienen regresores y clasificadores sobre los 60 datasets de CoordBench (`R^2` medio 0,730 y balanced accuracy 53,7 % en `xl`), útiles como baseline sin reentrenar la red.
- Simulacion y analisis climático o de exposicion poblacional: con 5,82 M de celdas de 5 km Equal-Earth se generan mapas PCA de 3 componentes en un solo pase de inferencia sobre la representacion global, lo que sirve para inspeccion visual y clustering de regiones.
- Integracion en sistemas de informacion geografica (SIG) y búsqueda por similitud espacial: consultas de "puntos con embedding semejante" para encontrar zonas analogas (clima, densidad, uso) mediante vecinos mas cercanos sobre los vectores unitarios.
- Alineacion multimodal con satelites: los embeddings `xl` alcanzan similitud coseno de 0,972 con AlphaEarth Foundations, por lo que sirven como puente entre coordenadas y observaciones de teledeteccion, incluyendo la alineacion de imagenes o embeddings de satelite a localizaciones.
- Fine-tuning parametrizado con gradientes en coordenadas: la ruta diferenciable `encoder(coords)` permite optimizar localizaciones continuas para ajustar modelos de regresion de atributos o de trayectorias.
- Entrenamiento y evaluacion de modelos en NeuralFTW: el checkpoint y el código `nerf_earth.py` se integran en el suite NeuralFTW (`taylor-geospatial/neuralftw`) para reproducir las puntuaciones de CoordBench.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (CoordBench, 60 datasets, validacion cruzada anidada con probes lineales ridge; `R²` medio y balanced accuracy no aplican igual en todas las columnas):

| Variante | CoordBench Random (R² / BA) | CoordBench 10° espacial (R² / BA) | Map s(100 m) / Bldg r_1/2 | AEF coseno | Throughput H100 fp32 / bf16 |
|---|---|---:|---|---:|---|
| `s` (11 MB) | 0,671 / 48,5 % | 0,536 / 37,9 % | +0,016 / >10 km | 0,949 | 618 k / 679 k pts/s |
| `m` (143 MB) | 0,713 / 52,6 % | 0,564 / 41,4 % | +0,056 / 4,35 km | 0,961 | 626 k / 650 k pts/s |
| `l` (567 MB) | 0,724 / 53,6 % | 0,580 / 41,9 % | +0,145 / 2,22 km | 0,966 | 342 k / 612 k pts/s |
| `xl` (2,26 GB) | 0,730 / 53,7 % | 0,586 / 42,3 % | +0,211 / 1,47 km | 0,972 | 152 k / 582 k pts/s |
| `xl-minus-aef` (2,26 GB) | 0,720 / 52,3 % | 0,576 / 39,9 % | +0,317 / 1,12 km | — | 152 k / 582 k pts/s |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros de LLM) en la informacion disponible, por no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM para inferencia: `s` 11 MB de pesos + activaciones; `m` 143 MB; `l` 567 MB; `xl`/`xl-minus-aef` 2,26 GB en fp16. Con 4-8 GB de VRAM cabe cualquier variante;
- GPU recomendadas: H100 o A100 para maximizar throughput (hasta 626 k puntos/s en `s`/`m`); RTX 4090/3090 sobran para todas las variantes (el `xl` ocupa 2,26 GB en fp16);
- Cabe en GPU de consumo: si, en todas las variantes; incluso en GPU de 8 GB se ejecuta `xl` en fp16;
- Opciones de despliegue: PyTorch nativo (clase `load` y `encoder(coords)`), con `torch`, `numpy`, `safetensors` y `huggingface_hub`. No se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI; no aplica al no ser un modelo de lenguaje. El script `nerf_earth.py` se descarga del repo con `hf download calebrob6/nerf-earth nerf_earth.py --local-dir .`;
- Latencia y throughput: en H100, de 618 k a 679 k puntos/s (`s`), 626 k / 650 k (`m`), 342 k / 612 k (`l`), y 152 k / 582 k (`xl` y `xl-minus-aef`) en fp32/bf16. En `64` bits haïda latencia no disponible; el modo `encode` por lotes es el recomendado.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension del embedding | Parametros / tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| NeRF Earth XL | Locacion encoder implicito (hash-grid + SIREN) | 1.023 | 2,26 GB fp16 (destilado de profesores 2,77 B) | No aplica (coordenada puntual) | MIT | Hugging Face `calebrob6/nerf-earth` |
| NeRF Earth S | Igual, variante ligera | 1.023 | 11 MB fp16 | No aplica | MIT | Mismo repo |
| GeoCLIP (referencia mencionada en la model card) | Locacion encoder basado en CLIP | No disponible | No disponible | No aplica | No disponible | Usado como senal de destilacion en checkpoints heredados |
| AlphaEarth Foundations 2024 (referencia supervisoria, no competidor directo) | Embeddings de superficie satelital | 320 | No disponible | Rejilla de 320 m | CC BY 4.0 | `source.coop/tge-labs/aef` |

Las comparativas de CoordBench se han publicado solo entre las propias variantes NeRF Earth; no se han publicado resultados de comparacion frente a otros encoders de localizacion en la informacion disponible.

## Limitaciones y advertencias

- El modelo no es un LLM ni un generador: no produce texto, codigo ni respuestas; solo embeddings por coordenada. No debe evaluarse con benchmarks de lenguaje.
- Riesgo de alucinacion: no aplica como tal, pero la representacion puede aportar informacion incorrecta en zonas con poca cobertura de Overture, Wikipedia o datos satelitales; las puntuaciones `R²` de CoordBench (~0,73 en random y ~0,586 en el split espacial de 10°) son probabilidades, no garantias puntuales.
- Sesgos conocidos: los sesgos de los datasets de origen (OpenStreetMap/Overture, Wikipedia, AlphaEarth) se heredan en el espacio latente; las metricas caen en la particion espacial (10°), lo que indica menor generalizacion lejos de localizaciones de entrenamiento.
- Limitacion de idioma: no es linguistico; la alineacion multilingue de Wikipedia usa embeddings de Cohere, y el comportamiento en idiomas de cobertura baja depende de la calidad de Wikipedia en esos idiomas.
- Licencia MIT pero con atribucion exigida: la supervision proviene de Overture Maps (© OpenStreetMap contributors, ODbL; Overture Maps Foundation), Wikipedia/Wikimedia (CC BY-SA 4.0) y AlphaEarth Foundations 2024 (CC BY 4.0). Cualquier redistribucion o uso derivado debe mantener las atribuciones.
- Caveat de produccion: las hash tables operan en float16 en memoria con interpolacion trilineal y SIREN en float32; comprobar la precision respecto al checkpoint fp32 (similitud coseno >0,999999 reportada, pero no verificado en todos los entornos).
- `xl-minus-aef` rinde peor en las metricas globales de CoordBench (`R²` 0,720 frente a 0,730) y carece de alineacion con AlphaEarth (sin AEF coseno disponible); elegirlo solo si se prioriza la geometria vectorial fina de mapas y edificios.
- Tamaño de repo de 9,8 GB (incluye todas las variantes mas los checkpoints heredados `n10` de 4,5 GB, `smooth_global_seed65` y `hashgrid_depth4_seed54`); descargar solo la variante necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/calebrob6/nerf-earth
- Dataset de entrenamiento: https://huggingface.co/datasets/calebrob6/nerf-earth-overture
- Repositorio NeuralFTW (suite de evaluacion CoordBench): https://github.com/taylor-geospatial/neuralftw
- Atribucion Overture Maps: https://docs.overturemaps.org/attribution/
- AlphaEarth Foundations: https://source.coop/tge-labs/aef
- Mapas PCA 5 km: https://huggingface.co/calebrob6/nerf-earth/resolve/main/xl/pca3_5km.png (y equivalentes en `l/`, `m/`, `s/`, `xl-minus-aef/`)
- Script de carga: https://huggingface.co/calebrob6/nerf-earth/resolve/main/nerf_earth.py (descargable via `hf download`)
