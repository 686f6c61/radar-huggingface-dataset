# m-m-pruthvi-raj/enzyme-retrieval

## Resumen

Enzyme retrieval (v7) es un sistema de recuperación y clasificación de enzimas desarrollado por el usuario m-m-pruthvi-raj y publicado en Hugging Face. Su función es predecir números EC (Enzyme Commission) a partir de una reacción química representada como SMILES. El paquete combina redes neuronales sobre huellas dactilares (fingerprints) de reacciones con un modelo BERT de reacciones (rxnfp, de Schwaller et al.) afinado para la predicción de EC, y todo el pipeline de inferencia se ejecuta en CPU con numpy y scipy, sin acceso a red.

El repositorio tiene un tamaño de 4.1 GB y está etiquetado con `leak-curber`, `enzyme` y `leaderboard`, lo que sugiere que se ha desarrollado en el contexto de una competición o leaderboard con control de fugas de datos. Incluye módulos propios para el parseo de SMILES sin dependencias (`chem.py`, `features.py`, `featurize.py`, `desc.py`), redes sobre fingerprints dispersos con cabezas EC jerárquicas (`tmlp.py`, `tnp.py`), y el BERT de reacciones afinado (`tbert.py`, `nbert.py`, `tok.py`). Los pesos de mezcla entre modelos se almacenan en `weights/blend.json`.

La relevancia actual radica en su enfoque de despliegue ligero: un sistema de clasificación enzimática que no requiere GPU ni conexión a red en inferencia, lo que facilita su integración en pipelines bioinformáticos o entornos con restricciones de recursos. No obstante, la información pública disponible es muy limitada: no se especifican parámetros, contexto, licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble: redes sobre fingerprints TF-IDF de reacciones (MLP con cabezas EC jerárquicas) + BERT de reacciones (rxnfp) afinado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Capa de entrada en int8 en las redes de fingerprints; resto en numpy (float) |
| Idiomas soportados | no disponible (dominio químico, no lingüístico) |
| Licencia | no disponible (el BERT base rxnfp es MIT según la model card) |
| Formato de pesos | JSON (`weights/blend.json`) y pesos en numpy; tamaño del repo 4.1 GB |

## Arquitectura y entrenamiento

El sistema es un ensemble de dos familias de modelos. Por un lado, redes neuronales sobre fingerprints TF-IDF de reacciones generados a partir de fragmentos circulares de reactivos y productos, fragmentos ganados y perdidos, identidad molecular y descriptores globales. Estas redes se entrenaron en PyTorch pero se ejecutan en numpy en inferencia, con la capa de entrada cuantizada a int8. Por otro lado, se emplea el BERT de reacciones preentrenado rxnfp (Schwaller et al., licencia MIT), afinado para la predicción de números EC y también ejecutado en numpy.

La combinación de ambos modelos y sus pesos se seleccionó sobre una partición local con control de fugas (`leak-curber`), lo que indica que se prestó atención a evitar filtración de datos entre entrenamiento y validación. El entrenamiento se realizó en un notebook de Kaggle con GPU (`v7_kaggle.ipynb`). No se dispone de información sobre el número de tokens, la composición del dataset, ni si hubo RLHF o DPO (en un dominio de clasificación química estos últimos no serían aplicables). Tampoco se detallan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Predicción de números EC a partir de reacciones químicas en formato SMILES.
- Parseo de SMILES sin dependencias externas (implementación propia en `chem.py`).
- Generación de fingerprints de reacción mediante TF-IDF con fragmentos circulares de reactivos y productos.
- Clasificación jerárquica de EC mediante cabezas específicas en las redes de fingerprints.
- Inferencia solo en CPU con numpy y scipy, sin acceso a red.
- Cuantización int8 de la capa de entrada para reducir huella de memoria.
- Ensemble configurable mediante `weights/blend.json`.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Anotación automática de reacciones en bases de datos químicas: el modelo predice el número EC de una reacción a partir de su SMILES, lo que permite etiquetar grandes volúmenes de reacciones sin intervención manual y sin GPU.
- Integración en pipelines bioinformáticos en entornos sin red: al ejecutarse solo con numpy y scipy en CPU, puede desplegarse en clústeres aislados o contenedores sin acceso a internet.
- Filtrado previo en búsquedas de enzimas: dado un conjunto de reacciones candidatas, el ensemble asigna números EC para priorizar las candidatas antes de validaciones experimentales costosas.
- Herramienta de apoyo en laboratorios con recursos limitados: la ausencia de requisitos de GPU y de red facilita su uso en estaciones de trabajo modestas.
- Validación cruzada de anotaciones existentes: comparar las predicciones del modelo con los números EC ya anotados en una base de datos para detectar posibles errores o inconsistencias.
- Prototipado de clasificadores enzimáticos en investigación: el código modular (`chem.py`, `features.py`, `tbert.py`, etc.) permite reutilizar componentes para experimentos propios de clasificación de reacciones.
- Benchmarking en leaderboards de química: las etiquetas `leaderboard` y `leak-curber` indican que el sistema está pensado para evaluarse en competiciones con control de fugas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia es solo en CPU con numpy y scipy.
- GPU recomendadas: no se requiere GPU; el entrenamiento se realizó en una GPU de Kaggle (modelo no especificado).
- Cabe en consumer GPU: no aplica (no requiere GPU).
- Opciones de despliegue: ejecución directa de los módulos Python (`tmlp.py`, `tnp.py`, `tbert.py`, `nbert.py`) con numpy y scipy; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.
- Tamaño del repositorio: 4.1 GB, lo que condiciona el espacio en disco y la memoria necesaria para cargar los pesos.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa con alternativas concretas. Como referencia cualitativa, el componente BERT de reacciones se basa en rxnfp (Schwaller et al., MIT), pero no se han publicado métricas que permitan comparar el ensemble con otros clasificadores de EC.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| enzyme-retrieval (v7) | no disponible | no disponible | no disponible | no disponible | Hugging Face (repo 4.1 GB) |
| rxnfp (BERT de reacciones base) | no disponible | no disponible | no disponible | MIT | público (Schwaller et al.) |
| Alternativas de clasificación EC | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Información pública muy escasa: no se especifican parámetros, contexto, licencia ni idiomas, lo que dificulta evaluar su idoneidad en producción.
- Licencia no disponible: no puede confirmarse si el uso comercial está permitido; el componente rxnfp es MIT, pero la licencia del ensemble completo no se declara.
- Riesgo de alucinación en sentido amplio: al ser un clasificador, el riesgo se traduce en asignaciones de EC incorrectas o de baja confianza; no se documentan umbrales ni calibración.
- Sesgos desconocidos: no hay información sobre la composición del dataset de entrenamiento ni sobre su cobertura de clases EC.
- Dependencia de la calidad del SMILES: el parseo propio de SMILES puede fallar o degradarse con representaciones no canónicas o mal formadas.
- Tamaño del repositorio de 4.1 GB: puede ser problemático en entornos con espacio limitado.
- Sin benchmarks publicados: no es posible verificar el rendimiento frente a alternativas.
- Etiquetas `leak-curber` y `leaderboard`: sugieren un contexto de competición; conviene verificar que el modelo no esté sobreajustado a la partición local empleada.

## Enlaces

- Hugging Face: https://huggingface.co/m-m-pruthvi-raj/enzyme-retrieval
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
