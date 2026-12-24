# happyRud/repro-s202-geneformer-tf-dosage-sensitivity-v1-10m-cv5-default

## Resumen

`repro-s202-geneformer-tf-dosage-sensitivity-v1-10m-cv5-default` es un repositorio de reproduccion independiente que contiene cinco clasificadores de genes entrenados por ajuste fino del modelo base oficial `Geneformer-V1-10M`. El objetivo reproduce el benchmark de sensibilidad a la dosis genica de factores de transcripcion (TFs) publicado en Theodoris et al., *Nature* 616 (2023), un trabajo de referencia en modelos de lenguaje aplicados a biologia de redes y celulas unicas.

El modelo resuelve una tarea de clasificacion binaria sobre embeddings de celulas: distinguir factores de transcripcion sensibles a dosis (122 clases) de los insensibles (368 clases) a partir de un subconjunto de ejemplo de 50.000 celulas derivado de `ctheodoris/Genecorpus-30M`. La relevancia actual es de caracter metodologico: ofrece pesos, manifiesto de hashes, registro de entorno y metricas por pliegue para auditar la reproducibilidad de un resultado publicado.

Los artefactos pesan 0,2 GB en total (base mas cinco pliegues de validacion cruzada) y se distribuyen en formato safetensors bajo licencia Apache-2.0. No son los pesos oficiales publicados por los autores originales, sino clasificadores de pliegue entrenados de nuevo siguiendo el protocolo del cuaderno oficial `examples/gene_classification.ipynb`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT con tokenizacion de genes; base Geneformer-V1-10M de 6 capas, mas cabeza de clasificacion de genes |
| Parametros totales | No disponible en la informacion proporcionada (etiqueta "10M" en el identificador del modelo base; cifra exacta no declarada) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; el entrenamiento usa `max_ncells=10_000` celdas por clase como parametro de datos, no de contexto |
| Tipos de cuantizacion | No disponible; solo se distribuyen pesos safetensors sin cuantizar |
| Idiomas soportados | Ingles (campo `language: en` de la model card); el dominio es genomico, no linguistico |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`folds/fold_1/model.safetensors` a `folds/fold_5/model.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es Geneformer-V1-10M, un transformer de 6 capas (configuracion V1) que opera sobre secuencias de genes ordenadas por expresion, en la linea de los modelos tipo BERT aplicados a datos de celula unica. Sobre ese backbone se anade una cabeza de clasificacion a nivel de gen (`classifier="gene"`), que produce una prediccion binaria de sensibilidad a la dosis por cada factor de transcripcion presente en la muestra.

El ajuste fino sigue de forma literal el protocolo del cuaderno oficial: `Classifier(classifier="gene", max_ncells=10_000, freeze_layers=4, num_crossval_splits=5, forward_batch_size=200, model_version="V1", nproc=16)`, seguido de `prepare_data` sobre `gc-30M_sample50k.dataset` y `validate` con `Geneformer-V1-10M`. Se congelan 4 de las 6 capas del backbone, se usa validacion cruzada de 5 pliegues, 1 epoca, tamano de lote por dispositivo de 12, tasa de aprendizaje 5e-5, planificador lineal y 500 pasos de calentamiento. El conjunto de ejemplo empleado (no redistribuido en el repositorio) contiene 50.000 celulas con 122 TFs sensibles a dosis y 368 insensibles.

El entrenamiento se ejecuto en una unica GPU Tesla V100-PCIE-32GB con controlador 535.146.02, Python 3.10.22, PyTorch 2.6.0+cu124, transformers 4.46.0 y datasets 3.3.2. No se modifico codigo fuente del modelo; los parches registrados en `i1_patch.diff` son solo de entorno (fijar `transformers==4.46.0`, instalar `anndata`, `h5py`, `scanpy`, `loompy`, `optuna`, `statsmodels` y `tdigest`, y apuntar `model_directory` al repositorio local de Geneformer-V1-10M). El coste computacional fue de 0,4753 horas de reloj en una GPU, equivalente a 0,4753 GPU-horas.

## Capacidades

- Clasificacion binaria de genes por sensibilidad a la dosis genica a partir de perfiles de expresion de celula unica.
- Clasificacion a nivel de gen mediante cabeza especifica, no generacion de texto libre.
- Inferencia sobre lotes de hasta 10.000 celulas por clase en la configuracion de entrenamiento.
- Extraccion de representaciones celulares del backbone Geneformer-V1-10M (reutilizable para otras tareas de red biologica).
- Evaluacion integrada con la funcion `validate()` del repositorio oficial, que devuelve exactitud, macro-F1 y AUROC.
- Soporte de validacion cruzada con particiones deterministas y metricas por pliegue.
- No dispone de tool calling, function calling, capacidades de agente, modo de pensamiento ni procesamiento multimodal.
- Capacidades multilingues: no aplicables; unico idioma declarado, ingles.

## Casos de uso

- Auditoria de reproducibilidad: permite verificar de forma independiente el AUROC de 0,91 reportado en el articulo, comparando los 0,9159 +/- 0,0380 obtenidos aqui pliegue a pliegue mediante `fold_metrics_detail.csv`.
- Analisis de sensibilidad a dosis en estudios de regulacion genica: clasificar un panel de factores de transcripcion como sensibles o insensibles a dosis usando perfiles de celula unica antes de priorizar experimentos de perturbacion.
- Priorizacion de dianas terapeuticas: los TFs sensibles a dosis son candidatos a sufrir efectos de haploinsuficiencia; el clasificador ayuda a filtrar listas largas de TFs en estudios de enfermedad.
- Integracion en pipelines de solapamiento de datos: la salida binaria por gen puede alimentar analisis posteriores de enriquecimiento funcional o de redes de coexpresion, con metricas de confianza derivadas de los cinco pliegues.
- Docencia y formacion: el repositorio incluye entorno congelado (`pip_freeze.txt`), manifiesto de hashes (`weights_manifest.json`) y registro de licencias, lo que lo hace util como plantilla de laboratorio reproducible.
- Verificacion de protocolos de ajuste fino: permite comparar variantes de hiperparametros (por ejemplo, distintas tasa de aprendizaje o numero de capas congeladas) contra una linea base creible en 0,47 GPU-horas en V100.
- Analisis de incertidumbre: la dispersion entre pliegues (AUROC de 0,8775 a 0,9793) sirve para calibrar cuan estable es la clasificacion de un TF concreto segun la particion.

## Benchmarks y rendimiento

| Metrica | Esta reproduccion | Articulo |
|---|---|---|
| AUROC (validacion cruzada, 5 pliegues) | 0,9159 +/- 0,0380 | 0,91 |
| AUROC por pliegue | 0,9665 / 0,9232 / 0,9793 / 0,8775 / 0,8851 | no disponible |
| Exactitud por pliegue | 0,8960 / 0,8283 / 0,9355 / 0,8145 / 0,8028 | no disponible |
| Macro-F1 por pliegue | 0,8957 / 0,8281 / 0,9355 / 0,8124 / 0,7925 | no disponible |
| Exactitud agregada (106.006 decisiones) | 0,8577 | no disponible |

Matriz de confusion agregada (filas = real, columnas = predicho; 0 = sensible a dosis, 1 = insensible a dosis): `[[41016, 9394], [5688, 49908]]`. El modelo incurre en mas falsos positivos de insensibilidad (9394) que falsos positivos de sensibilidad (5688), es decir, tiende a clasificar como insensible a dosis algunos TFs realmente sensibles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano del repositorio (0,2 GB con cinco pliegues, aproximadamente 40 MB por juego de pesos) el modelo cabe con holgura en cualquier GPU de consumo con 4 GB o mas, asumiendo memoria adicional para el lote de celulas.
- GPU utilizada en entrenamiento: 1x Tesla V100-PCIE-32GB, con 0,4753 horas de reloj por ejecucion completa de los 5 pliegues.
- GPU recomendadas: V100-32GB (referencia declarada); en inferencia, cualquier GPU de centro de datos (A100, H100) o de consumo reciente (RTX 3090, RTX 4090) es suficiente.
- Cabe en GPU de consumo: si, condicionado por la memoria necesaria para cargar los datos de celula unica en lotes; no se especifica la huella maxima de memoria.
- Opciones de despliegue: scripts y cuadernos del repositorio oficial `ctheodoris/Geneformer` (funciones `Classifier` y `validate`); no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; no se reportan tiempos por inferencia ni celdas procesadas por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tarea de dosificacion genica) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta reproduccion (5 pliegues de Geneformer-V1-10M) | 10M (modelo base) | no disponible | AUROC 0,9159 +/- 0,0380 | Apache-2.0 | Hugging Face, pesos y manifiestos |
| Geneformer-V1-10M oficial (ctheodoris) | 10M | no disponible | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face `ctheodoris/Geneformer` |
| Geneformer-V2-104M oficial | 104M | 4096 tokens (segun documentacion oficial, no verificada aqui) | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face `ctheodoris/Geneformer` |
| Geneformer-V2-316M oficial | 316M | 4096 tokens (segun documentacion oficial, no verificada aqui) | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face `ctheodoris/Geneformer` |

## Limitaciones y advertencias

- No son los pesos oficiales de Geneformer: la model card indica explicitamente que se trata de clasificadores de pliegue entrenados de nuevo, no de pesos ajustados oficiales.
- No afiliado ni respaldado por los autores originales; es una reproduccion academica independiente.
- Los datos de ejemplo (`ctheodoris/Genecorpus-30M`, subconjunto de 50.000 celulas) no se redistribuyen, de modo que la reproducibilidad completa depende de descargarlos por separado.
- Evaluacion limitada a un unico conjunto de 50.000 celulas y a una tarea binaria; no se reportan resultados de generalizacion a otros tejidos, especies o conjuntos de datos.
- Riesgo de falsos negativos de sensibilidad: 9394 TFs sensibles clasificados como insensibles en la matriz de confusion agregada, lo que puede descartar dianas relevantes.
- Dispersion notable entre pliegues (AUROC de 0,8775 a 0,9793), por lo que predicciones individuales deben interpretarse con cautela.
- Unico idioma declarado: ingles; no hay soporte ni validacion fuera de ese ambito.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion con atribucion; no obstante, el uso en aplicaciones clinicas no esta validado ni respaldado.
- No se proporcionan datos de calibracion de probabilidades, intervalos de confianza por gen ni analisis de sesgo poblacional.
- El campo `pipeline` no esta definido en la ficha de Hugging Face, lo que puede dificultar el consumo automatico mediante librerias como `transformers.pipeline`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/happyRud/repro-s202-geneformer-tf-dosage-sensitivity-v1-10m-cv5-default
- Repositorio oficial de Geneformer (codigo y pesos): https://huggingface.co/ctheodoris/Geneformer
- Conjunto de datos GeneCorpus-30M: https://huggingface.co/ctheodoris/Genecorpus-30M
- Articulo original: Theodoris CV, Xiao L, Chopra A, et al. *Transfer learning enables predictions in network biology*. Nature 616, 616-624 (2023)
- DOI del articulo: https://doi.org/10.1038/s41586-023-06139-9
- PMC: PMC10949956
