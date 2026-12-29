# mcra-anon-iclr27/mcra-weights

## Resumen
MCRA es un conjunto de pesos para extraccion de caracteristicas de proteinas construido sobre ESM2-650M congelado (biohub/esm2_t33_650M_UR50D). El repositorio agrupa adaptadores y cabezales de distintos anchos de rama lateral (MCRA-60, MCRA-120, MCRA-240, ademas de dos variantes de mayor tamano MCRA-Small de 18,21 M y MCRA de 125,3 M parametros), junto con 288 checkpoints de referencia de tres semillas, 26 ficheros de ablacion y 143 puntuaciones de test por semilla.

El modelo resuelve el problema de obtener representaciones utiles de proteinas sin reentrenar el tronco ESM2: mantiene el codificador congelado y aprende ramas laterales compactas capaces de abordar 13 tareas distintas (solubilidad, clasificacion de pliegue, contacto, interaccion proteina-proteina humana, resistencia a antibioticos, senal de ordenamiento, termoestabilidad, etc.). Su relevancia actual radica en que demuestra que adaptadores ligeros sobre un PLM de 650 M compiten con modelos especializados mucho mas grandes (VenusPLM, ESM-C, ProtGPT2, PGLM, DPLM, ProtST, ESM3) en tareas de clasificacion y regresion proteica.

El repositorio es anonimizado (`mcra-anon-iclr27`), lo que sugiere un envio en revision en ICLR 2027, y ocupa 36,4 GB, mayoritariamente por el volumen de checkpoints y ablaciones, no por el tamano de cada adaptador individual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ESM2-650M congelado + ramas laterales y cabezales MCRA (tipo adaptador) |
| Parametros totales | ESM2 t33 650M (tronco) + adaptador MCRA: 18,21 M (Small) o 125,3 M (MCRA); anchos laterales 60, 120 y 240 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de secuencias de proteinas, no de lenguaje natural) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de `facebook/esm2_t33_650M_UR50D` (ESM-2 con 33 capas, 650 M de parametros, vocabulario UR50D de aminoacidos) mantenido congelado. Sobre las representaciones del tronco se insertan ramas laterales ("side-branch") con anchos de 60, 120 y 240, y cabezales por tarea. Adicionalmente se publican dos arquitecturas MCRA de mayor capacidad: MCRA-Small (18,21 M de parametros) y MCRA (125,3 M), cuyos resultados superan en varias tareas a los modelos compactos.

El entrenamiento se evalua con tres semillas (2024, 2025, 2026) en la comparativa principal y cinco semillas (hasta 2028) para MCRA-60. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF/DPO; para un PLM entrenado solo con ramas laterales, estos terminos no aplican habitualmente, pero el dato no esta confirmado. El repositorio publica 288 checkpoints de referencia de tres semillas y 26 ficheros de ablacion, incluidos refits aparados de cabezales, lo que indica un trabajo de reproducibilidad y analisis de sensibilidad a semilla mas que un entrenamiento de un unico modelo.

## Capacidades
- Extraccion de caracteristicas/embeddings de secuencias de proteinas (pipeline `feature-extraction`).
- Clasificacion de solubilidad proteica (DeepSol, DeepSoluE) por AUROC.
- Clasificacion de pliegue (Fold Class).
- Prediccion de contacto de residuos (Contact Top-L/5).
- Prediccion de interaccion proteina-proteina humana (Human-PPI).
- Prediccion de resistencia a antibioticos (Anti. Res.).
- Prediccion de senal de ordenamiento (Sor. Sig., F1-max).
- Regresion de termoestabilidad (Thermo., AUROC).
- Clasificacion binaria y multitarea de localizacion subcelular (DL Bin, DL2 Multi).
- Clasificacion de rojo de clorofenol (Clo. CLF, AUROC).
- Prediccion de propiedades de materiales proteicos (Mat. Pro.).
- No es un modelo generativo de texto ni soporta tool calling, agentes ni conversacion multilingue; estas capacidades no estan disponibles en la informacion proporcionada.

## Casos de uso
- Cribado computacional de solubilidad en pipelines de expresion recombinante: cargar el tronco ESM2-650M congelado y el cabezal DeepSol para predecir solubilidad de miles de construcciones antes de sintetizarlas, filtrando candidatos con AUROC ~0,849 (MCRA-240) y desviacion tipica por semilla de ~0,003.
- Anotacion de proteoma en 13 tareas simultaneas: reutilizar un unico tronco ESM2 con ramas MCRA-240 por tarea para clasificar pliegue, localizacion subcelular y senal de ordenamiento sobre databases de secuencias sin reentrenar el PLM, ahorrando coste de GPU frente al ajuste completo de un modelo de 650 M.
- Prediccion de interacciones proteina-proteina humana en estudios de red interactoma: los adaptadores MCRA-Small y MCRA alcanzan AUROC 0,9108 y 0,8526 respectivamente, lo que los hace utiles como filtro previo a experimentos de doble hibrido o co-IP.
- Priorizacion de variantes con termoestabilidad alterada: usar el cabezal Thermo. (AUROC ~0,970) para ordenar mutantes antes de expresion, con la advertencia de que las puntuaciones son medias de tres semillas y la varianza es baja (~0,0003-0,0011).
- Clasificacion de contacto estructural como aproximacion a mapas 2D para validacion rapida de predicciones de AlphaFold o para filtrar enzimas candidatas antes de correr modelos de plegado completos (Top-L/5 = 0,8500 con MCRA-Small).
- Analisis de resistencia a antibioticos en cepas bacterianas: aplicar el cabezal Anti. Res. (exactitud 0,6811 con MCRA, 0,6794 con MCRA-Small) como senal adicional en modelos de vigilancia genomicos, teniendo en cuenta la variabilidad de ~0,022-0,031 entre semillas.
- Estudio de materiales proteicos y biopolimeros: la rama Mat. Pro. (exactitud ~0,831) permite puntuar disenos basados en proteina como aproximacion inicial en cribados de materiales.
- Reproduccion de experimentos: usar los 288 checkpoints y las 143 puntuaciones por semilla publicadas para replicar tablas de referencia en un paper o comparar nuevos adaptadores sobre la misma base ESM2-650M.

## Benchmarks y rendimiento

| Tarea (metrica) | MCRA-60 | MCRA-120 | MCRA-240 | MCRA-Small (18,21M) | MCRA (125,3M) |
|---|---|---|---|---|---|
| DeepSol (AUROC) | 0,8339 ± 0,0068 | 0,8453 ± 0,0049 | **0,8493 ± 0,0028** | **0,8444 ± 0,0017** | 0,8290 ± 0,0187 |
| Fold Cls (Acc.) | 0,7943 ± 0,0037 | 0,7996 ± 0,0041 | **0,8006 ± 0,0083** | 0,8045 ± 0,0025 | **0,8065 ± 0,0057** |
| Contact (Top-L/5) | 0,8427 ± 0,0009 | 0,8448 ± 0,0007 | **0,8486 ± 0,0007** | **0,8500 ± 0,0008** | 0,8466 ± 0,0044 |
| Human-PPI (AUROC) | 0,8383 ± 0,0074 | 0,8571 ± 0,0231 | **0,8636 ± 0,0253** | **0,9108 ± 0,0232** | 0,8526 ± 0,0085 |
| Anti. Res. (Acc.) | 0,6372 ± 0,0164 | **0,6676 ± 0,0238** | 0,6598 ± 0,0112 | 0,6794 ± 0,0221 | **0,6811 ± 0,0310** |
| Sor. Sig. (F1-max) | **0,8377 ± 0,0062** | 0,8351 ± 0,0036 | 0,8344 ± 0,0037 | **0,8682 ± 0,0074** | 0,8640 ± 0,0172 |
| Thermo. (AUROC) | 0,9696 ± 0,0003 | 0,9700 ± 0,0006 | **0,9701 ± 0,0011** | 0,9701 ± 0,0001 | **0,9703 ± 0,0003** |
| M. I. Bin. (Acc.) | 0,7289 ± 0,0190 | 0,7400 ± 0,0126 | **0,7502 ± 0,0106** | 0,7433 ± 0,0167 | **0,7437 ± 0,0024** |
| DL Bin (AUROC) | 0,9430 ± 0,0020 | 0,9431 ± 0,0026 | **0,9446 ± 0,0029** | 0,9411 ± 0,0026 | **0,9426 ± 0,0010** |
| DL2 Multi (F1-max) | 0,7855 ± 0,0007 | 0,7837 ± 0,0059 | **0,7887 ± 0,0013** | **0,7868 ± 0,0032** | 0,7828 ± 0,0062 |
| Clo. CLF (AUROC) | 0,8366 ± 0,0015 | 0,8403 ± 0,0014 | **0,8414 ± 0,0011** | **0,8427 ± 0,0023** | 0,8340 ± 0,0091 |
| DeepSoluE (AUROC) | 0,7598 ± 0,0098 | **0,7661 ± 0,0061** | 0,7659 ± 0,0037 | **0,7664 ± 0,0104** | 0,7579 ± 0,0065 |
| Mat. Pro. (Acc.) | 0,8293 ± 0,0018 | **0,8309 ± 0,0020** | 0,8256 ± 0,0074 | **0,8312 ± 0,0023** | — |

En la comparativa ampliada del autor contra VenusPLM, ESM-C, ProtGPT2, PGLM, DPLM, ProtST y ESM3 recogida en la model card, MCRA-Small y MCRA figuran como mejor resultado en varias filas: DeepSol (MCRA-Small 0,8444 frente a 0,7458 de ESM-C), Contact (MCRA-Small 0,8500 frente a 0,7944 de ESM-C), Human-PPI (MCRA-Small 0,9108 frente a 0,8114 de VenusPLM), Fold Cls (MCRA 0,8065 frente a 0,7748 de DPLM) y Sor. Sig. (MCRA-Small 0,8682 frente a 0,8681 de ESM-C). Los datos de la comparativa publicada estan truncados en la informacion disponible.

## Requisitos de hardware
- Inferencia con tronco ESM2-650M congelado en FP16: aproximadamente 1,6-2 GB de VRAM para los pesos base (650 M parametros), mas overhead de activaciones segun longitud de secuencia y tamano de batch.
- Adaptadores MCRA-Small (18,21 M) y MCRA (125,3 M) anaden entre ~40 MB y ~250 MB en FP16 respectivamente.
- GPU consumer: RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB) y RTX 4060 Ti (16 GB) son suficientes para inferencia con lotes pequenos y secuencias de hasta ~1000 residuos; en GPU de 8 GB es posible con precisión reducida y secuencias cortas.
- GPU de centro de datos: A100 (40/80 GB), H100 y L40S permiten lotes grandes y procesado de proteinas largas.
- Opciones de despliegue: el pipeline nativo de Hugging Face `transformers` con `AutoModel`/`AutoModelForFeatureExtraction` y ejecucion via vLLM no es aplicable (no es un modelo generativo de texto). No se documenta soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tareas comunmente reportadas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MCRA (this) | Tronco ESM2-650M + adaptador 18,21 M-125,3 M | No disponible | DeepSol AUROC 0,8444-0,8493; Contact 0,8486-0,8500; Human-PPI 0,8636-0,9108 | No disponible | Hugging Face (`mcra-anon-iclr27/mcra-weights`) |
| ESM-C | No disponible | No disponible | DeepSol 0,7458 ± 0,1614; Contact 0,7944 ± 0,0642 | No disponible | No disponible |
| VenusPLM | No disponible | No disponible | Human-PPI 0,8114 ± 0,0199; Fold Cls 0,7209 ± 0,0292 | No disponible | No disponible |
| ProtGPT2 | No disponible | No disponible | DeepSol 0,7083 ± 0,1300; Contact 0,0441 ± 0,0236 | No disponible | No disponible |
| PGLM | No disponible | No disponible | Fold Cls 0,7381 ± 0,0282; Human-PPI 0,8411 ± 0,0331 | No disponible | No disponible |
| DPLM | No disponible | No disponible | Fold Cls 0,7748 ± 0,0170; Sor. Sig. 0,8599 ± 0,0218 | No disponible | No disponible |
| ProtST | No disponible | No disponible | Fold Cls 0,5826 ± 0,1240; Contact 0,4592 ± 0,0537 | No disponible | No disponible |
| ESM3 | No disponible | No disponible | Fold Cls 0,6325 ± 0,0803; Anti. Res. 0,6136 ± 0,0257 | No disponible | No disponible |

La comparativa procede de los propios resultados reportados en la model card del autor; los parametros, contexto y licencia de los competidores no se detallan en la informacion proporcionada.

## Limitaciones y advertencias
- Los pesos son adaptadores sobre ESM2-650M congelado; la inferencia exige cargar tambien el tronco base (`facebook/esm2_t33_650M_UR50D`), por lo que los 36,4 GB del repositorio no equivalen al peso efectivo del modelo en ejecucion.
- La licencia no aparece en la informacion disponible; antes de usar en produccion o publicar resultados derivados, es necesario consultar al autor del repositorio. El ID incluye "anon", indicando un modelo anonimizado en revision.
- Variabilidad por semilla notable en tareas como Anti. Res. (SD hasta 0,031), Human-PPI (SD hasta 0,0253) y M. I. Bin. (SD hasta 0,0190): conviene reportar intervalos y no confiar en una unica semilla.
- Algunas celdas de la comparativa publicada estan incompletas (p. ej. Mat. Pro. de MCRA 125,3 M, ESM3 en DeepSol y Contact), lo que impide concluir superioridad en todas las tareas.
- La model card esta truncada en la informacion disponible; detalles de entrenamiento (datos, epocas, hiperparametros, regularizacion) no figuran.
- Riesgo de alucinacion: no procede en sentido generativo; el modelo no produce texto libre, sino embeddings y predicciones, pero las predicciones de tareas biologicas pueden estar sesgadas hacia los datasets usados (DeepSol, Fold Cls, Contact, etc.).
- No disponible informacion sobre sesgos conocidos, cambios de distribucion o rendimiento fuera de proteina canonica (p. ej. peptidos cortos o proteinas muy largas por encima de la longitud de contexto no declarada).

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mcra-anon-iclr27/mcra-weights
- Pesos por tamano (mcra-60): https://huggingface.co/mcra-anon-iclr27/mcra-weights/tree/main/sizes/mcra-60
- Pesos por tamano (mcra-120): https://huggingface.co/mcra-anon-iclr27/mcra-weights/tree/main/sizes/mcra-120
- Pesos por tamano (mcra-240): https://huggingface.co/mcra-anon-iclr27/mcra-weights/tree/main/sizes/mcra-240
- Indice de experimentos del paper: https://huggingface.co/mcra-anon-iclr27/mcra-weights/blob/main/paper/index.json
- README de pesos del paper: https://huggingface.co/mcra-anon-iclr27/mcra-weights/blob/main/paper/README.md
- Puntuaciones de test por semilla: https://huggingface.co/mcra-anon-iclr27/mcra-weights/blob/main/sizes/README.md#test-scores-by-seed
- Modelo base ESM2-650M (referencia en la model card): https://huggingface.co/facebook/esm2_t33_650M_UR50D
- Los resultados de busqueda web devueltos corresponden a entidades no relacionadas (MCRA CRO, Microsoft MCRA, club de aeromodelismo); no se consideran enlaces validos del modelo.
