# deep-plasma-phenotyping/somascan-ad-classification-tabpfn-v2

## Resumen

El repositorio `deep-plasma-phenotyping/somascan-ad-classification-tabpfn-v2` contiene 33 modelos ligeros de clasificacion tabular que predicen fenotipos discretos asociados a la enfermedad de Alzheimer (uso de medicacion, genotipo APOE, patologia vascular, sexo, entre otros) a partir de proteomica plasmatica medida con la plataforma SomaScan 7K (v4.1). Lo desarrolla el equipo `deep-plasma-phenotyping` en el marco del articulo *Fusing depth and breadth in plasma proteomics to scale deep Alzheimer's phenotyping to global cohorts* (Tasaki et al., *Nat. Aging* 2026).

Cada fenotipo es un modelo independiente: un estudiante TabM (ensemble de MLP con embeddings lineales a trozos) destilado a partir de un profesor TabPFN v2, un modelo fundacional tabular. El profesor se descarta en inferencia, de modo que solo se distribuyen los pesos del estudiante (~22 MB por fenotipo) y metadatos JSON. La entrada son 7.287 aptameros SomaScan normalizados ANML y expresados como logaritmo natural de RFU, de los que cada modelo usa unos 500 seleccionados por CatBoost.

La relevancia practica es doble: por un lado, permite fenotipado profundo a escala de cohortes sin depender de un modelo fundacional pesado en produccion; por otro, los estudiantes igualan o superan al profesor en validacion cruzada agrupada por persona (ROC-AUC medio de 0,662 frente a 0,658 en los 26 fenotipos binarios), lo que valida la destilacion como estrategia de despliegue. Uso exclusivamente de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TabM (ensemble de MLP con embeddings lineales a trozos) destilado de TabPFN v2 |
| Parametros totales | no disponible (pesos de ~22 MB por fenotipo en `.pt`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin contexto secuencial) |
| Tipos de cuantizacion | no disponible (solo pesos PyTorch `.pt`; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Prior Labs License (Apache 2.0 con requisito adicional de atribucion), `license_name: prior-labs-license` |
| Formato de pesos | PyTorch `.pt` (`models/<id>_student_tabm.pt`) + `meta/<id>.json` |

Datos adicionales del repositorio: tamano total ~0,7 GB, 33 fenotipos (26 binarios y 7 multiclase con 3-6 clases), 7.287 aptameros en el esquema de entrada (`input_schema.csv`), ~500 aptameros seleccionados por modelo, libreria `tabpfn`, pipeline `tabular-classification`.

## Arquitectura y entrenamiento

El proceso de construccion tiene cuatro pasos documentados en la model card. Primero, un pre-filtrado de caracteristicas con CatBoost que ordena los aptameros y pasa los 500 mejores al profesor; el autor aclara que es reduccion de capacidad para ajustarse al limite de entrada de TabPFN, no seleccion de caracteristicas en sentido estricto. Segundo, el profesor es el clasificador TabPFN v2 (`tabpfn-v2-classifier.ckpt`), un modelo fundacional tabular. Tercero, se destila a un estudiante TabM entrenado para reproducir las probabilidades de clase del profesor sobre un conjunto de transferencia aumentado con GMM (`gmm:10000`). Cuarto, el profesor se elimina y solo se distribuyen el estudiante y sus metadatos; no hay escalado de caracteristicas en inferencia.

En inferencia, las probabilidades por miembro del ensemble TabM se promedian con sigmoide (binarios) o softmax (multiclase), y el campo `classes` de cada `meta.json` mapea la salida a la etiqueta original. El estudiante se destila de forma independiente dentro de cada uno de los 10 folds agrupados por persona del articulo, lo que permite comparar directamente con los resultados publicados. No se documenta el numero de tokens ni datos de RLHF/DPO porque no es un modelo de lenguaje.

## Capacidades

- Clasificacion tabular de 33 fenotipos discretos relacionados con Alzheimer: 26 binarios y 7 multiclase (3-6 clases).
- Prediccion de etiqueta y de probabilidades por clase (`--proba`, columnas `<name>::<classlabel>`).
- Seleccion de subconjunto de fenotipos por nombre o `target_id` (`--target dcfdx,apoe_genotype`) y listado (`--list`).
- Entrada flexible: CSV/TSV con columna de identificador opcional (`sample_id` / `SAMPLE.ID`) y columnas de aptamero por nombre; el orden de columnas es irrelevante y las columnas extra se ignoran.
- Requiere datos completos: no incluye imputador y rechaza celdas NaN.
- Capacidades de lenguaje, vision, audio, tool calling o agentes: no disponibles (modelo tabular, no generativo).

## Casos de uso

- Fenotipado de cohortes de investigacion en Alzheimer: aplicar los 33 modelos sobre una matriz SomaScan 7K para obtener etiquetas poblacionales de uso de medicacion, genotipo APOE, patologia vascular o sexo sin entrenar modelos nuevos, gracias a que cada estudiante ocupa ~22 MB y el pipeline solo depende de paquetes publicos.
- Validacion de genotipo APOE a partir de proteomica: el modelo de genotipo APOE alcanza 0,982 de exactitud en validacion cruzada, por lo que puede usarse como control de calidad o cribado cuando no hay genotipado disponible.
- Estudios de asociacion a escala global: al ser modelos ligeros y deterministas, permiten replicar el fenotipado en cohortes externas con el mismo panel SomaScan y comparar con los resultados del articulo, que usa la misma particion de 10 folds.
- Integracion en pipelines bioinformaticos: `predict.py` acepta TSV con columnas extra ignoradas y devuelve CSV con `sample_id` mas una columna por fenotipo, lo que facilita encadenarlo a flujos existentes de normalizacion ANML y calculo de `ln(RFU)`.
- Analisis de subconjuntos de fenotipos: usar `--target` para ejecutar solo los modelos relevantes en un estudio concreto (por ejemplo, solo fenotipos vasculares) y reducir tiempo de computo.
- Auditoria y reproducibilidad metodologica: `parity_table.csv` y `phenotypes.tsv` permiten revisar metrica, numero de clases y comparacion profesor-estudiante por fenotipo antes de adoptar un modelo en un analisis.

## Benchmarks y rendimiento

Evaluacion en la particion exacta del articulo: 10 folds agrupados por persona, con destilacion independiente por fold.

| Tipo de tarea | Metrica | n | Profesor (media) | Estudiante (media) | Estudiante >= profesor |
|---|---|---|---|---|---|
| Binaria | ROC-AUC | 26 | 0,658 | 0,662 | 85% |
| Multiclase | macro OVR-AUC | 6 | 0,654 | 0,656 | 67% |
| Genotipo APOE | exactitud | 1 | 0,981 | 0,982 | no disponible |

Los valores por fenotipo estan en `parity_table.csv` del repositorio. No se han publicado en la informacion disponible resultados de benchmarks frente a otros modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; cada estudiante pesa ~22 MB en `.pt`, por lo que el conjunto completo de 33 modelos cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo es lo bastante pequeno para ejecutarse en CPU o en GPU de gama baja.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con unos pocos GB de VRAM, aunque el autor no publica requisitos minimos.
- Opciones de despliegue: script `predict.py` con PyTorch, `tabm`, `rtdl_num_embeddings`, NumPy y pandas; no se documentan exportaciones a ONNX, vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo tabular).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| somascan-ad-classification-tabpfn-v2 (estudiante TabM) | Tabular, 33 fenotipos | ~22 MB por fenotipo | no aplica | ROC-AUC 0,662 (binarios), 0,656 (multiclase) | Prior Labs License (Apache 2.0 + atribucion) | Hugging Face, repo 0,7 GB |
| TabPFN v2 (profesor, `Prior-Labs/TabPFN-v2-clf`) | Modelo fundacional tabular | no disponible | limite de entrada ~500 caracteristicas en este uso | ROC-AUC 0,658 (binarios), 0,654 (multiclase) | Prior Labs License | Hugging Face |
| somascan-ad-regression-tabpfn-v2 (repo hermano) | Tabular de regresion, fenotipos continuos | no disponible | no aplica | no disponible | no disponible | Hugging Face (companero) |

No se dispone de comparativas con otros modelos de clasificacion tabular en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: no es un dispositivo diagnostico y las predicciones son estimaciones a nivel poblacional.
- Especifico de plataforma: entrenado con mediciones de aptameros SomaScan; no es transferible a otras plataformas proteomicas sin recalibracion.
- Entrada obligatoria completa: no hay imputador y las celdas NaN se rechazan.
- Entrada esperada en `ln(RFU)` normalizado ANML; usar log2 o log10 produce predicciones invalidas.
- Los aptameros se identifican por SeqId (por ejemplo `seq.10001.7`) y cada modelo usa su propio subconjunto de ~500; el orden de columnas no importa, pero los nombres deben coincidir.
- Rendimiento moderado en fenotipos binarios (ROC-AUC medio 0,662) y multiclase (0,656); el genotipo APOE destaca con 0,982 de exactitud.
- Licencia: los pesos son derivados destilados de TabPFN v2 y exigen preservar la atribucion a Prior Labs / TabPFN al redistribuir o usar.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de datos de cohortes especificas, la generalizacion a otras poblaciones no esta documentada en la model card.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero si existe riesgo de predicciones erroneas en muestras fuera de distribucion.

## Enlaces

- Hugging Face: https://huggingface.co/deep-plasma-phenotyping/somascan-ad-classification-tabpfn-v2
- Articulo: https://doi.org/10.1038/s43587-026-01280-2
- Navegador de resultados por fenotipo: https://www.radc.rush.edu/projects/blood-phenome/index.htm
- Pipeline: https://github.com/stasaki/tabpfn-pipeline
- Licencia Prior Labs: https://priorlabs.ai/tabpfn-license/
- Repo hermano de regresion: `somascan-ad-regression-tabpfn-v2` (mismo autor en Hugging Face)
