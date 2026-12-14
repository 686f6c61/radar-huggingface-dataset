# daylight-00/prepibind

## Resumen

PREpiBind es un conjunto de cuatro modelos de predicción de union peptido-MHC de clase II, desarrollados por el autor daylight-00 y publicados en Hugging Face. Cada checkpoint corresponde a un tipo de medicion experimental distinto: ensayos cualitativos de union, ligandos eluidos por espectrometria de masas, e IC50 con dos umbrales de afinidad (500 nM y 1000 nM). El objetivo es predecir si un peptido (epitopo) se une a una molecula MHC de clase II, una tarea central en inmunologia computacional para el diseno de vacunas y el estudio de la respuesta T CD4+.

El modelo no es un transformer de lenguaje al uso: es una cabeza de clasificacion tabular que opera sobre embeddings precalculados de la proteina ESMC 300M (960 dimensiones por residuo). La arquitectura combina bloques de self-attention sobre las cadenas HLA y sobre el epitopo, seguidos de un bloque de atencion conjunta y un pool con media enmascarada. El resultado es un unico logit que se transforma en probabilidad mediante sigmoide.

Los pesos se distribuyen en float32, con 55,8 millones de parametros por checkpoint y un tamano de 213 MiB cada uno. La licencia es MIT. Es relevante para investigadores que necesiten un predictor de union MHC-II reproducible y con checkpoints abiertos, aunque su alcance esta limitado a peptidos de 15 residuos y a 116 cadenas HLA/H2 concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de clasificacion con atencion sobre embeddings ESMC 300M (2 bloques HLA + 2 bloques epitopo + 1 bloque conjunto, pool de media enmascarada, MLP 960-480-1) |
| Parametros totales | 55.820.161 por checkpoint |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como contexto de texto; entrada fija de peptidos de 15 residuos (otros largos se aceptan pero fuera de distribucion) |
| Tipos de cuantizacion | float32 (checkpoints publicados); float16 disponible en el repo `prepibind-demo` |
| Idiomas soportados | No aplica (modelo biologico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch, diccionario `model_state_dict` con 64 tensores float32) |

## Arquitectura y entrenamiento

La arquitectura, denominada `prepibind.model.plm_cat_mean_inf(hla_dim=960, epi_dim=960, head_div=64)`, procesa por separado los embeddings de las dos cadenas HLA (alfa y beta) y del epitopo. Aplica dos bloques de self-attention con 15 cabezas sobre cada conjunto, luego un bloque de atencion conjunta sobre las secuencias concatenadas, y finalmente un pool de media enmascarada seguido de `Linear(960, 480) -> GELU -> Dropout -> Linear(480, 1)`. El modelo no ve secuencias crudas: el epitopo se codifica en tiempo de ejecucion con ESMC 300M y las cadenas HLA se leen de un almacen precalculado (`emb_hla_esmc_small_0430.h5`).

El entrenamiento usa datos de IEDB Export v3 divididos por tipo de medicion en cuatro brazos. Cada brazo se entreno con 15 ejecuciones (3 semillas x 5 folds de validacion cruzada), optimizador AdamW con lr 1e-5, betas (0.9, 0.999), eps 1e-8 y weight decay 0.01. Los checkpoints publicados son el argmin de val_loss de cada brazo, no las medias del paper. Los conjuntos de test retenidos son de 48.352 filas (cualitativo), 33.490 (ms) y 14.150 (ambos IC50). Las tasas de positivos en entrenamiento son 58,1 % (cualitativo), 39,4 % (ms), 36,7 % (IC50 500) y 46,0 % (IC50 1000).

## Capacidades

- Prediccion de union peptido-MHC de clase II para peptidos de 15 residuos.
- Clasificacion binaria por brazo experimental: union cualitativa, ligandos eluidos por MS, e IC50 con umbral 500 nM y 1000 nM.
- Entrada tabular CSV con columnas `MHC` y `Epitope`; salida con `Logits` y `Score` (sigmoide del logit).
- Soporte de cadenas HLA humanas (98) y H2 de raton (18), con 116 cadenas en total.
- No soporta tool calling, agentes, generacion de texto ni capacidades multilingues.
- No es un modelo de lenguaje: no genera secuencias ni razona en texto.

## Casos de uso

- Priorizacion de epitopos para vacunas: dado un panel de peptidos candidatos y un alelo HLA-II de interes, el modelo puntua la probabilidad de union y permite ordenar candidatos antes de validacion experimental.
- Filtrado de resultados de espectrometria de masas: el checkpoint `ms` permite re-puntuar ligandos eluidos y descartar falsos positivos con baja probabilidad de union.
- Analisis de afinidad con umbrales clinicamente relevantes: los checkpoints IC50 500 e IC50 1000 permiten clasificar peptidos segun si superan umbrales de afinidad establecidos en la literatura.
- Estudio de reactividad cruzada entre alelos: al cubrir 98 cadenas HLA humanas, se puede comparar la puntuacion de un mismo epitopo frente a distintos alelos y detectar promiscuidad de union.
- Modelado en raton: las 18 cadenas H2 permiten trasladar hipotesis a modelos animales preclinicos con el mismo pipeline.
- Generacion de caracteristicas para modelos aguas abajo: los logits y scores pueden usarse como features en pipelines de inmunogenicidad o de prediccion de presentacion antigenica.
- Reproducibilidad de experimentos: los checkpoints y el codigo permiten replicar los resultados del paper y comparar con las medias de 15 ejecuciones reportadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta los valores de val_loss de los checkpoints seleccionados: 0,35582 (cualitativo), 0,12274 (ms), 0,46631 (IC50 500) y 0,49456 (IC50 1000). El autor advierte que las metricas del paper son medias sobre 15 ejecuciones y que no deben compararse con un unico checkpoint. Tambien senala que la columna `val_auc` de los CSV de analisis no es fiable por un error en los argumentos de `roc_auc_score`.

## Requisitos de hardware

- VRAM estimada: los pesos float32 ocupan unos 213 MiB por checkpoint; con activaciones y el encoder ESMC 300M (que debe cargarse aparte) el consumo total ronda varios GB, aunque no se especifica una cifra exacta.
- GPU recomendadas: cualquier GPU con suficiente VRAM para cargar ESMC 300M; una RTX 4090 o A100 son opciones holgadas. No se detalla un minimo oficial.
- Cabe en GPU de consumo: si, siempre que se disponga de memoria suficiente para el encoder ESMC 300M ademas de la cabeza.
- Opciones de despliegue: PyTorch con el repositorio oficial (`pip install -e ".[demo]"`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas en la informacion proporcionada. Como referencia cualitativa, existen predictores de union MHC-II como NetMHCIIpan o MixMHC2pred, pero no se aportan metricas comparables en la documentacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PREpiBind | 55,8 M por checkpoint | Peptidos de 15 residuos | MIT | Hugging Face + GitHub |
| NetMHCIIpan | No disponible | No disponible | Propietaria | Servicio web |
| MixMHC2pred | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Todos los epitopos de entrenamiento y test son de 15 residuos; otras longitudes se aceptan pero quedan fuera de la distribucion de entrenamiento.
- La cobertura se limita a 116 cadenas (98 HLA humanas y 18 H2 de raton); el almacen de embeddings contiene 134 claves, pero 18 de ellas no fueron usadas en entrenamiento.
- Los checkpoints publicados son el argmin de val_loss de cada brazo, no las medias del paper; para comparaciones de benchmark deben usarse las medias de 15 ejecuciones.
- La columna `val_auc` de los CSV de analisis no es fiable por un error en los argumentos de `roc_auc_score`.
- Riesgo de alucinacion en el sentido de predicciones sobreconfiadas fuera de distribucion (longitudes distintas de 15, alelos no cubiertos).
- No es un modelo generativo ni de lenguaje; no debe usarse para tareas de texto.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El modelo depende de ESMC 300M y del almacen de embeddings HLA, que deben descargarse por separado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/daylight-00/prepibind
- Repositorio de codigo: https://github.com/daylight-00/PREpiBind
- Copias float16 para demos: https://huggingface.co/daylight-00/prepibind-demo
- Backbone ESMC 300M: https://huggingface.co/daylight-00/esmc-300m-2024-12
- Almacen de embeddings HLA: https://huggingface.co/datasets/daylight-00/prepibind-embeddings
