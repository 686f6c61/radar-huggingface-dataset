# failed09/bashkir-pair-scorer

## Resumen

El bashkir-pair-scorer es una familia de tres modelos ONNX compactos (nano, mini y medium) desarrollados por el usuario failed09 para estimar si un par de frases bashkir-ruso es paralelo y apto para filtrar corpus bilingues. No es un modelo de traduccion: devuelve una puntuacion de compatibilidad entre 0 y 1 tras aplicar sigmoide al logit de salida, lo que permite construir cascadas de filtrado sobre grandes volumenes de texto alineado. El artefacto recomendado es `mini` (15 MB), con `nano` (9,1 MB) como primera pasada rapida y `medium` (23,2 MB) como verificador de mayor calidad.

La relevancia del modelo reside en su perfil de rendimiento: procesa entre 2.555 y 7.472 pares por segundo en una RTX 4060, entre 23 y 167 veces mas rapido que LaBSE, a costa de una perdida moderada de discriminacion (ROC-AUC de 0,95-0,96 frente a 0,99 de LaBSE). Para lenguas de bajos recursos como el bashkir, donde los corpus paralelos revisados son escasos, un filtro de alto throughput permite procesar candidatos masivamente antes de aplicar verificadores mas costosos.

Todos los modelos comparten tokenizador SentencePiece BPE de 16k, perfil `fast128` (FP16, batch dinamico, maximo 128 tokens por lado) y licencia Apache-2.0. La release incluye solo pesos y activos de tokenizacion; el corpus fuente no se distribuye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder compacto (transformer) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens por lado (perfil fast128); entradas mayores se truncan |
| Tipos de cuantizacion | FP16 e INT8 (exportacion ONNX); pesos FP16 por defecto |
| Idiomas soportados | bashkir (ba), ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model.onnx) + tokenizador SentencePiece (`spm_bpe_16k.model`) |
| Tamano de artefactos | nano 9,1 MB; mini 15,0 MB; medium 23,2 MB |
| Tarea | Text classification (pair scoring) |
| Salida | `score_logit` con sigmoide a rango 0,0-1,0 |
| Runtime | ONNX Runtime (CPU o GPU, CUDAExecutionProvider) |
| Direcciones | ba_ru y ru_ba |
| Umbrales iniciales | accepted >= 0,80; review >= 0,50 (heuristicos) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder que recibe la concatenacion de ambos textos codificados con el tokenizador SentencePiece BPE de 16k, con tokens especiales de separacion y padding hasta 128 posiciones. La construccion del input sigue el esquema `[CLS] ru_ids [SEP] ba_ids [SEP] [PAD]*`, con truncado simetrico a `(max_len - 3) // 2` tokens por lado. La salida es un unico logit que, tras sigmoide, se interpreta como puntuacion de compatibilidad del par.

El entrenamiento parte de datos paralelos revisados, pares negativos duros (hard negatives) y senales de un modelo profesor, con destilacion calibrada por margen. El pipeline descrito en la model card incluye la construccion de pares ba+ru, el entrenamiento del cross-encoder compacto, la optimizacion de grafos de inferencia con el perfilado `fast128` y la exportacion de la familia ONNX en FP16 e INT8. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Puntuacion de calidad de alineacion para pares de frases bashkir-ruso en ambas direcciones (ba_ru y ru_ba).
- Clasificacion binaria implicita mediante umbrales calibrables (accepted, review, quarantine).
- Filtrado de corpus a gran escala con throughput de miles de pares por segundo en GPU de consumo.
- Construccion de cascadas de filtrado combinando nano, mini y medium con verificadores de mayor coste.
- Inferencia en CPU o GPU mediante ONNX Runtime, con batch dinamico.
- No realiza traduccion, generacion de texto, tool calling ni razonamiento multi-paso: es exclusivamente un scorer de pares.

## Casos de uso

- Filtrado de corpus web bilingue: aplicar `nano` o `mini` como primera pasada sobre millones de pares candidatos extraidos de webs, wikis o documentos alineados, descartando pares con score bajo antes de un verificador mas caro.
- Construccion de corpus paralelos para entrenamiento de traduccion automatica: usar `medium` para generar la columna `pair_score` de un corpus publicable, como hace el dataset Bashkir-Russian Wikipedia Parallel Corpus del mismo autor.
- Minería de datos de Wikipedia: alinear articulos ba y ru por secciones y puntuar cada par de frases para conservar solo las alineaciones fiables.
- Control de calidad en pipelines de memoria de traduccion: detectar pares desalineados en memorias de traduccion existentes y marcar para revision humana los que caigan en la banda 0,50-0,80.
- Curaduria de datasets para lenguas de bajos recursos: priorizar pares de alta confianza para anotacion humana, reduciendo el coste de revision manual.
- Verificacion en produccion de traducciones asistidas: comprobar que una frase bashkir y su traduccion rusa propuesta son mutuamente compatibles antes de publicarlas.
- Investigacion en alineacion bilingue: usar la familia como baseline ligero y reproducible para comparar estrategias de filtrado frente a LaBSE o LASER.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto bilingue calibrado de 10.000 pares positivos y 20.000 negativos duros (globales y locales) excluidos del entrenamiento. Throughput medido en una RTX 4060.

| Modelo | ROC-AUC | Average Precision | Throughput (pares/s) |
|---|---:|---:|---:|
| LaBSE | 0,9944 | 0,9895 | 44,8 |
| LaBSE + LASER | 0,9939 | 0,9871 | 44,8 |
| DevLake BERT | 0,9896 | 0,9706 | 112,5 |
| Medium | 0,9633 | 0,9155 | 2.555,9 |
| Mini | 0,9590 | 0,9040 | 4.673,5 |
| Nano | 0,9498 | 0,8785 | 7.472,2 |

Los resultados completos estan en `benchmark_summary.json` dentro del repositorio.

## Requisitos de hardware

- VRAM estimada: muy baja; los artefactos pesan entre 9,1 y 23,2 MB, por lo que cualquier GPU con al menos 1-2 GB libres puede ejecutar el modelo con batch dinamico.
- GPU recomendadas: RTX 4060 (referencia de los benchmarks), RTX 3060, RTX 4090, A100 o H100; el modelo no necesita GPUs de datacenter para alcanzar throughput alto.
- Cabe en cualquier GPU de consumo e incluso en CPU: ONNX Runtime con CPUExecutionProvider es viable para lotes moderados.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Java), con CUDAExecutionProvider o CPUExecutionProvider; integrable en pipelines de preprocesamiento con sentencepiece y numpy.
- Throughput de referencia en RTX 4060: 2.555,9 pares/s (medium), 4.673,5 (mini) y 7.472,2 (nano). La latencia por lote depende del tamano de batch y de la longitud de las secuencias.
- Dependencias: `onnxruntime`, `sentencepiece`, `numpy`.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | ROC-AUC | Throughput (RTX 4060) | Licencia |
|---|---|---|---:|---:|---|
| bashkir-pair-scorer mini | Cross-encoder ONNX compacto | 128 tokens/lado | 0,9590 | 4.673,5 pares/s | Apache-2.0 |
| bashkir-pair-scorer medium | Cross-encoder ONNX compacto | 128 tokens/lado | 0,9633 | 2.555,9 pares/s | Apache-2.0 |
| LaBSE | Embedding multilingue + similitud | 256 tokens | 0,9944 | 44,8 pares/s | Apache-2.0 |
| DevLake BERT | Cross-encoder BERT | no disponible | 0,9896 | 112,5 pares/s | no disponible |

La familia compacta sacrifica entre 2,6 y 4,5 puntos de ROC-AUC frente a LaBSE a cambio de un throughput entre 57 y 167 veces superior. La estrategia recomendada por el autor es una cascada: nano/mini en primera pasada, medium para pares inciertos y LaBSE/LASER solo en la capa final de revision.

## Limitaciones y advertencias

- Las puntuaciones son estimaciones del modelo, no juicios humanos; no deben interpretarse como probabilidades calibradas.
- Los umbrales accepted (0,80) y review (0,50) son heuristicos y requieren calibracion por corpus con una muestra revisada.
- El perfil `fast128` trunca entradas de mas de 128 tokens por lado; para segmentos literarios o documentales largos hace falta una capa de revision con contexto mayor.
- El benchmark no garantiza la precision en produccion sobre todos los dominios; puede degradarse en generos o registros alejados de los datos de entrenamiento.
- Solo cubre bashkir y ruso; no es un modelo multilingue general.
- No traduce ni genera texto: usarlo como traductor o corrector produciria resultados invalidos.
- La licencia Apache-2.0 permite uso comercial, pero no se documentan sesgos especificos ni evaluaciones de robustez frente a texto ruidoso u OCR.
- El repositorio tiene un tamano de 0,0 GB reportado y solo 21 descargas, por lo que la validacion externa es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/failed09/bashkir-pair-scorer
- Dataset relacionado (Bashkir-Russian Wikipedia Parallel Corpus): https://huggingface.co/datasets/failed09/bashkir-wikipedia-parallel
- Fichero de benchmarks: https://huggingface.co/failed09/bashkir-pair-scorer/blob/main/benchmark_summary.json
- Configuracion del runtime: https://huggingface.co/failed09/bashkir-pair-scorer/blob/main/config.json
- Pasaporte de release: https://huggingface.co/failed09/bashkir-pair-scorer/blob/main/META.json
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
