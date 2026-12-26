# LatkoNazar/sentinel-2-loftr-adapters

## Resumen

`LatkoNazar/sentinel-2-loftr-adapters` es un par de adaptadores (checkpoints parciales en PyTorch) para LoFTR Outdoor, el detector de correspondencias densas basado en transformers de la familia LoFTR del laboratorio ZJU3DV. Los adaptadores afinan las dos ultimas capas del transformer grueso de LoFTR Outdoor sobre 400 pares de recortes de imagenes Sentinel-2 etiquetadas en el conjunto "Deforestation in Ukraine" de Kaggle, con el objetivo de mejorar el emparejamiento de imagenes satelitales tomadas en distintas estaciones del ano.

El modelo lo desarrolla Nazar Latko (usuario `LatkoNazar`) y se publica junto a un cargador propio basado en Kornia: el checkpoint base de LoFTR Outdoor no se incluye en el repositorio y se descarga por separado, verificandose por el propio cargador. El repositorio pesa 0.0 GB en Hugging Face y contiene unicamente los dos diccionarios de pesos (`seasonal.pt` y `augmented.pt`), por lo que no es un modelo autonomo sino un componente que requiere el codigo del proyecto asociado.

Su relevancia practica es limitada pero acotada: los resultados reportados por el autor muestran que el modelo base Outdoor recupera 64 de 78 pares solapados en la evaluacion estacional, mientras que cada adaptador recupera 56. Es decir, los adaptadores reducen el error medio de punto (de 1.117 px a 0.990 px y 0.987 px respectivamente) solo entre los emparejamientos devueltos, a costa de una cobertura menor. No se trata de un modelo de proposito general sino de una mejora incremental para un caso de uso muy especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de dos vias (LoFTR, backbone CNN + coarse/fine transformer); los adaptadores modifican las dos ultimas capas del transformer grueso |
| Parametros totales | No disponible (solo se publican dos capas del transformer grueso; el checkpoint completo de LoFTR Outdoor no se incluye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no aplica, modelo de imagen) |
| Licencia | No disponible en la model card; remite a `UPSTREAM-LICENSE.txt` del repositorio upstream de LoFTR |
| Formato de pesos | PyTorch state dict (`.pt`), cargado con `weights_only` |

## Arquitectura y entrenamiento

Los adaptadores modifican unicamente las dos ultimas capas del transformer grueso de LoFTR Outdoor. El resto del modelo (backbone convolucional y capas transformadoras previas) permanece congelado y se obtiene del checkpoint upstream de LoFTR Outdoor, que el cargador descarga y verifica de forma independiente. Se ofrecen dos variantes: `seasonal.pt` y `augmented.pt`, esta ultima entrenada con una aumentacion independiente de iluminacion.

El ajuste fino se realizo sobre 400 pares de recortes de Sentinel-2 provenientes del conjunto "Deforestation in Ukraine" de Kaggle (datos modificados de Copernicus Sentinel). No se especifica el numero de pasos, epocas, hiperparametros, funcion de perdida ni si se aplico RLHF o DPO (no aplica en un modelo de vision por correspondencia). Tampoco se describe si se usaron pares con separacion temporal estacional concreta ni la composicion exacta del dataset de entrenamiento.

## Capacidades

- Emparejamiento denso de imagenes (image matching): estima correspondencias punto a punto entre dos recortes de Sentinel-2.
- Especializacion en escenas satelitales Sentinel-2, con orientacion norte y resoluciones coincidentes.
- Robustez estacional: dos variantes orientadas a mitigar diferencias de iluminacion y estacion (la variante `augmented.pt` incluye aumentacion de iluminacion independiente durante el entrenamiento).
- Integracion con el ecosistema Kornia mediante el cargador del proyecto.
- No ofrece generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues: es exclusivamente un modulo de correspondencia de imagenes.

## Casos de uso

- Registro de imagenes satelitales multitemporales: alinear recortes Sentinel-2 de una misma zona tomados en estaciones distintas para construir mosaicos o series temporales coherentes. El modelo esta entrenado especificamente para este escenario.
- Deteccion de cambios y deforestacion: usar las correspondencias para registrar imagenes antes/despues y comparar regiones homogeneas en estudios de cobertura vegetal; el ajuste sobre el conjunto "Deforestation in Ukraine" lo hace plausible en ese dominio.
- Alineacion en pipelines de teledeteccion con Kornia: sustituir el emparejamiento de LoFTR Outdoor por los adaptadores cuando el objetivo prioritario sea minimizar el error medio de punto entre los emparejamientos devueltos.
- Generacion de puntos de control en triangulacion o fotogrametria satelital: aproximar correspondencias entre pares de recortes de alta resolucion con precision subpixel (0.99 px de error medio reportado).
- Evaluacion comparativa de metodos de matching: usar las dos variantes junto a LoFTR Outdoor como lineas base en experimentos de matching estacional, con la demo interactiva y el codigo de evaluacion provistos.
- Filtraje de pares en catalogos de imagenes: determinar que pares de recortes de un catalogo Sentinel-2 solapan lo suficiente; debe tenerse en cuenta que la cobertura cae respecto a Outdoor.

## Benchmarks y rendimiento

Datos reportados por el autor en la evaluacion estacional (referencia: rejilla de recortes en una misma tesela Sentinel-2):

| Metrica | LoFTR Outdoor | Seasonal | Seasonal + light (`augmented.pt`) |
|---|---|---|---|
| Pares solapados recuperados / 78 | 64 | 56 | 56 |
| Error medio de punto (px), entre emparejamientos devueltos | 1.117 | 0.990 | 0.987 |

No se han publicado otros resultados de benchmarks (por ejemplo, MMLU, HumanEval o GSM8K no aplican; tampoco se reportan metricas estandar de matching como AUC, precision o recall) en la informacion disponible. El autor advierte que estos resultados no establecen la precision en escenas arbitrarias.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del checkpoint completo de LoFTR Outdoor, que no se incluye en el repositorio; los adaptadores son solo dos capas del transformer grueso).
- GPU recomendadas: no disponibles en la documentacion; la arquitectura LoFTR completa suele requerir GPU con CUDA por su uso de Kornia y transformers, pero el autor no especifica modelos.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: ejecucion directa en PyTorch con el script `inference.py` del proyecto (`python inference.py muestras.png muestras.png --adapter output/hf-adapters/seasonal.pt`); no se documentan vLLM, Ollama, TGI ni llama.cpp (no aplican a este tipo de modelo). La descarga se realiza con `hf download LatkoNazar/sentinel-2-loftr-adapters --local-dir output/hf-adapters`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en matching estacional | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `LatkoNazar/sentinel-2-loftr-adapters` | Adaptadores de LoFTR Outdoor | No disponible (dos capas modificadas) | No aplica | 56/78 pares recuperados; error 0.987-0.990 px | No disponible (remite a `UPSTREAM-LICENSE.txt`) | Hugging Face + repo del proyecto |
| LoFTR Outdoor (checkpoint base) | Transformer de matching | No disponible en la informacion | No aplica | 64/78 pares recuperados; error 1.117 px | Remite a licencia upstream de LoFTR | GitHub ZJU3DV/LoFTR |
| Otros metodos de matching satelital (por ejemplo, SuperGlue, LightGlue, EcoTR) | No disponible en la informacion | No disponible | No aplica | No disponible | No disponible | No disponible |

El autor recomienda mantener LoFTR Outdoor cuando la cobertura importa mas que el error medio de punto.

## Limitaciones y advertencias

- Solo se publican dos capas del transformer grueso: el modelo no es autonomo y requiere descargar el checkpoint completo de LoFTR Outdoor desde el proyecto upstream.
- Los adaptadores recuperan menos pares solapados que el modelo base (56 frente a 64 de 78 en la evaluacion del autor). La mejora de error solo aplica a los emparejamientos que efectivamente se devuelven.
- Entrenamiento limitado a 400 pares de recortes de una unica zona (Ucrania) y una unica fuente Sentinel-2; no hay garantia de generalizacion a otras regiones, sensores o condiciones de nubes.
- Los recortes deben estar orientados al norte (north-up) y tener resoluciones coincidentes; no se documenta comportamiento fuera de esa condicion.
- No se ha publicado licencia propia en la model card; el uso comercial queda sujeto a la licencia del repositorio LoFTR upstream (`UPSTREAM-LICENSE.txt`), que debe consultarse antes de desplegar.
- No se incluye imagen de escena ni checkpoint completo en el repositorio, lo que dificulta la reproducibilidad completa a partir de las instrucciones de la model card.
- No hay informacion sobre cuantizacion ni despliegue optimizado; el uso en produccion a gran escala no esta documentado.
- El propio autor advierte que los resultados no establecen precision en escenas arbitrarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LatkoNazar/sentinel-2-loftr-adapters
- Demo interactiva: https://latkonazar.github.io/sentinel-2-image-matching/
- Codigo del proyecto: https://github.com/LatkoNazar/sentinel-2-image-matching
- Documentacion de evaluacion: https://github.com/LatkoNazar/sentinel-2-image-matching/blob/main/docs/matching.md
- Repositorio upstream de LoFTR: https://github.com/zju3dv/LoFTR
- Dataset de entrenamiento: https://www.kaggle.com/datasets/isaienkov/deforestation-in-ukraine
- Licencia upstream del repositorio del proyecto: `UPSTREAM-LICENSE.txt`
