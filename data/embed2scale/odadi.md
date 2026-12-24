# embed2scale/odadi

## Resumen

ODADi (Online Detection and Attribution of forest Disturbances) es un conjunto de 16 modelos recurrentes publicados por embed2scale para la deteccion y atribucion de perturbaciones forestales en series temporales de imagenes de satelite. Cada modelo procesa las adquisiciones de Sentinel-1 y/o Sentinel-2 de una localizacion forestal una a una, de forma causal, y tras cada adquisicion devuelve la probabilidad de siete clases: Clear Cut, Thinning, Salvage, Wildfire, Wind, Biotic y No Disturbance. Un filtro de confirmacion convierte esas probabilidades en alertas.

La relevancia del lanzamiento no esta en el tamano de la red, sino en el benchmark y en la comparacion sistematica de representaciones: los 16 modelos comparten exactamente la misma arquitectura (una capa lineal, un embedding temporal de 16 dimensiones, una GRU de una capa con 256 unidades ocultas y una MLP de clasificacion) y solo cambian en las caracteristicas de entrada por adquisicion, ya sean las bandas brutas del pixel anotado o los embeddings de encoders preentrenados congelados (TerraMind, UniverSat, OlmoEarth, SSL4EO-S12, DOFA, BetaEarth, GCHM, SatMAE). El repositorio contiene 80 redes entrenadas: 16 modelos por 5 folds de validacion cruzada, con entre 0,32 y 0,38 millones de parametros por modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red recurrente: proyeccion lineal a 32 dimensiones + embedding de fecha de 16 dimensiones + GRU de 1 capa con 256 unidades ocultas + MLP de clasificacion con 7 salidas |
| Parametros totales | Entre 0,32 y 0,38 millones por modelo (16 modelos, 80 redes en total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en terminos de tokens; la GRU procesa la serie temporal completa de forma causal, una adquisicion cada vez |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de datos geoespaciales, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (un `model.safetensors` por fold), acompanado de `config.yaml` y `binary_filter.json` |

## Arquitectura y entrenamiento

Todos los modelos comparten la misma arquitectura y difieren solo en la entrada por adquisicion. Una capa lineal proyecta las caracteristicas de cada adquisicion a 32 valores; a continuacion se concatena un embedding de fecha de 16 dimensiones; una GRU de una sola capa y 256 unidades ocultas recorre la serie hacia delante en el tiempo, de modo que la prediccion en una fecha solo emplea esa fecha y las adquisiciones anteriores (sin fuga de informacion futura). Finalmente, una MLP lee el estado actual de la GRU junto con el estado de la adquisicion mas cercana a la misma fecha del ano anterior y emite los logits de las siete clases.

Las caracteristicas de entrada son de dos tipos: bandas brutas del pixel anotado (S1: VV y VH en dB x 100 dividido entre 100; S2: 12 bandas convertidas con (DN - 1000) / 10000 y remuestreo bilineal de las bandas de 20 m y 60 m a la rejilla de 10 m) o embeddings de encoders preentrenados congelados (TerraMind, UniverSat, OlmoEarth, SSL4EO-S12, DOFA, BetaEarth, GCHM, SatMAE), computados por el usuario con los extractores del codigo ODADi. Los modelos usan unicamente la ubicacion anotada de cada parche (`image_size: 1`). Los encoders no forman parte de los pesos publicados: el repositorio contiene solo la proyeccion lineal, la GRU y la cabeza de clasificacion.

El entrenamiento sigue una validacion cruzada de 5 folds (`fold_id` 0 a 4 en `splits.parquet` del dataset `embed2scale/odadi`); el modelo de `fold_<k>` se entreno excluyendo las localizaciones de ese fold, que actuaron como validacion. Los scores de la Tabla 1 del articulo se calculan evaluando cada localizacion con el modelo del fold que la dejo fuera. Documentacion detallada del regimen de entrenamiento (tokens, composicion del dataset, RLHF/DPO) no disponible en la informacion proporcionada.

## Capacidades

- Clasificacion de perturbaciones forestales en linea sobre series temporales de Sentinel-1 y/o Sentinel-2, con siete clases: Clear Cut, Thinning, Salvage, Wildfire, Wind, Biotic y No Disturbance.
- Prediccion causal: cada salida emplea solo la adquisicion actual y las anteriores, apta para alertas operativas conforme llegan los datos.
- Deteccion de cambios estacionales mediante la comparacion del estado de la GRU con el de la misma fecha del ano anterior.
- Generacion de alertas binarias a partir de probabilidades, con umbrales de filtro ajustados por fold (`binary_filter.json`).
- Uso sobre bandas brutas o sobre embeddings de ocho encoders geoespaciales preentrenados distintos, lo que permite comparar representaciones con arquitectura fija.
- No dispone de tool calling, capacidades de agente, vision generativa, audio ni multilingues; es un clasificador especializado.

## Casos de uso

- Monitorizacion operativa de tala y claros forestales: el modelo consume cada nueva adquisicion Sentinel y emite la probabilidad de Clear Cut, integrable en un pipeline que dispare inspecciones sobre las alertas confirmadas por el filtro binario.
- Deteccion temprana de incendios y atribucion de dano: la clase Wildfire permite distinguir el fuego de otros agentes de perturbacion en la misma localizacion a lo largo del tiempo.
- Evaluacion de danos por viento en masas forestales: la clase Wind separa eventos meteorologicos de la tala intencionada usando la serie causal de adquisiciones.
- Seguimiento de claras selectivas (Thinning) y aprovechamiento por Salvage: permite separar intervenciones silvicolas planificadas de perturbaciones no previstas para inventarios y auditorias.
- Vigilancia fitosanitaria: la clase Biotic facilita la deteccion de mortalidad vinculada a plagas o enfermedades sobre series S1/S2.
- Investigacion comparativa de bases geoespaciales: con las bandas brutas o los embeddings de TerraMind, UniverSat, OlmoEarth, SSL4EO-S12, DOFA, BetaEarth, GCHM o SatMAE se puede medir que encoder mejora la atribucion de perturbaciones manteniendo fija la red recurrente.
- Sistemas de verificacion de cumplimiento de tala: alertas confirmadas sobre localizaciones concretas pueden alimentar informes de auditoria o de certificacion forestal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las metricas de los 16 modelos figuran en la Tabla 1 del articulo de ODADi (https://arxiv.org/abs/2612.29827), pero los valores no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM para inferencia: muy reducida. Con 0,32 a 0,38 millones de parametros por modelo, los pesos en float32 ocupan del orden de 1,3 a 1,5 MB; el cuello de botella real es la extraccion de embeddings si se usan los modelos basados en encoders.
- GPU recomendadas: cualquier GPU consumer reciente (por ejemplo, RTX 4090 o inferiores) es mas que suficiente para la red recurrente; para los extractores de embeddings se requiere una GPU acorde al encoder preentrenado congelado elegido (TerraMind, OlmoEarth, UniverSat, SatMAE, etc.).
- Cabe sin dificultad en CPU y en GPU integradas, especialmente los dos modelos de bandas brutas (`gru-mlp-raw-s1`, `gru-mlp-raw-s2`).
- Opciones de despliegue: no disponible informacion sobre vLLM, llama.cpp o Ollama (no son aplicables a este modelo); la carga prevista es mediante `load_pretrained` del repositorio de codigo ODADi sobre PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ODADi (gru-*) | 0,32-0,38 M | Bandas S1/S2 brutas o embeddings de 8 encoders | 7 | MIT | Pesos en Hugging Face; codigo en GitHub |
| ODADi U-Net (fila de la Tabla 1) | No disponible | S1/S2 | 7 | MIT (segun repositorio) | Pesos no publicados |
| Otros detectores de cambio forestal | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos concretos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Riesgo de alucinacion en sentido conversacional no aplica, pero si el riesgo de falsos positivos y negativos en las probabilidades por clase; el autor recomienda un filtro de confirmacion para emitir alertas.
- Los modelos usan solo la ubicacion anotada de cada parche (`image_size: 1`), sin contexto espacial vecino; perturbaciones parciales dentro del parche pueden quedar sin detectar.
- La mayoria de los modelos no funciona de forma autonoma: requiere ejecutar antes un visitador/extractor de embeddings concreto. Los encoders NO estan incluidos en los pesos publicados.
- El registro de cada localizacion debe evaluarse con el modelo del fold que la dejo fuera en entrenamiento; usar otro fold puede implicar contaminacion con datos de entrenamiento.
- No hay informacion sobre sesgos, cobertura geografica fuera del dataset ODADi ni rendimiento en idiomas (no aplica).
- Licencia MIT, sin restricciones de uso comercial declaradas en la model card, aunque conviene revisar la licencia de los encoders utilizados para la extraccion de embeddings.
- En los modelos con embeddings, es obligatorio contar con `config.yaml` y el perfil de extractor correspondiente; los `config.yaml` publicados tienen `data_root: null` y deben rellenarse.

## Enlaces

- Repositorio de modelos en Hugging Face: https://huggingface.co/embed2scale/odadi
- Dataset: https://huggingface.co/datasets/embed2scale/odadi (referenciado como `embed2scale/odadi`)
- Codigo ODADi: https://github.com/embed2scale/odadi
- Articulo ODADi: https://arxiv.org/abs/2612.29827
